<!-- Fiche assemblée par FableEtudes/campagnes/math-3eme-sec-math/assembler-fiche.py à partir des
     lectures par chapitre. Page PDF = page imprimée. -->

# Mathématiques : 3ᵉ année secondaire, section Mathématiques (`3eme-sec-math`) · manuel officiel CNP

> **Sources (dossier Drive `cnp-officiel/manuels`)** :
>
> - **Manuel élève, tome 1** : code **222343P00** (238 p.), chapitres 1 à 12 (analyse, suites, statistiques, probabilités).
> - **Manuel élève, tome 2** : code **222344P00** (216 p.), chapitres 1 à 11 (géométrie, complexes, dénombrement, arithmétique).
> - **Guide enseignant** : aucun au corpus pour ce couple ; le manuel élève fait référence.
> - **Lecture** : décembre 2026, toutes les pages vues en image (formules et figures absentes de la couche texte).
> - **Langue d'enseignement** : fr. **subject id** : `math-3eme-sec-math`. **gradeSlug** : `3eme-sec-math`.

## 1. Cadre & compétences

Le manuel ne reproduit pas le programme officiel. Sa préface (p.3 de chaque tome) annonce six rubriques par chapitre :
« Pour commencer » (consolider les acquis), « Cours » (activités pour chercher, expérimenter, modéliser, conjecturer et
démontrer, puis résultats à retenir), « QCM - Vrai ou faux » (autoévaluation ; apprentissage progressif des règles logiques),
« Mobiliser ses compétences » (problèmes intégratifs), « Exercices et problèmes » (dont « Avec l'ordinateur ») et
« Math-culture ». Le manuel n'imprime aucune réponse : les réponses marquées « complément du lecteur » viennent des lecteurs et
se re-résolvent avant tout emploi.

## 2. Plan annuel

Les deux tomes se suivent en parallèle dans l'année ; la fiche les numérote de 1 à 23, tome 1 puis tome 2. Conséquence à
connaître pour l'écriture : les fonctions trigonométriques (8) s'appuient sur la trigonométrie (15), et les probabilités (12) sur
le dénombrement (18).

| # | Chapitre | manuel | pages |
| --- | --- | --- | --- |
| 1 | Généralités sur les fonctions | 222343P00 | 5–20 |
| 2 | Continuité | 222343P00 | 21–39 |
| 3 | Limites et continuité | 222343P00 | 40–55 |
| 4 | Limites et comportements asymptotiques | 222343P00 | 56–79 |
| 5 | Nombre dérivé | 222343P00 | 80–99 |
| 6 | Fonction dérivée | 222343P00 | 100–117 |
| 7 | Exemples d'étude de fonctions | 222343P00 | 118–135 |
| 8 | Fonctions trigonométriques | 222343P00 | 136–155 |
| 9 | Suites réelles | 222343P00 | 156–172 |
| 10 | Limites de suites réelles | 222343P00 | 173–191 |
| 11 | Statistiques | 222343P00 | 192–220 |
| 12 | Probabilités | 222343P00 | 221–238 |
| 13 | Produit scalaire dans le plan | 222344P00 | 5–24 |
| 14 | Angles orientés | 222344P00 | 25–48 |
| 15 | Trigonométrie | 222344P00 | 49–69 |
| 16 | Rotations | 222344P00 | 70–90 |
| 17 | Nombres complexes | 222344P00 | 91–108 |
| 18 | Dénombrement | 222344P00 | 109–125 |
| 19 | Divisibilité dans ℕ | 222344P00 | 126–142 |
| 20 | Nombres premiers | 222344P00 | 143–155 |
| 21 | Vecteurs de l'espace | 222344P00 | 156–175 |
| 22 | Produit scalaire – Produit vectoriel dans l'espace | 222344P00 | 176–196 |
| 23 | Équations de droites et de plans. Équation d'une sphère | 222344P00 | 197–216 |

## 2.1 Chapitre 1 : Généralités sur les fonctions (manuel 222343, p.5-20)

**Page de garde (p.5)** : tome 1, chapitre 1. Citation : « Le livre de la nature est écrit dans un langage mathématique. » (Galilée).

Plan du manuel : 1. Rappels (1.1 Représentation graphique ; 1.2 Sens de variation d'une fonction ; 1.3 Fonctions paires – Fonctions impaires) ; 2. Restriction d'une fonction ; 3. Majorant – Minorant ; 4. Fonctions affines par intervalles (4.1 Définition d'une fonction affine par intervalles ; 4.2 Fonction partie entière) ; 5. La fonction x ↦ √(g(x)) ; 6. Opérations sur les fonctions. Puis QCM – Vrai – Faux, Mobiliser ses compétences, Exercices et problèmes (22), Avec l'ordinateur, Math-culture.

### Pour commencer (p.6)

- **Activité 1** (p.6) : le plan est muni d'un repère (O, i⃗, j⃗). Parmi les courbes C₁, C₂, C₃, C₄ et C₅ tracées, préciser celles qui représentent graphiquement une fonction et préciser l'ensemble de définition de la fonction en question. (Courbes : voir « Figures », F1.)
- **Activité 2** (p.6) : déterminer l'ensemble de définition de chacune des fonctions :
  - a. f : x ↦ (5x − 1)/(x + 3) ;
  - b. g : x ↦ √(1 − x) ;
  - c. h : x ↦ 4/(6 − x) − 1/x ;
  - d. k : x ↦ 1/√(1 + x) + 1/(x − 1).

### Cours : activités

**1. Rappels**

**1.1 Représentation graphique** (p.7)

- **Activité 1** (p.7) :
  1. Dans le plan muni d'un repère orthogonal (O, i⃗, j⃗), représenter les courbes C et C' d'équations respectives y = 1/(x − 2) et y = x² − 2x.
  2. Déterminer graphiquement le nombre de points d'intersection de C et C'.
  3. a. Montrer que si x² − 2x = 1/(x − 2) alors x³ − 4x² + 4x − 1 = 0. b. En déduire que le polynôme P défini par P(x) = x³ − 4x² + 4x − 1 admet au moins deux racines.
  4. a. Vérifier que 1 est une racine de P. b. En déduire les autres racines de P.
- **Activité 2** (p.7) : on a représenté dans un repère orthogonal les courbes C₁, C₂, C₃ des fonctions f, g et h définies sur [0, +∞[ par f : x ↦ √(x + 3) ; g : x ↦ √x + 3 ; h : x ↦ 2√(x + 3) + 3. Identifier chacune d'entre elles. (Figure F2.)

**1.2 Sens de variation d'une fonction** (p.7)

- **Activité 1** (p.7) : repère orthogonal. La courbe C (figure F3) est la représentation graphique d'une fonction f définie sur [−1, 3].
  1. Lire graphiquement les variations de f.
  2. Construire les courbes représentatives des fonctions −f : x ↦ −f(x) ; |f| : x ↦ |f(x)| ; h : x ↦ 2f(x). Expliquer le procédé de construction.
  3. Lire graphiquement les variations de chacune des fonctions −f, |f| et h.

**1.3 Fonctions paires – Fonctions impaires** (p.8)

- **Activité 1** (p.8) : repère orthogonal. f est une fonction paire définie sur ℝ. On a représenté l'ensemble {M(x, f(x)) tels que x ≥ 0} (figure F4). Reproduire la courbe donnée et achever le tracé de la courbe représentative de f.
- **Activité 2** (p.8) : g est une fonction impaire définie sur [−1, 1]. On a représenté l'ensemble {M(x, g(x)) tel que 0 < x ≤ 1} (figure F5).
  1. Reproduire la courbe donnée et achever le tracé de la courbe représentative de g.
  2. Quelle est l'image de 0 par g ?
  3. Donner l'expression de g(x) pour tout x ∈ [−1, 1].

**2. Restriction d'une fonction** (p.8-9)

- **Activité 1** (p.8) : 1. Représenter la parabole C, représentative de la fonction f définie sur ℝ par f(x) = x² + 6x + 5. 2. On désigne par C' l'ensemble des points de C d'abscisses appartenant à l'intervalle [−3, 0] et par g la fonction dont la représentation graphique est C'. Colorier C' et donner l'expression de g.
- **Activité 2** (p.9) : f définie sur ℝ par f(x) = 2|x − 2| − |x + 3| − x². 1. Donner l'expression de la fonction g, restriction de f à l'intervalle [2, +∞[. 2. Représenter graphiquement g.
- **Activité 3** (p.9) : repère orthonormé.
  1. Pour tout x > 0, P est le point de (O, i⃗) d'abscisse x. a. Montrer qu'il existe un unique point M d'ordonnée positive, tel que le triangle OPM soit rectangle en P et d'aire égale à 1. b. Sur quelle courbe varie le point M lorsque P varie ? c. On désigne par g la fonction qui à x associe l'ordonnée de M. Donner l'expression de g. d. Pour quelles valeurs de x a-t-on 2 ≤ g(x) ≤ 10 ?
  2. Pour tout x > 0, N est le point de coordonnées (0, g(x)). Existe-t-il une valeur de x pour laquelle le périmètre du rectangle OPMN est égal à 2 ?

**3. Majorant – Minorant** (p.9-10)

- **Activité 1** (p.9-10) : on a représenté la courbe d'une fonction f définie sur ]−∞, 5] (figure F6). Répondre par vrai ou faux :
  1. La fonction f admet un maximum sur ]−∞, 5] en −2/3.
  2. La restriction de f à ]−∞, 0] admet un maximum en −2/3.
  3. La fonction f admet un maximum sur ]−∞, 5] en 2.
  4. Le réel −4.5 est un minimum de la fonction f sur ]−∞, 5].
  5. La restriction de f à ]−2, 2] admet un minimum en 0.
  6. Pour tout x ∈ ]−∞, 5], f(x) ≤ 4.
  7. Pour tout x ∈ ]−∞, 5], f(x) ≤ 10.
  8. Pour tout x ∈ ]−∞, 5], −4.5 ≤ f(x).
  9. Pour tout x ∈ ]−∞, 5], −6 ≤ f(x).
  10. Pour tout x ∈ ]−∞, 5], −5 ≤ f(x) ≤ 3.
  - Complément du lecteur : 1 F ; 2 V ; 3 V ; 4 F (−4,5 est un minorant non atteint) ; 5 V ; 6 F ; 7 V ; 8 V ; 9 V ; 10 F.
- **Activité 2** (p.10) : repère orthonormé. f définie sur ℝ par f(x) = (x + 1)/(|x| + 1). Montrer que tous les points de la courbe C de f se trouvent dans la région du plan délimitée par les droites y = −1 et y = 1.

**4. Fonctions affines par intervalles**

**4.1 Définition d'une fonction affine par intervalles** (p.10-11)

- **Activité 1** (p.10) : un cycliste se dirige de la ville B vers la ville A. d(t) est la distance (en km) qui à l'instant t (en heure) le sépare de la ville A ; d est la fonction qui à t associe d(t). La courbe C (figure F7) représente d. 1. Quelle est la distance qui sépare les deux villes ? 2. Au bout de combien de temps le cycliste arrivera-t-il à la ville A ? 3. Donner l'expression de d(t) pour tout t ∈ [0, 4].
- **Activité 2** (p.11) : repère orthonormé, A(0, 4), B(3, 0), C(−3, 0) fixes ; M point variable de la droite (BC), d'abscisse x. H est le projeté orthogonal de M sur (AB), K le projeté orthogonal de M sur (AC). 1. On considère f : x ↦ MH + MK. Donner l'expression de f(x) pour tout réel x. 2. Montrer que la restriction de f à [−3, 3] est une fonction constante. 3. Déterminer les valeurs de x pour lesquelles MH + MK = 6. 4. Existe-t-il des points M tels que MH = MK ?

**4.2 Fonction partie entière** (p.11)

- **Activité 1** (p.11) :
  1. Pour chacun des réels suivants, donner un encadrement entre deux entiers consécutifs : −1.2 ; −1.99999999 ; 56/49 ; −√3 ; 5√13 ; π ; −2π.
  2. Pour chacun des réels suivants, déterminer le plus grand entier qui lui est inférieur : 5.1 ; −5.000002 ; √26 ; −76/15 ; 4 + √3.
- **Activité 2** (p.11) : déterminer et représenter graphiquement la restriction de la fonction partie entière à l'intervalle [−3, 2].

**5. La fonction x ↦ √(g(x))** (p.12)

- **Activité 1** (p.12) : triangle ABC rectangle en A (figure : hypoténuse BC = 5), AC = x et AB = y. 1. Exprimer y en fonction de x. 2. En déduire l'aire de ABC.
- **Activité 2** (p.12) : f : x ↦ √x. 1. Pour quelles valeurs de x les réels f(x²), f(x + 2) et f(1/x) existent-ils ? 2. En déduire l'ensemble de définition de k : x ↦ f(x²), m : x ↦ f(x + 2) et s : x ↦ f(1/x).
- **Activité 3** (p.12) : donner l'ensemble de définition de f : x ↦ √(x² − 1) ; g : x ↦ √(1/x² − 1/x + 2) ; h : x ↦ √(1/(x − 1)) ; k : x ↦ 1/√|x − 1|.
- **Activité 4** (p.12) :
  1. f définie et positive sur un intervalle I. a. Montrer : si f est croissante sur I alors √f est croissante sur I ; si f est décroissante sur I alors √f est décroissante sur I. b. Montrer que si f est majorée sur I alors √f est majorée sur I.
  2. Préciser l'ensemble de définition et étudier les variations de m : x ↦ √(x − 3) ; h : x ↦ 1/(2√(x² + 1)) ; k : x ↦ √(x(1 − x)).

**6. Opérations sur les fonctions** (p.13)

- **Activité 1** (p.13) :
  1. Vérifier que pour toutes fonctions f et g définies sur un même ensemble D, f + g = g + f ; fg = gf.
  2. f, g et h définies pour tout réel x par f(x) = (x − 1)² − 2 ; g(x) = x − 1 et h(x) = 2|x − 2| − |x + 3|. Donner les expressions de f + h ; fg ; h² ; 2f + 3g³.
  3. a. Résoudre dans ℝ les équations f(x) = 0 et h(x) = 0. b. Donner l'ensemble de définition des fonctions x ↦ 1/f(x) ; x ↦ 1/h(x) ; x ↦ 1/h²(x) ; x ↦ f(x)/g(x) ; x ↦ h(x)/g(x).
- **Activité 2** (p.13) : 1. Montrer que si f et g sont croissantes, alors f + g est croissante. 2. Montrer que si f et g sont décroissantes, alors f + g est décroissante. 3. Donner les variations de f : x ↦ −x + 5 + 1/x sur ]0, +∞[ et de g : x ↦ x² − 1 + √(x + 3) sur [1, +∞[.

### Cours : résultats à retenir (VERBATIM)

Encadrés bleus = rappels (marge) ; encadrés orange = résultats du cours. Aucun n'est dit « admis ».

> **Rappel, sens de variation** (p.7) : « Soit f une fonction définie sur un intervalle I.
> – La fonction f est croissante sur I si pour tous réels a et b de I tels que a ≤ b, f(a) ≤ f(b).
> – La fonction f est décroissante sur I si pour tous réels a et b de I tels que a ≤ b, f(a) ≥ f(b).
> – La fonction f est constante sur I si pour tous réels a et b de I, f(a) = f(b).
> Une fonction est dite monotone sur un intervalle I lorsqu'elle est croissante sur I ou décroissante sur I. »

> **Rappel, fonction paire** (p.8) : « Le plan est muni d'un repère orthogonal (O, i⃗, j⃗). Soit f une fonction définie sur un ensemble D. On dit que f est une fonction paire si pour tout x appartenant à D, –x appartient à D et f(–x) = f(x). La fonction f est paire, si et seulement si, sa courbe représentative est symétrique par rapport à l'axe des ordonnées. »

> **Rappel, fonction impaire** (p.8) : « Le plan est muni d'un repère (O, i⃗, j⃗). Soit f une fonction définie sur un ensemble D. On dit que f est une fonction impaire si pour tout x appartenant à D, –x appartient à D et f(–x) = –f(x). La fonction f est impaire, si et seulement si, sa courbe représentative est symétrique par rapport à l'origine du repère. »

> **Définition** (p.9) : « Soit f une fonction définie sur un ensemble E et C sa représentation graphique dans un repère (O, i⃗, j⃗). Soit D une partie de E. On appelle restriction de la fonction f à D, la fonction g définie sur D par g(x) = f(x), pour tout x de D. La représentation graphique de g est l'ensemble des points de C ayant pour coordonnées (x, f(x)), x appartenant à D. »
> (Légende de la figure : « La fonction f est définie sur ℝ et g est la restriction de f à l'intervalle [a, b]. »)

> **Rappel, maximum** (p.10) : « Soit f une fonction définie sur un ensemble D. S'il existe un réel x₀ appartenant à D tel que pour tout x de D, f(x) ≤ f(x₀), on dit que la fonction f admet sur D un maximum en x₀ ou encore que f(x₀) est un maximum de f sur D. »

> **Rappel, minimum** (p.10) : « Soit f une fonction définie sur un ensemble D. S'il existe un réel x₀ appartenant à D tel que pour tout x de D, f(x₀) ≤ f(x), on dit que la fonction f admet sur D un minimum en x₀ ou encore que f(x₀) est un minimum de f sur D. »

> **Définition** (p.10) : « Soit f une fonction définie sur un ensemble D.
> • La fonction f est dite majorée sur D s'il existe un réel M tel que pour tout x de D, f(x) ≤ M.
> • La fonction f est dite minorée sur D s'il existe un réel m tel que pour tout x de D, m ≤ f(x).
> • La fonction f est dite bornée sur D s'il existe deux réels m et M tels que pour tout x de D, m ≤ f(x) ≤ M. »

> **Définition** (p.11) : « On appelle fonction affine par intervalles toute fonction définie sur une réunion d'intervalles et telle que sa restriction à chacun de ces intervalles soit affine. »

> **Définition** (p.11) : « • On appelle partie entière d'un réel x et on note E(x), le plus grand entier inférieur ou égal à x. • On appelle fonction partie entière la fonction qui à tout réel associe sa partie entière. »

> **Encadré sans titre** (p.11) : « Soit E la fonction partie entière. Pour tout réel x, il existe un entier n tel que x appartient à [n, n+1[. On a alors E(x) = n. »

> **Théorème** (p.13) : « Soit f une fonction définie et positive sur un intervalle I.
> • Si f est croissante sur I alors √f est croissante sur I.
> • Si f est décroissante sur I alors √f est décroissante sur I.
> • Si f est majorée sur I alors √f est majorée sur I. »
> (Démonstration demandée à l'élève dans l'activité 4, p.12 ; non imprimée.)

> **Texte de cours, opérations** (p.13, hors encadré) : « Soit D une partie de ℝ. Nous pouvons munir l'ensemble des fonctions définies sur D et à valeurs dans ℝ d'une addition, d'une multiplication et de la multiplication par un réel de la manière suivante :
> • La fonction f + g est la fonction définie sur D par (f + g)(x) = f(x) + g(x).
> • La fonction f g est la fonction définie sur D par (fg)(x) = f(x).g(x).
> • Pour tout réel λ, la fonction λf est la fonction définie sur D par (λf)(x) = λ.f(x). »

> **Encadré bleu, inverse et quotient** (p.13) : « Soit f et g deux fonctions définies sur un ensemble D telles que g(x) ≠ 0 pour tout x ∈ D. La fonction x ↦ 1/g(x) est notée 1/g. La fonction x ↦ f(x)/g(x) est notée f/g. »

Les propriétés « somme de deux fonctions croissantes (décroissantes) » sont démontrées par l'élève dans l'activité 2 (p.13), sans encadré.

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.15) : « Situation »

Dans le plan muni d'un repère, on a représenté les fonctions f et g définies sur ]1, +∞[ par f(x) = √(x + 2) et g(x) = √2/(x − 1) (figure F9).

1. Résoudre graphiquement l'équation f(x) = g(x).
2. On se propose de déterminer par le calcul la solution de l'équation f(x) = g(x). a. Vérifier que si α est une solution de f(x) = g(x), alors α est une solution de (x − 1)²(x + 2) = 2. b. Résoudre l'équation (x − 1)²(x + 2) = 2. c. En déduire la solution de f(x) = g(x).
3. Résoudre graphiquement les inéquations f(x) > g(x) et f(x) < g(x).
4. Représenter graphiquement la fonction h définie sur ]1, +∞[ par h(x) = √2/(x − 1) si x ∈ ]1, α] ; h(x) = √(x + 2) si x > α.

(Solution non imprimée. Complément du lecteur : (x − 1)²(x + 2) = x³ − 3x + 2, donc l'équation devient x³ − 3x = 0 et α = √3.)

### QCM (p.14) : « Cocher la réponse exacte. »

1. La fonction f définie sur [−1, +∞[ par f(x) = 3x/(1 + |x|) : ☐ est paire ; ☐ est impaire ; ☐ n'est ni paire, ni impaire.
2. Repère orthogonal. Une des courbes suivantes ne représente ni une fonction paire ni une fonction impaire. Laquelle ? ☐ C₁ ; ☐ C₂ ; ☐ C₃ (figure F8).
3. La fonction f définie sur ℝ par f(x) = 2/(x² + 4) : ☐ n'est pas majorée sur ℝ ; ☐ n'est pas minorée sur ℝ ; ☐ est bornée sur ℝ.
4. L'ensemble de définition de la fonction x ↦ √|4 − 2x| est : ☐ ]−∞, 2] ; ☐ [2, +∞[ ; ☐ ℝ.
5. L'ensemble de définition de la fonction x ↦ (2x³ − 1)/(1 − |x|) est : ☐ ℝ \ {1} ; ☐ ℝ \ {−1} ; ☐ ℝ \ {1, −1}.

**Réponses (complément du lecteur)** : 1 → ni paire, ni impaire (l'ensemble [−1, +∞[ n'est pas symétrique par rapport à 0) ; 2 → C₂ ; 3 → bornée (0 < f(x) ≤ 1/2) ; 4 → ℝ ; 5 → ℝ \ {1, −1}.

### Vrai ou faux (p.14) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Si f est une fonction paire définie sur ℝ, alors f(0) = 0.
2. Si f est bornée sur D, alors f admet un minimum sur D.
3. Si f admet un maximum sur D, alors f est bornée sur D.
4. Si f n'est pas bornée sur D, alors elle n'admet ni un minimum ni un maximum sur D.
5. Soit f une fonction définie sur [0, +∞[. Si la restriction de f à [1, 3] est bornée sur [1, 3], alors f est bornée sur [0, +∞[.

**Réponses (complément du lecteur)** : 1 F (x ↦ x² + 1) ; 2 F (x ↦ 1/x sur [1, +∞[, bornée sans minimum) ; 3 F (x ↦ −x² sur ℝ) ; 4 F (x ↦ x² a un minimum et n'est pas bornée sur ℝ) ; 5 F (x ↦ x).

### Exercices et problèmes (p.16-18) : 22 exercices

- **Ex. 1** (p.16) : déterminer l'ensemble de définition et étudier la parité de f : x ↦ x/(1 + x²) ; g : x ↦ √x ; h : x ↦ √|x| ; k : x ↦ x² − x + 1.
- **Ex. 2** (p.16) : f et g définies sur un même ensemble D, a et b deux réels. 1. Que peut-on dire des fonctions fg et af + bg lorsque f et g sont paires ? 2. Même question lorsque f et g sont impaires.
- **Ex. 3** (p.16) : repère orthonormé, courbes C et C' de f et g (figure F10). Dans chacun des cas suivants, préciser si f et g admettent un maximum ou un minimum sur I ; dans l'affirmative, préciser leurs valeurs et en quel(s) réel(s) ils sont atteints. a. I = [−1, 1] ; b. I = [1, 3] ; c. I = [−2, 4].
- **Ex. 4** (p.16) : 1. Déterminer le minimum sur ℝ de : a. f : x ↦ 1 + |x| + 2x² ; b. g : x ↦ |x + 1| − 4. 2. Déterminer le maximum sur ℝ de : a. h : x ↦ 1/(|x| + 3) + 1 ; b. k : x ↦ 2/(1 + x²) − 3.
- **Ex. 5** (p.16) : 1. Donner les variations sur ]0, 1[ de f : x ↦ (x − 1/2)² − 1/4. 2. En déduire celles de g : x ↦ 2/(x² − x) sur ]0, 1[. 3. Quel est le maximum de g sur ]0, 1[ ?
- **Ex. 6** (p.16) : 1. Majorer et minorer sur ℝ la fonction g : x ↦ x²/(x² + 1). 2. a. Montrer que pour tout réel x, |2x| ≤ x² + 1. b. Majorer et minorer sur ℝ la fonction x ↦ (x² − 2x)/(x² + 1).
- **Ex. 7** (p.16) : majorer et minorer : 1. sur [0, +∞[ la fonction x ↦ 1/(1 + √x) − 2 ; 2. sur ℝ la fonction x ↦ 1/(1 + (2 + x)²) + 1 ; 3. sur ℝ la fonction x ↦ 2/(1 + 1/(2 + x²)).
- **Ex. 8** (p.16) : repère orthogonal. P(x) = 2x² − 5x − 3 ; Q(x) = −x² + 2x − 1 ; R(x) = −2x² + x − 5. 1. Déterminer les zéros éventuels de P, Q et R. 2. En déduire, pour chaque trinôme, la position relative de sa courbe représentative et de l'axe des abscisses. 3. Résoudre alors les inéquations P(x)/Q(x) ≥ 0 ; R(x)/Q(x) < 0.
- **Ex. 9** (p.16-17) : repère orthonormé. Tracer la représentation graphique d'une fonction f telle que : f est définie sur [−4, 4] ; f est paire ; f(0) = 1 ; f est majorée par 5 sur [−4, 4] ; f est croissante sur [0, 1] et décroissante sur [1, 4] ; la restriction de f à [−4, 0] admet un minimum égal à −3. A-t-on une unique fonction qui vérifie ces conditions ?
- **Ex. 10** (p.17) : repère orthonormé. 1. Tracer les représentations graphiques de f et g définies sur ℝ par f(x) = |2x − 1| − 3x et g(x) = 2 − 2|x|. 2. Résoudre graphiquement dans ℝ l'inéquation |2x − 1| + 2|x| > 3x + 2.
- **Ex. 11** (p.17) : f(x) = 2x² − 4x sur ℝ, C_f sa courbe dans un repère orthogonal. 1. Tracer C_f. 2. g définie sur ℝ par g(x) = 2x² − 4|x|. a. Étudier la parité de g. b. Vérifier que les restrictions de f et g à [0, +∞[ sont égales. c. Tracer alors C_g.
- **Ex. 12** (p.17) : en utilisant des considérations sur la somme de fonctions, donner le sens de variation de : a. f(x) = −(1/2)x + 3 + 1/x sur ]0, +∞[ ; b. g(x) = x² + 1 + √x sur ]0, +∞[ ; c. h(x) = 1 − x² − √(x + 3) sur ]0, +∞[.
- **Ex. 13** (p.17) : (C) cercle de centre O et de rayon 1, M point variable sur le segment [OA] distinct de O et de A, OM = x (figure F11). 1. Exprimer l'aire S(x) du rectangle PQRS en fonction de x. 2. S est la fonction qui à x associe S(x). a. Quel est l'ensemble de définition de S ? b. Donner un majorant et un minorant de S. 3. a. Montrer que pour tout réel x, 4x²(1 − x²) ≤ 1. b. En déduire que S est majorée par 2. 4. Pour quelle valeur de x le quadrilatère PQRS est-il un carré ? Montrer que S admet un maximum en cette valeur.
- **Ex. 14** (p.17) : dans une feuille rectangulaire de dimension 21 cm × 30 cm, on découpe un carré suivant le schéma (carré dans un coin inférieur de la feuille). Avec ce carré on réalise un cylindre de révolution. 1. Quelle est la longueur du côté du plus grand carré que l'on puisse obtenir ? Calculer le volume du cylindre que ce carré permet de réaliser. 2. On découpe un carré de côté x. a. À quel intervalle appartient x ? b. Exprimer le volume V(x) du cylindre obtenu en fonction de x. c. Déterminer une valeur approchée de x à 1 cm près pour laquelle on obtient un cylindre de volume 400 cm³.
- **Ex. 15** (p.17) : 1. f : t ↦ −20t² + 880t + 100. a. Étudier le signe de f. b. Étudier les variations de f. Le comptable d'une entreprise, créée en janvier 1995, estime que les bénéfices annuels bruts de l'entreprise sont de B(t) = √(−20t² + 880t + 100) en milliers de dinars, t années après sa création. On note B la fonction qui modélise la situation. 2. Quel est l'ensemble de définition de B ? 3. Donner une estimation des bénéfices annuels bruts en janvier 2000. 4. a. À partir des variations de f, déterminer celles de B. b. En quelle année A_m les bénéfices annuels bruts atteindront-ils leur valeur maximale ? Donner une estimation de ce maximum. c. Quelles prédictions peut-on faire pour l'entreprise après l'année A_m ?
- **Ex. 16** (p.18) : repère orthonormé. 1. Tracer les représentations graphiques de f et g définies sur [0, +∞[ par f(x) = √(x + 1) − 1 et g(x) = 2x. 2. Résoudre graphiquement sur [0, +∞[ l'inéquation (√(x + 1) − 1)/√x ≤ 2√x.
- **Ex. 17** (p.18) : f(x) = x² − 6x + 6, C sa courbe dans un repère orthonormé. 1. Donner la forme canonique de f, c'est-à-dire trouver les réels a, b et c tels que pour tout réel x, f(x) = a(x + b)² + c. 2. Déterminer les variations de f. 3. Préciser par quelle transformation géométrique on obtient C à partir de la parabole d'équation y = x². 4. Tracer C. 5. Résoudre graphiquement, puis par le calcul, les inéquations f(x) ≤ 0, f(x) < 2 et f(x) ≥ −4.
- **Ex. 18** (p.18) : f définie sur [−2, +∞[ par f(x) = √(x + 2) − 3, C_f sa courbe dans un repère orthonormé. 1. Déterminer les variations de f. 2. Préciser par quelle transformation géométrique on obtient C_f à partir de la courbe d'équation y = √x. On considère h définie sur [−2, +∞[ par h(x) = −√(x + 2) + 3 et C_h sa courbe. 2. [sic, second « 2. »] Préciser la position relative de C_f et C_h. 3. Tracer C_f et C_h. 4. Soit Q le demi-plan d'inéquation y ≥ 0 et C la courbe (C_f ∪ C_h) ∩ Q. a. Mettre en évidence C sur un second graphique. b. De quelle fonction k, C est-elle la représentation graphique ?
- **Ex. 19** (p.18) : f définie sur ℝ \ {−3} par f(x) = (x − 1)/(x + 3), C sa courbe dans un repère orthonormé. 1. Déterminer les réels a, b et c tels que pour tout réel x différent de −3, f(x) = a/(x + b) + c. 2. Déterminer les variations de f. 3. Tracer C. 4. Déterminer graphiquement le nombre de solutions dans ℝ de l'équation (x − 1)/(x + 3) = x² − 4.
- **Ex. 20** (p.18) : repère orthonormé. Résoudre graphiquement le système S : y = 3/x ; y = x − 2.
- **Ex. 21** (p.18) : repère orthonormé. Résoudre graphiquement l'inéquation (x − 1)/(x − 3) ≤ 2.
- **Ex. 22** (p.18) : repère orthonormé. Résoudre graphiquement l'inéquation √(x − 3) ≤ x².

### Avec l'ordinateur (p.19)

Logiciel CABRI. f(x) = x² + 1 et g(x) = √x, courbes C_f et C_g dans un repère orthonormé, D la droite d'équation y = x. But : construire la courbe représentative de h définie sur ℝ par h(x) = √(x² + 1).
Étapes : 1. ouvrir un nouveau fichier CABRI ; 2. montrer les axes, ainsi que la grille ; 3. afficher puis appliquer l'expression x ^ 2 + 1 (C_f) ; 4. afficher √x en tapant x ^ 0.5, puis appliquer (C_g) ; 5. afficher puis appliquer l'expression x (droite D) ; 6. sélectionner un point M sur C_f ; 7. construire le point N de D ayant la même ordonnée que M, expliquer la construction ; 8. construire le point P de C_g ayant la même abscisse que N ; 9. construire le point Q tel que MNPQ soit un rectangle ; 10. avec l'outil « Lieu », tracer le lieu des points Q lorsque M varie sur C_f ; montrer qu'une équation de ce lieu est y = √(x² + 1).
(Figure : M(√3, 4) environ, N(4, 4), P(4, 2), Q(√3, 2).)

### Math-culture (p.20)

Augustin Cauchy publia en 1821 ses _Cours d'analyse_, qui eurent très grande audience et constituèrent le premier exposé rigoureux sur les fonctions numériques. Rénovant l'analyse fonctionnelle, il formalise, en particulier, les notions de limite, de fonction et de continuité sur un intervalle. (Portrait de Cauchy.)

### Notations et vocabulaire du manuel

- Repère : (O, i⃗, j⃗), « orthogonal » ou « orthonormé » ; axe des abscisses noté (O, i⃗). Point : A(0, 4), M(x, f(x)).
- Fonction : f : x ↦ f(x) ; courbe représentative / représentation graphique C, C', C_f, C_g. « Ensemble de définition » (jamais « domaine »).
- Intervalles à la française avec virgule : [−1, 3], ]−∞, 5], [0, +∞[. Ensemble privé : ℝ \ {1, −1}.
- Partie entière : **E(x)** (pas ⌊x⌋, pas [x]). Opérations : f + g, fg, λf, 1/g, f/g, √f, |f|, h².
- Décimaux écrits avec un point (−1.2 ; −4.5) dans le texte, avec une virgule sur une figure (−2,5 ; −4,5).
- Termes : croissante, décroissante, constante, monotone ; paire, impaire ; restriction ; majorée, minorée, bornée ; majorant, minorant ; maximum, minimum « en x₀ » ; fonction affine par intervalles ; fonction partie entière ; forme canonique ; trinôme ; zéros d'un trinôme.
- Croissance définie avec des inégalités larges ; « strictement croissante » n'est pas défini ici.

### Figures

- **F1 (p.6, Pour commencer 1)** : C₁ : courbe d'allure sinusoïdale, de x = −2 à x = 5 (extrémités pleines), passe par O, maximum ≈ 2 vers x ≈ 1,6, zéro vers 3,2 : c'est une fonction sur [−2, 5]. C₂ : courbe qui part de x ≈ −2,3, monte après x = 0, passe à un maximum vers x ≈ 1,6 puis revient en arrière en dessous (plusieurs ordonnées pour une même abscisse) : pas une fonction. C₃ : asymptote verticale tracée x = −1, courbe décroissante puis croissante, minimum ≈ −1 vers x ≈ 0,1, extrémité pleine d'abscisse 2 (ordonnée ≈ 1) : fonction sur ]−1, 2]. C₄ : parabole couchée de sommet O, symétrique par rapport à (O, i⃗), x ≥ 0 : pas une fonction. C₅ : de x = −1 (ordonnée ≈ 1,2) à x = 5 (ordonnée ≈ 1,8), extrémités pleines, deux creux d'ordonnée ≈ −1,1 vers x ≈ 0,3 et x ≈ 2,9, contact avec l'axe vers x ≈ 1,6 : fonction sur [−1, 5].
- **F2 (p.7, act. 2 de 1.1)** : trois courbes croissantes sur [0, 50] (axe des x gradué 10 à 50, axe des y gradué 2 à 16). C₁ (rouge, la plus haute) part de ≈ 6,5 ; C₂ (verte) part de 3 ; C₃ (bleue) part de ≈ 1,7. Donc C₁ = h, C₂ = g, C₃ = f.
- **F3 (p.7, 1.2)** : courbe sur [−1, 3] : points (−1, −3), (0, 0), (1, −1), (2, 0), (3, 3) ; croissante sur [−1, 0], décroissante sur [0, 1], croissante sur [1, 3].
- **F4 (p.8)** : ligne brisée sur [0, +∞[ : (0, 0), (1, −1), puis segment montant jusqu'à (3, 3), puis constante égale à 3 (coupe l'axe vers x = 1,5).
- **F5 (p.8)** : segment de (0, 2) (point exclu) à (1, 3).
- **F6 (p.9, Majorant – Minorant)** : courbe sur ]−∞, 5]. Asymptote horizontale y = −4,5 en −∞ (courbe au-dessus) ; f croît jusqu'à 4 en x = −2/3, décroît jusqu'à −2,5 en 0, croît jusqu'à 7 en 2, décroît jusqu'à 1 en 4, croît jusqu'à 3 en 5 (point plein).
- **F7 (p.10, cycliste)** : t en h, d en km. Points (0 ; 16), (1 ; 6), (2,6 ; 6), (4 ; 0) si on lit les graduations de 1 km ; le pointillé horizontal est étiqueté « 5 » alors qu'il tombe sur la 6ᵉ graduation (voir Lecture).
- **F8 (p.14, QCM 2)** : C₁ : courbe en deux bosses symétrique par rapport à l'axe des ordonnées, sur [−2, 2] (paire). C₂ : ligne en V de sommet (≈ 0,15 ; 0), décalé à droite de O (ni paire ni impaire). C₃ : une bosse positive à droite (maximum ≈ 2 vers x ≈ 0,8), une bosse négative symétrique à gauche par rapport à O (impaire).
- **F9 (p.15)** : C_f (verte) part du point (1 ; √3) (environ 1,7), croissante ; C_g (rouge) décroissante, asymptotes x = 1 (pointillé) et y = 0. Intersection vers x ≈ 1,7, ordonnée ≈ 1,9. Axe des x gradué 4, 8, 12 ; axe des y 1, 2, 3.
- **F10 (p.16, ex. 3)** : grille unité. C (f) : ligne brisée (−3, −3), (−1, 3), (1, 2), (3, 4), (5, 0), prolongée des deux côtés. C' (g) : ligne brisée (−2, 3), (−1, 2), (1, 2), (3, −1), (4, 0), prolongée des deux côtés.
- **F11 (p.17, ex. 13)** : cercle (C) de centre O, A point du cercle sur la demi-droite des abscisses positives ; M ∈ [OA] ; la perpendiculaire en M à (OA) coupe (C) en P (en haut) et S (en bas) ; Q et R symétriques à gauche (Q en haut, R en bas) ; angle droit en M.
- **F12 (p.17, ex. 14)** : feuille rectangulaire verticale, carré rouge dans le coin inférieur gauche.

### Bornes de scope (chapitre 1)

- ✅ INCLUS : ensemble de définition ; représentation graphique et identification de courbes ; sens de variation (définition, lecture graphique) ; courbes de −f, |f|, 2f ; parité et symétries ; restriction ; maximum, minimum ; fonction majorée, minorée, bornée ; fonctions affines par intervalles ; partie entière E(x) ; variations de √f ; somme, produit, produit par un réel, inverse, quotient ; somme de fonctions de même monotonie ; résolution graphique d'équations et d'inéquations ; forme canonique et translation de courbe.
- ⛔ NON traité dans ce chapitre : limite, continuité, dérivée (les variations se justifient à la main ou se lisent) ; composée g∘f (le mot et la notation n'apparaissent pas ; seulement f(x²), f(x + 2), f(1/x)) ; fonction périodique ; centre ou axe de symétrie autres que O et l'axe des ordonnées ; bijection et réciproque ; monotonie stricte ; borne supérieure ou inférieure.

### Lecture

- Pages vues en image : 5 à 20 (toutes). Figures p.6, 9, 10, 14, 16 agrandies.
- Coquilles : p.7 « repectives » [sic] ; p.10 activité 2 « repère orthonormé repère » [sic] ; p.18 ex. 18, deux questions numérotées 2 ; p.19 « définie sur R ».
- Figure F6 (p.9) : l'abscisse du maximum local est étiquetée −2/3 mais le point est placé vers −1,6 à l'échelle de l'axe. L'étiquette et l'énoncé (−2/3) concordent : prendre −2/3 et redessiner juste.
- Figure F7 (p.10) : le palier est étiqueté 5 km, mais tracé à la 6ᵉ graduation (l'étiquette 5 est décalée ; de même 15 est en face de la 15ᵉ graduation et le départ à 16). Doute [?] entre 5 et 6 km pour le palier ; l'étiquette imprimée dit 5. Fin du palier lue à t = 2,6.
- Figure F2 (p.7) : les courbes sont tracées un peu trop haut pour x grand (h(50) ≈ 17,6 ; g(50) ≈ 10,1 ; f(50) ≈ 7,3) ; seules les valeurs en 0 permettent d'identifier.
- Ex. 14 : le mode de fabrication du cylindre n'est pas précisé (carré enroulé en surface latérale : circonférence x, hauteur x, V(x) = x³/(4π), interprétation du lecteur).

## 2.2 Chapitre 2 : Continuité (manuel 222343, p.21-39)

**Page de garde (p.21)** : tome 1, chapitre 2. Citation : « Quelque fois [sic] on a besoin de dire des choses difficiles, mais on devrait tâcher de les dire aussi simplement que l'on peut. » (Hardy).

Plan du manuel : 1. Continuité en un réel ; 2. Continuité de certaines fonctions usuelles ; 3. Continuité de la fonction |f| ; 4. Opérations algébriques sur les fonctions continues ; 5. Continuité de la fonction √f ; 6. Continuité à droite. Continuité à gauche ; 7. Continuité sur un intervalle ; 8. Image d'un intervalle par une fonction continue ; 9. Résolution d'équations de la forme f(x) = k. Puis QCM – Vrai – Faux, Mobiliser ses compétences (2 situations), Exercices et problèmes (20), Avec l'ordinateur, Math-culture.

### Pour commencer (p.22)

- **Activité 1** (p.22) : résoudre dans ℝ : 1) |x − 1| < 1/2 ; 2) |x + 1/2| < 0.1 ; 3) |x − 2| > 0.2.
- **Activité 2** (p.22) : repère orthonormé. 1. Représenter sur l'axe des ordonnées l'ensemble des réels y tels que |y − 2| < 1/2. 2. Représenter sur l'axe des abscisses l'ensemble des réels x tels que |x + 1| < 0.2. 3. En déduire l'ensemble des points M(x, y) du plan tels que |x + 1| < 0.2 et |y − 2| < 1/2.
- **Activité 3** (p.22) : repère orthonormé. 1. Tracer la parabole d'équation y = x². 2. a. Représenter l'ensemble des points M(x, y) de la courbe tels que y ∈ ]0.5, 1.5[. b. Déterminer graphiquement l'ensemble des abscisses de ces points.

### Cours : activités

**1. Continuité en un réel** (p.23-24)

- **Activité 1** (p.23) : f définie pour tout réel x par f(x) = 2x + 1 si x > 1 ; 3 si x = 1 ; 3x si x < 1.
  1. Représenter f dans un repère orthonormé.
  2. a. Représenter sur l'axe des ordonnées l'ensemble des réels y tels que |y − 3| < 0.1. b. En déduire graphiquement une condition suffisante sur x pour que |f(x) − 3| < 0.1.
  3. Donner graphiquement une condition suffisante sur x pour que |f(x) − 3| < 0.01.
  - Conclusion imprimée : « L'activité précédente suggère que f(x) peut être rendu aussi proche que l'on veut de f(1), dès que x est suffisamment proche de 1. On dit que f est continue en 1. »
- **Activité 2** (p.23) : repère orthonormé. On a représenté f définie par f(x) = 1 si x > 0 ; 0 si x = 0 ; −1 si x < 0 (figure F1). 1. Reproduire la figure. 2. Calculer |f(x) − f(0)|. 3. Peut-on rendre la quantité |f(x) − f(0)| aussi petite que l'on veut, en rapprochant x de 0 ?
  - Conclusion imprimée : « L'activité précédente illustre le cas d'une fonction non continue en 0. »

**2. Continuité de certaines fonctions usuelles** (p.24-25)

- **Activité 1** (p.24) : représenter la fonction et vérifier, en utilisant le graphique, qu'elle est continue en a : a. x ↦ √3, a = −0.5 ; b. x ↦ 2x, a = −1 ; c. x ↦ |x|, a = −3 ; d. x ↦ −3x + 4, a = 2.
- **Activité 2** (p.24-25) : justifier la continuité de f en a :
  - f(x) = −2x³ + 4x² − 1 ; a = 0 ;
  - f(x) = x³⁰ − 3(x² + 2x + 1)² + 1/100 ; a = √2 ;
  - f(x) = 1/(−2x + 1) ; a = 0.3 ;
  - f(x) = (x³ − 1)/(−x² + 3)² ; a = 1.

**3. Continuité de la fonction |f|** (p.25)

- **Activité 1** (p.25) : 1. Montrer que pour tous réels c et d, ||c| − |d|| ≤ |c − d|. 2. f définie sur un intervalle ouvert contenant a. Montrer que si f est continue en a, alors |f| est continue en a. (« On a donc obtenu le théorème ci-dessous. »)
- **Activité 2** (p.25) : justifier la continuité de f en a : 1. f : x ↦ |2x − 1|, a = −3 ; 2. f : x ↦ 1/|x|, a = 2 ; 3. f : x ↦ |(x³ − x + 1)/(x − 1)|, a = 1986.

**4. Opérations algébriques sur les fonctions continues** (p.25-26)

- **Activité 1** (p.25-26) : justifier la continuité de f en a : 1. f(x) = x² − 1/x + |x|, a = −3/2 ; 2. f(x) = |x|/(x² + 1), a = −1 ; 3. f(x) = |x|(x − 5)/((x² + 1)(x − 3)), a = 0.31.

**5. Continuité de la fonction √f** (p.26-27)

- **Activité 1** (p.26) : 1. Représenter f : x ↦ √(1 + x) dans un repère. 2. a. Montrer que √(1 + x) − √2 = (x − 1)/(√(1 + x) + √2). b. En déduire que |√(1 + x) − √2| ≤ |x − 1|/√2. c. La fonction f est-elle continue en 1 ?
- **Activité 2** (p.26) : f positive sur un intervalle ouvert I, a réel de I tel que f soit continue en a.
  1. On suppose f(a) > 0. a. Montrer que pour tout réel x de I, √f(x) − √f(a) = (f(x) − f(a))/(√f(x) + √f(a)). b. En déduire que pour tout réel x de I, |√f(x) − √f(a)| ≤ |f(x) − f(a)|/√f(a). c. En déduire que √f est continue en a.
  2. On suppose f(a) = 0. a. Écrire la définition de la continuité de f en a. b. En déduire que √f est continue en a. (« On a donc obtenu le théorème ci-dessous. »)
- **Activité 3** (p.26) : étudier la continuité de f en a : 1. f(x) = √((x − 2)/(x + 1)), a = 3 ; 2. f(x) = √((x² − 2x + 1)/(x + 1)), a = 1 ; 3. f(x) = √(|x − 3|/(x + 2)), a = 2.
- **Activité 4** (p.27) : ABCD carré de côté 1, M point du segment [AB], distinct de A et B, tel que DM = x (figure F3). f est la fonction x ↦ AM. 1. Donner l'ensemble de définition I de f. 2. Montrer que f est continue en tout point de I.
- **Activité 5** (p.27) : repère orthonormé, droite D d'équation y = 2x + 1, point A(0, 4). À tout réel x, on associe le point P de D, d'abscisse x. 1. Calculer AP en fonction de x. 2. f définie sur ℝ par f(x) = AP. a. Montrer que f est continue pour tout réel x. b. Montrer que f admet un minimum sur ℝ que l'on déterminera.

**6. Continuité à droite. Continuité à gauche** (p.27-28)

- **Activité 1** (p.27) : f est la restriction à ]0, 3[ de la fonction partie entière x ↦ E(x). 1. Représenter graphiquement f. 2. f est-elle continue en 2 ? Justifier graphiquement. 3. Que peut-on dire de |E(x) − 2| lorsque x est suffisamment proche de 2 en restant supérieur à 2 ? 4. Que peut-on dire de |E(x) − 2| lorsque x se rapproche de 2 en restant inférieur à 2 ?
- **Activité 2** (p.27) : on a représenté une fonction g définie sur ℝ (figure F4). 1. g est-elle continue en 1 ? 2. Déterminer graphiquement g(1). 3. Donner graphiquement une condition suffisante sur les réels x inférieurs à 1, pour que |g(x) − g(1)| ≤ 0.1. 4. Que peut-on conjecturer sur |g(x) − g(1)| lorsque x se rapproche de 1 en restant supérieur à 1 ?
- **Activité 3** (p.28) : 1. f : x ↦ |x² + x| ; étudier la continuité à droite (respectivement à gauche) de f en −1. 2. f : x ↦ √(3x² + 4) ; étudier la continuité à droite de f en 2. 3. f : x ↦ √((5x³ − 2)/(x + 1)) ; étudier la continuité à gauche de f en 3.
- **Activité 4** (p.28) : f : x ↦ √x. 1. Représenter graphiquement f. 2. Montrer que f est continue à droite en 0.
- **Activité 5** (p.28) : 1. f : x ↦ √(−2x + 1) ; justifier que f est continue à gauche en 0.5. 2. f : x ↦ √((3x + 5)(1 − x)) ; justifier que f est continue à droite en −5/3.

**7. Continuité sur un intervalle** (p.29-30)

- **Activité 1** (p.29) : g définie sur ℝ, telle que : g(x) = (x − 1)² + 0.5 si x ≥ 1 ; la restriction de g à ]−∞, 1[ est une fonction linéaire ; g est continue sur ℝ. 1. Représenter g. 2. Donner l'expression de g(x) pour tout x de ℝ.
- **Activité 2** (p.29-30) : justifier les affirmations : 1. x ↦ |x| + 1 est continue sur ℝ ; 2. x ↦ √(x + 1) est continue sur [0, 1] ; 3. x ↦ −3x + 5 est continue sur ]−0.1, 10] ; 4. x ↦ (2x + 3)/(x − 1) est continue sur [−1, 0] ; 5. x ↦ √(−2x + 1) est continue sur ]−0.1, 0.3] ; 6. x ↦ √(−3x + 6) est continue sur ]−∞, 2] ; 7. x ↦ (2x + 1)/(x − 2) est continue sur ]−2, 0[.

**8. Image d'un intervalle par une fonction continue** (p.30)

- **Activité 1** (p.30) : on a représenté f : x ↦ (x − 1)² (figure F5). 1. Justifier la continuité de f sur ℝ. 2. Reproduire le graphique et représenter les ensembles : f([2, +∞[) ; f(]−0.2, 0]) ; {f(x) ; −0.5 ≤ x et x ≠ 2}. Lequel de ces ensembles n'est pas un intervalle ? 3. Montrer que f([3, 4]) = [4, 9]. 4. Résoudre graphiquement l'équation f(x) = 5.
- **Activité 2** (p.30) : on a représenté f : x ↦ (x + 1)/(x − 2) (figure F6). 1. Justifier la continuité de f sur chacun des intervalles ]−∞, 2[ et ]2, +∞[. 2. Reproduire le graphique et représenter : a. f(]−1, 2[) ; b. f(]−3, 5[ \ {2}).
- **Activité 3** (p.30) : 1. Représenter f définie par f(x) = x si x < 0 ; 3 si x = 0 ; x² + 1 si x > 0. 2. Montrer graphiquement que f n'est pas continue en 0. 3. Déterminer f(ℝ). Cet ensemble est-il un intervalle ? 4. Montrer que l'équation f(x) = 0 ne possède pas de solution. 5. Que peut-on dire de l'équation f(x) = a ; a ≠ 0 ?

**9. Résolution d'équations de la forme f(x) = k** (p.31-32)

- **Activité 1** (p.31) : on a représenté x ↦ x⁴ + x − 1 (figure F7). Donner un encadrement d'amplitude 0.5 des solutions de chacune des équations f(x) = 2 ; f(x) = 8.
- **Activité 2** (p.31) : f définie sur [0, +∞[ par f(x) = x³ − 3. 1. Montrer que f est croissante sur [0, +∞[. 2. Déterminer l'intervalle f([0, 2]). 3. En déduire que l'équation x³ − 3 = 0 possède une solution dans [0, 2].
- **Activité 3** (p.31) : 1. a. Représenter f : x ↦ 5√x et g : x ↦ x² + 1. b. Résoudre graphiquement l'équation (E) : 5√x − x² − 1 = 0. c. Donner un encadrement d'amplitude 0.1 de la solution de (E). 2. h : x ↦ 5√x − x² − 1. a. Calculer h(0) et h(1). b. Justifier que 0 appartient à l'intervalle h([0, 1]). c. En déduire que (E) possède au moins une solution dans [0, 1].
- **Activité 4** (p.32) : on a représenté f définie sur ℝ par f(x) = 2x³ − 3x² − 12x + 5 (figure F9).
  1. Justifier la continuité de f sur ℝ.
  2. a. Calculer f(−3) et f(−2). En déduire que f(x) = 0 admet au moins une solution dans [−3, −2]. b. Calculer f(0) et f(1). En déduire que f(x) = 0 admet au moins une solution dans [0, 1]. c. Calculer f(3) et f(4). En déduire que f(x) = 0 admet au moins une solution dans [3, 4]. d. Montrer que f(x) = 0 admet exactement trois solutions réelles distinctes.
  3. α est la solution dans [0, 1]. a. Donner une valeur approchée à l'unité près par défaut de α. b. Calculer f(0.1), f(0.2), f(0.3), f(0.4), f(0.5), f(0.6), f(0.7), f(0.8), f(0.9) et en déduire une valeur approchée à 0.1 près par défaut de α. c. Donner une valeur approchée à 0.01 près par défaut de α.
  4. β est la solution dans [−3, −2]. Donner une valeur approchée, à 0.1 près par défaut, de β.
  5. λ est la solution sur [3, 4]. Donner une valeur approchée, à 0.1 près par excès, de λ.
  - Vérification du lecteur : f(−3) = −40, f(−2) = 1, f(0) = 5, f(1) = −8, f(3) = −4, f(4) = 37 ; f(0.3) = 1,184 et f(0.4) = −0,152.

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.23) : « Soit f une fonction définie sur un intervalle ouvert I et a un réel de I. On dit que la fonction f est continue en a si pour tout nombre β > 0, il existe un nombre α > 0 tel que si x appartient à I et |x – a| < α, alors |f(x) – f(a)| < β. »

> **Vocabulaire** (p.23, hors encadré) : « Une fonction non continue en a est dite discontinue en a. »

> **Conséquence** (p.24, deux figures légendées, F2) : « Lorsque la représentation graphique de f sur un intervalle ouvert I, met en évidence un tracé continu de la courbe la fonction f est continue en tout réel a de I. » / « Lorsque la représentation graphique de f sur un intervalle ouvert I met en évidence un saut du tracé de part et d'autre du point A (a, f(a)), la fonction f est discontinue en a. »

> **Théorème (admis)** (p.24) : « Toute fonction constante est continue en tout réel a.
> La fonction x ↦ x est continue en tout réel a.
> Toute fonction linéaire est continue en tout réel a.
> Toute fonction affine est continue en tout réel a.
> La fonction x ↦ x² est continue en tout réel a.
> La fonction x ↦ 1/x est continue en tout réel non nul a.
> La fonction x ↦ √x est continue en tout réel strictement positif a.
> Toute fonction polynôme est continue en tout réel.
> Toute fonction rationnelle est continue en tout réel où elle est définie. »

> **Théorème** (p.25 ; démontré par l'élève dans l'activité 1) : « Soit f une fonction définie sur un intervalle ouvert I et a un réel de I. Si f est continue en a, alors |f| est continue en a. »

> **Théorème** (p.25 ; « que nous admettrons ») : « Soit f et g deux fonctions définies sur un intervalle ouvert I. Soit a un réel de I et k un réel.
> Si f et g sont continues en a alors les fonctions f + g, fg et kf sont continues en a.
> Si f est continue en a et si f(a) ≠ 0 alors la fonction 1/f est continue en a.
> Si f et g sont continues en a et si g(a) ≠ 0 alors la fonction f/g est continue en a. »

> **Théorème** (p.26 ; démontré par l'élève dans l'activité 2) : « Soit f une fonction définie et positive sur un intervalle ouvert I et a un réel de I. Si f est continue en a, alors la fonction √f est continue en a. »

> **Définition** (p.28) : « Soit f une fonction définie sur un intervalle I et a un réel de I.
> On dit que la fonction f est continue à droite en a si, pour tout β > 0, il existe α > 0 tel que si x appartient à I et 0 ≤ x – a < α alors |f(x) – f(a)| < β.
> On dit que la fonction f est continue à gauche en a si, pour tout β > 0, il existe α > 0 tel que si x appartient à I et 0 ≤ a – x < α alors |f(x) – f(a)| < β. »

> **Théorème** (p.28 ; « établit le lien entre la continuité en un réel a et la continuité à droite et à gauche en a et se déduit des définitions ») : « Soit f une fonction définie sur un intervalle ouvert contenant a. f est continue en a, si et seulement si, f est continue à droite et à gauche en a. »

> **Théorème (admis)** (p.28) : « Soit f une fonction définie et positive sur un intervalle I et a un réel de I.
> • Si f est continue à droite en a, alors la fonction √f est continue à droite en a.
> • Si f est continue à gauche en a, alors la fonction √f est continue à gauche en a. »

> **Définition** (p.29) : « • Soit a et b finis ou infinis. Une fonction définie sur un intervalle ]a, b[ est dite continue sur ]a,b[ si elle est continue en tout réel de ]a, b[.
> • Soit a fini ou infini et b un réel. Une fonction définie sur un intervalle ]a, b] est dite continue sur ]a,b] si elle est continue sur ]a, b[ et continue à gauche en b.
> • Soit a un réel et b fini ou infini. Une fonction définie sur un intervalle [a, b[ est dite continue sur [a,b[ si elle est continue sur ]a, b[ et continue à droite en a.
> • Soit a et b deux réels. Une fonction définie sur un intervalle [a, b] est dite continue sur [a,b] si elle est continue sur ]a, b[, continue à droite en a et continue à gauche en b. »

> **Conséquence** (p.29) : « Si une fonction est continue sur un intervalle I, alors elle est continue sur tout intervalle inclus dans I. »

> **Conséquence** (p.29) : « Toute fonction polynôme est continue sur tout intervalle contenu dans ℝ. Toute fonction rationnelle est continue sur tout intervalle contenu dans son ensemble de définition. »

> **Encadré bleu, image d'un ensemble** (p.30) : « Soit f une fonction définie sur une partie D de ℝ et A une partie de D. L'ensemble des réels f(x) tels que x appartient à A est noté f(A). On écrit alors f(A) = {f(x) ; x ∈ A}. »

> **Théorème (admis)** (p.30) : « L'image d'un intervalle par une fonction continue est un intervalle. »

> **Théorème (admis)** (p.31) : « Soit f une fonction définie et continue sur un intervalle I. Soit a et b deux réels de I tels que a < b. Pour tout réel k compris entre f(a) et f(b), l'équation f(x) = k possède au moins une solution dans l'intervalle [a, b]. »
> (Phrase d'introduction : « Le théorème suivant, que nous admettons, nous donne une condition suffisante pour qu'une équation de la forme f(x) = k possède une solution. » Le manuel ne lui donne pas de nom.)

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.34)

- **Situation 1** : on a représenté la courbe d'une fonction g définie sur un intervalle ouvert (figure F11).
  1. a est un réel tel que g est continue en a et g(a) > 0. a. Représenter l'ensemble des points M(x, g(x)) tels que (1/2)g(a) < g(x) < (3/2)g(a). b. Montrer qu'il existe un intervalle ]a − h, a + h[ tel que pour tout x ∈ ]a − h, a + h[, on a g(x) ∈ ](1/2)g(a), (3/2)g(a)[. c. En déduire que g reste strictement positive sur cet intervalle.
  2. b est un réel tel que g est continue en b et g(b) < 0. Montrer qu'il existe un intervalle ]b − h, b + h[ sur lequel g reste strictement négative.
- **Situation 2** : f définie sur ℝ par f(x) = 5x³ − 10x² − 8x + 10.
  1. a. Montrer que f(x) = 0 admet au moins une solution dans chacun des intervalles [−2, −1], [0, 1] et [2, 3]. b. Montrer que f(x) = 0 admet dans ℝ exactement trois solutions distinctes.
  2. α est la solution sur [0, 1] ; on se propose de donner [un] encadrement plus précis de α. a. Calculer f(1/2) et en déduire que α ∈ [1/2, 1]. b. Calculer f(3/4) et en déduire que α ∈ [3/4, 1]. c. Calculer f(7/8) et en déduire que α ∈ [3/4, 7/8]. d. Calculer f(13/16) et en déduire que α ∈ [3/4, 13/16]. e. Calculer f(25/32) et en déduire que α ∈ [25/32, 13/16].
  3. β est la solution sur [−2, −1]. Déterminer un intervalle de longueur 0.04 contenant β.
  4. λ est la solution sur [2, 3]. Déterminer un intervalle de longueur 0.04 contenant λ.
  - Vérification du lecteur : f(−2) = −54, f(−1) = 3, f(0) = 10, f(1) = −3, f(2) = −6, f(3) = 31 ; f(1/2) = 4,125 ; f(3/4) ≈ 0,48 ; f(7/8) ≈ −1,31 ; f(13/16) ≈ −0,42 ; f(25/32) ≈ 0,03 : les encadrements imprimés sont justes.

### QCM (p.33) : « Cocher la réponse exacte. »

1. C_f, C_g et C_k sont les courbes représentatives de trois fonctions f, g et k (figure F10). Une seulement parmi ces fonctions est discontinue en a, laquelle ? ☐ f ; ☐ g ; ☐ h [sic, lire k].
2. La fonction f : x ↦ √(2x + 1) est continue en : ☐ 0 ; ☐ −2 ; ☐ −1/2.
3. C_f est la courbe représentative de f (figure F10 bis). Alors f est continue : ☐ en −1 ; ☐ à droite en −1 ; ☐ à gauche en −1.
4. L'équation 4√(x + 1) − x² − 3 = 0 possède une solution dans : ☐ [0, 1] ; ☐ [−1, 0] ; ☐ [2, 3].
5. La fonction E : x ↦ E(x) est continue sur : ☐ [1, 2[ ; ☐ [1, 2] ; ☐ ]1, 2].

**Réponses (complément du lecteur)** : 1 → g ; 2 → 0 (f est définie sur [−1/2, +∞[ ; en −1/2 elle est seulement continue à droite) ; 3 → à droite en −1 (f(−1) = 2, point plein) ; 4 → [−1, 0] (valeurs −4 en −1 et 1 en 0 ; positives sur [0, 1] ; ≈ −0,07 en 2 et −4 en 3) ; 5 → [1, 2[.

### Vrai ou faux (p.33) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Si f est continue en a, alors f est continue à droite en a.
2. Si f n'est pas continue en a, alors f n'est pas continue à droite en a.
3. Si f n'est pas continue à gauche en a, alors f n'est pas continue à droite en a.
4. f n'est pas continue en a, si et seulement si, f n'est pas continue à droite en a ou à gauche en a.
5. Si |f| est continue en a alors f est continue en a.

**Réponses (complément du lecteur)** : 1 V ; 2 F (E en 2) ; 3 F (E en 2) ; 4 V ; 5 F (f = 1 si x ≥ 0, −1 si x < 0).

### Exercices et problèmes (p.35-37) : 20 exercices

- **Ex. 1** (p.35) : justifier la continuité de f en a :
  - f(x) = √3·x⁸ − √2·x³ + 3x + 1, a = −√3 ;
  - f(x) = (2x⁵ − 2x + 1)/(x³ − x + 1), a = 0.2 ;
  - f(x) = √6·(2x − 5)³, a = −2.8 ;
  - f(x) = 2x⁴ − 3x(x + 1) + 5x⁵ − 4, a = −√3 ;
  - f(x) = x/10² − 10x⁴ + √3·x − 1, a = −1000500 ;
  - f(x) = (−10⁻³x⁴ + 2)/(3x + 10), a = −1/2 ;
  - f(x) = (x − 5)/(x⁴ + 10x² + 3), a = −0.000251.
- **Ex. 2** (p.35) : même consigne :
  - f(x) = (−|x| + 5)/(x − 10)⁴, a = 201 ;
  - f(x) = |(x² − 8)/(2x + 1)|, a = 2 ;
  - f(x) = |x − 1||x + 2|/(x − 2), a = 51 ;
  - f(x) = |x|/4 − |x|³ − 5|x⁵|, a = 11 ;
  - f(x) = (|x|³ + 2)/(|x| − 2), a = −5.
- **Ex. 3** (p.35) : même consigne :
  - f(x) = √(3x + 5), a = 2/3 ;
  - f(x) = √(−2x + 3), a = 0.01 ;
  - f(x) = √(4x² + x + 1), a = 1.25 ;
  - f(x) = (x − 4)√(2x² + 3x + 5), a = 10 ;
  - f(x) = √(x² + 3) − 5(x² + 2x + 2)/(x⁴ + 5x + 3), a = −1.
- **Ex. 4** (p.35) : repère orthonormé. A(−2, 0) et B(0, 1) fixés ; M d'abscisse x varie sur la droite d'équation y = x. f : x ↦ AM + BM. 1. Donner l'expression de f(x). 2. Justifier que f est continue en tout réel. 3. Déterminer x pour que le trajet AM + BM soit minimal. (Figure : A et B sont du même côté de la droite y = x ; pointillés de construction par symétrie.)
- **Ex. 5** (p.35) : f définie sur ℝ par f(x) = √(2x − 4) si x ≥ 2 ; x si x < 2. 1. Tracer la courbe de f. 2. Justifier la continuité de f sur [2, +∞[. 3. Justifier la continuité de f sur ]−∞, 2[. 4. Vérifier, à l'aide du graphique, que f n'est pas continue sur ℝ.
- **Ex. 6** (p.35-36) : f définie sur ℝ par f(x) = 1/x si x > 0 ; −1 si x ≤ 0. 1. Tracer la courbe de f. 2. Justifier la continuité de f sur ]0, +∞[. 3. Justifier la continuité de f sur ]−∞, 0[. 4. Vérifier, à l'aide du graphique, que f n'est pas continue sur ℝ. 5. Déterminer, à l'aide du graphique, le nombre de solutions de f(x) = 1 ; f(x) = 2/5 ; f(x) = −1/2 ; f(x) = 0.
- **Ex. 7** (p.36) : f définie sur ℝ telle que : f est continue sur ℝ ; f est impaire ; f(x) = −x² + 3 si x ≥ 2 ; la restriction de f à ]−2, 0[ est une fonction affine. 1. Représenter f. 2. Donner l'expression de f(x) pour tout x ∈ ℝ.
- **Ex. 8** (p.36) : f : x ↦ x/(2x − |x + 1|). 1. Déterminer l'ensemble de définition de f. 2. Étudier la continuité de f sur son ensemble de définition.
- **Ex. 9** (p.36) : trinôme f(x) = (1/2)x² + 5, courbe C, repère orthonormé. 1. Tracer C. 2. Quelles sont les images par f de 2 ; −2 ; 0 ; √3 et −√2 ? 3. Quelles sont les images par f des intervalles I = [1, 3], J = ]−2, 2[ et K = ]−∞, 0] ? 4. Quels sont les antécédents éventuels par f de 0, 7 et 9 ? 5. Déterminer l'ensemble des antécédents par f des réels de l'intervalle [7, 13].
- **Ex. 10** (p.36) : trinôme f(x) = x² − 4x + 1, courbe C, repère orthonormé. 1. Tracer C. 2. Images par f de I = [2, 3], J = [0, 3] et K = [0, +∞[. 3. Déterminer l'ensemble des antécédents par f des réels de [−2, 6].
- **Ex. 11** (p.36) : f : x ↦ √(x + 3) − 2. 1. Déterminer l'ensemble de définition. 2. Tracer C (repère orthonormé). 3. Images par f de I = [2, 3], J = [0, 5] et K = ]−1, +∞[. 4. Déterminer l'ensemble des antécédents par f des réels de [−1, +∞[.
- **Ex. 12** (p.36) : f : x ↦ −2/(x − 1). 1. Ensemble de définition. 2. Tracer C (repère orthonormé). 3. Images par f de I = [2, 4], J = [−1, 0] et K = ]−∞, −3[. 4. Déterminer l'ensemble des antécédents par f des réels de ]−∞, 0[.
- **Ex. 13** (p.36) : f(x) = x³ sur ℝ. 1. Étudier les variations de f sur ℝ. 2. Images par f de I = [1, 3], J = [2, 5] et K = ]−6, −1].
- **Ex. 14** (p.36) : f(x) = −x³ − 3x sur ℝ. 1. Étudier les variations de f sur ℝ. 2. Images par f de I = [2, 3], J = [−5, −3] et K = ]3, 4].
- **Ex. 15** (p.36) : f : x ↦ −(1/2)x + √(2x − 1). 1. Ensemble de définition. 2. Étudier la continuité de f sur son ensemble de définition. 3. Montrer que f(x) = 0 admet une solution α dans [1/2, 1]. 4. Donner une valeur approchée par défaut à 0.1 près de α.
- **Ex. 16** (p.37) : f : x ↦ x³ + 4x + 1. 1. Justifier la continuité de f sur ℝ. 2. Montrer que f(x) = 0 admet une solution α dans [−1, 0]. 3. Donner une valeur approchée par défaut à 0.1 près de α.
- **Ex. 17** (p.37) : f : x ↦ −2x³ − 7x + 4. Mêmes questions, solution α dans [0, 1], valeur approchée par défaut à 0.1 près.
- **Ex. 18** (p.37) : f : x ↦ −2x³ + 2x + 10. Mêmes questions, solution α dans [1, 2], valeur approchée par défaut à 0.1 près.
- **Ex. 19** (p.37) : on a représenté f définie sur ℝ [sic, lire [0, +∞[] par f(x) = x³ − 3√x + 1 (figure F12). 1. Déterminer graphiquement le nombre de solutions de f(x) = 0. 2. Déterminer graphiquement une valeur approchée à 0.5 près de chacune des solutions. 3. Donner une valeur approchée à 0.1 près par défaut de chacune de ces solutions.
- **Ex. 20** (p.37) : on a représenté f définie sur ℝ par f(x) = (1/2)x⁴ − x³ − 6x² + 5x + 10 (figure F13). 1. Justifier la continuité de f sur ℝ. 2. Calculer f(−3) et f(−2). En déduire que f(x) = 0 admet au moins une solution dans [−3, −2]. 3. Calculer f(−1.5) et f(−1) : au moins une solution dans [−1.5, −1]. 4. Calculer f(1) et f(2) : au moins une solution dans [1, 2]. 5. Calculer f(4) et f(4.5) : au moins une solution dans [4, 4.5]. 6. Montrer que f(x) = 0 admet dans ℝ exactement quatre solutions distinctes. 7. Donner une valeur [ap]prochée (« rapprochée » [sic]) à 0.1 près par défaut de chacune des solutions.
  - Vérification du lecteur : f(−3) = 8,5 ; f(−2) = −8 ; f(−1.5) ≈ −5,09 ; f(−1) = 0,5 ; f(1) = 8,5 ; f(2) = −4 ; f(4) = −2 ; f(4.5) ≈ 24,9.

### Avec l'ordinateur (p.38) : la dichotomie au tableur

f définie sur [1, 2] par f(x) = x³ − x² − x − 1. Équation (E) : f(x) = 0. Comme f(1).f(2) < 0, il existe au moins une solution α dans [1, 2]. But : donner un encadrement de la racine α en utilisant la dichotomie.

- Titres a, m, b, f(a), f(m), f(b) dans les colonnes A à F ; valeur 1 pour a (A4) et 2 pour b (C4).
- B4 : `=(A4+C4)/2` ; D4 : `=A4^3-A4^2-A4-1` ; F4 : `=C4^3-C4^2-C4-1` ; E4 : `=B4^3-B4^2-B4-1`.
- A5 : `=Si(D4*E4<=0;A4;B4)` : si f(a).f(m) ≤ 0, la borne « a » ne change pas, sinon elle prend la valeur de B4.
- C5 : `=Si(D4*E4<=0;B4;C4)` : si f(a).f(m) ≤ 0, la borne « b » prend la valeur de B4, sinon elle ne change pas.
- Sélectionner la plage A5 : F5 et la recopier vers le bas. Dans la cellule B25, on trouve une valeur approchée de α.

Premières lignes du tableau imprimé (a ; m ; b ; f(a) ; f(m) ; f(b)) :

| ligne | a | m | b | f(a) | f(m) | f(b) |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 1 | 1,5 | 2 | −2 | −1,375 | 1 |
| 5 | 1,5 | 1,75 | 2 | −1,375 | −0,453125 | 1 |
| 6 | 1,75 | 1,875 | 2 | −0,453125 | 0,20117188 | 1 |
| 7 | 1,75 | 1,8125 | 1,875 | −0,453125 | −0,14331055 | 0,20117188 |
| 8 | 1,8125 | 1,84375 | 1,875 | −0,14331055 | 0,02450562 | 0,20117188 |
| 9 | 1,8125 | 1,828125 | 1,84375 | −0,14331055 | −0,06049728 | 0,02450562 |
| … | … | … | … | … | … | … |
| 25 | 1,83928633 | 1,839286566 | 1,839286804 | −2,3405E-06 | −1,0363E-06 | 2,6797E-07 |

Cellule E1 : α = 1,83928657 ; « Epsilon = 0,0001 ».

### Math-culture (p.39)

Lorsque nous lisons, nous n'apercevons qu'un seul point du livre sur toute demi-droite issue de notre œil. La distance de notre œil à ce point est une fonction, par exemple de l'angle avec l'horizontale. Contrairement à l'intuition, cette fonction n'est pas continue : une infime (imprimé « infirme » [sic]) variation de l'angle peut engendrer un saut qui mesure, par exemple, la distance entre le bord du livre et tout objet opaque situé derrière le livre. (Illustration : tableau d'une jeune fille lisant, sans légende.)

### Notations et vocabulaire du manuel

- Définition en **(β, α)** : β est l'écart sur f(x), α l'écart sur x (pas ε, δ ou η). Inégalités strictes |x − a| < α, |f(x) − f(a)| < β.
- « continue en a », « discontinue en a », « continue à droite en a », « continue à gauche en a », « continue sur un intervalle ». « Tracé continu », « saut du tracé ».
- Image d'un ensemble : f(A), f([3, 4]), f(ℝ). Antécédent, image.
- Partie entière E(x). Fonction polynôme, fonction rationnelle, fonction linéaire, fonction affine.
- Encadrement « d'amplitude 0.5 » ; « valeur approchée à 0.1 près par défaut / par excès » ; intervalle « de longueur 0.04 ». Dichotomie (nommée seulement p.38).
- Convention des figures : point plein = point de la courbe ; petit arc (crochet) = point exclu.
- Solutions notées α, β, λ. Décimaux avec un point.

### Figures

- **F1 (p.23)** : demi-droite y = 1 pour x > 0 (extrémité exclue en (0, 1)), demi-droite y = −1 pour x < 0 (extrémité exclue en (0, −1)).
- **F2 (p.24, encadré Conséquence)** : à gauche, courbe C_f continue (sinusoïde), a > 0 avec f(a) < 0 ; à droite, courbe qui arrive en a à une ordonnée négative (point exclu), puis repart du point plein A(a, f(a)) avec f(a) > 0 et monte.
- **F3 (p.27, act. 4)** : carré ABCD, A en haut à gauche, B en haut à droite, C en bas à droite, D en bas à gauche ; M sur [AB] ; segment [DM] marqué x. Figure de l'activité 5 : droite y = 2x + 1, A(0, 4) sur l'axe des ordonnées, P sur la droite, segment [AP], projection pointillée de P sur l'axe des abscisses.
- **F4 (p.27, C_g)** : à gauche, demi-droite montante aboutissant au point plein (1, 1), passant par (0 ; ≈ 0,25) ; à droite, arc croissant partant du point exclu (1, 2). Donc g(1) = 1, g continue à gauche en 1 et non à droite.
- **F5 (p.30, act. 1)** : parabole y = (x − 1)², sommet (1, 0), passe par (0, 1), (2, 1), (3, 4), (−2, 9), (4, 9) ; grille unité.
- **F6 (p.30, act. 2)** : hyperbole y = (x + 1)/(x − 2), asymptotes pointillées x = 2 et y = 1, passe par (−1, 0), (0, −1/2), (1, −2), (3, 4), (5, 2) ; grille unité.
- **F7 (p.31, act. 1)** : courbe de x⁴ + x − 1 sur [−2, 2] : (−2, 13), (−1, −1), (0, −1), (1, 1), (2, 17) ; graduations de 2 en 2 en ordonnée.
- **F8 (p.31, encadré du théorème)** : courbe continue C_f ; f(a) < k < f(b) ; la droite d'ordonnée k coupe la courbe en trois points d'abscisses x₀, x₁, x₂ entre a et b (illustre « au moins une »).
- **F9 (p.32)** : cubique 2x³ − 3x² − 12x + 5 de x = −3 (≈ −40) à x = 4 (37) ; maximum 12 en −1, minimum −15 en 2 ; trois zéros, vers −2, 0,4 et 3,2.
- **F10 (p.33, QCM 1)** : C_f : courbe lisse, continue en a ; C_g : arc croissant jusqu'en a, puis saut vers le bas et nouvel arc croissant ; C_k : ligne brisée avec un angle en a < 0 (continue).
- **F10 bis (p.33, QCM 3)** : segment montant aboutissant au point exclu (−1, 1) ; puis arc depuis le point plein (−1, 2), décroissant jusqu'à (0, 1), croissant ensuite.
- **F11 (p.34, Situation 1)** : courbe d'allure cubique : monte jusqu'à un maximum un peu à gauche de a (a < 0, g(a) > 0), descend, coupe l'axe, minimum en b > 0 (g(b) < 0), remonte.
- **F12 (p.37, ex. 19)** : courbe de x³ − 3√x + 1 sur [0, 2] : part de (0, 1), coupe l'axe vers 0,1, minimum ≈ −1,1 vers x ≈ 0,8, coupe l'axe vers 1,35, monte jusqu'à ≈ 4,8 en 2.
- **F13 (p.37, ex. 20)** : quartique sur [−4, 5], ordonnées graduées 20, 40, 60, 80 : zéros vers −2,7 ; −1,05 ; 1,7 ; 4,1.

### Bornes de scope (chapitre 2)

- ✅ INCLUS : définition formelle (β, α) de la continuité en un réel ; lecture graphique d'une discontinuité ; continuité des fonctions usuelles, de |f|, de √f, de la somme, du produit, du quotient ; continuité à droite et à gauche ; continuité sur un intervalle ; f(A) ; image d'un intervalle ; existence d'au moins une solution de f(x) = k ; encadrement et valeur approchée d'une solution par balayage ou dichotomie ; signe constant au voisinage d'un réel (Situation 1).
- ⛔ NON traité dans ce chapitre : la notion de limite et le prolongement par continuité (chapitre 3) ; le nom « théorème des valeurs intermédiaires » ; l'unicité de la solution par stricte monotonie ; l'image d'un intervalle fermé borné [m, M] ; la continuité d'une composée v∘u ; la continuité des fonctions sinus et cosinus. Le nombre exact de solutions s'obtient par le nombre maximal de racines d'un polynôme.

### Lecture

- Pages vues en image : 21 à 39 (toutes). Figures et formules des p.24, 27, 30, 33, 35, 38 agrandies.
- Erreurs imprimées : p.33 QCM 1, option « h » au lieu de « k » ; p.37 ex. 19, « définie sur ℝ » alors que √x impose [0, +∞[ ; p.38, le texte place les titres dans « A2, B2, C2, D2, E2 et F2 » alors que la feuille les montre en ligne 3 ; p.39 « infirme variation » pour « infime » ; p.37 ex. 20 « valeur rapprochée » ; p.21 « Quelque fois ».
- Numérotations : p.24-25 activité 2, les questions sont numérotées 1, 2 puis de nouveau 1, 2 ; p.37 ex. 19, deux « 1. » (l'énoncé et la première question).
- p.31 activité 3 : l'équation (E) a en réalité deux solutions positives (vers 0,04 et vers 2,7) ; la question 1.c parle de « la solution ». Vérifier avant de reprendre l'énoncé.
- Aucun `[?]` restant.

## 2.3 Chapitre 3 : Limites et continuité (manuel 222343, p.40-55)

**Page de garde (p.40)** : tome 1, chapitre 3. Citation : « Tout le monde veut vivre au sommet de la montagne, sans soupçonner que le vrai bonheur est dans la manière de gravir la pente. » (Marquez).

Plan du manuel : 1. Limite finie en un réel ; 2. Limite en un réel a d'une fonction continue en a ; 3. Calcul de limites ; 4. Prolongement par continuité ; 5. Opérations sur les limites finies ; 6. Limite et ordre ; 7. Limite à droite. Limite à gauche ; 8. Limite à droite (ou à gauche) en a et continuité à droite (ou à gauche) en a. Puis QCM – Vrai – Faux, Mobiliser ses compétences (2 situations), Exercices et problèmes (22), Math-culture. Pas de rubrique « Avec l'ordinateur ».

### Pour commencer (p.41)

- **Activité 1** (p.41) : déterminer l'ensemble de définition et représenter la fonction f : x ↦ |x|/x.
- **Activité 2** (p.41) : déterminer l'ensemble de définition et représenter la fonction g telle que g(x) = 1/x si x < 1 ; 2x − 1 si x ≥ 1.
- **Activité 3** (p.41) : 1. Résoudre dans ℝ : a. 0 < |y + 2| < 1/2 ; b. 0 < |x − 1| < 0.2. 2. Repère orthonormé : représenter l'ensemble des points M(x, y) tels que 0 < |x − 1| < 0.2 et 0 < |y + 2| < 1/2.

### Cours : activités

**1. Limite finie en un réel** (p.42)

- **Activité 1** (p.42) : f définie, pour tout réel x distinct de 1, par f(x) = (x − 1)²/|x − 1| + 2. « La fonction f n'étant pas définie en 1, nous nous intéressons dans cette activité aux réels f(x), lorsque x est proche de 1. »
  1. Recopier et compléter le tableau : x = 0.9 ; 0.99 ; 0.999 ; 1.001 ; 1.01 ; 1.1 (ligne f(x) vide). Que peut-on conjecturer sur f(x) lorsque x se rapproche de 1 ?
  2. a. Donner l'expression de f(x), sans valeur absolue. b. Représenter f dans un repère orthonormé.
  3. Déterminer graphiquement une condition suffisante sur x pour que f(x) appartienne à ]1.9, 2.1[.
  - Complément du lecteur : f(x) = |x − 1| + 2 ; valeurs 2.1 ; 2.01 ; 2.001 ; 2.001 ; 2.01 ; 2.1.

**2. Limite en un réel a d'une fonction continue en a** (p.42-43)

- **Activité 1** (p.42) : f définie sur un intervalle ouvert I et a un réel de I. 1. On suppose que f est continue en a. a. Écrire la définition de la continuité de f en a. b. En déduire que f admet une limite en a, que l'on déterminera. 2. On suppose que f admet pour limite en a le réel f(a). Montrer que f est continue en a.
- **Application** (p.43, sans titre d'activité, après le théorème) : déterminer la limite de f en a : 1. f(x) = 2x³ − 4x + 1, a = 2 ; 2. f(x) = (x² + 5x)/(x − 1), a = −2 ; 3. f(x) = √(x² − 2x + 3), a = 1.

**3. Calcul de limites** (p.43-44)

- **Activité 1** (p.43) : g définie sur ℝ par g(x) = |x|. 1. Écrire la définition de la continuité de g en 0. 2. f définie pour tout réel non nul x par f(x) = x²/|x|. a. Montrer que f(x) = g(x) pour tout x ≠ 0. b. En déduire que f admet une limite en 0, que l'on déterminera.
- **Activité 2** (p.43) : g définie sur un intervalle ouvert I et continue en un réel a de I. 1. Écrire la définition de la continuité de g en a. 2. f définie sur I, sauf peut-être en a, et telle que f(x) = g(x) pour tout x ≠ a. Montrer que f admet une limite en a, que l'on déterminera.
- **Activité 3** (p.43-44) :
  1. f : x ↦ (x³ + 1)/(x + 1) et g : x ↦ x² − x + 1. a. Déterminer l'ensemble de définition de f ainsi que celui de g. b. Montrer que f(x) = g(x), pour tout x ≠ −1. c. En déduire lim_{x→−1} f(x).
  2. a. Montrer que pour tout réel x ≠ 2, (x³ − 8)/(x² − 4) = (x² + 2x + 4)/(x + 2). b. En déduire que h : x ↦ (x³ − 8)/(x² − 4) admet une limite en 2. Déterminer cette limite.
  3. a. Montrer que pour tout réel x ≠ 0, (√(x + 1) − 1)/x = 1/(√(x + 1) + 1). b. En déduire que k : x ↦ (√(x + 1) − 1)/x admet une limite en 0. Déterminer cette limite.
  4. Calculer la limite de f en a : f(x) = (x⁴ − 16)/(−x² + 4), a = 2 ; f(x) = (√(2x + 1) − √3)/(x − 1), a = 1 ; f(x) = |(x² − 2x + 1)/(x − 1)|, a = 1.

**4. Prolongement par continuité** (p.44-45)

- **Activité 1** (p.44) : f définie pour tout réel x ≠ 0 par f(x) = (x³ − x)/x et g définie par g(x) = f(x) si x ≠ 0 ; −1 si x = 0. 1. Vérifier que g(x) = x² − 1, pour tout réel x. 2. En déduire que g est continue en 0. 3. Déterminer la limite de f en 0.
- **Activité 2** (p.44) : f définie sur un intervalle ouvert I, sauf en un réel a de I ; on suppose que lim_a f = L. On considère F définie par F(x) = f(x) si x ≠ a ; L si x = a. Montrer que F est continue en a.

**5. Opérations sur les limites finies** (p.45)

- **Activité 1** (p.45) : f et g définies sur un intervalle ouvert I, sauf peut-être en un réel a de I, admettant pour limites respectives L et L' en a. F(x) = f(x) si x ≠ a, L si x = a ; G(x) = g(x) si x ≠ a, L' si x = a. 1. Justifier que F et G sont continues en a. 2. En déduire que lim_a (f + g) = L + L'. (« En utilisant un procédé analogue, on peut démontrer les résultats qui figurent dans le théorème ci-dessous. »)
- **Activité 2** (p.45) : déterminer la limite de f en a : 1. f(x) = (x³ − 2√2)/(x − √2) + x, a = √2 ; 2. f(x) = |(2x² + 5x − 3)/(x + 3)| − 1/(5 − |x|), a = −3.

**6. Limite et ordre** (p.46)

- **Activité 1** (p.46) : f définie sur [un] intervalle ouvert I, sauf peut-être en un réel a de I et admettant une limite L en a. 1. Quelle est la limite de |f| en a ? 2. On suppose que f(x) est positif, pour tout réel x distinct de a et appartenant à I. Déduire de l'unicité de la limite que L ≥ 0. 3. On suppose que f(x) est négatif, pour tout réel x distinct de a et appartenant à I. Montrer que L ≤ 0.
- **Activité 2** (p.46) : déterminer la limite de f en a : f(x) = √((x³ + 2x²)/(x + 2)), a = −2.

**7. Limite à droite. Limite à gauche** (p.46-47)

- **Activité 1** (p.46-47) : C est la courbe de h définie sur [−0.1, 0.1] \ {0} par h(x) = x + 0.09 si −0.1 ≤ x < 0 ; x + 0.1 si 0 < x ≤ 0.1. h n'est pas définie en 0. « Dans cette activité nous nous intéressons aux réels h(x) tels que x soit proche de 0. » 1. En observant le graphique, donner une condition suffisante sur x pour que h(x) appartienne à ]0.095, 0.105[. 2. De même pour que h(x) appartienne à ]0.085, 0.095[. (Figures F1, F2.)

**8. Limite à droite (ou à gauche) en a et continuité à droite (ou à gauche) en a** (p.47-49)

- **Activité 1** (p.47-48) : 1. Montrer que si f est continue à droite en a, alors elle admet une limite à droite en a. Que vaut cette limite ? 2. Même question à gauche.
- **Activité 2** (p.48) : calculer lim_{x→2⁺} √(x − 2) ; lim_{x→(−√2)⁻} 2x + 5 ; lim_{x→1⁺} (−x − 1)/(x + 1).
- **Activité 3** (p.48) : f définie sur ℝ\{−1} par f(x) = x + 1 si x < −1 ; 1 si x > −1. 1. Représenter f. 2. a. Calculer la limite à gauche en −1 de x ↦ x + 1. b. En déduire la limite de f à gauche en −1. 3. Calculer la limite de f à droite en −1.
- **Activité 4** (p.48) : f : x ↦ (x² − 9)/√((x − 3)²). 1. Donner l'ensemble de définition de f. 2. Donner l'expression de f(x) suivant les valeurs de x. 3. a. Calculer la limite de f à droite en 3. b. Calculer la limite de f à gauche en 3. c. f admet-elle une limite en 3 ?
- **Activité 5** (p.49) : f : x ↦ √((x + 1)²)/(x + 1). 1. Ensemble de définition. 2. Expression de f(x) suivant les valeurs de x. 3. a. Limite à droite en −1. b. Limite à gauche en −1. c. f admet-elle une limite en −1 ?
- **Activité 6** (p.49) : repère orthonormé, polygone OABCD (figure F3 : A(3, 4), B(3, 6), C(6, 6), D(6, 0)). Pour tout réel x de ]0, 6], M est le point du segment [OD] d'abscisse x. La droite passant par M et parallèle à l'axe des ordonnées coupe la ligne brisée OABC en un point N. R(x) est la région du plan délimitée par l'axe des abscisses, la droite (MN) et la ligne brisée OABC.
  1. a. Représenter R(x) pour x ∈ ]0, 3]. b. Représenter R(x) pour x ∈ ]3, 6].
  2. p(x) et a(x) sont le périmètre et l'aire de R(x). a. Calculer a(3) et p(3). b. Montrer que a(x) = (2/3)x² si 0 < x ≤ 3 ; 6x − 12 si 3 < x ≤ 6, et p(x) = 4x si 0 < x ≤ 3 ; 2x + 10 si 3 < x ≤ 6. c. Représenter les fonctions a et p. d. Étudier la continuité des fonctions a et p en 3.
  - Vérification du lecteur : a(3) = 6, p(3) = 12 ; a est continue en 3 (6 et 6), p ne l'est pas (12 à gauche, 16 à droite).

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.42) : « Soit f une fonction définie sur un intervalle ouvert I, sauf peut-être en un réel a de I. On dit que f(x) tend vers le réel L lorsque x tend vers a, si pour tout β > 0, il existe α > 0 tel que si x appartient à I et 0 < |x – a| < α, alors |f(x) – L| < β. »

> **Théorème (admis)** (p.42) : « Soit f une fonction définie sur un intervalle I, sauf peut-être en un réel a de I. Si f admet une limite en a alors cette limite est unique. »

> **Notation et vocabulaire** (p.42) : « Si f(x) tend vers L lorsque x tend vers a, on écrit lim_{x→a} f(x) = L ou lim_a f = L et on dit que f admet pour limite L en a. »

> **Théorème** (p.43 ; démontré par l'élève, activité 1 du § 2) : « Soit f une fonction définie sur un intervalle ouvert I et a un réel de I. f est continue en a, si et seulement si, lim_{x→a} f(x) = f(a). »

> **Théorème** (p.43 ; démontré par l'élève, activité 2 du § 3) : « Soit f une fonction définie sur un intervalle ouvert I, sauf peut-être en un réel a de I et soit g une fonction définie sur l'intervalle I. Si g est continue en a et si g(x) = f(x) pour tout x ≠ a, alors lim_{x→a} f(x) = g(a). »

> **Théorème et définition** (p.45 ; démontré par l'élève, activité 2 du § 4) : « Soit f une fonction définie sur un intervalle ouvert I, sauf en un réel a de I et admettant une limite L en a. Alors la fonction F définie par F(x) = f(x) si x ≠ a ; L si x = a est continue en a. »
> **Vocabulaire** : « On dit que la fonction F est le prolongement par continuité en a de la fonction f. On dit aussi que f est prolongeable par continuité en a. »

> **Théorème** (p.45 ; somme démontrée dans l'activité 1, le reste « par un procédé analogue ») : « Soit f et g deux fonctions définies sur un intervalle ouvert I, sauf peut-être en un réel a de I et telles que f et g admettent pour limites respectives L et L' en a. Alors
> lim_a (f + g) = L + L' ; lim_a kf = kL, pour tout réel k ; lim_a (fg) = LL' ; lim_a |f| = |L|.
> Si L ≠ 0 alors lim_a 1/f = 1/L. Si L' ≠ 0 alors lim_a f/g = L/L'. »

> **Théorème** (p.46 ; démontré par l'élève, activité 1 du § 6) : « Soit f une fonction définie sur intervalle [sic] ouvert I, sauf peut-être en un réel a de I et admettant pour limite L en a. Si f(x) est positif pour tout réel x distinct de a, alors L ≥ 0. Si f(x) est négatif pour tout réel de x [sic] distinct de a, alors L ≤ 0. »

> **Théorème** (p.46 ; sans démonstration ni mention « admis ») : « Soit f une fonction définie sur intervalle [sic] ouvert I, sauf peut-être en un réel a de I et admettant pour limite L en a. Si f(x) est positif pour tout réel x distinct de a, alors lim_a √f = √L. »

> **Définition** (p.47) : « Soit f une fonction définie sur un intervalle ouvert I, sauf peut-être en un réel a de I.
> On dit que la fonction f admet pour limite L à droite en a, si pour tout β > 0, il existe α > 0 tel que si x appartient à I et 0 < x – a < α alors |f(x) – L| < β.
> On écrit lim_{x→a⁺} f(x) = L ou lim_{a⁺} f = L ou lim_{x→a, x>a} f(x) = L.
> On dit que la fonction f admet pour limite le réel L à gauche en a, si pour tout β > 0, il existe α > 0 tel que si x appartient à I et 0 < a – x < α alors |f(x) – L| < β.
> On écrit lim_{x→a⁻} f(x) = L ou lim_{a⁻} f = L ou lim_{x→a, x<a} f(x) = L. »

> **Théorème (admis)** (p.47 ; « Le théorème qui suit résulte des définitions. ») : « Soit f une fonction définie sur un intervalle ouvert I, sauf peut-être en un réel a de I. lim_{x→a} f(x) = L, si et seulement si, lim_{x→a⁺} f(x) = lim_{x→a⁻} f(x) = L. »

> **Théorème** (p.48 ; sens direct démontré par l'élève, activité 1 du § 8) : « Soit f une fonction définie sur un intervalle I et a un réel de I. La fonction f est continue à droite en a, si et seulement si, lim_{x→a⁺} f(x) = f(a). La fonction f est continue à gauche en a, si et seulement si, lim_{x→a⁻} f(x) = f(a). »

> **Théorème** (p.48) : « Soit f une fonction définie sur un intervalle [a, b[ sauf peut-être en a et g une fonction définie sur un intervalle contenant [a, b[. Si g est continue à droite en a et si g(x) = f(x) pour tout x de ]a, b[, alors lim_{x→a⁺} f(x) = g(a).
> Soit f une fonction définie sur un intervalle ]a, b] sauf peut-être en b et g une fonction définie sur un intervalle contenant ]a, b]. Si g est continue à gauche en b et si g(x) = f(x) pour tout x de ]a, b[, alors lim_{x→b⁻} f(x) = g(b). »

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.51)

- **Situation 1** : a est un réel. f définie sur [−2, +∞[ par f(x) = (√(x + 2) − 1)/(x + 1) si x ≠ −1 ; a si x = −1. Pour quelle valeur de a la fonction f est-elle continue sur [−2, +∞[ ? (Complément du lecteur : a = 1/2.)
- **Situation 2** : repère orthogonal, courbes de f : x ↦ x² + 1 et g : x ↦ −1 si x ≤ −2 ; x + 1 si x > −2 (figure F5).
  1. h : x ↦ f(x) si x ≥ 0 ; g(x) si x < 0. a. Donner l'expression de h(x) sur ℝ. b. Étudier la continuité de h sur ℝ.
  2. t : x ↦ f(x) si x ≥ 0 ; |g(x)| si x < 0. a. Représenter graphiquement la fonction t. b. Étudier la continuité de t sur ℝ.

### QCM (p.50) : « Cocher la réponse exacte. »

1. Si f et g sont continues sur ℝ et f(2) = g(2) = −2, alors lim_{x→2} (fg)(x) = ☐ 4 ; ☐ −2 ; ☐ 0.
2. Si f et g sont continues sur ℝ et f(2) = g(2) = −1, alors lim_{x→2} (f/g)(x) = ☐ 1 ; ☐ −1 ; ☐ −2.
3. Si f est continue sur ℝ et f(2) = 0, alors lim_{x→2} f(x)(x¹⁰⁰ + 4) = ☐ 4 ; ☐ 2¹⁰⁰ + 4 ; ☐ 0.
4. lim_{x→0} ((x²⁰⁰⁶ + 1)/(x + 1)²⁰⁰⁵) = ☐ 0 ; ☐ 2006 ; ☐ 1.
5. C_f est la courbe représentative de f (figure F4). Graphiquement on a lim_{x→−1⁺} f(x) = ☐ 1 ; ☐ 2 ; ☐ 1.5.

**Réponses (complément du lecteur)** : 1 → 4 ; 2 → 1 ; 3 → 0 ; 4 → 1 ; 5 → 2.

### Vrai ou faux (p.50) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Si f n'est pas définie en a alors f n'admet pas de limite en a.
2. Si f n'admet pas de limite en a alors f n'est pas continue en a.
3. f admet une limite en a, si et seulement si, f admet une limite à droite en a ou à gauche en a.
4. Si |f| admet une limite en a alors f admet une limite en a.
5. Si |f| admet une limite égale à 0 en a alors f admet une limite égale à 0 en a.

**Réponses (complément du lecteur)** : 1 F (x ↦ x²/|x| en 0) ; 2 V ; 3 F (il faut les deux limites, égales) ; 4 F (x ↦ |x|/x en 0) ; 5 V.

### Exercices et problèmes (p.52-54) : 22 exercices

- **Ex. 1** (p.52) : calculer la limite de f en a :
  - f(x) = x⁸ − x³ + x + 1, a = −1 ;
  - f(x) = (6x⁴ + x + 1)/(x² − x + 1), a = 0.1 ;
  - f(x) = −x⁵ − 2x(x − 1) + 5x³ − 4, a = −1 ;
  - f(x) = x/10¹⁰ − 10x²¹ + (√3/25)x − 3, a = 0 ;
  - f(x) = −3(−2x + 1)⁵, a = 1 ;
  - f(x) = −10x²/(x + 2), a = −3 ;
  - f(x) = (x − 1)/(x² + 3), a = 0.1.
- **Ex. 2** (p.52) : même consigne :
  - f(x) = |(x² − √2)/(2x + 1)|, a = 0 ;
  - f(x) = (−|x| + 50)/(x − 10)², a = 20 ;
  - f(x) = (3|x| + |x − √2|)/(|x|³ + π), a = 0 ;
  - f(x) = |−2x|/3 − 5|x|³, a = −2 ;
  - f(x) = (|x|⁵ + 3)/(|x| + 1), a = −1.
- **Ex. 3** (p.52) : même consigne :
  - f(x) = √(3x − 5), a = 8 ;
  - f(x) = √(−2x + 1), a = 0.02 ;
  - f(x) = √(2x² − 3x + 4), a = −1.23 ;
  - f(x) = (−x + 5)² + √(2x² + 3x + 5), a = 0 ;
  - f(x) = √(3x² + 2) − 3(x² − 3x + 2)/(x⁴ − 8x + 1), a = −1.
- **Ex. 4** (p.52) : même consigne :
  - f(x) = x(x² − 2)/(x − √2), a = √2 ;
  - f(x) = (x² − 3x + 2)/(x − 1), a = 1 ;
  - f(x) = (x² − 2x)/(x² − 5x + 6), a = 2 ;
  - f(x) = (√(x + 3) − 1)/(x + 2), a = −2 ;
  - f(x) = |(x³ + 27)/(x + 3)|, a = −3 ;
  - f(x) = (√(x + 6) − √6)/√x, a = 0 ;
  - f(x) = (1/(1 + x) − 1)/x, a = 0 ;
  - f(x) = (√(1 + x) − 1)/x, a = 0.
- **Ex. 5** (p.52) : f définie sur ]−2, 1[ par f(x) = x² si x ∈ ℤ ; x si x ∉ ℤ. 1. Justifier que f est continue sur chacun des intervalles ]−2, −1[, ]−1, 0[ et ]0, 1[. 2. Déterminer lim_{x→−1⁻} f(x) ; lim_{x→−1⁺} f(x) ; lim_{x→0⁻} f(x) ; lim_{x→0⁺} f(x). 3. En déduire que f est continue sur ]−1, 1[ et que f n'est pas continue sur ]−2, 0[.
- **Ex. 6** (p.52-53) : f, g, h définies sur ℝ par f(x) = 0 si x < 1 ; x² + 1 si x ≥ 1 ; g(x) = x − 1 et h(x) = 1/(x² + 1). 1. Déterminer les fonctions f + g ; fg ; fh. 2. Étudier la continuité de f ; f + g ; fg ; fh sur chacun des intervalles ]−∞, 1[ et ]1, +∞[. 3. Étudier la continuité en 1 de f ; f + g ; fg et fh.
- **Ex. 7** (p.53) : f définie sur ℝ par f(x) = (x − 3)²/|x − 3| si x ≠ 3 ; 0 si x = 3. 1. Représenter f. 2. Étudier la continuité de f à droite et à gauche en 3. 3. f est-elle continue en 3 ? 4. f est-elle continue sur ℝ ?
- **Ex. 8** (p.53) : f définie [sur] ℝ par f(x) = x³ − 2 si x ≤ 2 ; √(x + 2) si x > 2. 1. Étudier la continuité de f à droite et à gauche en 2. 2. f est-elle continue en 2 ?
- **Ex. 9** (p.53) : f définie sur ℝ par f(x) = 1 + √x si x > 0 ; −1 − √(−x) si x < 0 ; 0 si x = 0. 1. Étudier la continuité de f à droite et à gauche en 0. 2. f est-elle continue en 0 ?
- **Ex. 10** (p.53) : f définie sur ℝ par f(x) = (|x|/x)·√|x| si x ≠ 0 ; 0 si x = 0. 1. Étudier la continuité de f à droite et à gauche en 0. 2. f est-elle continue en 0 ? 3. Étudier la continuité de f sur ℝ.
- **Ex. 11** (p.53) : f définie sur ℝ \ {−1/3} par f(x) = √((3x + 1)²)/(3x + 1). 1. Limite à droite en −1/3. 2. Limite à gauche en −1/3. 3. f admet-elle une limite en −1/3 ?
- **Ex. 12** (p.53) : f : x ↦ (x² − 4)/|x − 2|. Calculer les limites de f en −2 et en 2.
- **Ex. 13** (p.53) : f définie sur ℝ \ {2} par f(x) = (x² − 4)/(x − 2) si x < 2 ; (x − 2)/(√(x + 2) − 2) si x > 2. 1. Limite à droite en 2. 2. Limite à gauche en 2. 3. f admet-elle une limite en 2 ? 4. f est-elle prolongeable par continuité en 2 ?
- **Ex. 14** (p.53) : f définie sur ]−1, +∞[\{0} [sic, 1 est aussi à exclure] par f(x) = (x² + 2x)/(x² − x). 1. Calculer la limite de f en 0. 2. f est-elle prolongeable par continuité en 0 ? Si oui définir ce prolongement.
- **Ex. 15** (p.53) : étudier la continuité sur [−1, 2] de la fonction x ↦ (x − 1)E(x), où E(x) désigne la partie entière de x.
- **Ex. 16** (p.54) : f définie sur [−1, +∞[ par f(x) = (√(x + 1) − 1)/x si x ≠ 0 ; 0.5 si x = 0. Montrer que f est continue sur [−1, +∞[.
- **Ex. 17** (p.54) : f définie sur ℝ par f(x) = 2x + 1 si x ≥ 1 ; x − 1 si 0 ≤ x < 1 ; (x + 1)/(x − 1) si x < 0. 1. Représenter f. 2. Étudier la continuité de f sur ℝ.
- **Ex. 18** (p.54) : f définie sur ℝ telle que : f(−4) = 4 et f(−3) = 3 ; f(x) = √(x + 2) si x > −2 ; la restriction de f à ]−∞, −2[ est une fonction affine ; f est continue à gauche en −2. 1. Représenter f. 2. Donner l'expression de f(x) pour tout réel x. 3. Étudier la continuité de f en −2.
- **Ex. 19** (p.54) : f définie sur [1, +∞[ par f(x) = (√(x − 1) − 1)/(x − 2) si x ≠ 2 ; a si x = 2. Pour quelle valeur de a la fonction f est-elle continue en 2 ?
- **Ex. 20** (p.54) : f définie sur ℝ par f(x) = (3x³ − 2x² − 3x + 2)/(x² − 1) si x ≠ −1 et x ≠ 1 ; a si x = 1 ; b si x = −1. 1. Déterminer a pour que f soit continue en 1. 2. Déterminer b pour que f soit continue en −1.
- **Ex. 21** (p.54) : P(x) = aₙxⁿ + aₙ₋₁xⁿ⁻¹ + … + a₁x + a₀. 1. Déterminer lim_{x→0} (P(x) − P(0))/x. 2. Appliquer le résultat précédent pour déterminer lim_{x→0} (3(x + 1)² − 3)/x ; lim_{x→0} ((x³ + 2)(x − 1) + 2)/x ; lim_{x→0} ((x + 1)³ − 1)/x.
- **Ex. 22** (p.54) : f définie sur ℝ* par f(x) = (1/x)(√(1 + x²) − 1). 1. Déterminer lim_{x→0} f(x). 2. Déterminer lim_{x→0} f(x)/x.

### Math-culture (p.55)

- Tout au long du XVIIIᵉ siècle, la définition de fonction était un sujet de débat parmi les mathématiciens. Au XIXᵉ siècle, Cauchy fut le premier à donner une fondation logique stricte du calcul infinitésimal.
- Ce n'est qu'en 1850 que le mathématicien allemand Karl Weierstrass, poursuivant l'effort de rigueur entrepris par Cauchy, donne la définition de la limite d'une fonction en un point. Cette définition marquera la naissance de l'analyse moderne. (Portrait de Weierstrass.)
- Citation : « Homme toujours debout sur le cap Pensée, à s'écarquiller les yeux sur les limites » (Paul Valéry).
- La distance parcourue par une navette spatiale est déterminée par une expression d(t), où t désigne le temps. Pour déterminer la distance parcourue par la navette Columbia, depuis sa [sic] lancer jusqu'à l'instant t_f du crash, on calcule lim_{t→t_f} d(t). (Photo de la navette.)

### Notations et vocabulaire du manuel

- Limite notée L (et L' pour la seconde fonction) ; lim_{x→a} f(x) = L ou lim_a f = L.
- Limite à droite : lim_{x→a⁺} f(x), lim_{a⁺} f, lim_{x→a, x>a} f(x) ; à gauche : lim_{x→a⁻} f(x), lim_{a⁻} f, lim_{x→a, x<a} f(x).
- Définition en (β, α), comme pour la continuité, avec **0 < |x − a|** : a est exclu (le manuel ne donne pas de nom à cette variante).
- « f admet pour limite L en a », « f(x) tend vers L lorsque x tend vers a », « prolongement par continuité en a », « prolongeable par continuité en a », « condition suffisante ».
- « positif » et « négatif » sont au sens large.
- Hypothèse type : « définie sur un intervalle ouvert I, sauf peut-être en un réel a de I ».

### Figures

- **F1 (p.46)** : graphe de h sur [−0,1 ; 0,1] : deux segments parallèles de pente 1 ; à gauche de (−0,1 ; −0,01) à (0 ; 0,09) exclu ; à droite de (0 ; 0,1) exclu à (0,1 ; 0,2). Axe des y gradué 0,05 ; 0,1 ; 0,15 ; 0,2.
- **F2 (p.47)** : deux zooms autour de 0 (abscisses de −0,004 à 0,006). En haut, bande horizontale colorée entre 0,095 et 0,105 : contient les points de la branche droite pour 0 < x < 0,005. En bas, bande entre 0,085 et 0,095 : contient les points de la branche gauche pour −0,005 < x < 0. Les extrémités en 0 sont des points exclus.
- **F3 (p.49, act. 6)** : O(0, 0), A(3, 4), B(3, 6), C(6, 6), D(6, 0) ; segment [OA], segment vertical [AB], segment [BC], segment [CD]. Exemple tracé avec M(4, 0), N(4, 6), région R(x) coloriée.
- **F4 (p.50, QCM 5)** : même courbe qu'au chapitre 2 (QCM 3) : segment montant vers le point exclu (−1, 1) ; arc partant du point plein (−1, 2), minimum (0, 1), puis croissant.
- **F5 (p.51, Situation 2)** : C_f parabole y = x² + 1 sur [−3, 3] (ordonnées 2 à 12) ; C_g : demi-droite y = −1 pour x ≤ −2, puis demi-droite y = x + 1. Les deux courbes se coupent en (0, 1) et (1, 2).

### Bornes de scope (chapitre 3)

- ✅ INCLUS : définition (β, α) de la limite finie en un réel ; unicité (admise) ; lien limite et continuité ; calcul par égalité avec une fonction continue (factorisation, expression conjuguée, valeur absolue) ; prolongement par continuité ; opérations sur les limites finies ; signe et limite ; limite de √f ; limites à droite et à gauche ; continuité à droite ou à gauche par les limites ; paramètres pour assurer la continuité.
- ⛔ NON traité dans ce chapitre : limites infinies, limites à l'infini, asymptotes, formes indéterminées nommées (chapitre 4) ; théorème d'encadrement (« gendarmes ») et comparaison ; limite d'une composée ; limites trigonométriques (sin x / x) ; nombre dérivé (l'ex. 21 le prépare sans le nommer).

### Lecture

- Pages vues en image : 40 à 55 (toutes). Formules des p.47, 48, 52, 53, 54 agrandies.
- Erreurs imprimées : p.53 ex. 14, f(x) = (x² + 2x)/(x² − x) n'est pas définie en 1, l'ensemble juste est ]−1, +∞[ \ {0, 1} ; p.44 « pout tout réel » (deux fois) et, à la question 2.a, il faut aussi x ≠ −2 ; à la question 3.a, il faut aussi x ≥ −1 ; p.46 « sur intervalle ouvert » (« un » manque, trois fois), « tout réel de x » ; p.53 ex. 8 « définie ℝ » (« sur » manque) ; p.55 « sa lancer ».
- p.43 : les trois limites après le théorème n'ont pas de titre d'activité.
- p.48 activité 2 : signes lus sur agrandissement (2⁺, −√2⁻, 1⁺).
- Aucun `[?]` restant.

## 2.4 Chapitre 4 : Limites et comportements asymptotiques (manuel 222343, p.56-79)

**Page de garde (p.56)** : tome 1, chapitre 4. Citation : « Seul [sic] deux choses sont infinies : l'univers et la bêtise humaine. Mais je ne suis pas sûr pour l'univers. » (Einstein).

Plan du manuel : 1. Limites infinies en +∞ ; 2. Limites infinies en −∞ ; 3. Limites finies en +∞ ou en −∞ ; 4. Asymptotes horizontales ; 5. Limites infinies en un réel ; 6. Asymptotes verticales ; 7. Opérations sur les limites ; 8. Limites d'une fonction polynôme ou d'une fonction rationnelle ; 9. Limites de √f ; 10. Asymptotes obliques. Puis QCM – Vrai – Faux, Mobiliser ses compétences (2 situations), Exercices et problèmes (21), Avec l'ordinateur, Math-culture.

### Pour commencer (p.57)

- **Activité 1** (p.57) : f définie pour tout réel x > 0 par f(x) = 1/x (courbe donnée, x de 0 à 350, y gradué 0,003 à 0,015). 1. Représenter l'ensemble B des points M(x, y) du plan tels que 0 < y < 5.10⁻³. 2. Donner une condition suffisante sur x pour qu'un point M(x, f(x)) appartienne à B.
- **Activité 2** (p.57) : on donne les représentations graphiques C_f, C_g et C_h de trois fonctions (figure F1). Donner une condition suffisante sur x pour que : a. 0 < f(x) < 1/2 ; b. −2 < g(x) < 1 ; c. |h(x) − 1| < 1/4.

### Cours : activités

**1. Limites infinies en +∞** (p.58-60)

- **Activité 1** (p.58) : on a représenté f et g définies sur [1, +∞[ par f(x) = (x − 1)² et g(x) = −(x − 1)². 1. a. Que peut-on conjecturer sur f(x) lorsque x prend des valeurs de plus en plus grandes ? b. Donner une condition suffisante sur x pour que f(x) > 10⁴⁰. c. Soit A > 0. Donner une condition suffisante sur x pour que f(x) > A. 2. a. Que peut-on conjecturer sur g(x) lorsque x prend des valeurs de plus en plus grandes ? b. Condition suffisante pour que g(x) < −10⁴⁰. c. Soit A > 0. Condition suffisante pour que g(x) < −A.
- **Activité 2** (p.59) : on a représenté C_g et C_h (figure F2). Vérifier qu'aucune de ces fonctions ne tend vers +∞ en +∞.
- **Activité 3** (p.59) : f, g et h définies sur [1, +∞[ par f(x) = x², g(x) = x³ et h(x) = √x. 1. Soit A > 0 et x ≥ 1. a. Donner une condition suffisante sur x pour que f(x) > A et g(x) > A. b. Donner une condition suffisante sur x pour que h(x) > A. 2. En déduire le comportement de chacune des fonctions f, g et h au voisinage de +∞.
- **Activité 4** (p.59) : f et g définies sur [2, +∞[, lim_{x→+∞} f(x) = +∞ et lim_{x→+∞} g(x) = −∞. Justifier : il existe B > 2 tel que f(x) > 1, pour tout x > B ; il existe B > 2 tel que g(x) < −1, pour tout x > B ; f n'est pas majorée sur [2, +∞[ ; g n'est pas minorée sur [2, +∞[.
- **Activité 5** (p.59) : C₁, C₂ et C₃ sont les courbes respectives de x ↦ √(x − 2), x ↦ (x − 2)² et x ↦ (x − 2)³. 1. Donner l'ensemble de définition de chacune. 2. Déterminer graphiquement leurs limites en +∞.
- **Activité 6** (p.60) : k définie sur [1, +∞[ par k(x) = xⁿ, n entier supérieur ou égal à 1. 1. Soit A > 0 et x ≥ 1. Donner une condition suffisante sur x pour que k(x) > A. 2. Déterminer la limite de k lorsque x tend vers +∞.

**2. Limites infinies en −∞** (p.60-62)

- **Activité 1** (p.60) : f et g définies sur ]−∞, −1] par f(x) = (x + 1)² et g(x) = −(x + 1)². 1. Soit A > 0 et x ≤ −1. Condition suffisante sur x pour que f(x) > A. 2. Soit A < 0 et x ≤ −1. Condition suffisante sur x pour que g(x) < A.
- **Activité 2** (p.61) : on a représenté C_g et C_h (figure F3). Vérifier qu'aucune de ces fonctions ne tend vers −∞ en −∞.
- **Activité 3** (p.61) : fonctions définies sur ]−∞, −1] par f : x ↦ x² ; g : x ↦ x³ ; h : x ↦ √(−x). 1. Soit A > 0 et x ≤ −1. a. Condition suffisante pour que f(x) > A et g(x) < −A. b. Condition suffisante pour que h(x) > A. 2. En déduire le comportement de f, g et h au voisinage de −∞.
- **Activité 4** (p.61) : f et g définies sur ]−∞, −1], lim_{x→−∞} f(x) = +∞ et lim_{x→−∞} g(x) = −∞. Justifier : il existe B < −1 tel que f(x) > 1, pour tout x < B ; il existe B < −1 tel que g(x) < −1, pour tout x < B ; f n'est pas majorée sur ]−∞, −1] ; g n'est pas minorée sur ]−∞, −1].
- **Activité 5** (p.62) : C₁, C₂ et C₃ sont les courbes respectives de x ↦ √(2 − x), x ↦ (x − 2)² et x ↦ (x − 2)³. 1. Ensemble de définition de chacune. 2. Déterminer graphiquement leurs limites en −∞.
- **Activité 6** (p.62) : h définie sur ]−∞, −1] par h(x) = xⁿ, n entier supérieur ou égal à 1. Discuter suivant la parité de n la limite de h lorsque x tend vers −∞. (Figure : y = x⁴, y = x³, y = x⁵ sur ]−∞, −1].)

**3. Limites finies en +∞ ou en −∞** (p.62-64)

- **Activité 1** (p.62) : repère orthonormé, f définie sur [2, +∞[ par f(x) = 1/(x − 1)² + 1. 1. Que peut-on conjecturer sur f(x) lorsque x tend vers +∞ ? 2. a. Condition suffisante sur x pour que |f(x) − 1| < 10⁻²⁰⁰. b. Soit β > 0. Condition suffisante pour que |f(x) − 1| < β. 3. M(x, f(x)) et P(x, 1). Que peut-on dire de la distance PM lorsque x tend vers +∞ ?
- **Activité 2** (p.63) : repère orthonormé, f définie sur ]−∞, 0] par f(x) = 1/(x − 1)³ + 1. 1. Que peut-on conjecturer sur f(x) lorsque x tend vers −∞ ? 2. a. Condition suffisante pour que |f(x) − 1| < 10⁻³⁰⁰. b. Soit β > 0. Condition suffisante pour que |f(x) − 1| < β. 3. M(x, f(x)) et P(x, 1). Que peut-on dire de la distance PM lorsque x tend vers −∞ ?
- **Activité 3** (p.64) : 1. lim_{+∞} f = +∞. Que peut-on dire de la limite de 1/f en +∞ ? 2. Si lim_{−∞} f = +∞, que peut-on dire de la limite de 1/f en −∞ ? 3. Que peut-on dire de la limite de 1/f dans le cas où f tend vers −∞ en +∞ ou −∞ ?
- **Activité 4** (p.64) : déduire du théorème précédent les résultats encadrés (limites de 1/√(x − a), 1/√(a − x), 1/(x − a)ⁿ ; voir plus bas).

**4. Asymptotes horizontales** (p.64-65)

- **Activité 1** (p.64) : lim_{x→+∞} f(x) = L, repère orthonormé, M(x, f(x)) et P(x, L). Montrer que la distance PM tend vers 0.
- **Activité 2** (p.65) : 1. Représenter f : x ↦ 2 + 1/(x + 1) et g : x ↦ −1/2 + 1/(x + 2). 2. Préciser les asymptotes horizontales à C_f et C_g, au voisinage de +∞ et de −∞.

**5. Limites infinies en un réel** (p.65-66)

- **Activité 1** (p.65) : on a représenté h et t définies sur [0, 1[ ∪ ]1, +∞[ par h(x) = 1/(x − 1)³ et t(x) = −1/(x − 1)³. 1. Déterminer le signe de chacune des fonctions h et t. 2. a. Que peut-on dire de h(x) lorsque x se rapproche de 1, en restant supérieur à 1 ? b. En déduire le comportement de h lorsque x tend vers 1 à droite. 3. a. Que peut-on dire de h(x) lorsque x se rapproche de 1, en restant inférieur à 1 ? b. En déduire le comportement de h lorsque x tend vers 1 à gauche. 4. Étudier le comportement de t lorsque x tend vers 1.
- **Activité 2** (p.66) : f définie sur un intervalle I, sauf peut-être en un réel a de I, telle que f(x) ≠ 0, x ≠ a. 1. a. On suppose que f est positive sur I et lim_{a⁻} f = 0. Que peut-on conjecturer sur lim_{a⁻} 1/f ? b. On suppose que f est négative sur I et lim_{a⁻} f = 0. Que peut-on conjecturer sur lim_{a⁻} 1/f ? 2. Reprendre les mêmes questions dans le cas où lim_{a⁺} f = 0.
- **Activité 3** (p.66) : utiliser l'activité précédente pour justifier les résultats encadrés (limites de 1/(x − a)²ⁿ et 1/(x − a)²ⁿ⁻¹ ; voir plus bas).

**6. Asymptotes verticales** (p.67)

- **Activité 1** (p.67) : g définie sur ℝ par g(x) = (x − 1)². 1. a. Que vaut la limite de g à droite en 1 ? b. À gauche en 1 ? 2. Déterminer la limite de 1/g à droite et à gauche en 1. Que représente la droite d'équation x = 1 pour la courbe de 1/g ?
- **Activité 2** (p.67) : f : x ↦ 1/(x + 4)⁴ + 2 et g : x ↦ 1/(x + 4)⁵ − 0.75. Étudier le comportement de chacune des fonctions aux bornes de son ensemble de définition, en précisant les asymptotes à leurs courbes représentatives.

**7. Opérations sur les limites** (p.67-68), tableaux admis (voir plus bas)

- **Activité 1** (p.68) : calculer
  - lim_{x→0} (x + 1/x² − 1) ; lim_{x→+∞} (x + 1/x² − 1) ; lim_{x→+∞} (√x + 1/(x − 2)² − 1) ;
  - lim_{x→−∞} (x − √(1 − x) + 1) ; lim_{x→2⁺} (x + 1/(x − 2)³ + 3/(x − 2)² − 1) ; lim_{x→1⁺} (1/√(x − 1) + 1/(x − 1)³ + √(x − 1)).
- **Activité 2** (p.68) : calculer
  - lim_{x→+∞} x(1/x² − 1) ; lim_{x→2} −√(x + 2)·(1/(x − 2)² − 1) ;
  - lim_{x→2⁻} x²(1/(x − 2)³ − 3/(x − 2)² − √(x − 0.5)) ; lim_{x→−1⁺} (1/(x + 1) − x)(1/√(x + 1) + x).
- **Activité 3** (p.68) : calculer
  - lim_{x→+∞} (1/(x√x) + 1/x²) ; lim_{x→2⁺} 1/(x√(x − 2)) ; lim_{x→1} 1/((x − 1)²√(x + 3)) ;
  - lim_{x→−∞} (1/(x√(−x)) + 1/x² + 3x) ; lim_{x→+∞} (1/(x√(x − 100) + 1) + x) ; lim_{x→−3⁺} (−5/((x − 1)²√(x + 3)) − 1) ;
  - lim_{x→2⁻} √(x + 2)/(x − 2) ; lim_{x→+∞} x√x/(1 − 1/√x) ; lim_{x→0⁻} |5/(x³(x + 2))| ; lim_{x→−3⁺} |−3 + (1 + x)/√(x + 3)| ;
  - lim_{x→+∞} |(x − 1)(1/x² − 2)| ; lim_{x→−∞} |x³ + 1/x⁴ + 2|.

**8. Limites d'une fonction polynôme ou d'une fonction rationnelle** (p.68-70)

- **Activité 1** (p.68-69) : 1. a. Vérifier que pour tout réel non nul x, x³ − x + 1 = x³(1 − 1/x² + 1/x³). b. En déduire que lim_{x→+∞} (x³ − x + 1) = lim_{x→+∞} x³. 2. f(x) = aₙxⁿ + aₙ₋₁xⁿ⁻¹ + … + a₁x + a₀ où aₙ ≠ 0. On se propose de montrer que lim_{x→+∞} f(x) = lim_{x→+∞} aₙxⁿ. a. Vérifier que f(x) = aₙxⁿ(1 + aₙ₋₁/(aₙx) + … + a₁/(aₙxⁿ⁻¹) + a₀/(aₙxⁿ)), pour tout réel non nul x. b. Calculer la limite en +∞ de la parenthèse. c. Conclure. 3. Montrer que lim_{x→−∞} f(x) = lim_{x→−∞} aₙxⁿ.
- **Activité 2** (p.69) : calculer lim_{x→−∞} (x³ − 3x² + 2x − 1) ; lim_{x→−∞} (x³ − x² − 4x + 1)⁶ ; lim_{x→−∞} ((5x² − x − 1)³ − 125x⁶) ; lim_{x→−∞} (5x¹⁰¹ − x)³⁰.
- **Activité 3** (p.69) : 1. f(x) = (3x⁴ − x³ + 1)/(−2x² + x). a. Vérifier que f(x) = −(3/2)x²·Q(x), avec Q(x) = (1 − 1/(3x) + 1/(3x⁴))/(1 − 1/(2x)). b. En déduire la limite de f en +∞. 2. f(x) = (aₙxⁿ + … + a₀)/(b_m x^m + … + b₀), aₙ ≠ 0 et b_m ≠ 0. a. Vérifier que f(x) = (aₙxⁿ/(b_m x^m))·Q(x), avec Q(x) = (1 + aₙ₋₁/(aₙx) + … + a₀/(aₙxⁿ))/(1 + b_{m−1}/(b_m x) + … + b₀/(b_m x^m)). b. En déduire le résultat encadré.
- **Activité 4** (p.69) : calculer lim_{x→−∞} (x³ − 3x² + 2x − 1)/(2x + 5)¹⁰ ; lim_{x→−∞} (x³ − 1)³⁰⁰⁰/(x² + 1) ; lim_{x→−∞} (x² − x − 1)²⁰/(x³ + x + 1) ; lim_{x→−∞} (−5x³ − 1)³⁰⁰⁰/(x² + 1).
- **Activité 5** (p.70) : h(x) = (2x² + 2)/(x² − 1). Étudier les limites de h aux bornes de son ensemble de définition, en précisant les asymptotes à sa courbe représentative.
- **Activité 6** (p.70) : courbes de f : x ↦ x/(x − 1)³ + 1000 et g : x ↦ x²/(x − 1)⁴ − 2000 (figure F6). 1. Donner l'ensemble de définition de f. 2. Donner les limites de f aux bornes de son ensemble de définition et préciser les asymptotes à C_f. 3. Mêmes questions pour g.
- **Activité 7** (p.70) : f : x ↦ (x² − 1)/(x|x − 1|). 1. Donner l'expression de f(x) lorsque x > 1, puis lorsque x < 1. 2. Déterminer les limites de f aux bornes de son ensemble de définition et préciser les asymptotes à sa courbe.
- **Activité 8** (p.70) : f : x ↦ (2x² + 5x − 3)/(x² − 3x − 4). 1. Donner l'ensemble de définition de f. 2. Déterminer les limites de f aux bornes de son ensemble de définition, en précisant les asymptotes à sa courbe.

**9. Limites de √f** (p.71)

- **Activité 1** (p.71) : calculer lim_{x→−∞} (1/√(−x³) − 1/x²) ; lim_{x→−∞} −1/√(−x³ + 2x²) ; lim_{x→+∞} √((x² + 1)/(x² − x + 1)) ; lim_{x→+∞} √(5x⁴ + 10x² + 1).
- **Activité 2** (p.71) : f : x ↦ (√(1 + x) − 1)/(x(x − 1)). 1. Donner l'ensemble de définition D de f. 2. a. Montrer que f(x) = 1/((x − 1)(√(1 + x) + 1)), pour tout réel x de D. b. En déduire les limites de f aux bornes de D. c. Montrer que f admet un prolongement par continuité en 0, que l'on déterminera. 3. Préciser les asymptotes à la courbe de f.
- **Activité 3** (p.71) : f définie « par » [sic, lire sur] [−1, +∞[ par f(x) = √(1 + x) − x − 1. 1. Montrer que pour tout réel positif x, f(x) = (x + 1)(1/√(1 + x) − 1). 2. En déduire la limite de f en +∞.

**10. Asymptotes obliques** (p.71-72)

- **Activité 1** (p.71) : lim_{x→+∞} f(x) = +∞, repère orthonormé, droite D d'équation y = αx + β, M(x, f(x)), P(x, αx + β). Montrer que si lim_{x→+∞} (f(x) − (αx + β)) = 0 alors la distance PM tend vers 0.
- **Activité 2** (p.72) : f : x ↦ (3x² − 2x − 3)/(x − 2), courbe C, repère orthonormé. 1. a. Ensemble de définition D. b. Limites de f aux bornes de D. 2. Vérifier que, pour tout x ≠ 2, f(x) = 3x + 4 + 5/(x − 2). 3. a. Calculer lim_{x→+∞} (f(x) − 3x − 4). b. Expliquer pourquoi la droite Δ d'équation y = 3x + 4 est asymptote oblique à C au voisinage de +∞ et de −∞. c. Étudier la position de C par rapport à Δ.
- **Activité 3** (p.72) : f : x ↦ √(x² + 4x + 3), courbe C, repère orthonormé. 1. a. Ensemble de définition D. b. Limites de f aux bornes de D. 2. a. Déterminer la forme canonique du trinôme x² + 4x + 3. b. Déterminer alors lim_{x→−∞} (f(x) + (x + 2)) et lim_{x→+∞} (f(x) − (x + 2)). c. En déduire que C admet une asymptote oblique au voisinage de +∞ et une autre au voisinage de −∞.

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.58) : « Soit a un réel et f une fonction définie sur [a, +∞[.
> On dit que f admet pour limite +∞ quand x tend vers +∞ si, pour tout A > 0, il existe B > 0 tel que si x ≥ a et x > B alors f(x) > A. On note lim_{x→+∞} f(x) = +∞ ou lim_{+∞} f = +∞.
> On dit que f admet pour limite –∞ quand x tend vers +∞ si, pour tout A < 0, il existe B > 0 tel que si x ≥ a et x > B alors f(x) < A. On note lim_{x→+∞} f(x) = –∞ ou lim_{+∞} f = –∞. »

> **Vocabulaire** (p.58) : « Lorsque lim_{+∞} f = +∞, on dit que f tend vers +∞ quand x tend vers +∞, ou f(x) tend vers +∞ quand x tend vers +∞, ou encore f tend vers +∞ en +∞. Lorsque lim_{+∞} f = –∞, on dit que f tend vers –∞ quand x tend vers +∞, ou f(x) tend vers –∞ quand x tend vers +∞, ou encore f tend vers –∞ en +∞. »

> **Encadré bleu** (p.59) : « Lorsqu'on étudie la limite de f(x) quand x tend vers +∞, il suffit d'étudier le comportement de f(x), lorsque x est positif et prend de grandes valeurs. On dit alors que l'on étudie le comportement de f au voisinage de +∞. »

> **Encadré sans titre** (p.59) : « Si lim_{+∞} f = +∞ alors il existe un réel B > 0 tel que f(x) > 0, pour tout x > B. Si lim_{+∞} f = –∞ alors il existe un réel B > 0 tel que f(x) < 0, pour tout x > B. »

> **Théorème** (p.60) : « Pour tout réel a et tout entier naturel n non nul, lim_{x→+∞} √(x – a) = +∞ ; lim_{x→+∞} (x – a)ⁿ = +∞. »

> **Définition** (p.60) : « Soit a un réel et f une fonction définie sur ]–∞, a].
> On dit que f admet pour limite +∞ quand x tend vers –∞ si, pour tout A > 0, il existe B < 0 tel que si x ≤ a et x < B alors f(x) > A. On note lim_{x→–∞} f(x) = +∞ ou lim_{–∞} f = +∞.
> On dit que f admet pour limite –∞ quand x tend vers –∞ si pour tout A < 0, il existe B < 0 tel que si x ≤ a et x < B alors f(x) < A. On note lim_{x→–∞} f(x) = –∞ ou lim_{–∞} f = –∞. »

> **Vocabulaire** (p.61) : « Lorsque lim_{–∞} f = +∞, on dit que f tend vers +∞ quand x tend vers –∞, ou f(x) tend vers +∞ quand x tend vers –∞, ou encore f tend vers +∞ en –∞. Lorsque lim_{–∞} f = –∞, on dit que f tend vers –∞ quand x tend vers –∞, ou f(x) tend vers –∞ quand x tend vers –∞, ou encore f tend vers –∞ en –∞. »

> **Encadré bleu** (p.61) : « Lorsqu'on étudie la limite de f(x) quand x tend vers –∞, il suffit d'étudier le comportement de f(x), lorsque x est négatif et tel que |x| prend de grandes valeurs. On dit alors que l'on étudie le comportement de f au voisinage de –∞. »

> **Encadré sans titre** (p.61) : « Si lim_{–∞} f = +∞ alors il existe un réel B < 0 tel que f(x) > 0, pour tout x < B. Si lim_{–∞} f = –∞ alors il existe un réel B < 0 tel que f(x) < 0, pour tout x < B. »

> **Théorème** (p.62) : « Pour tout réel a et tout entier naturel n non nul, lim_{x→–∞} √(a – x) = +∞ ; lim_{x→–∞} (x – a)²ⁿ = +∞ ; lim_{x→–∞} (x – a)²ⁿ⁻¹ = –∞. »

> **Définition** (p.63) : « Soit a un réel et f une fonction définie sur l'intervalle [a, +∞[. On dit que f admet pour limite L quand x tend vers +∞, si pour tout β > 0, il existe un réel B > 0, tel que si x ≥ a et x > B alors |f(x) – L| < β. »

> **Définition** (p.63) : « Soit a un réel et f une fonction définie sur l'intervalle ]–∞, a]. On dit que f admet pour limite L quand x tend vers –∞, si pour tout β > 0, il existe un réel B < 0, tel que si x ≤ a et x < B alors |f(x) – L| < β. »

> **Théorème (admis)** (p.63) : « Si une fonction admet une limite L en +∞ (respectivement en –∞) alors cette limite est unique. On note lim_{x→+∞} f(x) = L ou lim_{+∞} f = L (respectivement lim_{x→–∞} f(x) = L ou lim_{–∞} f = L). »

> **Vocabulaire** (p.63) : « Lorsque lim_{+∞} f = L, on dit que f tend vers L quand x tend vers +∞, ou f(x) tend vers L quand x tend vers +∞, ou encore f tend vers L en +∞. Lorsque lim_{–∞} f = L, on dit que f tend vers L quand x tend vers –∞, ou f(x) tend vers L quand x tend vers –∞, ou encore f tend vers L en –∞. »

> **Théorème (admis)** (p.64) : « Si lim_{+∞} f = +∞ alors lim 1/f = 0 [sic, +∞ omis sous ce « lim »]. Si lim_{+∞} f = –∞ alors lim_{+∞} 1/f = 0. Si lim_{–∞} f = +∞ alors lim_{–∞} 1/f = 0. Si lim_{–∞} f = –∞ alors lim_{–∞} 1/f = 0. »

> **Encadré** (p.64 ; à déduire du théorème, activité 4) : « Pour tout réel a et tout entier non nul n, lim_{x→+∞} 1/√(x – a) = 0 ; lim_{x→–∞} 1/√(a – x) = 0 ; lim_{x→+∞} 1/(x – a)ⁿ = 0 ; lim_{x→–∞} 1/(x – a)ⁿ = 0. »

> **Définition** (p.64) : « Soit f une fonction et C_f sa courbe représentative dans un repère. Lorsque lim_{x→+∞} f(x) = L, on dit que la droite d'équation y = L est une asymptote horizontale à la courbe C_f au voisinage de +∞. Lorsque lim_{x→–∞} f(x) = L, on dit que la droite d'équation y = L est une asymptote horizontale à la courbe C_f au voisinage de –∞. »

> **Définition** (p.65) : « Soit f une fonction définie sur un intervalle ouvert I, sauf en un réel a de I.
> On dit que la fonction f a pour limite +∞, à droite en a si, pour tout A > 0, il existe α > 0 tel que si x appartient à I et 0 < x – a < α alors f(x) > A. On note lim_{x→a⁺} f(x) = +∞ ou lim_{a⁺} f = +∞.
> On dit que la fonction f a pour limite +∞, à gauche en a si, pour tout A > 0, il existe α > 0 tel que si x appartient à I et 0 < a – x < α alors f(x) > A. On note lim_{x→a⁻} f(x) = +∞ ou lim_{a⁻} f = +∞. »

> **Définition** (p.66) : « Soit f une fonction définie sur un intervalle ouvert I, sauf en un réel a de I. On dit que la fonction f a pour limite –∞, à droite en a (respectivement à gauche en a) si la fonction –f a pour limite +∞, à droite en a (respectivement à gauche en a). »

> **Définition** (p.66) : « Soit f une fonction définie sur un intervalle ouvert I, sauf en un réel a de I. On dit que la fonction f a pour limite +∞ en a si lim_{a⁻} f = lim_{a⁺} f = +∞. On note lim_a f = +∞. On dit que la fonction f a pour limite –∞ en a si lim_{a⁻} f = lim_{a⁺} f = –∞. On note lim_a f = –∞. »

> **Encadré** (p.66 ; à justifier dans l'activité 3) : « Pour tout réel a et tout entier naturel n non nul, on a lim_{x→a} 1/(x – a)²ⁿ = +∞ ; lim_{x→a⁻} 1/(x – a)²ⁿ⁻¹ = –∞ ; lim_{x→a⁺} 1/(x – a)²ⁿ⁻¹ = +∞. »

> **Définition** (p.67) : « Soit f une fonction définie sur un intervalle ouvert I, sauf en un réel a de I et C_f sa courbe représentative dans un repère (O, i⃗, j⃗). Si la limite de f, à droite en a (respectivement à gauche en a), est infinie, on dit que la droite d'équation x = a est une asymptote verticale à la courbe C_f, à droite en a (respectivement à gauche en a). »

> **Opérations sur les limites (admis)** (p.67) : « Nous admettrons les résultats qui suivent et qui concernent les limites en un réel ou en l'infini, de la somme, du produit et du quotient et de la valeur absolue. »

| lim f | lim g | lim (f + g) |
| ----- | ----- | ----------- |
| L     | L'    | L + L'      |
| L     | +∞    | +∞          |
| −∞    | L'    | −∞          |
| +∞    | +∞    | +∞          |
| −∞    | −∞    | −∞          |

| lim f | lim g  | lim (f × g) |
| ----- | ------ | ----------- |
| L     | L'     | L × L'      |
| +∞    | L' > 0 | +∞          |
| +∞    | L' < 0 | −∞          |
| +∞    | +∞     | +∞          |
| +∞    | −∞     | −∞          |
| −∞    | −∞     | +∞          |

| lim f | lim g  | lim f/g                                |
| ----- | ------ | -------------------------------------- |
| L     | L' ≠ 0 | L/L'                                   |
| +∞    | L' > 0 | +∞                                     |
| +∞    | L' < 0 | −∞                                     |
| L     | +∞     | 0                                      |
| L     | −∞     | 0                                      |
| L ≠ 0 | 0      | ∞ (et on applique la règle des signes). |

| lim f | lim \|f\| |
| ----- | --------- |
| L     | \|L\|     |
| +∞    | +∞        |
| −∞    | +∞        |

> **Encadré** (p.69 ; démontré par l'élève, activité 1) : « La limite d'une fonction polynôme, quand la variable tend vers l'infini, est la même que celle de son terme de plus haut degré. »

> **Encadré** (p.69 ; démontré par l'élève, activité 3) : « La limite d'une fonction rationnelle, quand la variable tend vers l'infini est la même que celle du quotient des termes de plus haut degré. »

> **Théorème sur √f** (p.71 ; « Nous admettrons le théorème ci-dessous ») : « Soit f une fonction positive, a fini ou infini et L un réel. Si lim_a f = L alors lim_a √f = √L. Si lim_a f = +∞ alors lim_a √f = +∞. »

> **Définition** (p.72) : « Soit f une fonction et C_f sa courbe représentative dans un repère (O, i⃗, j⃗). Lorsque lim_{x→+∞} (f(x) – (αx + β)) = 0, on dit que la droite d'équation y = αx + β est une asymptote oblique à la courbe C_f de f au voisinage de +∞. Lorsque lim_{x→–∞} (f(x) – (αx + β)) = 0, on dit que la droite d'équation y = αx + β est une asymptote oblique à la courbe C_f au voisinage de –∞. »

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.74)

- **Situation 1, « Asymptote oblique »** : f : x ↦ (x² + x + 1)/(x + 1).
  1. a. Déterminer son ensemble de définition D. b. Calculer les limites de f aux bornes de D.
  2. Montrer qu'il existe deux réels a et b tels que, pour tout x ≠ −1, on a f(x) = ax + b + 1/(x + 1).
  3. C courbe de f, repère orthonormé. a. Expliquer pourquoi la droite Δ d'équation y = x est asymptote oblique à C au voisinage de +∞ et de −∞. Étudier la position de C par rapport à Δ. b. x réel différent de −1 ; M et P sont les points respectifs de C et Δ d'abscisse x. Si l'on veut que la distance MP soit inférieure [à] 0.001, suffit-il de prendre |x| > 11 ? |x| > 101 ? |x| > 1001 ? Justifier votre réponse. c. Déterminer, sans faire de calcul, une approximation de f(3000) et un majorant de l'erreur ainsi commise.
  - Complément du lecteur : a = 1, b = 0 ; MP = 1/|x + 1| ; seule |x| > 1001 suffit.
- **Situation 2, « courbe asymptote »** : f : x ↦ x²/2 + 1/x.
  1. Déterminer son ensemble de définition D. 2. Calculer les limites de f aux bornes de D. 3. g : x ↦ x²/2. Calculer lim_{x→+∞} (f(x) − g(x)).
  4. Repère orthonormé, C et C' courbes de f et g ; x réel non nul ; M et N les points respectifs de C et C' d'abscisse x. a. Calculer MN en fonction de x. b. Vérifier que cette distance [sic, « a »] tend vers zéro quand x tend vers +∞. « On dit que C' est asymptote à C au voisinage de +∞. On dit aussi que la fonction g est une approximation de f au voisinage de +∞. » c. Étudier la position de C par rapport à C' sur ]0, +∞[. d. Expliquer pourquoi C' est asymptote à C au voisinage de −∞. e. Étudier la position de C par rapport à C' sur ]−∞, 0[.
  5. Déterminer, sans faire de calcul, l'erreur commise en remplaçant f(5.10⁹⁹) par (5.10⁹⁹)²/2.

### QCM (p.73) : « Cocher la réponse exacte. »

1. On a représenté graphiquement une fonction f (figure F9). lim_{x→−∞} (f(x) − x) = ☐ 0 ; ☐ +∞ ; ☐ −3.
2. lim_{x→2⁻} 7/(x − 2)² = ☐ −∞ ; ☐ 0 ; ☐ +∞.
3. Si lim_{x→+∞} f(x) = −5 alors ☐ lim_{x→+∞} (f(x) + 5) = 0 ; ☐ x = −5 est une asymptote à C_f ; ☐ lim_{x→−∞} (f(x) + 5) = 0.
4. Sachant que pour tout réel x, on a f(x) ≥ x³ − x, on peut conclure que ☐ lim_{x→+∞} f(x) = +∞ ; ☐ lim_{x→1} f(x) = 0 ; ☐ lim_{x→−∞} f(x) = −∞.
5. lim_{x→+∞} 5/x² = ☐ +∞ ; ☐ 0 ; ☐ 5.

**Réponses (complément du lecteur)** : 1 → +∞ (f tend vers 0 en −∞, −x tend vers +∞) ; 2 → +∞ ; 3 → lim_{x→+∞} (f(x) + 5) = 0 ; 4 → lim_{x→+∞} f(x) = +∞ (par la définition : f(x) est plus grand que x³ − x ; le théorème de comparaison n'est pas énoncé dans le chapitre) ; 5 → 0.

### Vrai ou faux (p.73, sans consigne imprimée)

1. Si f est une fonction polynôme de degré supérieur ou égal à 1 alors f tend vers l'infini au voisinage de l'infini.
2. Si f est une fonction strictement positive sur [1, +∞[, alors f tend vers +∞ au voisinage de +∞.
3. Si f est une fonction qui tend vers −∞, au voisinage de +∞ alors f est strictement négative pour les grandes valeurs de x.
4. Si f est une fonction qui tend vers a en +∞ alors f tend vers a en −∞.
5. Si f est une fonction qui tend vers a en +∞ alors |f| tend vers a en +∞.

**Réponses (complément du lecteur)** : 1 V ; 2 F (x ↦ 1/x) ; 3 V ; 4 F (f(x) = |x|/x hors de 0) ; 5 F (si a < 0, |f| tend vers −a).

### Exercices et problèmes (p.75-77) : 21 exercices

- **Ex. 1** (p.75) : limite de f en +∞ : f(x) = −5/(x − 1000)³ ; f(x) = −2(x + 100)¹⁰⁰ ; f(x) = √(x − 2006) ; f(x) = −3/√(x − 2006).
- **Ex. 2** (p.75) : limites de f en +∞ et en −∞ : f(x) = x² + |x| ; f(x) = x² + x|x| + 2 ; f(x) = −2(x + 100)¹⁰⁰ − 3x⁵ ; f(x) = (−2x + 1)³ + 8x³ ; f(x) = (−2x + 1)¹⁰ + |x¹¹|.
- **Ex. 3** (p.75) : limites de f en +∞ et en −∞ : f(x) = (−5x + 1)/(x − 1000)³ ; f(x) = (x⁴ + 3x² − 1)/(2x − 5)¹⁷ ; f(x) = |(2x² − 3x)/(x − 2)| ; f(x) = |x|(1 − x)/(1 + x²) ; f(x) = x³ − x²/(x + 1) ; f(x) = (x² + |x| + 1)/(|x| − 2).
- **Ex. 4** (p.75) : limites en +∞ et en −∞ des fonctions f, g, f + g, f − g, fg et f/g : a. f(x) = −1/x², g(x) = 3x³ + 2x − 1 ; b. f(x) = x²/(x + 1), g(x) = (2x − 1)/(x³ − 1) ; c. f(x) = (−3x³ + 2)/(x² + x³), g(x) = (x⁴ − 6x³)/(1 − x⁵).
- **Ex. 5** (p.75) : calculer lim_{x→3⁻} 3x/((x − 3)(2x + 5)) ; lim_{x→3⁺} 3x/((x − 3)(2x + 5)) ; lim_{x→−2⁻} (−3x² + 1)/(2x + 4) ; lim_{x→−2⁺} (−3x² + 1)/(2x + 4).
- **Ex. 6** (p.75) : calculer lim_{x→3⁻} (−3x + 9)/(x² − 2x − 3) ; lim_{x→−1} (x − 1)/(x³ + 1) ; lim_{x→1⁺} (x − 1)√(x/(x − 1)) ; lim_{x→2⁺} (x + 3)(x − 2)/|x − 2|.
- **Ex. 7** (p.75) : limite éventuelle de f à gauche, respectivement à droite, en a : f(x) = −4/(x − 2)³, a = 2 ; f(x) = 2/(3 − x)⁴ + 2√x, a = 3 ; f(x) = (2x − x³)/√(x² + 2x), a = −2.
- **Ex. 8** (p.75) : limites de f aux bornes de son ensemble de définition : f(x) = (−x − 5)/x ; f(x) = (3x − 1)/(2 − 5x) ; f(x) = (1 − x³)/(2x + 3) ; f(x) = (−3x² + x)/(−5x + 10).
- **Ex. 9** (p.75) : même consigne : f(x) = (−2x + 3)/(x² − 5) ; f(x) = (−x⁴ + 2x)/(x² + 2) ; f(x) = (x³ − 2x² + 1)/(x² + 3x) ; f(x) = (−3x³ + x + 1)/(x² + x − 2).
- **Ex. 10** (p.75) : même consigne : f(x) = |(x³ − 3)/(x + 2)| ; f(x) = |(x + 2)/(x² − 5)| ; f(x) = |x|(2 − x)/(1 − |x|) ; f(x) = (x² − |x| − 1)/(|−2x| − 3).
- **Ex. 11** (p.76) : limites en +∞ et en −∞ : f(x) = √(x² + |x| − 1) ; f(x) = x√((x − 1)/(x + 1)) ; f(x) = −1/(x − 4) + √(3x/(x − 1)³) ; f(x) = x − 1/√((−x + 2)⁶).
- **Ex. 12** (p.76) : on a tracé la courbe C de f : x ↦ x + 1/x² (figure F8). 1. Déterminer son ensemble de définition. 2. Limites de f aux bornes de son ensemble de définition. 3. Montrer que C admet une asymptote verticale dont on donnera une équation.
- **Ex. 13** (p.76) : f définie sur ℝ par f(x) = √(x² + 1) − x, courbe C. 1. Limite de f en −∞. 2. a. Vérifier que pour tout réel x, f(x) = 1/(√(x² + 1) + x). b. En déduire la limite de f en +∞. Interpréter graphiquement le résultat.
- **Ex. 14** (p.76) : f : x ↦ (2x² − 4x + 6)/(x² − 3x + 2), courbe C. 1. Ensemble de définition de f. 2. Factoriser le trinôme x² − 3x + 2. 3. Limites de f aux bornes de son ensemble de définition, en précisant les asymptotes à C. 4. Déterminer le signe de f(x) − 2. En déduire la position de C par rapport à son asymptote en +∞ (respectivement en −∞).
- **Ex. 15** (p.76) : f définie sur ℝ\{2} par f(x) = (x² + x − 10)/(x − 2)², courbe C. 1. Limites de f aux bornes de son ensemble de définition. 2. Vérifier que pour tout x ≠ 2, f(x) = 1 + (5x − 14)/(x − 2)². 3. En déduire les asymptotes à C. 4. Préciser la position de C par rapport à son asymptote en +∞ (respectivement en −∞).
- **Ex. 16** (p.76) : f : x ↦ (√(1 + x²) − 1)/x, courbe C. 1. a. Ensemble de définition. b. Parité de f. 2. a. Montrer que pour tout réel x non nul, f(x) = x/(√(1 + x²) + 1). b. En déduire que f admet un prolongement par continuité en 0. 3. a. Montrer que pour tout réel x > 0, f(x) = √((1 + x²)/x²) − 1/x. b. En déduire que f admet une asymptote D d'équation y = 1 en +∞. c. Position de C par rapport à D. 4. Étudier la limite de f en −∞ en précisant l'asymptote à C en −∞. Étudier la position de C par rapport à cette asymptote.
- **Ex. 17** (p.77) : f : x ↦ √(x² − 1)/x³, courbe C. 1. Parité de f. 2. Vérifier que pour tout x ≥ 1, f(x) = √((x² − 1)/x⁶). En déduire lim_{x→+∞} √(x² − 1)/x³, puis lim_{x→−∞} √(x² − 1)/x³. 3. Déterminer les asymptotes à C. 4. Préciser la position de C par rapport à son asymptote en +∞ (respectivement en −∞).
- **Ex. 18** (p.77) : f définie sur ]0, +∞[ par f(x) = (x² − 2x + 2)/(2x), courbe C. 1. Limites de f aux bornes de son ensemble de définition. 2. a. Montrer que la droite D d'équation y = x/2 − 1 est une asymptote à C au voisinage de +∞. b. Position de C par rapport à D.
- **Ex. 19** (p.77) : f : x ↦ −x + 1 + (x − 1)/(x − 2)², courbe C, repère orthonormé. 1. Ensemble de définition. 2. Limites de f aux bornes. 3. Δ : y = −x + 1. a. Coordonnées du point d'intersection de C et Δ. b. Position de C par rapport à Δ. 4. x réel différent de 2, M et N les points respectifs de C et Δ d'abscisse x. a. Calculer en fonction de x la distance MN. b. Calculer la limite de f(x) − (−x + 1) quand x tend vers l'infini. c. Interpréter le résultat obtenu.
- **Ex. 20** (p.77) : f : x ↦ ax + b + 1/(3 − x), a et b réels, courbe C, repère orthonormé. 1. Ensemble de définition. 2. Sachant que f(2) = 1 et f(4) = −3, déterminer a et b. 3. a. Montrer que C admet une asymptote verticale D, dont on donnera une équation. b. D' : y = −x + 2. Déterminer les coordonnées du point d'intersection de D et D'. On note I ce point. 4. On se propose de montrer que I est un centre de symétrie de C. Pour tout point M(x, y), on note N = S_I(M). a. Exprimer les coordonnées de N en fonction de celles de M. b. Soit M(x, f(x)) où x ≠ 3. Vérifier que N est un point de C, si et seulement si, 6 − x ≠ 3 et f(6 − x) = −2 − f(x). c. Conclure.
  - Vérification du lecteur : a = −1, b = 2, I(3, −1).
- **Ex. 21** (p.77) : f : x ↦ ax² + bx + c − 1/(x + 1), courbe C, repère orthonormé ; f(0) = 0, f(1) = 1/2 et f(2) = 8/3. 1. Déterminer a, b et c. 2. P est la parabole d'équation y = x² − x + 1. a. Étudier la position de P par rapport à C. b. x réel différent de −1, M point de C et N point de P, de même abscisse x. Calculer en fonction de x la distance MN. c. Calculer la limite de f(x) − (x² − x + 1) quand x tend vers l'infini. d. À quelle condition la distance MN est-elle inférieure ou égale à 0.01 ?
  - Vérification du lecteur : a = 1, b = −1, c = 1.

### Avec l'ordinateur (p.78)

Rectangle ABCD tel que AB = a et BC = b. MNP triangle isocèle de sommet principal P tel que A et B appartiennent à [MN], C appartient [à] [PN], D appartient [à] [PM]. H est le projeté orthogonal de P sur (MN), PH = x. A(x) est l'aire du triangle MNP.

1. Montrer MH = ax/(2(x − b)). 2. En déduire que A(x) = ax²/(2(x − b)).

But : étudier le comportement de A(x) lorsque P varie sur la perpendiculaire à (AB) en H. Avec Cabri : ouvrir un fichier et faire apparaître les axes ; construire ABCD (on pourra prendre AB = 2 et BC = 1) ; la médiatrice de [AB] coupe [CD] en I ; placer un point variable P sur la demi-droite opposée à [IH) ; reporter sur l'axe des abscisses la longueur PH, sur l'axe des ordonnées la longueur MH ; placer sur l'axe des ordonnées le point K tel que OK = PH.MH, puis le point m de coordonnées (PH, OK) ; déplacer P et conjecturer le comportement de A(x).
(Figure : courbe décrite par m, avec un minimum vers (2, 4), branche verticale vers x = 1, branche oblique à droite.)

### Math-culture (p.79)

- Aborder l'infini : la façon la plus simple consiste à poser un élément dénommé infini et à le caractériser par certaines de ses propriétés, sans lien a priori avec la notion courante. Georg Cantor est le premier à donner une caractérisation en termes formels : « Un ensemble est infini s'il est en bijection biunivoque avec l'une de ses parties strictes. » Ainsi ℤ est infini car l'application [formule absente à l'impression, sans doute n ↦ 2n] le met en bijection avec l'ensemble des entiers pairs. (Portrait de Cantor.)
- L'image primitive d'infini est l'idée d'un très grand nombre : les étoiles, les gouttes d'eau de la mer. L'antiquité ne disposait pas de moyen commode d'exprimer les grands nombres.
- Au XIXᵉ siècle, Cauchy (1789-1857) et Weierstrass (1815-1897) ont réussi à donner une définition claire du concept de limite, en abandonnant l'idée de mouvement pour prendre celle d'approximation aussi fine que l'on veut.

### Notations et vocabulaire du manuel

- lim_{x→+∞} f(x) = L ou lim_{+∞} f = L ; lim_{a⁺} f = +∞ ; lim_a f = +∞.
- Lettres des définitions : **A** (seuil sur f(x)), **B** (seuil sur x), **β** (écart sur f(x)), **α** (écart sur x). Attention : dans « y = αx + β » α et β sont les coefficients de l'asymptote.
- « au voisinage de +∞ », « comportement de f au voisinage de +∞ », « limites aux bornes de l'ensemble de définition », « asymptote horizontale / verticale / oblique à la courbe C_f ».
- « courbe asymptote », « approximation de f au voisinage de +∞ » (Situation 2).
- « quand x tend vers l'infini » = en +∞ et en −∞.
- S_I : symétrie centrale de centre I.
- Le terme « forme indéterminée » n'est pas imprimé ; les cas +∞ + (−∞), 0 × ∞, ∞/∞, 0/0 sont simplement absents des tableaux.

### Figures

- **F1 (p.57, act. 2)** : C_f : hyperbole décroissante, points (1, 1), (2, 1/2), (4, 1/4) environ, tend vers 0. C_g : décroissante jusqu'au minimum (0, −2), croissante ensuite, points (−2, 2), (−1, −1), (1, −1), (2 ; ≈ 1,6), (3 ; ≈ 2,3), tend vers 3 en +∞. C_h : oscillations amorties autour de y = 1 pour x > 0,5 ; l'écart à 1 passe sous 1/4 à partir de x ≈ 8.
- **F2 (p.59, act. 2)** : C_g croissante, négative, tend vers 0 (axe des abscisses) en +∞. C_h décroissante, coupe l'axe des abscisses puis devient négative.
- **F3 (p.61, act. 2)** : C_g : parabole tournée vers le haut (tend vers +∞ en −∞). C_h : courbe décroissante, positive à gauche, qui coupe l'axe des abscisses un peu avant O, passe sous O (ordonnée à l'origine négative) et plonge vers −∞ à droite.
- **F4 (p.64, encadré)** : deux courbes avec asymptote y = L (L < 0), l'une en +∞, l'autre en −∞. **F5 (p.65-67, encadrés)** : quatre cas de l'asymptote verticale x = a (a < 0) : +∞ à droite, +∞ à gauche, −∞ à droite, −∞ à gauche.
- **F6 (p.70, act. 6)** : C_f : asymptotes x = 1 et y = 1000, branche gauche sous y = 1000 et plongeante, branche droite au-dessus ; axe des x de 0,7 à 1,3. C_g : asymptotes x = 1 et y = −2000, deux branches montant vers +∞ en 1 ; coupe l'axe vers 0,86 et 1,16.
- **F7 (p.72, encadré)** : C_f au-dessus de la droite y = αx + β en +∞ (α > 0) ; symétriquement en −∞ (α < 0).
- **F8 (p.76, ex. 12)** : courbe de x + 1/x² : deux branches montant vers +∞ de part et d'autre de x = 0 ; asymptote oblique y = x tracée ; minimum local à droite de 0 ; zéro en −1.
- **F9 (p.73, QCM 1)** : trois branches, deux asymptotes verticales (x < 0 et x > 1). À gauche : f < 0, tend vers 0 en −∞ et vers −∞ à gauche de la première asymptote. Au milieu : décroissante de +∞ à −∞, passe par (0, 1) et (1, 0). À droite : décroissante de +∞ vers une limite positive (environ 2).
- **Situation 1 (p.74)** : C de part et d'autre de x = −1, asymptote Δ : y = x ; branche droite au-dessus de Δ avec minimum (0, 1), branche gauche en dessous avec maximum (−2, −3). **Situation 2** : parabole C' : y = x²/2 ; C au-dessus pour x > 0 (minimum vers x = 1), en dessous pour x < 0.
- **Avec l'ordinateur (p.78)** : triangle MNP, base [MN] contenant M, A, H, B, N dans cet ordre, D sur [PM], C sur [PN].

### Bornes de scope (chapitre 4)

- ✅ INCLUS : définitions formelles (A, B, α, β) des limites infinies et des limites à l'infini ; limites de référence ; tableaux d'opérations ; polynômes et fractions rationnelles à l'infini ; limites avec √ et |·| ; expression conjuguée et factorisation pour lever une indétermination ; asymptotes horizontales, verticales, obliques ; position relative ; courbe asymptote (en situation) ; centre de symétrie (ex. 20).
- ⛔ NON traité dans ce chapitre : branches paraboliques et directions asymptotiques, étude systématique de f(x)/x puis f(x) − ax ; théorèmes de comparaison et d'encadrement (« gendarmes ») ; limite d'une composée ; limites trigonométriques ; expression « forme indéterminée » ; dérivée.

### Lecture

- Pages vues en image : 56 à 79 (toutes). Formules et figures des p.57, 60, 62, 68, 69, 70, 71, 72, 73, 75, 76 agrandies.
- Erreurs imprimées : p.60, les trois courbes de l'activité 6 sont toutes étiquetées « y = x³ » (trois puissances différentes ; d'après l'échelle de la figure, de la plus basse à la plus haute : x³, x⁴, x⁵, valeurs lues, non imprimées) ; p.60, activité 1 du § 2, les noms des axes x et y sont intervertis ; p.64, « lim 1/f = 0 » sans +∞ ; p.64, « tout entier non nul n » (il faut entier naturel non nul) ; p.72, sous la figure en −∞, la légende imprimée est lim_{x→+∞} (il faut −∞) et les légendes écrivent ax + b au lieu de αx + β ; p.71 « définie par [−1, +∞[ » ; p.61 « il existe B < −1 telle que » ; p.73 « on a représentée ».
- Ex. 6, 2ᵉ limite : x → −1 sans signe ; la limite n'existe pas (+∞ à gauche, −∞ à droite). À traiter en limites à gauche et à droite.
- Ex. 7, 3ᵉ fonction : définie seulement à gauche de −2 (x < −2 ou x > 0).
- Activité 7 (p.70) : pour x < 1, il faut aussi x ≠ 0.
- Situation 2, p.74 : « Vérifier que cette distance a tend vers zéro » [sic].
- p.79 : la formule de l'application de Cantor manque.

## 2.5 Chapitre 5 : Nombre dérivé (manuel 222343, p.80-99)

**Page de garde (p.80)** : tome 1, chapitre 5. Citation : « Il ne dépend que de nous de suivre la route qui monte et d'éviter celle qui descend. » (Platon).

Plan du manuel : 1. Nombre dérivé ; 2. Approximation affine d'une fonction ; 3. Nombre dérivé de fonctions usuelles ; 4. Opérations algébriques sur les fonctions dérivables en a ; 5. Fonction √f ; 6. Nombre dérivé à droite – Nombre dérivé à gauche ; 7. Demi-tangente à une courbe ; 8. Dérivabilité d'une fonction sur un intervalle ; 10. [sic, pas de § 9] Demi-tangente verticale. Puis QCM – Vrai – Faux, Mobiliser ses compétences (2 situations), Exercices et problèmes (21), Avec l'ordinateur, Math-culture.

### Pour commencer (p.81)

- **Activité 1** (p.81) : repère orthogonal, A(2, −1), B(5, 2) et C(1, 3). 1. Déterminer le coefficient directeur de la droite (AB). 2. Déterminer une équation de la droite passant par C et parallèle à (AB).
- **Activité 2** (p.81) : f : x ↦ √(x − 3) et g : x ↦ (2x − 1)/(x + 3). 1. Déterminer une valeur approchée à 10⁻² près de f(3.001). 2. Déterminer une valeur approchée à 10⁻² près de g(−3.001).
- **Activité 3** (p.81) : repère orthogonal, parabole P d'équation y = x², hyperbole H d'équation y = 1/x, A le point de P d'abscisse 1, B le point de H d'abscisse 1 (courbes données). 1. E est le point de P d'abscisse 1.5. a. Équation cartésienne de la droite (AE). b. Tracer (AE). 2. F est le point de H d'abscisse −0.5. a. Équation cartésienne de la droite (BF). b. Tracer (BF).

### Cours : activités

**1. Nombre dérivé** (p.82-83)

- **Activité 1** (p.82) : un mobile se déplace sur un axe (xx') muni d'un repère (O, i⃗) (1 unité = 1 m). Loi horaire x(t) = 3t − 10 (t en seconde). 1. Déterminer la vitesse moyenne du mobile entre les instants t₀ et t₀ + h. 2. Quelle est la vitesse du mobile à l'instant t₀ = 2 ?
- **Activité 2** (p.82) : la distance (en mètre) parcourue par un mobile à l'instant t (en seconde) est donnée par d : t ↦ 5t², t ≥ 0 (courbe donnée). 1. a. Distance parcourue aux instants t = 1, 2, 3, 4 et 5. b. Vitesse moyenne sur chacun des intervalles de temps [0, 1], [1, 2], [3, 4] et [4, 5]. 2. Valeur exacte de la vitesse instantanée à l'instant t₀ = 4 : a. h un nombre réel ; déterminer la vitesse moyenne entre les instants 4 et 4 + h. b. En déduire la valeur exacte de la vitesse instantanée à l'instant t₀ = 4.
- **Activité 3** (p.82) : repère orthogonal, P est la courbe de f : x ↦ (1 + x)². A(0, 1) et B(b, (1 + b)²), b ≠ 0. 1. Calculer le coefficient directeur m(b) de la droite (AB). 2. Calculer la limite L de m(b) lorsque b tend vers zéro. 3. Que devient l'équation de la droite (AB) lorsque B se rapproche de A ? 4. T est la droite d'équation y = Lx + 1. Reproduire le graphique. Tracer T et les droites (AB) pour b = 1 et b = 0.5.
- **Activité 4** (p.83) : repère orthonormé, droite D d'équation y = −1/2 et point F(0, 1/2). M(x, y) un point et H son projeté orthogonal sur D. (Encadré : « La droite D est la directrice de la parabole P et le point F est son foyer. »)
  1. a. Calculer les distances MF et MH. b. En déduire que MF = MH, si et seulement si, y = (1/2)x². 2. Quel est l'ensemble des points M tels que MF = MH ? 3. Montrer que f : x ↦ (1/2)x² est dérivable en tout réel a. 4. A(2, 2) point de la parabole P d'équation y = (1/2)x², A' son projeté orthogonal sur D et T la tangente à P en A. a. Donner une équation de T. b. Que représente T pour le segment [FA'] ? 5. a un réel, M(a, (1/2)a²) un point de P et H' son projeté orthogonal sur D. Que représente la tangente à P en M pour le segment [FH'] ? 6. En déduire un procédé pour construire la tangente à la parabole au point M.
- **Activité 5** (p.83) : repère orthonormé, hyperbole H d'équation y = 1/x et M(a, 1/a) un point de H avec a ≠ 0. 1. Montrer que f : x ↦ 1/x est dérivable en tout réel non nul a. 2. Écrire une équation de la tangente T à H au point M. 3. T coupe l'axe des abscisses en N et l'axe des ordonnées en N'. Déterminer les coordonnées de N et de N' en fonction de a. 4. Calculer l'aire du triangle ONN'.

**2. Approximation affine d'une fonction** (p.84-85)

- **Activité 1** (p.84) : f définie sur un intervalle ouvert I, a réel de I, f dérivable en a. On pose g(x) = (f(x) − f(a))/(x − a) − f'(a). 1. Montrer que lim_{x→a} g(x) = 0. 2. Vérifier que f(x) = f(a) + f'(a)(x − a) + (x − a)g(x) et en déduire que f est continue en a.
- **Activité 2** (p.84) : repère orthonormé, courbe C de f : x ↦ x³, A le point de C d'abscisse 1. 1. a. Montrer que f est dérivable en 1. b. Déterminer l'équation de la tangente D à C au point d'abscisse 1. 2. M₁ est le point de C d'abscisse 1.1 et A₁ le point de D d'abscisse 1.1. a. Vérifier que M₁A₁ ≤ 10⁻¹. b. En déduire, sans faire de calcul, une valeur approchée à 10⁻¹ près de (1.1)³.
- **Activité 3** (p.84) : repère orthogonal, courbe C d'une fonction f et ses tangentes aux points d'abscisses −1, 0 et 1 (figure F3). 1. Déterminer graphiquement f'(−1), f'(0) et f'(1). 2. Déterminer les équations des tangentes à C en chacun de ses points d'abscisses respectives −1, 0 et 1. 3. Donner des approximations affines de f(−1.001), f(0.0001) et f(1.1).
- **Activité 4** (p.85) : en faisant réagir deux substances chimiques A et B on obtient un produit C dont la quantité en fonction du temps est q(t) = 2 − 1/t, t ≥ 1. 1. Tracer, dans un repère orthogonal, la courbe de q. 2. Calculer le taux de production moyen entre les instants t = 1 et t = 3. 3. a. h réel non nul. Calculer (q(3 + h) − q(3))/h. b. En déduire le taux de production instantané à l'instant t₀ = 3 et une approximation affine de q(3.001).

**3. Nombre dérivé de fonctions usuelles** (p.85-87)

- **Activité 1** (p.85) : a réel. Montrer la dérivabilité en a et calculer le nombre dérivé : 1. f : x ↦ β (constante) ; 2. g : x ↦ x ; 3. h : x ↦ αx + β ; 4. k : x ↦ (x − α)² + β.
- **Activité 2** (p.85) : f définie sur ℝ\{−1} par f(x) = 1/(x + 1). I. 1. a > −1. a. Calculer (f(a + h) − f(a))/h, h ≠ 0 et a + h > −1. b. En déduire que f est dérivable en a. Que vaut f'(a) ? 2. Calculer f'(a) pour a < −1. II. α et β réels, α non nul, g : x ↦ 1/(αx + β). 3. a > −β/α. a. Calculer (g(a + h) − g(a))/h, h ≠ 0 et a + h > −β/α. b. En déduire que g est dérivable en a. Que vaut g'(a) ? 4. Calculer g'(a) pour a < −β/α.
- **Activité 3** (p.86) : f définie sur [0, +∞[ par f(x) = √x, a réel strictement positif. 1. Montrer que (√(a + h) − √a)/h = 1/(√(a + h) + √a), pour tout réel h tel que h ≠ 0 et a + h > 0. 2. En déduire que f est dérivable en a. Que vaut f'(a) ?
- **Activité 4** (p.86) : f définie sur ℝ\{−2} par f(x) = 1/(x + 2). 1. En utilisant le nombre dérivé de f en 1 [sic, lire 0], estimer 1/2.5, 1/2.1, 1/2.05, 1/2.001, 1/1.999. 2. Comparer les résultats obtenus avec ceux affichés par la calculatrice.
- **Activité 5** (p.87) : f définie sur [0, +∞[ par f(x) = √x. 1. En utilisant le nombre dérivé de f en 25, 100, 10 000, estimer √27, √24, √101, √98, √10013. 2. Comparer avec la calculatrice.

**4. Opérations algébriques sur les fonctions dérivables en a** (p.87-88)

- **Activité 1** (p.87) : f(x) = x² + 1 et g(x) = x³ − x² − 6x + 4 sur ℝ. Calculer le nombre dérivé en 1 de f, g, f + 3g, 5fg, f⁴, 1/f et g/f.
- **Activité 2** (p.88) : repère orthogonal, f(x) = x³ − x, courbe C. 1. Justifier la dérivabilité de f en tout réel a. 2. Déterminer les points de C où la tangente est parallèle à l'axe des abscisses. 3. Déterminer les points de C où la tangente est parallèle à la droite d'équation y = x.

**5. Fonction √f** (p.88)

- **Activité 1** (p.88) : nombre dérivé en a : 1. f(x) = √(3x + 5), a = 1 ; 2. g(x) = √(−2x + 4), a = 0 ; 3. h(x) = √(x² − 2x + 2), a = 0.
- **Activité 2** (p.88) : f définie sur [−1, +∞[ par f(x) = √(x + 1). 1. En utilisant le nombre dérivé de f en 0, estimer √1.1, √1.01, √1.001, √1.0001. 2. Comparer avec la calculatrice.

**6. Nombre dérivé à droite – Nombre dérivé à gauche** (p.88-89)

- **Activité 1** (p.88) : f : x ↦ |x|. 1. Représenter f (repère orthogonal). 2. Que peut-on conjecturer sur la dérivabilité de f en zéro ? 3. a. Calculer φ(h) = (f(h) − f(0))/h, h ≠ 0. b. Déterminer lim_{h→0⁺} φ(h). c. Déterminer lim_{h→0⁻} φ(h). 4. Justifier votre conjecture.
- **Activité 2** (p.89) : f définie sur un intervalle ouvert I et a un réel de I. Montrer que f est dérivable en a, si et seulement si, f est dérivable à droite et à gauche en a et f'_g(a) = f'_d(a).

**7. Demi-tangente à une courbe** (p.89-90)

- **Activité 1** (p.89) : repère orthogonal, C courbe de f définie sur ℝ par f(x) = x² − 2x si x ≤ 2 ; 2x − x² si x > 2 (figure F4). A(2, 0). 1. Calculer f'_g(2) et f'_d(2). f est-elle dérivable en 2 ? 2. h réel strictement positif et M un point de C d'abscisse (2 + h). Montrer que lorsque M se rapproche de A, les coefficients directeurs des demi-droites [AM) tendent vers le coefficient directeur de la demi-droite [AT₁) où T₁(3, −2). 3. h réel strictement positif et N un point de C d'abscisse (2 − h). Montrer que lorsque N se rapproche de A, les coefficients directeurs des demi-droites [AN) tendent vers le coefficient directeur de [AT₂) où T₂(1, −2).
- **Activité 2** (p.90) : courbes C, C' et C'' de f, g et h définies sur ℝ par f : x ↦ |x² − 2x| ; g : x ↦ |x| si x ≤ 4, −x + 8 si x > 4 ; h : x ↦ (x + 2)² si x ≤ 0, −x² + 4 si x > 0 (figure F6). Pour chacune, identifier les points où elle n'est pas dérivable, donner les équations des demi-tangentes en ces points et les représenter.

**8. Dérivabilité d'une fonction sur un intervalle** (p.90-91)

- **Activité 1** (p.91) : montrer que f est dérivable sur I : 1. f : x ↦ 3x + 1, I = ℝ ; 2. f : x ↦ √(x + 1), I = ]−1, 1[ ; 3. f : x ↦ √(x² + x + 2), I = ℝ ; 4. f : x ↦ 3x + 5, I = [2, 5] ; 5. f : x ↦ x√x, I = [0, +∞[ ; 6. f : x ↦ √(x² − x + 1), I = ]−∞, 1].
- **Activité 2** (p.91) : f définie sur ℝ par f(x) = −x(x + 2) si x ≤ 0 ; x(x + 2) si x > 0. 1. Étudier la dérivabilité de f sur ]−∞, 0]. 2. Étudier la dérivabilité de f sur ]0, +∞[. 3. f est-elle dérivable sur ℝ ?
- **Activité 3** (p.91) : f : x ↦ |2x + 1| + |x − 2|. 1. Montrer que f est dérivable sur chacun des intervalles ]−∞, −1/2[, ]−1/2, 2[ et ]2, +∞[. 2. Étudier la dérivabilité de f en −1/2 et en 2.

**10. Demi-tangente verticale** (p.91-92)

- **Activité 1** (p.91-92) : repère orthonormé, C_f et C_g courbes de f(x) = √x et g(x) = x². a > 0, A(a, √a) et A'(√a, a) (figure F7). 1. Vérifier que A ∈ C_f et que A' ∈ C_g. 2. I est le milieu de [AA']. a. Montrer que I appartient à la première bissectrice d'équation y = x. b. Montrer que les droites (OI) et (AA') sont perpendiculaires. c. En déduire que A et A' sont symétriques par rapport à la première bissectrice. 3. a. Écrire l'équation de la tangente D à C_f au point A. b. Écrire l'équation de la tangente D' à C_g au point A'. c. Montrer que D et D' sont symétriques par rapport à la première bissectrice. 4. a. Montrer que C_g admet une demi-tangente au point O, déterminée par y = 0, x ≥ 0. b. Peut-on tracer une demi-tangente à C_f au point O ? c. Calculer la limite de (f(h) − f(0))/h quand h tend vers 0⁺.
- **Activité 2** (p.92) : repère orthogonal, g définie sur ℝ par g(x) = −√|x|. 1. Tracer C, courbe de g. 2. Étudier la limite de (g(h) − g(0))/h quand h tend vers 0. 3. Tracer les demi-tangentes à C au point d'abscisse 0.

### Cours : résultats à retenir (VERBATIM)

> **Encadré bleu, vitesse moyenne** (p.82) : « La vitesse moyenne entre les instants t₀ et t₀ + h est le quotient de la distance parcourue par la durée h. »

> **Encadré bleu, vitesse instantanée** (p.82) : « La vitesse instantanée à l'instant t₀ est la limite lorsque h tend vers zéro de la vitesse moyenne entre les instants t₀ et t₀ + h. »

> **Définition** (p.82) : « Soit f une fonction définie sur un intervalle ouvert I et a un réel de I. On dit que f est dérivable en a, s'il existe un nombre réel ℓ tel que lim_{h→0} (f(a + h) – f(a))/h = ℓ ou encore lim_{x→a} (f(x) – f(a))/(x – a) = ℓ. Le réel ℓ est alors appelé le nombre dérivé de f en a et il est noté f'(a). »

> **Conséquence** (p.83) : « Le plan est muni d'un repère (O, i⃗, j⃗). Soit f une fonction définie sur un intervalle ouvert I et a un réel de I. f est dérivable en a, si et seulement si, la courbe représentative de f admet au point M (a, f(a)) une tangente de pente un nombre réel. Cette tangente est d'équation y = f'(a)(x – a) + f(a). Un vecteur directeur de cette tangente est u⃗(1 ; f'(a)) » (vecteur écrit en colonne).

> **Théorème** (p.84 ; démontré par l'élève, activité 1 du § 2) : « Soit f une fonction définie sur un intervalle ouvert I et a un réel de I. Si f est dérivable en a, alors f est continue en a. »

> **Définition** (p.84) : « Soit f une fonction définie sur un intervalle ouvert I et a un réel de I. Si f est dérivable en a, alors le réel f(a) = f'(a)h [sic, lire f(a) + f'(a)h] est une approximation affine de f(a + h) et on écrit f(a + h) ≃ f(a) + f'(a)h, pour h voisin de zéro. »

> **Encadré bleu, taux de production** (p.85) : « Le taux de production moyen entre les instants t₀ et t₀ + h est le rapport (q(t₀ + h) – q(t₀))/h. Le taux de production instantané à l'instant t₀ est la limite, lorsque h tend vers zéro, du taux de production moyen entre les instants t₀ et t₀ + h. »

> **Théorème** (p.86 ; « Dans les activités précédentes, on a établi les résultats suivants. ») : « Toute fonction constante est dérivable en tout réel a.
> La fonction x ↦ x est dérivable en tout réel a.
> La fonction x ↦ αx + β est dérivable en tout réel a.
> La fonction x ↦ (x – α)² + β est dérivable en tout réel a.
> La fonction x ↦ 1/(αx + β) est dérivable en tout réel a ≠ –β/α.
> La fonction x ↦ √x est dérivable en tout réel a > 0. »

« Le tableau ci-dessous donne les nombres dérivés de quelques fonctions usuelles. » (p.86)

| fonction f                | f'(a)                                    |
| ------------------------- | ---------------------------------------- |
| f : x ↦ β                 | f'(a) = 0, a ∈ ℝ                         |
| f : x ↦ αx + β            | f'(a) = α, a ∈ ℝ                         |
| f : x ↦ (x − α)² + β      | f'(a) = 2(a − α), a ∈ ℝ                  |
| f : x ↦ 1/(αx + β)        | f'(a) = −α/(aα + β)², a ≠ −β/α           |
| f : x ↦ √(x + α)          | f'(a) = 1/(2√(a + α)), a > −α            |
| f : x ↦ (αx + β)/(λx + γ) | f'(a) = (αγ − λβ)/(λa + γ)², a ≠ −γ/λ    |

> **Opérations** (p.87 ; « Les règles de dérivation suivantes résultent de la définition du nombre dérivé d'une fonction. ») : « Soit f et g deux fonctions définies sur un intervalle ouvert I, a un réel de I, α et β deux réels.
> • Si f et g sont dérivables en a alors les fonctions f + g, fg, αf + βg sont dérivables en a et on a (f + g)'(a) = f'(a) + g'(a), (fg)'(a) = f'(a)g(a) + g'(a)f(a), (αf + βg)'(a) = αf'(a) + βg'(a),
> • Soit k un entier naturel strictement supérieur à 1. Si la fonction f est dérivable en a alors la fonction fᵏ est dérivable en a et on a (fᵏ)'(a) = k f'(a) fᵏ⁻¹(a).
> • Si a est un réel et f est une fonction polynôme définie par f(x) = b₀ + b₁x + b₂x² + ... + b_k xᵏ alors f est dérivable en a et on a f'(a) = b₁ + 2b₂a + … + k b_k aᵏ⁻¹. »

> **Inverse et quotient** (p.87) : « Soit f et g deux fonction [sic] définies sur un intervalle ouvert I et a un réel de I. Si f et g sont deux fonctions dérivables en a et si f ne s'annule pas en a alors les fonctions 1/f et g/f sont dérivables en a et on a (1/f)'(a) = –f'(a)/(f(a))², (g/f)'(a) = (g'(a)f(a) – g(a)f'(a))/(f(a))². »

> **Théorème** (p.88 ; « Nous admettons le théorème suivant. ») : « Soit f une fonction définie et positive sur un intervalle ouvert I et a un réel de I. Si f est une fonction dérivable en a et si f(a) > 0, alors la fonction √f est dérivable en a et on a (√f)'(a) = f'(a)/(2√f(a)). »

> **Définition** (p.89) : « • Soit f une fonction définie sur un intervalle de la forme ]b, a]. On dit que f est dérivable à gauche en a, si le rapport (f(a + h) – f(a))/h admet une limite finie quand h tend vers 0⁻. Cette limite est alors notée f'_g(a) et est appelée le nombre dérivé de f à gauche en a.
> • Soit f une fonction définie sur un intervalle de la forme [a, b[. On dit que f est dérivable à droite en a, si le rapport (f(a + h) – f(a))/h admet une limite finie quand h tend vers 0⁺. Cette limite est alors notée f'_d(a) et est appelée le nombre dérivé de f à droite en a. »

> **Théorème** (p.89 ; démontré par l'élève, activité 2) : « Soit f une fonction définie sur un intervalle ouvert I et a un réel de I. La fonction f est dérivable en a si, et seulement si, f est dérivable à droite et à gauche en a et f'_g(a) = f'_d(a). On a alors f'(a) = f'_g(a) = f'_d(a). »

> **Conséquence** (p.90) : « Le plan est muni d'un repère (O, i⃗, j⃗). Soit f une fonction définie sur un intervalle ouvert I et a un réel de I.
> • f est dérivable à droite en a, si et seulement si, la courbe représentative de f admet au point A (a, f(a)) une demi-tangente déterminée par y = f'_d(a)(x – a) + f(a), x ≥ a. Un vecteur directeur de cette demi-tangente est u⃗_d(1 ; f'_d(a)).
> • f est dérivable à gauche en a, si et seulement si, la courbe représentative de f admet au point A (a, f(a)) une demi-tangente déterminée par y = f'_g(a)(x – a) + f(a), x ≤ a. Un vecteur directeur de cette demi-tangente est u⃗_g(–1 ; –f'_g(a)). »

> **Définition** (p.90) : « • Soit a et b finis ou infinis. On dit que la fonction f est dérivable sur ]a, b[ si f est dérivable en tout réel de ]a, b[.
> • Soit a un réel et b fini ou infini. On dit que la fonction f est dérivable sur [a, b[ si f est dérivable sur ]a, b[ et si elle est dérivable à droite en a.
> • Soit a fini ou infini et b un réel. On dit que la fonction f est dérivable sur ]a, b] si f est dérivable sur ]a, b[ et si elle est dérivable à gauche en b.
> • Soit a et b deux réels. On dit que la fonction f est dérivable sur [a, b] si f est dérivable sur ]a, b[ et si elle est dérivable à droite en a et si elle est dérivable à gauche en b. »

> **Encadré, demi-tangente verticale** (p.92) : « Le plan est muni d'un repère orthogonal (O, i⃗, j⃗). Soit f une fonction définie sur un intervalle I et a un réel de I.
> Si lim_{h→0⁺} (f(a + h) – f(a))/h = +∞ (ou –∞) alors la courbe représentative de f admet au point M (a, f(a)) une demi-tangente verticale.
> Si lim_{h→0⁻} (f(a + h) – f(a))/h = +∞ (ou –∞) alors la courbe représentative de f admet au point M (a, f(a)) une demi-tangente verticale. »

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.94)

- **Situation 1 (méthode de Newton)** : repère orthogonal, courbe de f définie sur ℝ par f(x) = 2x³ + x − 4 (figure F9).
  1. Résoudre graphiquement f(x) = 0.
  2. α est la solution de f(x) = 0. Montrer que α ∈ [1, 2].
  3. On se propose de déterminer des valeurs approchées de α par excès en appliquant la méthode de Newton. a. Déterminer l'abscisse x₁ du point d'intersection de l'axe des abscisses et de la tangente à la courbe au point d'abscisse 1. Vérifier que α ∈ [1, x₁]. b. Déterminer l'abscisse x₂ du point d'intersection de l'axe des abscisses et de la tangente à la courbe au point d'abscisse x₁. Vérifier que α ∈ [1, x₂]. c. Réitérer le procédé en considérant la tangente au point d'abscisse x₂. En déduire un encadrement plus précis de α.
  - Vérification du lecteur : x₁ = 8/7 ≈ 1,1429 ; x₂ ≈ 1,1283 ; α ≈ 1,128.
- **Situation 2** : f définie pour tout réel x différent de 1 par f(x) = (1 − x¹⁰)/(1 − x). 1. Montrer que pour tout réel x différent de 1, f(x) = 1 + x + x² + … + x⁹. 2. a réel différent de 1 ; calculer de deux manières différentes le réel f'(a). 3. En déduire la somme 1 + 2a + 3a² + … + 9a⁸.

### QCM (p.93) : « Cocher la réponse exacte. »

1. C est la courbe d'une fonction f dérivable en 1 et telle qu'une équation de la tangente au point d'abscisse 1 est y = (1/2)x + 3. Alors f'(1) = ☐ 7/2 ; ☐ 1/2 ; ☐ 3.
2. C est la courbe de f définie sur ℝ par f(x) = x³. Alors la tangente à C au point d'abscisse −1 a pour équation ☐ y = −3x − 1 ; ☐ y = 3(x + 1) − 1 ; ☐ y = (x + 1) − 1.
3. La courbe C de f définie par f(x) = x³ − x admet au point d'abscisse 0 une tangente de coefficient directeur ☐ 3 ; ☐ −1 ; ☐ 0.
4. C_f est la courbe d'une fonction f et T est la tangente à C_f au point d'abscisse 2 (figure F8 : point (2, 1), tangente horizontale). Graphiquement on a f'(2) = ☐ 0 ; ☐ 2 ; ☐ 1.
5. C est la courbe de f définie sur ]0, +∞[ par f(x) = 1/x. Alors il existe une tangente à C parallèle à ☐ l'axe (O, i⃗) ; ☐ la droite y = 2x + 3 ; ☐ la droite y = −2x + 3.

**Réponses (complément du lecteur)** : 1 → 1/2 ; 2 → y = 3(x + 1) − 1 ; 3 → −1 ; 4 → 0 ; 5 → la droite y = −2x + 3 (f'(a) = −1/a² < 0, égal à −2 pour a = √2/2).

### Vrai ou faux (p.93) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Si f est une fonction dérivable à droite et à gauche en a, alors f est dérivable en a.
2. La fonction x ↦ |x| est dérivable en 0.
3. La fonction x ↦ √(2x + 3) est dérivable à droite en −3/2.
4. Si f est continue en a, alors f est dérivable en a.
5. Si f est une fonction impaire dérivable en 0 alors f'(0) = 0.

**Réponses (complément du lecteur)** : 1 F (x ↦ |x| en 0) ; 2 F ; 3 F (limite +∞, demi-tangente verticale) ; 4 F ; 5 F (x ↦ x).

### Exercices et problèmes (p.95-97) : 21 exercices

- **Ex. 1** (p.95) : nombre dérivé de f en a : f(x) = x⁴ − 3x³ + 5, a = 1 ; f(x) = 4/(2x + 3), a = −1 ; f(x) = (3x + 5)/(−2x + 3), a = 1/3 ; f(x) = −3/(x² + 3), a = 2 ; f(x) = (2x + 3)³, a = 1/2 ; f(x) = √(4x + 5), a = 0 ; f(x) = x√(4x), a = 1 ; f(x) = √(−x² + 5x − 4), a = 3.
- **Ex. 2** (p.95) : étudier la continuité, la dérivabilité à droite, la dérivabilité à gauche et la dérivabilité en a : f : x ↦ |x|√x, a = 0 ; g : x ↦ |x − 1|, a = 1.
- **Ex. 3** (p.95) : calculer la limite de f en a, en utilisant le nombre dérivé en a d'une fonction que l'on déterminera : f(x) = (x² − 16)/(x + 4), a = −4 ; f(x) = (1/(x + 5) − 1)/(x + 4), a = −4 ; f(x) = (√x − 1)/(x − 1), a = 1 ; f(x) = ((x + 1)²⁰⁰⁶ − 1)/x, a = 0.
- **Ex. 4** (p.95) : f(x) = x² + 4x − 7. 1. Nombre dérivé de f en 1. 2. C courbe de f, T la tangente à C au point d'abscisse 1. a. Équation de T. b. Tracer T et C.
- **Ex. 5** (p.95) : f définie sur [−4, +∞[ par f(x) = √(x + 4). 1. Nombre dérivé de f en 0. 2. T la tangente à C au point d'abscisse 0. a. Équation de T. b. Tracer T et C.
- **Ex. 6** (p.95) : f définie sur ]1, +∞[ par f(x) = (3x + 1)/(x − 1). 1. Montrer que pour tout x ∈ ]1, +∞[, f(x) = 3 + 4/(x − 1). 2. Nombre dérivé de f en 3. 3. T la tangente à C au point d'abscisse 3. a. Équation de T. b. Tracer T et C.
- **Ex. 7** (p.95) : f définie sur ℝ par f(x) = ax² + bx + c telle que : la courbe de f passe par A(−1, −8) ; la tangente T à la courbe au point d'abscisse 1 a pour équation y = x − 3. 1. Déterminer a, b et c. 2. Représenter f ainsi que T. (Vérification du lecteur : a = −1, b = 3, c = −4.)
- **Ex. 8** (p.95-96) : repère orthonormé, paraboles P : y = x² et P' : y = −(1/3)x² + 1. 1. Coordonnées des points d'intersection de P et P' ; A le point d'abscisse négative, B le point d'abscisse positive. 2. T et T' les tangentes respectives à P et P' au point A. a. Équation de chacune. b. En déduire que T et T' sont perpendiculaires. 3. D et D' les tangentes respectives à P et P' au point B. a. Équation de chacune. b. En déduire que D et D' sont perpendiculaires. 4. Tracer P, P', T, T', D et D'.
- **Ex. 9** (p.96) : repère orthogonal, C et C' courbes de f(x) = x³ + 3x² − 2 et g(x) = x³ + 3x² + 1 sur ℝ. 1. Vérifier que f et g sont dérivables sur ℝ. 2. Nombre dérivé de f, respectivement de g, en tout réel a. 3. a réel ; montrer que les tangentes respectives à C et à C' au point d'abscisse a sont parallèles.
- **Ex. 10** (p.96) : repère orthonormé, C courbe de f définie sur ℝ par f(x) = 5/(2x² + 3). 1. Montrer que f est dérivable sur ℝ. 2. Nombre dérivé de f en tout réel a. 3. En déduire, lorsqu'elles existent : a. les tangentes à C parallèles à l'axe (O, i⃗) ; b. les tangentes à C parallèles à l'axe (O, j⃗) ; c. les tangentes à C parallèles à la première bissectrice d'équation x = y ; d. les tangentes à C parallèles à la deuxième bissectrice d'équation x = −y.
- **Ex. 11** (p.96) : repère orthogonal, C courbe de f(x) = x³ sur ℝ. 1. Vérifier que f est dérivable sur ℝ. 2. Nombre dérivé de f en tout réel a. 3. A et B les points de C d'abscisses respectives −1 et 2. a. Coefficient directeur de (AB). b. Points de C en lesquels la tangente à C est parallèle à (AB).
- **Ex. 12** (p.96) : repère orthogonal, C courbe de f(x) = x⁵ − 3x³ sur ℝ. 1. Montrer que f est impaire. 2. a. Vérifier que f est dérivable sur ℝ. b. Nombre dérivé de f en tout réel a. 3. a réel ; montrer que les tangentes à C respectivement aux points d'abscisses a et −a sont parallèles.
- **Ex. 13** (p.96) : repère orthonormé, C et C' courbes de f(x) = x² + 2x − 1 et g(x) = −x² − 6x − 9 sur ℝ. 1. Montrer que C et C' se coupent en un seul point que l'on notera A. 2. Montrer que C et C' admettent au point A la même tangente T dont on déterminera une équation. 3. Montrer que C est au-dessus de T et que C' est en dessous de T. 4. Tracer C, C' et T.
- **Ex. 14** (p.96) : f définie sur ℝ par f(x) = −x⁴ + 4x − 5. 1. Nombre dérivé de f en 1. 2. Estimer f(1,0001) et f(0.999999). 3. Comparer avec la calculatrice.
- **Ex. 15** (p.96) : f(x) = √(2x + 5). 1. Nombre dérivé de f en 10. 2. Estimer √25.0002, √25.000002. 3. Comparer avec la calculatrice.
- **Ex. 16** (p.96) : f(x) = x√x si x ≥ 0 ; x³ si x < 0. 1. f est-elle continue en 0 ? 2. Étudier la dérivabilité de f à droite et à gauche en 0. 3. f est-elle dérivable en 0 ?
- **Ex. 17** (p.97) : repère orthonormé, C courbe de f(x) = |x² − 4|. 1. f est-elle continue sur ℝ ? 2. a. Dérivabilité à droite et à gauche en −2. b. f est-elle dérivable en −2 ? c. Équations des demi-tangentes à C en −2. 3. Mêmes questions a, b, c en 2. 4. Tracer C, ainsi que les demi-tangentes à C aux points d'abscisse 2 et −2.
- **Ex. 18** (p.97) : repère orthonormé, C courbe de f(x) = √(2x − 6) si x ≥ 3 ; x² − 3x si x < 3. 1. f est-elle continue en 3 ? 2. a. Dérivabilité à gauche en 3. b. Équation de la demi-tangente à C en 3. 3. a. Dérivabilité à droite en 3. b. En déduire que C admet une demi-tangente verticale à droite en 3. c. f est-elle dérivable en 3 ? 4. Tracer C, ainsi que les demi-tangentes à C au point d'abscisse 3.
- **Ex. 19** (p.97) : repère orthonormé. Tracer la représentation graphique d'une fonction f telle que : f est définie et continue sur [−2, 4] ; la courbe admet en 1 une tangente d'équation y = 3 ; la courbe admet en 4 une demi-tangente d'équation y = −2 ; la courbe admet en −2 une demi-tangente verticale ; f(x) = 0 admet −2 et 3 pour solutions ; f est décroissante sur [1, 4] ; f est positive sur [−2, 3].
- **Ex. 20** (p.97) : repère orthonormé. 1. Tracer la représentation graphique d'une fonction f telle que : f est définie et continue sur [−1, 1] ; f est paire ; f est croissante sur [0, 1] ; f est dérivable à droite en 0 et f'_d(0) = 1. A-t-on une unique fonction qui vérifie ces conditions ? 2. Vérifier, à l'aide du graphique, que f est dérivable à gauche en 0. Que vaut f'_g(0) ? 3. f est-elle dérivable en 0 ?
- **Ex. 21** (p.97) : f définie sur [−1, 1] par f(x) = √(1 − x²). 1. Montrer que f est paire. 2. Déterminer les équations des demi-tangentes aux points d'abscisses −1 et 1. C_f courbe de f, repère orthonormé. 3. On se propose de montrer que C_f est le demi-cercle C de centre O et de rayon 1 situé au-dessus de l'axe des abscisses. a. M point de C_f d'abscisse x ; déterminer OM et en déduire que M appartient au demi-cercle C. b. N point de C d'abscisse x ; déterminer l'ordonnée de N en fonction de x et en déduire que N appartient à C_f. c. Conclure. 4. Tracer C_f ainsi que les demi-tangentes aux points d'abscisses −1 et 1. 5. A le point de C_f d'abscisse 3/5. a. Équation de la tangente T à C_f au point A. b. T coupe l'axe des abscisses en P. Déterminer les coordonnées de P puis calculer OP et PA. c. En déduire que T est perpendiculaire à la droite (OA).

### Avec l'ordinateur (p.98)

C est la parabole de f : x ↦ x² + 2x − 3 et A le point de C d'abscisse 1. À tout point M de C distinct de A, on associe m, coefficient directeur de la sécante (AM). But : étudier à l'aide d'un tableur le comportement de m lorsque M varie sur C privée de A.

- A1 : `f(x) = x^2 + 2*x − 3` (A1 et B1 fusionnées) ; B2 : valeur initiale x0 (par exemple 1) ; B3 : f(x0).
- L'écart initial entre x et x0 est 0,2 ; on le réduit à chaque étape de moitié : A7 = 0,2 ; A8 `=A7/2`, recopiée jusqu'à A22.
- B7 `=$B$2+A7` ; C7 `=B7^2+2*B7-3` ; D7 `=(C7-B3)/A7`. Recopier la plage vers le bas jusqu'à A22:D22.
- « Que peut-on conjecturer sur la limite en x0 de f ? » [sic, il s'agit de la limite du taux (f(x0 + h) − f(x0))/h quand h tend vers 0].

Tableau imprimé (extraits) :

| h | x = x0 + h | f(x) | (f(x0 + h) − f(x0))/h |
| --- | --- | --- | --- |
| 0,2 | 1,2 | 0,84 | 4,2 |
| 0,1 | 1,1 | 0,41 | 4,1 |
| 0,05 | 1,05 | 0,2025 | 4,05 |
| 0,025 | 1,025 | 0,100625 | 4,025 |
| 0,0125 | 1,0125 | 0,05015625 | 4,0125 |
| … | … | … | … |
| 6,1035E-06 | 1,000006104 | 2,44141E-05 | 4,000006103 |

### Math-culture (p.99)

- Chronophotographies : on repère les positions successives d'une balle au cours du temps ; par dérivation numérique, on peut obtenir les différentes valeurs des vitesses.
- Au XVIIIᵉ siècle, Jean d'Alembert introduit la définition du nombre dérivé en tant que limite du taux d'accroissement sous une forme semblable à celle d'aujourd'hui ; c'est seulement avec les travaux de Weierstrass au milieu du XIXᵉ siècle que le concept sera entièrement formalisé.
- La première fonction continue partout mais dérivable nulle part a été construite par Weierstrass. Elle a obligé les mathématiciens à donner des définitions précises : auparavant, ils pensaient qu'une fonction continue était toujours dérivable sauf éventuellement en quelques points. Idée : partir d'une fonction f₀ dérivable, la perturber en lui ajoutant f₁ pour que la courbe de f₁ + f₀ zigzague autour de celle de f₀, puis itérer. (Figures : courbes C0, C1, C2 sur [0, π], puis courbe de Weierstrass.)

### Notations et vocabulaire du manuel

- Nombre dérivé f'(a), limite notée **ℓ** ; accroissement **h** ; f'_d(a) (à droite), f'_g(a) (à gauche) : indice sous l'apostrophe.
- « dérivable en a », « à droite », « à gauche », « dérivable sur un intervalle » (bornes fermées : dérivable à droite ou à gauche).
- Tangente : « pente » ou « coefficient directeur » ; équation y = f'(a)(x − a) + f(a) ; vecteurs directeurs u⃗, u⃗_d, u⃗_g en colonne.
- Demi-tangente : équation avec contrainte (x ≥ a ou x ≤ a) ; « demi-tangente verticale ».
- « approximation affine », signe **≃** ; « estimer » = utiliser f(a + h) ≃ f(a) + f'(a)h.
- Vitesse moyenne, vitesse instantanée, loi horaire ; taux de production moyen, instantané ; taux d'accroissement (seulement p.99). Première bissectrice (y = x), deuxième bissectrice (y = −x). Foyer, directrice.

### Figures

- **F1 (p.82, act. 3)** : parabole y = (1 + x)², sommet (−1, 0), A(0, 1), B au-dessus à droite, d'abscisse b.
- **F2 (p.83, encadré)** : sinusoïde ; tangente au point d'abscisse a, de pente négative.
- **F3 (p.84, act. 3)** : courbe C passant par (−2, −1), (−1, 3), (0, 1), (1, −1), (2, 3) ; tangentes horizontales en −1 (y = 3) et en 1 (y = −1) ; tangente en 0 passant par (0, 1) et (1, −2), donc de pente −3. (Compatible avec x³ − 3x + 1, expression non donnée par le manuel.)
- **F4 (p.89, act. 1)** : C : arc de parabole passant par (0, 0), sommet (1, −1), A(2, 0), puis arc descendant ; point anguleux en A. **F5 (p.90, encadré)** : courbe C_f avec un point anguleux A et deux demi-tangentes fléchées, l'une vers le haut à gauche, l'autre vers le haut à droite.
- **F6 (p.90, act. 2)** : C : |x² − 2x|, points anguleux en 0 et 2, sommet (1, 1). C' : ligne brisée (−4, 4), (0, 0), (4, 4), puis pente −1. C'' : parabole de sommet (−2, 0) jusqu'à (0, 4), puis arc de y = −x² + 4 passant par (2, 0) ; point anguleux en (0, 4).
- **F7 (p.91, § 10)** : C_f, C_g, droite y = x ; A(a, √a) et A'(√a, a) symétriques par rapport à cette droite (a > 1 sur la figure).
- **F8 (p.93, QCM 4)** : courbe à minimum (2, 1), tangente horizontale T.
- **F9 (p.94)** : cubique 2x³ + x − 4, croissante, ordonnées graduées −60 à 40, coupe l'axe un peu après 1.
- **Pour commencer, act. 3 (p.81)** : parabole y = x² avec A(1, 1), hyperbole y = 1/x avec B(1, 1).

### Bornes de scope (chapitre 5)

- ✅ INCLUS : vitesse moyenne et instantanée ; nombre dérivé en a (deux écritures) ; tangente et son équation ; dérivable ⇒ continue ; approximation affine ; nombres dérivés usuels ; somme, produit, puissance, inverse, quotient, polynôme, √f ; dérivabilité à droite et à gauche ; demi-tangentes, demi-tangente verticale ; dérivabilité sur un intervalle ; méthode de Newton (en situation) ; foyer et directrice d'une parabole (activité).
- ⛔ NON traité dans ce chapitre : la fonction dérivée f' en tant que fonction, le signe de f' et les variations (chapitre 6) ; la dérivée d'une composée en général ; les dérivées de sin et cos ; la dérivée seconde et le point d'inflexion ; les accroissements finis ; l'écriture différentielle dy/dx.

### Lecture

- Pages vues en image : 80 à 99 (toutes). Formules et figures des p.84, 90, 95 agrandies.
- Erreurs imprimées : p.84, définition de l'approximation affine : « le réel f(a) = f'(a)h » ; lire f(a) **+** f'(a)h. p.86, activité 4 : « le nombre dérivé de f en 1 » alors que les réels à estimer (1/2.5, …, 1/1.999) sont proches de f(0) = 1/2 ; lire « en 0 ». p.98 : « la limite en x0 de f » ; et la formule D7 `=(C7-B3)/A7` doit porter `$B$3` pour être recopiée. p.94 : l'axe des abscisses de la figure est gradué « 3 2 1 » à gauche sans les signes −.
- Numérotation : pas de paragraphe 9 (on passe de 8 à 10). p.85, activité 2 : la partie II commence à la question 3.
- p.95 ex. 2 : f : x ↦ |x|√x n'est définie que pour x ≥ 0 : la dérivabilité à gauche en 0 n'a pas de sens.
- Coquilles : p.87 « deux fonction », p.96 « fontion » et « f définies », p.97 « au points d'abscisse 2 et −2 », p.99 « a en donner ». p.90 : les deux vecteurs u_d et u_g portent une barre au lieu d'une flèche.
- Aucun `[?]` restant.

## 2.6 Chapitre 6 : Fonction dérivée (manuel 222343, p.100-117)

**Page de garde (p.100)** : tome 1, chapitre 6. Citation : « Ne lise pas mes principes qui n'est pas mathématicien » (De Vinci).

Plan du manuel : 1. Fonction dérivée ; 2. Opérations sur les fonctions dérivées ; 3. Dérivée de la fonction √f ; 4. Dérivée de la fonction x ↦ f(αx + β) ; 5. Sens de variation ; 6. Extrema ; 7. Tableau de variation ; 8. Problèmes. Puis QCM – Vrai – Faux, Mobiliser ses compétences (2 situations), Exercices et problèmes (19), Avec l'ordinateur, Math-culture.

### Pour commencer (p.101)

- **Activité 1** (p.101) : résoudre dans ℝ : x⁴ + 2x² + 1 > 0 ; x² − 3x + 1 < 0 ; (x³ − 1)/(x + 2)² > 0.
- **Activité 2** (p.101) : f définie sur ℝ par f(x) = x³ + 3x. 1. Montrer que f est croissante sur ℝ. 2. f admet-elle un maximum sur ℝ ? 3. f admet-elle un minimum sur ℝ ?
- **Activité 3** (p.101) : a et b deux réels distincts et f une fonction définie sur [a, b]. Montrer que si f est monotone sur [a, b] alors elle admet un maximum et un minimum sur [a, b].

### Cours : activités

**1. Fonction dérivée** (p.102)

- **Activité 1** (p.102) : 1. Le mouvement d'un mobile est décrit par le graphique (figure F1), où d(t) désigne la distance parcourue à l'instant t. Montrer que le mobile se déplace à vitesse constante. 2. Le mouvement d'un mobile est décrit par le graphique (figure F2), où d(t) désigne la distance parcourue à l'instant t. a. Quelle est la distance parcourue entre t = 0 et t = 2 ? b. Quelle est la vitesse moyenne entre t = 0 et t = 2 ? c. Déterminer la vitesse instantanée v(t), sur chacun des intervalles [0, 2[, ]2, 3[ et ]3, 5[.
- **Activité 2** (p.102) : un mobile se déplace sur un axe (xx') muni d'un repère (O, i⃗) (1 unité = 1 m). Loi horaire (t en seconde) : x(t) = t² − 2t − 3, t ∈ [0, 5]. 1. Exprimer la vitesse instantanée v(t) du mobile, à l'instant t. 2. À quel instant t₀ la vitesse instantanée s'annule-t-elle ? Quelle est alors la position du mobile ? 3. À quel instant t₁ le mobile passe-t-il par le point O ? Quelle est alors sa vitesse instantanée ? 4. Représenter la fonction v : t ↦ v(t), t ∈ [0, 5].

**2. Opérations sur les fonctions dérivées** (p.103 ; la numérotation des activités continue)

- **Activité 3** (p.103) : f et g définies sur ]0, +∞[ par f(x) = 2x² + 2 et g(x) = (x − 1)/(x + 1). Donner l'ensemble de définition de chacune des fonctions suivantes, ainsi que sa fonction dérivée : f + g ; fg ; (1/2)f − 3g ; f⁵ ; 1/f ; 1/f + g.

**3. Dérivée de la fonction √f** (p.103)

- **Activité 4** (p.103) : déterminer la fonction dérivée de f définie sur ]0, +∞[ : 1. f(x) = √(2x + 1) ; 2. f(x) = √(3x² + 1) ; 3. f(x) = √(x² + x + 1).

**4. Dérivée de la fonction x ↦ f(αx + β)** (p.104)

- **Activité 1** (p.104) : 1. Vérifier que f : x ↦ 3/x² est dérivable en tout réel non nul et calculer f'(x). 2. g : x ↦ f(2x + 3). Montrer que g est dérivable en tout réel x différent de −3/2 et que g'(x) = 2f'(2x + 3), pour tout x différent de −3/2.

**5. Sens de variation** (p.104-106)

- **Activité 1** (p.104) : f dérivable sur un intervalle I, a un élément de I et φ(h) = (f(a + h) − f(a))/h, pour tout h ≠ 0 tel que a + h appartient à I. 1. Montrer que si f est croissante sur I alors φ(h) ≥ 0. En déduire le signe de f'(a). 2. Que peut-on dire du signe de f' lorsque f est croissante sur I ? 3. Donner une condition suffisante sur les variations de f pour que f'(x) soit négatif, pour tout x de I.
- **Activité 2** (p.104) : on a représenté f, g et k ainsi que leurs fonctions dérivées f', g' et k' (figure F3 ; la courbe de la troisième fonction est étiquetée C_h [sic]). Identifier pour chaque fonction la courbe de sa fonction dérivée. (Lecture du lecteur : C_f → C₃ ; C_g → C₁ ; C_h → C₂.)
- **Activité 3** (p.105) : représenter une fonction f définie et dérivable sur [−1, 3] telle que f' est négative sur [−1, 0[ et positive sur [0, 3].
- **Activité 4** (p.105) : une météorologiste affirme que, dans sa ville, la température (en °C), une journée de printemps, peut être évaluée approximativement à l'aide de la fonction T définie par T(x) = −(1/100)(x − 10)³(x + 2), où x est le nombre d'heures qui se sont écoulées depuis midi et 0 < x < 12 (courbe donnée, F4). 1. Calculer le taux de variation instantané T' de la température. 2. a. Déterminer l'intervalle de temps sur lequel T'(t) est positif. b. Lire graphiquement les variations de la température sur cet intervalle. 3. a. Déterminer l'intervalle de temps sur lequel T'(t) est négatif. b. Lire graphiquement les variations de la température sur cet intervalle. (Vérification du lecteur : T'(x) = −(1/25)(x − 10)²(x − 1).)
- **Activité 5** (p.105) : courbe d'une fonction f définie et dérivable sur [−2, 3] (figure F5). 1. Donner les valeurs de f'(−1) et f'(1). 2. a. Variations de f sur [−2, −1] (graphiquement). b. Signe de f'(x), pour x appartenant à [−2, −1]. 3. a. et b. Mêmes questions sur [−1, 1]. 4. a. et b. Mêmes questions sur [1, 3]. 5. Établir le lien entre les variations de f et le signe de f'.
- **Activité 6** (p.105) : on a représenté la variation pendant 5 minutes de la vitesse d'une rame de métro (figure F6). 1. La rame de métro a marqué un arrêt dans une station. Retrouver graphiquement la période d'arrêt. 2. Décrire le mouvement de la rame.
- **Activité 7** (p.106) : 1. Tracer la courbe représentative d'une fonction f définie sur ℝ, telle que la tangente en chacun de ses points soit de pente nulle. 2. Que peut-on conjecturer sur f ?
- **Activité 8** (p.106, après le théorème) : α > 0, f définie et dérivable sur un intervalle ]−α, α[. 1. Montrer que si f est paire alors f' est impaire. 2. Montrer que si f est impaire alors f' est paire.

**6. Extrema** (p.106-108)

- **Activité 1** (p.106) : courbes de f et g dérivables sur ℝ (figure F7). 1. On considère la restriction f₁ de f à l'intervalle ]−2, 2[. a. Identifier les réels en lesquels f₁ admet un maximum ou un minimum. b. Donner la valeur de la dérivée de f₁ en ces réels. c. Étudier le signe de f₁' à droite et à gauche de chacun de ces réels a. d. On désigne par M le maximum de f₁ sur ]−2, 2[ ; M est-il un maximum de f sur ℝ ? 2. Reprendre les mêmes questions pour la fonction g₁, restriction de g à ]−1, 1[.
- **Activité 2** (p.107) : courbes de f, g et k dérivables sur ℝ, avec la tangente à chaque courbe au point d'abscisse 0 (figure F8). 1. Que valent f'(0), g'(0) et k'(0) ? 2. Quelles sont les courbes qui présentent un extremum local en 0 ? 3. a. Déterminer le signe de k'(x) pour x > 0. b. Déterminer le signe de k'(x) pour x < 0.
  - Texte qui suit (p.107) : « Dans l'activité précédente les fonctions proposées ont toutes des dérivées qui s'annulent en zéro. Cependant, une des fonctions ne possèdent [sic] pas un extremum local en 0. Dans ce qui suit on se propose de déterminer une condition suffisante pour qu'une fonction dérivable admette un extremum local. »
- **Activité 3** (p.107-108) : f dérivable sur un intervalle I et a un réel de I. h réel strictement positif tel que ]a − h, a + h[ soit inclus dans I. g est la restriction de f à ]a − h, a + h[. 1. On suppose que g'(a) = 0 ; g'(x) > 0 pour a − h < x < a ; g'(x) < 0 pour a < x < a + h. a. Montrer que g admet un maximum en a. b. Donner une condition suffisante pour que f admette un maximum local. 2. On suppose que g'(a) = 0 ; g'(x) < 0 pour a − h < x < a ; g'(x) > 0 pour a < x < a + h. a. Montrer que g admet un minimum en a. b. Donner une condition suffisante pour que f admette un minimum local.

**7. Tableau de variation** (p.108)

- **Activité 1** (p.108) : f définie et dérivable sur [−2, +∞[. « On a synthétisé dans le tableau ci-contre, dit tableau de variation, les limites aux bornes et les variations de la fonction f. »

| x              | −2 |   | 0 |   | 3  |   | +∞ |
| -------------- | -- | - | - | - | -- | - | -- |
| signe de f'(x) |    |   |   |   |    |   |    |
| f              | 1  | ↗ | 5 | ↘ | −4 | ↗ | +∞ |

  1. Donner les limites de f aux bornes de [−2, +∞[. 2. Décrire les variations de f. 3. Donner le signe de f' et compléter le tableau. 4. Identifier les extrema locaux de f. 5. Déterminer le minimum de f sur [−2, +∞[.
- **Activité 2** (p.108) : courbe d'une fonction f définie et dérivable sur [−1.5, 4.5] (figure F9). 1. a. Dresser le tableau de variation de f. b. En déduire le signe de la dérivée f' sur [−1.5, 4.5]. 2. On suppose que la fonction f est la fonction dérivée d'une fonction g définie et dérivable sur [−1.5, 4.5]. a. Donner le signe de f sur [−1.5, 4.5]. b. Dresser le tableau de variation de g.

**8. Problèmes** (p.109-110)

- **Activité 1** (p.109) : f définie sur ℝ par f(x) = −x³ + 6x² − 9x + 1. 1. Limites de f en +∞ et en −∞. 2. Vérifier que f est dérivable sur ℝ et calculer f'(x). Étudier le signe de f'. 3. a. Dresser le tableau de variation de f. b. Déterminer les extrema locaux de f. c. Montrer que f(x) = 0 admet exactement trois racines. d. Donner pour chacune des racines un encadrement à 10⁻¹ près. 4. Discuter suivant les valeurs du réel m, le nombre des solutions de l'équation f(x) = m. (Vérification du lecteur : f(1) = −3, f(3) = 1 ; racines ≈ 0,121 ; 2,347 ; 3,532.)
- **Activité 2** (p.109) : 1. a. Montrer que 1 − x ≤ 1/(1 + x), pour tout x ≥ 0. b. En déduire que 1 − x ≤ 1/√(1 + x), pour tout x ≥ 0. 2. Montrer que √(1 + x) ≤ 1 + (1/2)x, pour tout x ≥ 0. 3. f définie sur [0, +∞[ par f(x) = 1 + (1/2)x − (1/4)x² − √(1 + x). a. Déterminer la dérivée f' de f. b. Utiliser la question 1 pour déduire le signe de f'. c. En déduire que 1 + (1/2)x − (1/4)x² ≤ √(1 + x), pour tout x ≥ 0. 4. Vérifier que 1 + 10⁻¹⁵/2 est une valeur approchée de √(1 + 10⁻¹⁵) à 10⁻³⁰ près.
- **Activité 3** (p.109) : k entier, k ≥ 1. 1. Montrer que xᵏ ≥ k(x − 1), pour tout x ≥ 1. 2. En déduire que xᵏ ≥ k(x − 1), pour tout x ≥ 0.
- **Activité 4** (p.109) : a₁, a₂, …, a_n des réels et f définie sur ℝ par f(x) = (a₁ − x)² + (a₂ − x)² + … + (a_n − x)². En quel réel x la fonction f atteint-elle son minimum ? (Lecteur : la moyenne des a_i.)
- **Activité 5** (p.109) : de tous les rectangles de périmètre 20 cm, quel est celui qui a la plus grande aire ?
- **Activité 6** (p.110) : C un cercle de rayon 1 ; construire un rectangle inscrit dans C de périmètre maximal (figure F10 : côtés x et y). 1. Exprimer y en fonction de x et en déduire l'expression du périmètre p(x) du rectangle. 2. Étudier sur l'intervalle ]0, 2[ les variations de la fonction p qui à x associe p(x). 3. En déduire les dimensions du rectangle de périmètre maximal inscrit dans le cercle. Faire une figure dans ce cas. (Lecteur : y = √(4 − x²) ; x = y = √2.)
- **Activité 7** (p.110) : une compagnie loue, à des groupes de 15 personnes ou plus, des bus d'excursion dont la capacité est de 80 personnes. Si un groupe compte exactement 15 personnes, chacune d'elles doit payer 90 dinars. Pour les groupes plus nombreux, le tarif par personne est réduit de n dinars lorsque n personnes s'ajoutent aux premières. On cherche l'effectif d'un groupe pour que la location d'un bus rapporte un revenu maximal. n est le nombre de personnes s'ajoutant aux quinze premières ; R(n) est le revenu de la compagnie. 1. Vérifier que R(n) = (15 + n)(90 − n). 2. f : x ↦ (15 + x)(90 − x) modélise la situation. a. Étudier les variations de f sur l'intervalle [0, 65]. b. En déduire le réel x₀ de [0, 65] en lequel f atteint son maximum local. Que vaut f(x₀) ? c. Donner un encadrement de x₀ entre deux entiers successifs m et m + 1. Puis comparer f(m), f(m + 1) et f(x₀). d. Conclure. (Lecteur : x₀ = 37,5 ; f(x₀) = 2756,25 ; f(37) = f(38) = 2756.)

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.102) : « Soit f une fonction définie et dérivable sur un intervalle ouvert I. On appelle fonction dérivée de f et on note f', la fonction qui à tout réel x appartenant à I, associe le nombre dérivé f'(x), de f en x. »

Texte sous la définition (p.102, sans encadré) : « Soit a et b deux réels, f une fonction définie sur [a, b] et dérivable sur ]a, b[. Si f admet un nombre dérivé à droite en a (respectivement à gauche en b), en adoptant ce nombre dérivé pour f'(a) (respectivement f'(b)) on peut définir la fonction dérivée de f sur [a, b[ (respectivement ]a, b]). »

> **Opérations** (p.103, sans titre ni démonstration) : « Soit f et g deux fonctions dérivables sur un intervalle I, α et β deux réels.
> • Les fonctions f+g, fg, αf + βg sont dérivables sur I et on a (f + g)' = f' + g' ; (fg)' = f'g + g'f ; (αf + βg)' = αf' + βg'.
> • Pour tout entier naturel k ≥ 2, la fonction fᵏ est dérivable sur I et on a (fᵏ)' = kf' fᵏ⁻¹. »

> **Encadré** (p.103) : « En particulier toute fonction polynôme est dérivable sur ℝ. »

> **Inverse, quotient, inverse d'une puissance** (p.103, sans démonstration) : « Soit f et g deux fonctions dérivables sur un intervalle I telles que f ne s'annule pas sur I.
> • Les fonctions 1/f et g/f sont dérivables sur I et on a (1/f)' = –f'/f² ; (g/f)' = (g'f – gf')/f².
> • Pour tout entier naturel k ≥ 1, la fonction 1/fᵏ est dérivable sur I et on a (1/fᵏ)' = –kf'/fᵏ⁺¹. »

> **Dérivée de √f** (p.103, sans démonstration) : « Soit f une fonction dérivable et strictement positive sur un intervalle I. Alors la fonction √f est dérivable sur I et on a (√f)' = f'/(2√f). »

> **Théorème (admis)** (p.104) : « Soit f une fonction dérivable sur un intervalle I et soit α et β deux réels. Alors la fonction g : x ↦ f(αx + β) est dérivable en tout réel x tel que αx + β appartient à I. De plus la fonction g' est définie par g'(x) = αf'(αx + β). »

> **Théorème (admis)** (p.106) : « Soit f une fonction dérivable sur un intervalle I.
> La fonction f est constante sur I, si et seulement si, pour tout x appartenant à I, f'(x) = 0.
> La fonction f est croissante sur I, si et seulement si, pour tout x appartenant à I, f'(x) ≥ 0.
> La fonction f est décroissante sur I, si et seulement si, pour tout x appartenant à I, f'(x) ≤ 0. »

> **Définition** (p.107) : « Soit f une fonction définie sur un intervalle I et a un réel de I.
> On dit que f admet un maximum local en a, s'il existe un intervalle ouvert J contenant a et inclus dans I tel que f(x) ≤ f(a), x ∈ J.
> On dit que f admet un minimum local en a, s'il existe un intervalle ouvert J contenant a et inclus dans I, tel que f(x) ≥ f(a), x ∈ J.
> Lorsque f admet un minimum ou un maximum local en a on dit que f admet un extremum local en a. »

> **Théorème (admis)** (p.107) : « Soit f une fonction dérivable sur un intervalle I, et a un élément de I. Si f admet un extremum local en a, alors f'(a) = 0. »

> **Théorème** (p.108 ; établi par l'élève, activité 3) : « Soit f une fonction dérivable sur un intervalle I, a un réel de I et h > 0 tel que ]a–h, a+h[ ⊂ I. Si f' s'annule en a en changeant de signe alors f admet un extremum local en a. »

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.112)

- **Situation 1** : repère orthonormé, M(1, 1), α un réel différent de 0 et de 1. D_α est la droite passant par M et de coefficient directeur α. 1. Vérifier que D_α a pour équation y = αx + (1 − α). 2. A et B sont les points d'intersection de D_α respectivement avec l'axe des abscisses et l'axe des ordonnées. a. Coordonnées de A et B en fonction de α. b. Exprimer AB² en fonction de α. c. Déterminer α pour que la distance AB soit minimale.
  - Vérification du lecteur : A((α − 1)/α, 0), B(0, 1 − α), AB² = (1 − α)²(1 + 1/α²). La dérivée ne s'annule (hors α = 1) qu'en α = −1, où AB = 2√2. ⚠️ C'est un minimum **pour α < 0** seulement : quand α tend vers 1, AB tend vers 0. L'énoncé est à préciser (α < 0) avant reprise.
- **Situation 2 (dérivées successives)** : 1. a réel, f : x ↦ 1/(x − a). a. Vérifier que f est dérivable en tout réel x différent de a. b. Calculer f'(x) pour tout réel x différent de a. c. « On note f'' la dérivée de f' ; on note f⁽³⁾ la dérivée de f'' et pour tout entier k ≥ 2, f⁽ᵏ⁾ la dérivée de f⁽ᵏ⁻¹⁾. » Calculer f⁽ᵏ⁾(x), k ≥ 2. 2. g : x ↦ (1 + x)/(1 − x). a. Vérifier que g(x) = −1 + 2/(1 − x). b. Montrer que g est dérivable en tout réel x différent de 1 et calculer sa dérivée. c. Calculer g⁽ᵏ⁾(x), k ≥ 2. (Lecteur : f⁽ᵏ⁾(x) = (−1)ᵏ k!/(x − a)ᵏ⁺¹ ; g⁽ᵏ⁾(x) = 2·k!/(1 − x)ᵏ⁺¹.)

### QCM (p.111) : « Cocher la réponse exacte. »

1. f définie sur ℝ par f(x) = 5x⁴ − 3x + 1 a pour dérivée f' définie par ☐ f'(x) = 5x⁴ − 2 ; ☐ f'(x) = 20x³ − 3 ; ☐ f'(x) = 20x³.
2. On a représenté une fonction f définie et dérivable sur ℝ (figure F11). L'une des courbes ci-dessous est la représentation graphique de la fonction dérivée de f. Laquelle ? ☐ C₁ ; ☐ C₂ ; ☐ C₃.
3. On a représenté la fonction dérivée f' d'une fonction dérivable f sur ]1, 10[ (figure F12). Dans quel cas a-t-on f(a) > f(b) ? ☐ 1ᵉʳ graphique (f' > 0, décroissante) ; ☐ 2ᵉ graphique (f' < 0) ; ☐ 3ᵉ graphique (f' > 0).
4. La fonction x ↦ x⁴ + 3x² + 1 admet pour minimum ☐ 0 ; ☐ 1 ; ☐ −1.
5. La fonction x ↦ −1/(x + 1) est ☐ décroissante sur ]−∞, −1[ ; ☐ décroissante sur ]−1, +∞[ ; ☐ croissante sur ]−∞, −1[.

**Réponses (complément du lecteur)** : 1 → 20x³ − 3 ; 2 → C₂ (f' < 0, puis > 0 entre −4 environ et 1, puis < 0) ; 3 → 2ᵉ graphique ; 4 → 1 ; 5 → croissante sur ]−∞, −1[.

### Vrai ou faux (p.111) : « Répondre par vrai ou faux en justifiant la réponse. »

1. La fonction x ↦ |x| est dérivable sur ℝ.
2. La fonction x ↦ √(−2x + 1) est dérivable sur ]−∞, 1/2].
3. Si f'(a) = 0 alors f admet un minimum en a.
4. Si les fonctions dérivées de deux fonctions f et g sont égales sur un intervalle ouvert I alors f = g sur I.
5. Soit f une fonction définie et dérivable sur ]0, +∞[ et a et b deux réels strictement positifs. Si f' est positive sur [a, b] et f(b) = 0 alors f est négative sur [a, b].

**Réponses (complément du lecteur)** : 1 F ; 2 F (non dérivable à gauche en 1/2) ; 3 F (x³ en 0) ; 4 F (elles diffèrent d'une constante) ; 5 V (f croissante, donc f(x) ≤ f(b) = 0).

### Exercices et problèmes (p.113-116) : 19 exercices

- **Ex. 1** (p.113) : déterminer l'ensemble de définition, étudier la dérivabilité puis calculer la dérivée de chacune des fonctions f, f³, 1/f, 1/f² et √f : a. f(x) = x² + 2 ; b. f(x) = (x + 1)/(x − 3) ; c. f(x) = 1 − x² ; d. f(x) = √x.
- **Ex. 2** (p.113) : mêmes consignes pour f, g, f + g, fg et f/g : a. f(x) = x³ − 2 et g(x) = 1/(x² + 2) ; b. f(x) = 1/(x − 1) et g(x) = (1 − 2x)/(x − 1)² ; c. f(x) = √x + 1 et g(x) = x√x.
- **Ex. 3** (p.113) : fonction dérivée de f définie sur ]0, +∞[ : f(x) = x⁵ − 3x³ + 2x − 1 ; f(x) = −x⁶ + x⁴ + √2·x (le radical ne couvre que 2) ; f(x) = (−3x² + 1)³ ; f(x) = 2x²(−x³ + 1)³ ; f(x) = (x³ + x)/(x + 1) ; f(x) = −5/(2x + 2)⁵ ; f(x) = 1/(x + 3) − (3x + 2)³.
- **Ex. 4** (p.113) : fonction dérivée de f définie sur ]0, +∞[ : f(x) = √(2x + 3) ; f(x) = √(2x² + 3) ; f(x) = 3x√(2x + 1) ; f(x) = −4/(√(3x))³.
- **Ex. 5** (p.113) : ensemble de définition, limites aux bornes, dérivée, tableau de variation, extrema éventuels : 1. f(x) = 4x − 3 + 1/(x − 5) ; 2. g(x) = (x² − 1)/(4 − x²) ; 3. h(x) = 2x⁴ − x² + 5 ; 4. s(x) = (4x − 1)/(2x + 3).
- **Ex. 6** (p.113) : f définie sur ℝ par f(x) = ax³ + 3x où a est un réel. f admet deux extrema locaux en 1 et −1. 1. Calculer a. 2. Dresser le tableau de variation de f et préciser la nature de chacun des extrema. (Lecteur : a = −1.)
- **Ex. 7** (p.113) : f définie sur ℝ par f(x) = (a − x)/(x² − a) où a est un réel. f admet un extremum local en 1. 1. Calculer a. 2. Dresser le tableau de variation de f et préciser la nature de chacun des extrema. ⚠️ **Énoncé défectueux** : f'(1) = 1/(1 − a) ne s'annule pour aucun a ≠ 1 ; et pour a = 1, f n'est pas définie en 1 et f(x) = −1/(x + 1) n'a pas d'extremum. Ne pas reprendre.
- **Ex. 8** (p.114) : f définie sur ℝ par f(x) = (x² − ax)/(x² + 1) si x > 1 ; (1 − ax²)/(x − 2) si x ≤ 1, où a est un réel. On suppose que f est continue en 1. 1. Déterminer a. 2. Étudier la dérivabilité de f en 1. 3. Dresser le tableau de variation de f et préciser la nature de chacun des extrema. (Lecteur : a = 1 ; f'_g(1) = 2, f'_d(1) = 1/2, non dérivable en 1 ; minimum en 2 − √3.)
- **Ex. 9** (p.114) : comparer A = ((5.012013014015016)² + 3)/3.012013014015016 et B = ((5.012013014015017)² + 3)/3.012013014015017. f définie sur ℝ\{2} par f(x) = (x² + 3)/(x − 2). 1. Quelles sont les images par f des réels 5.012013014015016 et 5.012013014015017 ? 2. Calculer la dérivée de f. 3. Dresser le tableau de variation de f. 4. Conclure. (Lecteur : f croissante sur [2 + √7, +∞[, donc A < B.)
- **Ex. 10** (p.114) : dans une usine, un ouvrier produit, au cours d'une matinée, q(t) = −t³ + 3t² + 9t unités, où t désigne le nombre d'heures de travail. Le rendement moyen entre les instants t₀ et t₀ + h est le rapport (q(t₀ + h) − q(t₀))/h. Le rendement instantané à l'instant t₀ est la limite lorsque h tend vers zéro du rendement moyen entre t₀ et t₀ + h. 1. r est la fonction définie sur [0, 4], qui à t associe le rendement instantané r(t) d'un ouvrier. Donner l'expression de r(t). 2. a. À quel instant le rendement instantané s'annule-t-il ? b. Étudier le signe de la fonction r. En déduire les variations de la quantité produite. (Lecteur : r(t) = −3t² + 6t + 9, nul en t = 3.)
- **Ex. 11** (p.114) : démontrer l'inégalité √(1 + x³) ≤ 1 + (1/2)x³, pour tout x ≥ 0.
- **Ex. 12** (p.114) : montrer que de tous les triangles rectangles d'hypoténuse 4 cm, le triangle isocèle est celui qui a le plus grand périmètre.
- **Ex. 13** (p.114) : boîtes de lait en carton obtenues selon un patron (figure F13 : hauteur totale 30 cm, largeur totale « 300 cm » [sic, lire 30 cm], rabats de hauteur x). 1. Dimensions de la boîte et son volume lorsque x = 10 cm. On suppose que 0 < x < 15 et on désigne par V(x) le volume de la boîte. 2. Exprimer V(x) en fonction de x. 3. Étudier les variations de V sur ]0, 15[. 4. En déduire la valeur de x pour laquelle le volume est maximal. Quel est ce volume ? (Lecteur, avec 30 cm de largeur : V(x) = x(15 − x)(30 − 2x) = 2x(15 − x)² ; V(10) = 500 cm³ ; maximum en x = 5, V = 1000 cm³.)
- **Ex. 14** (p.114) : station de repos en bordure d'une autoroute ; terrain rectangulaire, d'aire 5000 m², clôturé sur trois de ses côtés (figure F14 : x est le côté parallèle à l'autoroute, y l'autre). Trouver les dimensions pour que la longueur de la clôture soit minimale. 1. Exprimer y en fonction de x, puis en déduire l'expression de la longueur L(x) de la clôture en fonction de x. 2. Étudier les variations de L sur ]0, +∞[. 3. En déduire les dimensions du terrain et la longueur minimale. (Lecteur : L(x) = x + 10000/x ; x = 100 m, y = 50 m, L = 200 m.)
- **Ex. 15** (p.115) : un fabricant de bicyclettes doit acheter 5000 pneus par année d'un distributeur, toutes les commandes contenant le même nombre de pneus. Il veut déterminer la taille de chaque commande pour que le coût total soit minimal. Pour une commande de n pneus, le coût total (en dinars) est c(n) = 0.48n + 124000/n + 1200. On pose c : x ↦ 0.48x + 124000/x + 1200. 1. Variations de c sur [1, 5000]. 2. En déduire pour quelle valeur x₀ de [1, 5000] la fonction c atteint son minimum local. Que vaut c(x₀) ? 3. Encadrer x₀ entre deux entiers successifs m et m + 1. Puis comparer f(m), f(m + 1) et f(x₀) [sic, lire c]. 4. Conclure. (Lecteur : x₀ ≈ 508,27 ; c(508) ≈ 1687,9345 < c(509) ≈ 1687,9349.)
- **Ex. 16** (p.115) : figure F15 : CD = 5, AC = 3, BD = 4 et M est un point variable sur [CD]. Montrer que si la somme AM + BM est minimale alors les angles α et β sont égaux. On pose x = CM et f(x) = AM + BM. 1. Exprimer f(x) en fonction de x. 2. a. Montrer que f admet un minimum que l'on déterminera. b. Montrer que dans ce cas tan α = tan β. c. Conclure. (Lecteur : f(x) = √(x² + 9) + √((5 − x)² + 16) ; x = 15/7, minimum √74.)
- **Ex. 17** (p.115) : 1. Une particule se déplace sur un axe (xx') muni d'un repère (O, i⃗) ; x(t) = t³ − 12t + 17, t ≥ 0. a. Vitesse instantanée. b. Tableau de variation de la fonction qui à t associe x(t). c. À quel instant la particule s'arrête-t-elle ? Sur quel intervalle de temps s'approche-t-elle de l'origine ? Sur quel intervalle de temps s'en éloigne-t-elle ? À quel instant se trouve-t-elle à une distance minimale de l'origine ? Quelle est cette distance ? 2. Même cadre avec x(t) = t³ − 8, t ≥ 0. a. Vitesse instantanée. b. Tableau de variation. c. À quel instant la particule s'arrête-t-elle ? Décrire la position de la particule par rapport à l'origine. (Lecteur : 1. arrêt en t = 2, distance minimale 1 ; 2. vitesse nulle en t = 0, passage par O en t = 2.)
- **Ex. 18** (p.115) : demande d'électricité entre 12:00 et 18:00 pendant une journée d'hiver : d(t) = −27t⁴ + 252t³ + 540t² + 9400 mégawatts, 0 ≤ t ≤ 6. 1. Tableau de variation de d. 2. À quel moment la demande devrait-elle atteindre son minimum ? 3. Son maximum ? (Lecteur : d croissante sur [0, 6] ; minimum 9400 à 12:00, maximum 48 280 à 18:00.)
- **Ex. 19** (p.116) : relier une usine en bordure d'un fleuve, de profondeur 8 m et de 900 m de largeur, à une centrale électrique située sur la rive opposée (figure F16 : 3000 m entre l'usine et le point de la rive situé en face de la centrale). Il en coûte 5 D/m pour installer le câble sous l'eau, et 4 D/m pour l'installer au-dessus de l'eau. x est la distance entre le piquet P et le point situé en face de la centrale ; C(x) (en dinars) est le coût d'installation du câble. 1. Vérifier que C(x) = 80 + 5√(900² + x²) + 4(3000 − x). 2. Étudier les variations de C sur [0, 3000]. 3. En déduire à quelle distance doit-on placer le piquet P pour que le coût soit minimal. Quel est ce coût ? (Lecteur : 80 = 5 × 2 × 8, descente et remontée du câble ; x = 1200 m, donc P à 1800 m de l'usine ; coût 14 780 D.)

### Avec l'ordinateur (p.116)

f définie sur un intervalle [a, b] par f(x) = x² + 2. But : illustrer avec le logiciel CABRI que lorsque x varie dans [a, b], les droites de coefficients directeurs 2x et passant par M(x, f(x)) enveloppent la parabole C, courbe de f.

- Montrer les axes ; tracer un segment [a, b] avec a et b sur l'axe des abscisses, puis un point H (point sur objet) de [a, b].
- À l'aide de la calculatrice, calculer l'image de l'abscisse x de H ; la rapporter (Report de mesure) sur l'axe des ordonnées pour obtenir le point M(x, f(x)).
- Calculer 2*x, rapporter le résultat sur l'axe des ordonnées et placer le point N(x, 2x). Le segment [TT'] de milieu M et parallèle à (ON) est tangent à C en M.
- Faire varier H pour faire apparaître la courbe décrite par M. Avec le mode trace, on illustre comment [TT'] enveloppe C.

### Math-culture (p.117)

- **Bulles d'air** : la bulle de savon est une fine pellicule d'eau et de savon, qui renferme un certain volume d'air. À l'équilibre, le savon doit minimiser sa surface, sous la contrainte de volume fixé ; c'est pourquoi la bulle est sphérique. Tableau à volume égal (16 cm³), forme (nombre de faces) → surface : tétraèdre (4) → 46 cm² ; cube (6) → 39 cm² ; octaèdre (8) → 37 cm² ; dodécaèdre (12) → 34 cm² ; sphère (infini) → 31 cm².
- **Elyssa et la fondation de Carthage** : Elyssa demande à Iarbas, roi de Numidie, une concession de terrain ne couvrant que la peau d'un bœuf. Elle fait découper la peau en très fines lanières mises bout à bout, délimitant un territoire assez vaste pour y établir une cité sur une colline, Byrsa (« Peau de bœuf » en grec).
- **Les alvéoles d'abeilles** : l'autre extrémité de ces cellules n'est pas un hexagone régulier, mais un emboîtement de trois losanges identiques, appelés rhombes. Pour un même volume, le raccordement par ces trois losanges minimise la surface de raccordement des prismes.

### Notations et vocabulaire du manuel

- Fonction dérivée **f'** ; écritures globales (fg)' = f'g + g'f, (fᵏ)' = kf'fᵏ⁻¹ ; dérivées successives f'', f⁽³⁾, f⁽ᵏ⁾ (seulement p.112).
- Coefficients **α, β** : f(αx + β).
- « extremum local », pluriel **extrema** ; « maximum local », « minimum local » ; la dérivée « s'annule en a en changeant de signe ».
- **« tableau de variation »** (au singulier), avec une ligne « signe de f'(x) ».
- « croissante » signifie f' ≥ 0 ; pas d'énoncé sur la stricte monotonie. « Restriction » d'une fonction à un intervalle (f₁, g₁).
- « taux de variation instantané », « rendement moyen / instantané », « modéliser la situation », « Discuter suivant les valeurs du réel m ».
- « positive » / « négative » : sens large (f' ≥ 0, f' ≤ 0).

### Figures

- **F1 (p.102, act. 1.1)** : segment de (0, 2) à (30, 47 environ), passant par (20, 32) ; d en m, t en s ; vitesse 1,5 m/s.
- **F2 (p.102, act. 1.2)** : ligne brisée (0, 0), (2, 1), (3, 1), (5, 5). Sous le dernier point, l'axe porte « 6 » au lieu de 5 [sic]. Vitesses : 0,5 ; 0 ; 2 m/s.
- **F3 (p.104, act. 2)** : C_f : croît de −3 à −1,7 environ, décroît jusqu'à 1,7 environ, puis croît ; coupe l'axe en −3, 0, 3. C_g : parabole de minimum au point d'abscisse 0,7 environ. C_h : décroissante et positive sur [−3, 3]. C₁ : droite croissante, nulle vers 0,7. C₂ : courbe croissante, toujours négative. C₃ : parabole paire, nulle vers ±1,7.
- **F4 (p.105, act. 4)** : T part de 20, maximum (1, 22 environ), décroît, s'annule en 10 avec tangente horizontale, devient négative.
- **F5 (p.105, act. 5)** : f sur [−2, 3], maximum local en −1, minimum local en 1, tangentes horizontales en ces points ; flèches de tangentes ailleurs. **F6 (p.105, act. 6)** : vitesse (km/h) en fonction de t (min) : (0, 30), (2, 0), (4, 0), (5, 40).
- **F7 (p.106)** : C_f comme en F5. C_g : croît jusqu'à −0,5 (maximum local), décroît jusqu'à 0 (minimum local), croît jusqu'à 1 (maximum), puis décroît vers une asymptote horizontale en pointillés.
- **F8 (p.107, act. 2)** : C_f : maximum local en 0, puis point anguleux vers x = 0,7. C_g : minimum local en 0. C_k : allure de x³, tangente horizontale en 0 sans extremum.
- **F9 (p.108, act. 2)** : points (−1.5 ; −0,5), zéros −1, 2 et 4, maximum (0,5 ; 2,75), minimum en 3 (ordonnée non écrite, environ −2), point final (4,5 ; 4,25).
- **F10 (p.110)** : rectangle inscrit dans un cercle de centre O, diagonales en pointillés, côtés x (horizontal) et y.
- **F11 (p.111, QCM 2)** : C_f décroît jusque vers −4, croît jusqu'à 1 (ordonnée 1), puis décroît. C₁ est positive, négative, positive ; C₂ négative, positive, négative ; C₃ toujours positive.
- **F12 (p.111, QCM 3)** : trois courbes de f' avec 1 < a < b < 10 : droite décroissante positive ; courbe négative ; courbe positive.
- **F13 (p.114, ex. 13)** : patron : quatre faces côte à côte (large, étroite, large, étroite) et deux rabats de hauteur x sur la première. **F14 (p.114, ex. 14)** : terrain posé sur le bord de l'autoroute, clôture sur les trois autres côtés.
- **F15 (p.115, ex. 16)** : A au-dessus de C, B au-dessus de D, angles droits en C et D ; α = angle CMA, β = angle DMB. **F16 (p.116, ex. 19)** : vue de dessus, puis coupe du lit du fleuve (900 m sur 8 m), puis modèle avec P et x.

### Bornes de scope (chapitre 6)

- ✅ INCLUS : fonction dérivée ; opérations, 1/fᵏ, √f ; dérivée de x ↦ f(αx + β) ; sens de variation et signe de f' ; parité de f et de f' ; extremum local (condition nécessaire, condition suffisante) ; tableau de variation ; nombre de solutions de f(x) = m ; inégalités par étude de fonction ; problèmes d'optimisation ; cinématique sur un axe ; dérivées successives (une seule situation, p.112).
- ⛔ NON traité dans ce chapitre : la dérivée d'une composée générale g ∘ f (seulement x ↦ f(αx + β)) ; les dérivées de sin et cos ; la concavité et les points d'inflexion ; les accroissements finis ; la stricte monotonie par f' > 0 ; les asymptotes et l'étude complète d'une fonction avec sa courbe ; les primitives (approchées seulement par p.108 act. 2).

### Lecture

- Pages vues en image : 100 à 117 (toutes). Formules et figures des p.102, 103, 104, 105, 106, 107, 108, 109, 111, 113 et 114 agrandies.
- **Énoncés à ne pas reprendre tels quels** : p.113 ex. 7 (aucune valeur de a ne convient) ; p.112 situation 1, question 2.c (minimum seulement pour α < 0) ; p.114 ex. 13 (« 300 cm » pour 30 cm, seule valeur compatible avec 0 < x < 15 et avec le dessin).
- Autres erreurs imprimées : p.102 graphique 2, graduation « 6 » à la place de 5 (l'énoncé parle de ]3, 5[) ; p.104 activité 2, texte « f, g et k » mais courbe « C_h » ; p.105 activité 4, variable x puis t ; p.107 activité 2, f est dite dérivable sur ℝ mais sa courbe a un point anguleux ; p.115 ex. 15, « f(m), f(m + 1) et f(x₀) » pour c.
- p.106 activité 1, question 2 : sur ]−1, 1[, g₁ n'atteint pas de maximum absolu (g croît jusqu'en 1, exclu) ; elle a un maximum local en −0,5 et un minimum local en 0.
- Coquilles : p.107 « une des fonctions ne possèdent pas » ; p.111 « L'une des courbes ci-dessous laquelle est » ; p.115 « doivent-être » ; p.116 « enveloppe » pour « enveloppent », « éléctrique », « Cable ».
- Numérotation : les activités du § 1 continuent dans les § 2 et 3 (1 à 4), puis repartent à 1.
- Aucun `[?]` restant.

## 2.7 Chapitre 7 : Exemples d'étude de fonctions (manuel 222343P00, p.118-135)

**Page de garde (p.118)** : « La connaissance s'acquiert par l'expérience, tout le reste n'est que de
l'information. » (Einstein).

Plan du manuel : Pour commencer (p.119) ; Cours : 1. Eléments de symétries d'une courbe (p.120) ;
2. Exemples de fonctions polynômes (p.121-124) ; 3. Exemples de fonctions rationnelles (p.124-126) ;
4. Fonction √f (p.126-128) ; QCM – Vrai – Faux (p.129) ; Mobiliser ses compétences (p.130) ; Exercices et
problèmes (p.131-134) ; Avec l'ordinateur (p.134) ; Math-culture (p.135).

### Pour commencer (p.119)

- **Activité 1** : le plan est muni d'un repère (O, i⃗, j⃗). On a représenté trois fonctions f, g et h ainsi
  que leurs fonctions dérivées f′, g′ et h′. Associer à chaque courbe celle de sa fonction dérivée (figures F1).
  _Complément du lecteur : C_f ↔ C₂, C_g ↔ C₃, C_h ↔ C₁._
- **Activité 2** : f est dérivable sur [−5, 3] ; on donne la courbe de f′ (figure F2).
  1. a. Déterminer graphiquement f′(0), f′(−4) et f′(−1). b. Interpréter graphiquement ces nombres.
  2. Une parmi les courbes C₁, C₂, C₃ est la représentation graphique de f, laquelle ?
  _Complément du lecteur : f′(0) = −4, f′(−4) = f′(−1) = 0 ; c'est C₂._

### Cours : activités

**1. Eléments de symétries d'une courbe** (p.120)

- **Activité 1** (p.120) : repère orthogonal ; C courbe de f : x ↦ (2x² − 4x + 3)/(x − 1)² (figure F3). Montrer
  que Δ : x = 1 est un axe de symétrie de C. Pour tout point M(x, y), on note N = S_Δ(M).
  1. Exprimer les coordonnées de N en fonction de celles de M.
  2. Soit M(x, f(x)) où x ≠ 1. Vérifier que N est un point de C, si et seulement si, 2 − x ≠ 1 et
     f(2 − x) = f(x). 3. Conclure.
- **Activité 2** (p.120) : repère (O, i⃗, j⃗) ; C courbe de f : x ↦ ½(x − 2)³(x² − 4x) − 1 (figure F4). Montrer que
  O′(2, −1) est un centre de symétrie de C. Pour tout M(x, y), on note N = S_{O′}(M).
  1. Exprimer les coordonnées de N en fonction de celles de M. 2. Soit M(x, f(x)). Vérifier que N est un
     point de C, si et seulement si, f(4 − x) = −2 − f(x). 3. Conclure.

**2. Exemples de fonctions polynômes** (p.121)

- **Activité 1** (p.121) : repère orthonormé ; parabole P : y = x² et droite Δ : y = x + 2 (figure F5).
  1. Coordonnées des points d'intersection A et B de Δ et de P. 2. C est le point de P d'abscisse 1 :
  déterminer l'aire du triangle ABC. 3. x ∈ ]−1, 2[, M le point de P d'abscisse x. a. Exprimer l'aire S(x) du
  triangle AMB. b. Représenter dans un repère orthogonal S : x ↦ S(x) et déterminer la valeur x₀ en laquelle S
  atteint son maximum.
  _Complément du lecteur : A(−1, 1), B(2, 4), aire ABC = 3, S(x) = (3/2)(−x² + x + 2), x₀ = 1/2._
- **Activité 2** (p.121) : f(x) = x³ − 4x² + 3x + 1 sur ℝ. 1. Justifier la continuité de f sur ℝ. 2. a. Calculer
  f(−1), f(0), f(2) et f(3). b. En déduire que f(x) = 0 admet exactement trois solutions, notées α < β < γ.
  3. Déterminer le signe de f sur ]−∞, α[, ]α, β[, ]β, γ[ et ]γ, +∞[.
  _Complément : f(−1) = −7, f(0) = 1, f(2) = −1, f(3) = 1._
- **Activité 3** (p.121) : f(x) = −3x³ + 3, g(x) = x³ − 3x² − x + 3, h(x) = x³ + x² − x − 1 sur ℝ. Associer à
  chacune sa courbe (figures F6). _Complément : f ↔ C₂, g ↔ C₃, h ↔ C₁._
- **Activité 4** (p.122) : n ≥ 2 entier, f : x ↦ xⁿ. 1. Calculer lim_{x→+∞} f(x)/x. 2. Discuter suivant la parité
  de n, lim_{x→−∞} f(x)/x. → Théorème (branche parabolique).
- **Activité 5** (p.122) : f(x) = x³ sur ℝ, C sa courbe dans un repère orthogonal.
  1. Étudier f et représenter C : a. vérifier que O est un centre de symétrie de C ; b. limites de f aux
     bornes de [0, +∞[ ; c. continuité, dérivabilité et fonction dérivée sur [0, +∞[, en déduire le tableau de
     variation sur [0, +∞[ ; d. vérifier que C admet une branche parabolique de direction (O, j⃗) au voisinage
     de +∞ ; e. tracer C.
  2. En déduire les représentations graphiques de |f|, g : x ↦ f(x) − 2 et h : x ↦ f(|x|).
  → Encadré « Pour l'étude et la représentation graphique d'une fonction ».
- **Activité 6** (p.122-123) : f(x) = x³ − 3x sur ℝ, C sa courbe. 1. Vérifier que O est un centre de symétrie de C.
  2. Etudier f. 3. Coordonnées des points d'intersection de C et de l'axe des abscisses. 4. a. Équation de la
  tangente T₀ à C en O, position de C par rapport à T₀. b. Tracer T₀ et C. 5. g(x) = x³ + 3x² − 2 sur ℝ, courbe
  C′. a. Montrer que pour tout x réel, g(x) = f(x + 1). b. En déduire la construction de C′.
- **Activité 7** (p.123) : 1. Représenter f(x) = 6x² − 2 et g(x) = x³ (sur ℝ). 2. h(x) = f(x) − g(x), x ∈ ℝ. a. Montrer
  que h(x) = 0 admet exactement trois solutions. b. Valeur approchée de chacune à 0.5 près. c. Etudier et
  représenter h. d. Déterminer suivant les valeurs du réel m le nombre de solutions de h(x) = m.
- **Activité 8** (p.123) : « On a montré que le taux de croissance du nombre de bactéries dans une culture
  donnée, t heures après le début de l'expérience est de 24(t² + t – 5) bactéries par heure. » Le nombre de
  bactéries est de 1000 au début. 1. Vérifier que le nombre de bactéries après t heures est
  N(E) [sic, pour N(t)] = 24t(t² + t − 5) + 1000. 2. Etudier et représenter N : t ↦ N(t). 3. Donner une estimation
  du temps nécessaire pour que le nombre de bactéries atteigne 5000, 10000, 15000.
  (Voir « Lecture » : le « taux » ne convient que comme taux moyen entre 0 et t.)
- **Activité 9** (p.123) : f(x) = x⁴ sur ℝ, repère orthogonal. 1. Etudier et représenter f. 2. En déduire les
  représentations graphiques de g : x ↦ f(x) + 1 et h : x ↦ |x| x³.
- **Activité 10** (p.123) : f définie sur ℝ par ax⁴ + bx² + c où a ≠ 0. 1. Montrer que si x₀ est solution de
  f(x) = 0 alors −x₀ est aussi solution. 2. On suppose que f(x) = 0 admet exactement trois solutions.
  a. Montrer que c = 0 et que ab < 0. b. Déterminer alors en fonction de a et b les solutions.
  _Complément : 0, √(−b/a), −√(−b/a)._
- **Activité 11** (p.124) : t semaines après le début d'expériences, le nombre d'insectes était
  N(t) = −t⁴ + 8t² + 9. (La numérotation imprimée commence à 2.) 2. Etudier et représenter N : t ↦ N(t).
  3. La courbe de N passe par A(0, 9) et B(3, 0). Qu'est-ce que cela signifie dans le contexte donné ?
  4. Estimer le temps nécessaire pour que le nombre d'insectes atteigne son maximum. Donner une valeur
  approchée à l'unité de ce maximum. _Complément : maximum 25 pour t = 2._

**3. Exemples de fonctions rationnelles** (p.124)

- **Activité 1** (p.124) : f(x) = (2x − 2)/(x − 2) sur ℝ \ {2}. 1. Déterminer a et b tels que f(x) = a + b/(x − 2),
  x ≠ 2 : a. calculer lim_{x→2} (x − 2)f(x) ; b. vérifier que (x − 2)f(x) = a(x − 2) + b, x ≠ 2 ; c. en déduire b ;
  d. calculer lim_{x→+∞} f(x) et en déduire a. 2. Etudier f. 3. En déduire les variations de −f, |f| et
  g_k : x ↦ f(x) + k où k est un réel. _Complément : a = 2, b = 2._
- **Activité 2** (p.124) : f(x) = (x² + 7x + 2)/(x² + x) sur ℝ \ {−1, 0}, C sa courbe, repère orthogonal.
  1. Déterminer a, b, c tels que f(x) = a + b/x + c/(x + 1) pour tout x différent de 0 et de −1 : a. calculer
  lim_{x→−1} (x + 1)f(x), en déduire c ; b. lim_{x→0} xf(x), en déduire b ; c. lim_{x→+∞} f(x), en déduire a.
  2. Etudier f. 3. Tracer C. 4. Pour tout réel m, équation E_m : (1 − m)x² + (7 − m)x + 2 = 0. a. Discuter
  suivant m le nombre de solutions. b. En déduire le nombre de points d'intersection de C avec la droite y = m.
  5. a. Représenter g : x ↦ f(−|x|). b. En déduire son tableau de variation.
  _Complément : a = 1, b = 2, c = 4 ; Δ = m² − 6m + 41 > 0, donc deux solutions si m ≠ 1, une seule si m = 1._
- **Activité 3** (p.125) : f : x ↦ (6x − 3)/(2x² − 2x + 1), C sa courbe. 1. Ensemble de définition. 2. Etudier f.
  3. I est le point de C d'abscisse 1/2. a. Montrer que I est un centre de symétrie de C. b. Équation de la
  tangente T à C en I. c. Position relative de T et de C. 4. Tracer C et T.
  _Complément : D = ℝ, I(1/2, 0), T : y = 12x − 6._
- **Activité 4** (p.125) : associer à chaque fonction sa courbe (figures F7) :
  f : x ↦ (x² − 4x + 3)/(x² − 4x) ; g : x ↦ (x² + 4)/(x² + 3x + 4) ; h : x ↦ (x − 1)²/(x² − 4) ;
  u : x ↦ (2x² + 2x − 4)/(x² − 2x − 3) ; v : x ↦ (2x² + 3x + 1)/(x² − 2x − 3) ; w : x ↦ (2x + 1)/(x² − 2x − 3).
  _Complément : f ↔ C₅, g ↔ C₃, h ↔ C₆, u ↔ C₁, v ↔ C₄, w ↔ C₂. v se simplifie en (2x + 1)/(x − 3) pour
  x ≠ −1 ; la figure C₄ ne montre pas le point exclu d'abscisse −1._
- **Activité 5** (p.126) : f(x) = (x² + x − 1)/(x + 2) sur ℝ \ {−2}, C sa courbe, repère orthogonal. 1. Déterminer
  a, b, c tels que f(x) = ax + b + c/(x + 2), x ≠ −2 : a. lim_{x→+∞} f(x)/x, en déduire a ; b. déterminer c ;
  c. calculer f(0), en déduire b. 2. Etudier f. 3. a. Montrer que C admet une asymptote D au voisinage de +∞
  (respectivement −∞) d'équation y = x − 1. b. Position relative de C et de D. 4. Tracer C et D. 5. a. Représenter
  g : x ↦ f(−x). b. Dresser son tableau de variation. _Complément : a = 1, b = −1, c = 1._
- **Activité 6** (p.126) : le volume initial d'un ballon est de 1 m³ ; on laisse l'air s'en échapper ; t secondes
  après, le volume décroît au taux de 5/(4(t + 1)²) m³/s. 1. Vérifier que le volume de la balle [sic] après t
  secondes est v(t) = 1 − 5t/(4(t + 1)²) **[sic, faux : voir « Lecture » ; v(t) = 1 − 5t/(4(t + 1))]**. 2. Combien
  de temps faut-il pour que le ballon soit vide ? 3. Etudier et représenter v : t ↦ v(t). 4. Estimation du temps
  nécessaire pour que le volume atteigne la moitié du volume initial.
  _Complément, avec la formule corrigée : vide à t = 4 s ; moitié à t = 2/3 s._

**4. Fonction √f** (p.126)

- **Activité 1** (p.126) : f : x ↦ √(ax + b), a ≠ 0. 1. Si a > 0, déterminer lim_{x→+∞} f(x)/x. 2. Si a < 0,
  déterminer lim_{x→−∞} f(x)/x. → Théorème (branche parabolique de direction (O, i⃗)).
- **Activité 2** (p.127) : f : x ↦ √(−2x + 4), C sa courbe. 1. Ensemble de définition. 2. Etudier f. 3. a. Dérivabilité
  de f à gauche en 2. b. En déduire que C admet une demi-tangente verticale T au point d'abscisse 2.
  4. Tracer C et T. 5. En déduire les représentations graphiques de −f et g : x ↦ f(x − 1) − 2.
- **Activité 3** (p.127) : f : [1, +∞[ → ℝ, x ↦ x² − 2x − 3 et g : [−4, +∞[ → ℝ, x ↦ √(x + 4) + 1 (le manuel
  imprime ↦ à la place de →) ; repère orthonormé. 1. Tracer C_f et C_g. 2. Montrer que C_f et C_g sont
  symétriques par rapport à la première bissectrice Δ : y = x. Pour tout M(x, y), N = S_Δ(M). a. Coordonnées de N
  en fonction de celles de M. b. Soit M(x, f(x)) où x ≥ 1. Vérifier que N est un point de C_g. c. Réciproquement,
  soit N(x, g(x)) où x ≥ −4. Vérifier que M est un point de C_f. d. Conclure.
- **Activité 4** (p.127-128) : f : x ↦ √(x² − x − 6), C sa courbe, repère orthogonal. 1. Ensemble de définition.
  2. Etudier f. 3. a. Dérivabilité à gauche en −2 et à droite en 3. b. En déduire que C admet deux demi-tangentes
  verticales que l'on précisera. 4. a. Forme canonique de x² − x − 6. b. Déterminer alors
  lim_{x→+∞} (f(x) − x + 1/2) et lim_{x→−∞} (f(x) + x − 1/2). c. En déduire que C admet une asymptote oblique au
  voisinage de +∞ et une autre au voisinage de −∞. 5. Tracer C et ses deux asymptotes. 6. En déduire la
  représentation graphique de g : x ↦ f(|x|).
  _Complément : D = ]−∞, −2] ∪ [3, +∞[ ; asymptotes y = x − 1/2 (+∞), y = −x + 1/2 (−∞)._
- **Activité 5** (p.128) : f : x ↦ √(x² − 4x + 5), C sa courbe, repère orthogonal. 1. Ensemble de définition.
  2. Etudier f. 3. Montrer que Δ : x = 2 est un axe de symétrie de C. 4. a. Forme canonique de x² − 4x + 5.
  b. lim_{x→+∞} (f(x) − x + 2) et lim_{x→−∞} (f(x) + x − 2). c. En déduire une asymptote oblique D au voisinage de
  +∞ et une autre D′ au voisinage de −∞. d. Vérifier que D et D′ sont symétriques par rapport à Δ. 5. Tracer C, D
  et D′.
- **Activité 6** (p.128) : f : x ↦ √(1 − x²), C sa courbe. 1. Ensemble de définition. 2. Etudier f. 3. a. Dérivabilité à
  droite en −1 et à gauche en 1. b. En déduire que C admet deux demi-tangentes verticales que l'on précisera.
  4. Tracer C. 5. En déduire la représentation graphique de g : x ↦ √(−x² − 2x).
  _Complément : g(x) = f(x + 1), translation de vecteur −i⃗._
- **Activité 7** (p.128) : sur [0, 1], f(x) = √(8x + 4), g(x) = 2 + 2x − x², h(x) = 2 + 2x − x² + x³. 1. Etudier f, g et h.
  2. Montrer que g(x) ≤ f(x) ≤ h(x), x ∈ [0, 1]. 3. Tracer C_f, C_g et C_h. 4. Déterminer une valeur approchée à
  10⁻¹⁸ près de √4.000008. _Complément : x = 10⁻⁶, h − g = 10⁻¹⁸ ; valeur g(10⁻⁶) = 2,000001999999._

### Cours : résultats à retenir (VERBATIM)

> **Encadré, axe de symétrie** (p.120), préparé par l'activité 1 : « Le plan est muni d'un repère orthogonal
> (O, i⃗, j⃗). Soit f une fonction définie sur un ensemble D de courbe représentative C et Δ la droite
> d'équation x = a. La droite Δ est un axe de symétrie de C, si et seulement si, pour tout x appartenant à D,
> 2a – x appartient à D et f(2a – x) = f(x). »

> **Encadré, centre de symétrie** (p.120), préparé par l'activité 2 : « Le plan est muni d'un repère orthogonal
> (O, i⃗, j⃗). Soit f une fonction définie sur un ensemble D de courbe représentative C et O' le point de
> coordonnées (a, b). Le point O' est un centre de symétrie de C, si et seulement si, pour tout x appartenant à
> D, 2a – x appartient à D et f(2a – x) = 2b – f(x). »

> **Théorème** (p.122), après l'activité 4 (faite pour xⁿ ; cas général non démontré) : « Soit f une fonction
> polynôme de degré n, n ≥ 2. Alors f(x)/x tend vers l'infini quand x tend vers l'infini. On dit que la courbe
> représentative C de f dans un repère (O, i⃗, j⃗) admet une branche parabolique de direction (O, j⃗), au
> voisinage de l'infini. »

> **Encadré, plan d'étude** (p.122) : « Pour l'étude et la représentation graphique d'une fonction f :
> • Déterminer son ensemble de définition D. Il est parfois possible de réduire l'ensemble d'étude de f à une
> partie de D, c'est le cas par exemple, si f est paire ou impaire, il suffirait d'étudier f pour les réels
> positifs de D.
> • Etudier la continuité et la dérivabilité de f et déterminer sa fonction dérivée ainsi que son signe.
> • Dresser alors le tableau de variation de f en effectuant les études de limites nécessaires.
> • Tracer la courbe représentative C de f dans un repère (O, i⃗, j⃗) en étudiant éventuellement les asymptotes ou
> les branches paraboliques. »

> **Théorème** (p.127), démontré dans l'activité 1 de la partie 4 : « Soit la fonction f : x ↦ √(ax + b), a ≠ 0.
> Alors f(x)/x tend vers zéro quand x tend vers l'infini. On dit que la courbe représentative C de f dans un
> repère (O, i⃗, j⃗) admet une branche parabolique de direction (O, i⃗) au voisinage de l'infini. »

Aucun autre encadré. Les courbes associées (−f, |f|, f + k, x ↦ f(x + a), f(−x), f(|x|), f(−|x|)) sont utilisées
dans les activités, sans règle encadrée dans ce chapitre.

### Exercices résolus

Aucun dans ce chapitre.

### Mobiliser ses compétences (p.130)

- **Situation 1, La cubique d'Agnesi** : O et A tels que OA = 4, 𝒞 le cercle de diamètre [OA], N un point de 𝒞
  distinct de O. La tangente à 𝒞 en A coupe la droite (ON) en P. La parallèle à (AP) passant par N et la
  perpendiculaire à (AP) passant par P se coupent en M. Construire 𝒞′, ensemble des points M lorsque N varie
  sur 𝒞 (figure F8). Repère orthonormé tel que OA⃗ = 4j⃗.
  1. a. Équation de 𝒞. b. t est l'abscisse de N, (x, y) les coordonnées de M. Montrer que 4t = xy.
     c. En déduire que y = 64/(x² + 16).
  2. f(x) = 64/(x² + 16) sur ℝ. a. Etudier f. b. Tracer la courbe 𝒞′ et le cercle 𝒞.
  « 𝒞′ est appelée, la cubique d'Agnesi, au nom d'une mathématicienne italienne (1718-1799). »
  _Complément : 𝒞 : x² + (y − 2)² = 4._
- **Situation 2, courbe asymptote** : f : x ↦ √(x² + 3), g : x ↦ (4x + 2)/(6x − 3), courbes C_f et C_g.
  1. a. Ensemble de définition de f. b. Vérifier que f est paire. c. Etudier f sur [0, +∞[. d. Calculer
     lim_{x→+∞} (f(x) − x) et en déduire que C_f admet une asymptote au voisinage de +∞ que l'on précisera.
  2. a. Ensemble de définition de g. b. Déterminer a et b tels que g(x) = a + b/(6x − 3) : calculer
     lim_{x→1/2} (6x − 3)g(x), en déduire b ; calculer lim_{x→+∞} g(x), en déduire a. c. Etudier g.
  3. Tracer C_f et C_g.
  4. a. Vérifier graphiquement que f(x) = g(x) admet une seule solution que l'on note α. b. Donner une valeur
     approchée de α à 0.1 près.
  5. Représenter h définie sur ]1/2, +∞[ par h(x) = (4x + 2)/(6x − 3) si x ∈ ]1/2, α], √(x² + 3) si x > α.
  _Complément : a = 2/3, b = 4 ; α = 1 exactement (f(1) = g(1) = 2)._

### QCM (p.129) : « Cocher la réponse exacte. » (réponses : complément du lecteur)

1. La courbe de f : x ↦ 1/(x + 2) + 1/(x − 2) admet pour centre de symétrie le point : ☐ O(0, 0) ☐ A(−2, 0)
   ☐ B(2, 0). **→ O(0, 0)** (f est impaire).
2. Repère orthogonal. La courbe de f : x ↦ x²(1 − x)² admet pour axe de symétrie la droite d'équation : ☐ x = 0
   ☐ x = 1/2 ☐ x = 1. **→ x = 1/2.**
3. La courbe représentative de f : x ↦ x⁴ − 2x² + 15 est : ☐ (courbe non symétrique, qui part du haut à gauche,
   descend puis remonte à un maximum à droite et redescend) ☐ (courbe en « M », deux maximums symétriques,
   branches vers le bas) ☐ (courbe en « W », deux minimums symétriques au-dessus de l'axe, maximum local en 0,
   branches vers le haut). **→ la troisième.**
4. f : x ↦ (3x² − 5x + 3)/(x − 1) et a, b, c tels que f(x) = ax + b + c/(x − 1), x ≠ 1 : ☐ a = 3 ☐ c = −1 ☐ a = 0.
   **→ a = 3** (b = −2, c = 1).
5. f définie sur [0, +∞[ par f(x) = √(4 + x²), D : y = x. La courbe de f : ☐ est au dessus de D ☐ est en dessous de
   D ☐ coupe D. **→ est au dessus de D.**

### Vrai ou faux (p.129) : « Répondre par vrai ou faux en justifiant la réponse. »

f est une fonction définie sur un ensemble D, C sa courbe dans un repère orthogonal. (Réponses : complément du
lecteur.)

1. Si f(2a − x) = f(x) alors la droite d'équation x = a est un axe de symétrie de C. **Vrai**, si l'on comprend
   « pour tout x de D, 2a − x ∈ D et… » (le manuel omet cette quantification).
2. Si f est impaire alors la courbe de x ↦ f(1 + x) admet un centre de symétrie. **Vrai** : (−1, 0).
3. Si f est paire alors la courbe de x ↦ f(1 + x) admet un axe de symétrie. **Vrai** : x = −1.
4. La représentation graphique de x ↦ |f(x)| s'obtient par une translation de C. **Faux.**
5. La représentation graphique de x ↦ f(|x|) s'obtient par une translation de C. **Faux.**

### Exercices et problèmes (p.131-134) : 20 exercices

- **Ex. 1** (p.131) : f(x) = x² + x + 1, g(x) = −x² − 2x + 3, repère orthonormé. m réel, D_m : x = m coupe C_f et C_g
  en M et N. 1. Position relative de C_f et C_g. 2. Ensemble C des milieux I des segments [MN], lorsque m varie
  dans ℝ. 3. Tracer C_f, C_g et C.
- **Ex. 2** (p.131) : f : x ↦ |x² − 4| − |x − 2|. 1. Etudier f. 2. Dérivabilité en −2 et en 2. 3. Tracer C. 4. Discuter
  graphiquement suivant le réel m les solutions de f(x) = m.
- **Ex. 3** (p.131) : 1. Tracer dans un même repère orthonormé f : x ↦ x² − 1, g : x ↦ x² + x + 1 et h : x ↦ 2x + 1. Soit
  x > 1. 2. Montrer qu'on peut construire un triangle ABC tel que AB = h(x), AC = g(x) et BC = f(x). 3. En
  utilisant la formule d'El Kashi : AC² = BA² + BC² − 2BA.BC.cos ABĈ, montrer que l'angle ABĈ est indépendant
  du réel x. 4. Le triangle ABC peut-il être isocèle ?
  _Complément : cos ABĈ = −1/2 ; isocèle en B pour x = 1 + √3._
- **Ex. 4** (p.131) : f(x) = −x³ + 3x + 1 sur ℝ. 1. Etudier f et tracer C. 2. a. Montrer que f(x) = 0 admet exactement
  trois solutions. b. Valeur approchée à 0.1 près de chacune.
- **Ex. 5** (p.131) : f(x) = −(1/3)x³ + x² + 1/3 sur ℝ. 1. Etudier f. 2. a. Montrer que I(1, 1) est un centre de symétrie de
  C. b. Équation de la tangente T à C en I. c. Position de C par rapport à T. 3. Tracer C et T. 4. Tracer les
  représentations graphiques de g : x ↦ f(x) + 1 et h : x ↦ f(x + 1).
- **Ex. 6** (p.131) : f : x ↦ x³ − 4x² − 2x + 15, g : x ↦ −x² + 2x + 3. 1. Etudier f. 2. a. Vérifier que
  x³ − 3x² − 4x + 12 = (x − 2)(x² − x − 6). b. Position relative de C_f et C_g. 3. Tracer C_f et C_g.
- **Ex. 7** (p.131) : f : x ↦ x⁴ + 2x² − 3, g : x ↦ x³ − x. 1. Etudier f. 2. Etudier g. 3. a. Vérifier que pour tout réel x,
  x⁴ − x³ + 2x² + x − 3 = (x² − 1)(x² − x + 3). b. Position relative de C_f et C_g. 4. Tracer C_f et C_g.
- **Ex. 8** (p.131) : f définie sur [0, 4] par : f(x + 2) = f(x) pour tout x ∈ [0, 2] ; f(x) = x⁴ + ax² pour tout
  x ∈ [0, 2[ ; f est continue à gauche en 2. 1. a. Déterminer f(2). b. Déterminer a. 2. f₁ restriction de f à
  [0, 2] : étudier f₁ et tracer sa courbe C₁. 3. f₂ restriction de f à [2, 4], courbe C₂. a. Montrer que C₂ est
  l'image de C₁ par une translation que l'on précisera. b. Tracer alors la courbe de f.
  _Complément : f(2) = f(0) = 0, a = −4, translation de vecteur 2i⃗._
- **Ex. 9** (p.132) : f(x) = (−2x + 5)/(x + 3) sur ℝ \ {−3}. 1. Déterminer a et b tels que f(x) = a + b/(x + 3), x ≠ −3 :
  a. lim_{x→−3} (x + 3)f(x), déduire b ; b. lim_{x→+∞} f(x), en déduire a. 2. Etudier f et tracer C. 3. En déduire la
  représentation graphique de g : x ↦ f(−x). 4. Tableau de variation de k : x ↦ f(|x|). _Complément : a = −2, b = 11._
- **Ex. 10** (p.132) : f(x) = (−2x² + x + 2)/(x − 1) sur ℝ \ {1}, repère orthogonal. 1. Déterminer a, b, c tels que
  f(x) = ax + b + c/(x − 1), x ≠ 1 : a. déterminer lim_{x→+∞} f(x) [sic, pour f(x)/x], en déduire a ; b. déterminer
  c ; c. calculer f(0), en déduire b. 2. Etudier f. 3. a. Montrer que C admet une asymptote au voisinage de +∞
  (respectivement −∞) d'équation y = −2x − 1. b. Position relative de C et de D [sic : D, non nommée, est cette
  asymptote]. 4. Tracer C et D. 5. a. Représenter |f|. b. Dresser son tableau de variation.
  _Complément : a = −2, b = −1, c = 1._
- **Ex. 11** (p.132) : f(x) = (x² − 2x − 2)/(x + 2) sur ℝ \ {−2}, repère orthogonal. 1. Déterminer a, b, c tels que
  f(x) = ax + b + c/(x + 2), x ≠ −2 : a. lim_{x→+∞} f(x) [sic, pour f(x)/x], en déduire a ; b. c ; c. f(0), en déduire b.
  2. Etudier f. 3. a. Montrer que C admet une asymptote au voisinage de +∞ (respectivement −∞) d'équation
  y = x − 4. b. Position relative de C et de D. 4. Vérifier que C admet une asymptote verticale D′ dont on
  déterminera une équation. 5. Montrer que le point d'intersection de D et D′ est un centre de symétrie de C.
  6. Tracer C, D et D′. _Complément : a = 1, b = −4, c = 6 ; centre (−2, −6)._
- **Ex. 12** (p.132) : f(x) = (−x² − 3x + 2)/(x² + 4x) sur ℝ \ {0, −4}, repère orthogonal. 1. Déterminer a, b, c tels que
  f(x) = a + b/x + c/(x + 4) pour tout x différent de 0 et de −4 : a. lim_{x→−4} (x + 4)f(x), en déduire c ;
  b. lim_{x→0} xf(x), en déduire b ; c. lim_{x→+∞} f(x), en déduire a. 2. Etudier f. 3. Tracer C. 4. Discuter suivant m
  le nombre de points d'intersection de C avec la droite y = m. 5. a. Représenter g : x ↦ f(−|x|). b. En déduire
  son tableau de variation. _Complément : a = −1, b = 1/2, c = 1/2 ; un point si m = −1, deux sinon._
- **Ex. 13** (p.132) : f : x ↦ (−2x + 1)/(x² − x + 1). 1. Ensemble de définition. 2. Etudier f. 3. I point de C d'abscisse
  1/2. a. Montrer que I est un centre de symétrie de C. b. Équation de la tangente T à C en I. c. Position relative
  de T et de C. 4. Tracer C et T. 5. Représenter g : x ↦ f(x + 1) − 3. _Complément : T : y = −(8/3)(x − 1/2)._
- **Ex. 14** (p.133) : f : x ↦ (x − 3)²/(x − 2). 1. Etudier f et tracer C. m réel, D_m : y = mx. 2. a. Existence et nombre de
  solutions de f(x) = mx. b. Vérifier graphiquement. M et N, lorsqu'ils existent, sont les points d'intersection
  de C et de D_m, K le milieu de [MN]. 3. a. Coordonnées de K en fonction de m. b. Montrer que les coordonnées
  de K vérifient une équation indépendante de m. c. Que décrit alors K lorsque m varie ?
  _Complément : Δ/4 = m(m + 3) ; x_K = (3 − m)/(1 − m) ; y = (x² − 3x)/(x − 1)._
- **Ex. 15** (p.133) : f : x ↦ √(−x + 3). 1. Ensemble de définition. 2. Etudier f. 3. a. Dérivabilité à gauche en 3. b. En
  déduire que C admet une demi-tangente verticale T au point d'abscisse 3. 4. Tracer C et T. 5. a. En déduire la
  représentation graphique de g : x ↦ f(|x|). b. Tableau de variation de g.
- **Ex. 16** (p.133) : f : x ↦ √(−x² + 5x − 4), repère orthogonal. 1. Ensemble de définition. 2. Etudier f.
  3. a. Dérivabilité à droite en 1 et à gauche en 4. b. En déduire deux demi-tangentes verticales que l'on
  précisera. 4. Montrer que Δ : x = 5/2 est un axe de symétrie de C. 5. Tracer C.
- **Ex. 17** (p.133) : f : x ↦ √(4 + x²), repère orthogonal. 1. Ensemble de définition. 2. Etudier f. 3. a. Déterminer
  lim_{x→+∞} (f(x) − x) et lim_{x→−∞} (f(x) + x). b. En déduire que C admet une asymptote D au voisinage de +∞ et une
  autre D′ au voisinage de −∞. c. Vérifier que D et D′ sont symétriques par rapport à l'axe des ordonnées.
  4. Tracer C, D et D′. 5. En déduire la représentation graphique de g : x ↦ √(x² − 4x + 8).
- **Ex. 18** (p.133) : sur [0, 2], f(x) = √(−x² + 4x + 4), g(x) = 2 + x − ½x², h(x) = 2 + x − ½x² + ¼x³. 1. Etudier f, g et h.
  2. Montrer que g(x) ≤ f(x) ≤ h(x), x ∈ [0, 2]. 3. Tracer C_f, C_g et C_h. 4. Valeur approchée à 10⁻¹² près de
  √4.00039999. _Complément : x = 10⁻⁴, h − g = 2,5·10⁻¹³ ; g(10⁻⁴) = 2,000099995._
- **Ex. 19** (p.133) : f : x ↦ 1 − √(x² + x), repère orthogonal. 1. Ensemble de définition. 2. Etudier f. 3. a. Dérivabilité à
  droite en 0 et à gauche en −1. b. En déduire deux demi-tangentes verticales que l'on précisera. 4. Montrer que
  Δ : x = −1/2 est un axe de symétrie de C. 5. Montrer que D : y = −x + 1/2 est une asymptote à C au voisinage de
  +∞. 6. Tracer C, Δ et D.
- **Ex. 20** (p.134) : f(x) = √(x² − 3x − 4), g = −f, repère orthogonal. 1. Etudier f. 2. a. Dérivabilité à gauche en −1 et à
  droite en 4. b. En déduire deux demi-tangentes verticales que l'on précisera. 3. a. Forme canonique de
  x² − 3x − 4. b. lim_{x→+∞} (f(x) − x + 3/2) et lim_{x→−∞} (f(x) + x − 3/2). c. En déduire une asymptote oblique au
  voisinage de +∞ et une autre au voisinage de −∞. 4. a. Tracer C_f et C_g. b. Vérifier que C_f ∪ C_g a pour
  équation x² − y² − 3x − 4 = 0. 5. u⃗ = i⃗ − j⃗, v⃗ = i⃗ + j⃗, O′(3/2, 0). On cherche une équation de C_f ∪ C_g dans
  (O′, u⃗, v⃗). M a pour coordonnées (x, y) dans (O, i⃗, j⃗) et (X, Y) dans (O′, u⃗, v⃗). a. Exprimer x et y en
  fonction de X et Y. b. En déduire que M ∈ C_f ∪ C_g, si et seulement si, Y = 25/(16X). c. Conclure.
  _Complément : x = X + Y + 3/2, y = −X + Y ; C_f ∪ C_g est une hyperbole._

### Avec l'ordinateur (p.134)

Repère orthonormé, A(0, 2). À tout réel x on associe B, point de (O, i⃗) d'abscisse x. Le cercle de centre B et
passant par A coupe l'axe des abscisses en deux points ; E est celui d'abscisse inférieure à celle de B. Étudier
avec CABRI la fonction f qui à tout réel x associe la distance OE. Étapes : 1. montrer les axes, créer A, puis B
« point sur objet » ; 2. cercle C de centre B passant par A ; 3. outil « points sur deux objets » : créer E, puis le
segment [OE] ; 4. mesurer OE (« Distance ou longueur ») ; 5. reporter cette distance sur l'axe des ordonnées
(« Report de mesure ») ; 6. créer M(x, OE) ; 7. déplacer B et conjecturer les positions de M ; 8. créer le lieu des
points M lorsque B varie sur (O, i⃗). Figure : courbe décroissante passant par A(0, 2), se rapprochant de l'axe des
abscisses à droite. _Complément : f(x) = √(x² + 4) − x._

### Math-culture (p.135)

- Le lancement d'un nouveau produit suit une loi logistique : courbe d'abord très ascendante, puis infléchie, qui
  s'aligne enfin sur une asymptote horizontale (électroménager, machine à laver, TV en couleurs, services de
  télécommunications). La fonction logistique appartient à l'arsenal théorique du marketing ; une de ses expressions
  est la « loi de Gompertz » (graphique : abscisses 1 à 31, courbe croissante de 0 vers 1, sans formule).
- Une torche émet un cône de lumière ; dirigé vers un mur avec un certain angle, son « intersection » avec le mur
  est une hyperbole (photo).

### Notations et vocabulaire du manuel

- Repère (O, i⃗, j⃗) ; « repère orthogonal », « repère orthonormé ». Le manuel exige un repère orthogonal pour l'axe
  de symétrie x = a. Axes notés (O, i⃗) et (O, j⃗).
- Courbe représentative : C, C_f, C_g ; cercle : 𝒞. Symétries : S_Δ(M), S_{O′}(M). Ensemble de définition D.
- « f : x ↦ … », fonction dérivée f′, « tableau de variation » (au singulier), « Etudier f », « demi-tangente
  verticale », « dérivabilité à gauche / à droite en a », « forme canonique », « première bissectrice ».
- « branche parabolique de direction (O, j⃗) / (O, i⃗), au voisinage de l'infini » ; « asymptote oblique au voisinage
  de +∞ (respectivement −∞) » ; « position relative ».
- « si et seulement si » entre virgules. Le point décimal est employé pour les approximations (0.5, 0.1, 4.000008).
- Intervalles à crochets : ]−∞, α[, [0, +∞[ ; ℝ \ {2}.

### Figures

- **F1 (p.119, act. 1)** : C_f : point de rebroussement en O, symétrique par rapport à (O, j⃗), positive, croissante à
  droite (type √|x|). C_g : type x³, tangente horizontale en O. C_h : impaire, croissante, tangente verticale en O
  (type racine). C₁ : positive, paire, asymptote verticale x = 0, tend vers l'axe des abscisses. C₂ : impaire,
  négative à gauche, positive à droite, asymptote x = 0. C₃ : parabole de sommet O.
- **F2 (p.119, act. 2)** : quadrillage unité. Courbe de f′ : zéros −4, −1, 2 ; maximum ≈ 5,2 vers x ≈ −2,7 ; f′(0) = −4 ;
  minimum ≈ −5,2 vers x ≈ 0,7. C₁ : parabole de sommet ≈ (−1, −3), passant par (0, −2). C₂ : sur [−5, 3], minimums ≈ −7
  en −4 et 2, maximum ≈ 3,2 en −1, passe par (0, 1), extrémités vers −1. C₃ : minimum 0 vers −2,8, maximum ≈ 6,5 vers
  −0,4, puis décroissante, coupe l'axe vers 0,8.
- **F3 (p.120)** : C à deux branches, asymptotes x = 1 (tiretée, Δ) et y = 2, courbe au-dessus de y = 2, f(0) = 3.
- **F4 (p.120)** : C passe par (0, −1), O′(2, −1), (4, −1) ; maximum ≈ 1,9 vers x ≈ 0,5, minimum ≈ −3,9 vers x ≈ 3,5 ; tangente
  horizontale en O′ ; axes tiretés passant par O′.
- **F5 (p.121)** : P, Δ, A(−1, 1), B(2, 4), M d'abscisse 0,5 ; triangle AMB grisé.
- **F6 (p.121)** : C₁ : zéros −1 (tangence) et 1, C₁(0) = −1. C₂ : décroissante, passe par (0, 3) avec tangente horizontale
  et (1, 0). C₃ : zéros −1, 1, 3, passe par (0, 3).
- **F7 (p.125)** : C₁ : asymptotes x = −1, x = 3, y = 2, zéros −2 et 1. C₂ : asymptotes x = −1, x = 3, y = 0, zéro −1/2.
  C₃ : définie sur ℝ, asymptote y = 1, maximum 4 en −2, passe par (0, 1), minimum ≈ 0,6 vers x = 2. C₄ : asymptotes x = 3,
  y = 2, décroissante sur chaque branche, zéro ≈ −1/2. C₅ : asymptotes x = 0, x = 4, y = 1, zéros 1 et 3, maximum ≈ 0,25
  en 2 sur ]0, 4[. C₆ : asymptotes x = −2, x = 2, y = 1, tangente à l'axe des abscisses en 1, minimum ≈ 0,75 vers x = 4.
- **F8 (p.130)** : cercle de diamètre [OA] (A au-dessus de O, A(0, 4)), tangente horizontale en A, droite (ON) coupant
  cette tangente en P, verticale de P, horizontale de N (tiretée), M à leur intersection.

### Bornes de scope

- ✅ INCLUS : axe et centre de symétrie d'une courbe (critères f(2a − x) = f(x) et f(2a − x) = 2b − f(x)) ; plan d'étude ;
  polynômes de degrés 2, 3, 4 (dont bicarrées) ; rationnelles des types (ax + b)/(cx + d), degré 2 / degré 1, degré 2 /
  degré 2, degré 1 / degré 2, avec décomposition guidée par limites ; √ d'une fonction affine ou d'un trinôme ;
  asymptotes verticales, horizontales, obliques ; branches paraboliques de direction (O, j⃗) (polynômes) et (O, i⃗)
  (√(ax + b)) ; demi-tangentes verticales ; courbes associées ; discussion graphique de f(x) = m ; encadrement d'une
  racine par des polynômes ; changement de repère dans un exercice guidé.
- ⛔ NON traité : composée de fonctions et sa dérivée comme théorème ; fonction réciproque (la symétrie par rapport à
  y = x est vue sur un seul exemple, sans le mot) ; point d'inflexion, dérivée seconde, convexité ; « direction
  asymptotique » ; tableau général de la nature d'une branche infinie ; fonctions trigonométriques (chapitre 8) ;
  logarithme, exponentielle ; le mot « hyperbole » n'apparaît qu'en Math-culture.

### Lecture

- Pages 118 à 135 toutes vues en image ; agrandissements des figures p.119 et p.125.
- **Erreurs imprimées** :
  1. p.126, act. 6 : v(t) = 1 − 5t/(4(t + 1)²) ne correspond pas au taux 5/(4(t + 1)²) et ne s'annule jamais (minimum
     11/16 en t = 1) : les questions 2 et 4 seraient sans réponse. Formule juste : **v(t) = 1 − 5t/(4(t + 1))**.
  2. p.123, act. 8 : « N(E) » pour N(t). De plus N′(t) = 24(3t² + 2t − 5), différent du « taux de croissance »
     imprimé 24(t² + t − 5), qui n'est que le taux moyen entre 0 et t.
  3. p.132, ex. 10 et 11, question 1.a : lim f(x) au lieu de lim f(x)/x ; D employée sans être nommée.
  4. p.124, act. 11 : numérotation commençant à 2. p.127, act. 3 : flèche ↦ au lieu de →. p.126 : « ballon » puis « balle ».
  5. p.129, Vrai-Faux 1 : hypothèse « pour tout x de D, 2a − x ∈ D » omise.
- p.130, situation 2 : α demandé « à 0.1 près » vaut exactement 1.
- Doutes `[?]` : aucun sur les énoncés. Valeurs lues sur les figures marquées ≈.

## 2.8 Chapitre 8 : Fonctions trigonométriques (manuel 222343P00, p.136-155)

**Page de garde (p.136)** : « Les mathématiciens étudient le soleil et la lune et oublient ce qu'ils ont sous les
pieds. » (Diogène).

Plan du manuel : Pour commencer (p.137) ; Cours : 1. Fonctions périodiques (p.138-139) ; 2. Fonctions sinus et
cosinus (2.1 Définition, p.139-141 ; 2.2 Dérivabilité des fonctions sinus et cosinus, p.141-144) ; 3. Fonction
tangente (p.144-146) ; 4. Fonctions x ↦ cos(ωx) ; x ↦ sin(ωx) ; x ↦ cos(ωx + a) ; x ↦ sin(ωx + a) (p.146-148) ;
QCM – Vrai – Faux (p.149) ; Mobiliser ses compétences (p.150) ; Exercices et problèmes (p.151-153) ; Avec
l'ordinateur (p.154) ; Math-culture (p.155).

### Pour commencer (p.137)

- **Activité 1** : repère orthonormé ; f définie sur ℝ avec : pour tout réel x, f(x + 2) = f(x) ; pour tout x de
  [−1, 1[, f(x) = x. Représenter la restriction de f à l'intervalle [−4, 3].
- **Activité 2** : f définie sur ℝ, f(x + 3) = f(x) pour tout réel x ; on donne la courbe de sa restriction à [−1, 2[
  (figure F1). 1. Donner l'expression de f(x) pour x ∈ [−1, 2[. 2. Utiliser le graphique pour représenter la
  restriction de f à [2, 5[. Expliquer le procédé de construction.
  _Complément du lecteur : f(x) = −1 sur [−1 ; −0,5], 2x sur [−0,5 ; 0,5], 1 sur [0,5 ; 1], −2x + 3 sur [1, 2[._
- **Activité 3** : repère orthonormé direct (O, i⃗, j⃗), cercle trigonométrique de centre O ; M est le point du cercle tel
  que (i⃗, OM⃗)^ ≡ x [2π]. 1. Coordonnées cartésiennes de M. 2. Signe de sinx lorsque x ∈ ]−π, π]. 3. Signe de cosx
  lorsque x ∈ ]−π, π].

### Cours : activités

**1. Fonctions périodiques** (p.138)

- **Activité 1** (p.138) : graphique de la tension alternative u(t) (volts) aux bornes d'un générateur, t en secondes
  (figure F2). 1. a. Donner la tension aux instants t = 0, t = 0.015 et t = 0.045. b. La tension est égale à +8.4 v à
  l'instant t = 0.01. Déterminer d'autres instants pour lesquels elle vaut +8.4 v. 2. Fonction u : t ↦ u(t).
  a. Colorer la représentation de chacune des restrictions de u à [0, 0.02[ et [0.02, 0.04[. Que remarque-t-on ?
  b. Donner la tension aux instants t = 0.07 et t = 0.095.
  _Complément : u(0) = −8,4 ; u(0,015) = u(0,045) = 0 ; +8,4 en 0,03 et 0,05 ; u(0,07) = 8,4 ; u(0,095) = 0._
- **Activité 2** (p.138) : f définie sur ℝ, f(x + 2) = f(x) pour tout réel x ; courbe de sa restriction à [0, 2[ : segment
  de (0, 0) à (2, 1), extrémité droite exclue. 1. Déterminer f(x) pour x ∈ [0, 2[. 2. Déterminer f(2006), f(2007),
  f(−1997), f(√5) et f(π). 3. Représenter f sur [2, 4[, [4, 6[, [−2, 0[ et [5, 7[. 4. Donner l'expression de f(x)
  lorsque x ∈ [2, 4[, x ∈ [4, 6[.
  _Complément : f(x) = x/2 ; f(2006) = 0, f(2007) = f(−1997) = 1/2, f(√5) = (√5 − 2)/2, f(π) = (π − 2)/2 ; sur [2, 4[ :
  (x − 2)/2 ; sur [4, 6[ : (x − 4)/2._

**2.1 Définition** (p.139)

- **Activité 1** (p.139-140) : repère orthonormé direct ; x, x′ réels, M et M′ points du cercle trigonométrique tels que
  (i⃗, OM⃗)^ ≡ x [2π] et (i⃗, OM′⃗)^ ≡ x′ [2π]. 1. Coordonnées de M et M′. 2. Figure : 0 ≤ x < x′ ≤ π/2. Comparer cosx et
  cosx′, en déduire le sens de variation de cosinus sur [0, π/2] ; de même pour sinus. 3. Figure : π/2 ≤ x < x′ ≤ π.
  a. Comparer cosx et cosx′, en déduire le sens de variation de cosinus sur [π/2, π]. b. Comparer sin x et sin x′, en
  déduire le sens de variation de la fonction cosinus [sic, pour sinus] sur [π/2, π].
  → tableaux de variation et courbes (p.140).
- **Activité 2** (p.141) : repère orthonormé ; C, C₁, C₂ courbes de x ↦ sinx ; x ↦ |sinx| ; x ↦ sin|x|. 1. Tracer C.
  2. Déduire C₁ et C₂ de C, expliquer à chaque fois le procédé de construction.
- **Activité 3** (p.141) : courbe C de f : x ↦ sin(x + 1) (tracée entre −10 et environ 8). 1. Expliquer comment tracer la
  courbe de f à partir de celle de sin. 2. Même procédé pour g : x ↦ cos(x + 2) à partir de cos.

**2.2 Dérivabilité des fonctions sinus et cosinus** (p.141)

- **Activité 1** (p.141-142) : repère orthonormé direct, x ∈ ]0, π/2[ ; A et B points du cercle trigonométrique tels que
  (OA⃗, OB⃗)^ ≡ x [2π] ; H projeté orthogonal de B sur (OA). 1. a. Montrer que l'aire du triangle OAB vaut (sinx)/2 et
  que l'aire du secteur OAB vaut x/2. b. En déduire que sinx < x, pour tout réel x de ]0, π/2[. 2. Montrer que
  sinx ≤ x, pour tout réel x ≥ 0. 3. Continuité de sinus en 0 : a. montrer que |sin x| ≤ |x| pour tout x de
  ]−π/2, π/2[ ; b. utiliser la continuité de x ↦ |x| en 0. 4. a. Montrer que pour tout x de ]−π/2, π/2[,
  cosx = √(1 − sin²x). b. En déduire que cosinus est continue en 0.
- **Activité 2** (p.142) : x ∈ ]0, π/2[, A et B points du cercle trigonométrique, (OA⃗, OB⃗)^ ≡ x [2π] ; C est
  l'intersection de la tangente au cercle en A avec la droite (OB). 1. Montrer que l'aire de OAC vaut sinx/(2cosx).
  2. a. En comparant les aires des triangles OAB, OAC et du secteur OAB, montrer que sinx ≤ x ≤ sinx/cosx, pour tout
  x de [0, π/2[. b. En déduire que cos x < (sinx)/x < 1, pour tout x de ]0, π/2]. c. Montrer alors que
  cos x < (sinx)/x < 1, pour tout x de ]−π/2, 0[. 3. a. Montrer que |(sinx)/x − 1| ≤ |cosx − 1|, pour tout réel non nul
  x de ]−π/2, π/2[. b. En déduire que lim_{x→0} (sinx)/x = 1.
- **Activité 3** (p.142) : 1. Vérifier que (1 − cosx)/x = x · (sin²x)/x² · 1/(1 + cosx), pour tout x non nul de
  ]−π/2, π/2[. 2. En déduire que lim_{x→0} (1 − cos x)/x = 0 et lim_{x→0} (1 − cos x)/x² = 1/2.
- **Activité 4** (p.143) : dérivabilité de sinus et cosinus sur ℝ. 1. a et h réels, h ≠ 0. a. Montrer que
  (sin(a + h) − sina)/h = sina·(cosh − 1)/h + cosa·(sinh)/h. b. Calculer la limite quand h → 0. c. En déduire que sinus
  est dérivable sur ℝ et que (sin)′(x) = cos x. 2. a. Montrer que
  (cos(a + h) − cosa)/h = cosa·(cosh − 1)/h − sina·(sinh)/h. b. Limite quand h → 0. c. En déduire que cosinus est
  dérivable sur ℝ et que (cos)′(x) = −sin x. (« cosh », « sinh » = cos h, sin h.)
- **Activité 5** (p.143) : approximation affine 1. de sin h pour h voisin de zéro ; 2. de cos h pour h voisin de zéro ;
  3. de sin(0.001), cos(0.001), sin(−0.002). _Complément : sin h ≈ h, cos h ≈ 1 ; 0,001 ; 1 ; −0,002._
- **Activité 6** (p.143) : justifier la dérivabilité sur ℝ et calculer f′(x) : 1. sinx cosx ; 2. cos²x ; 3. 1 − 2sin²x ;
  4. cos(x − π/3) ; 5. cosx cos(x + 2) ; 6. sin³(x + a), a ∈ ℝ.
- **Activité 7** (p.143-144) : calculer la limite de f en x₀ en utilisant le nombre dérivé en x₀ d'une fonction que l'on
  déterminera : 1. (sinx − 0.5)/(x − π/6), x₀ = π/6 ; 2. (cosx − 0.5)/(x − π/3), x₀ = π/3 ;
  3. (cos(x − π/4) − 1)/(x − π/4), x₀ = π/4. _Complément : √3/2 ; −√3/2 ; 0._
- **Activité 8** (p.144) : x ∈ ]0, π[ ; A et B points du cercle trigonométrique, (OA⃗, OB⃗)^ ≡ x [2π] ; partie colorée :
  segment circulaire entre la corde [AB] et l'arc (figure F5). 1. Déterminer l'aire de la partie colorée.
  2. Déterminer la valeur de x en laquelle cette aire est maximale. **[Énoncé défectueux, voir « Lecture » : l'aire
  (x − sinx)/2 est strictement croissante sur ]0, π[, sans maximum.]**
- **Activité 9** (p.144) : θ ∈ ]0, π/2[ ; trapèze de petite base a et de côtés obliques a, θ étant l'angle entre la
  grande base et un côté oblique (figure F6). f(θ) est l'aire. 1. Montrer que f(θ) = a²cosθ·sinθ + a²sinθ. 2. Calculer
  f′(θ) et vérifier que f′(θ) = 2a²(cosθ + 1)(cosθ − 1/2). 3. Valeur de θ en laquelle l'aire est maximale.
  _Complément : θ = π/3._

**3. Fonction tangente** (p.144)

- **Activité 1** (p.144) : repère orthonormé ; tan : x ↦ sinx/cosx. 1. Montrer que tan est impaire et périodique, de
  période π. 2. Montrer que tan est dérivable sur ]−π/2, π/2[ et calculer (tan)′(x). 3. Limites de tan aux bornes de
  ]−π/2, π/2[. 4. Tableau de variation sur ]−π/2, π/2[. 5. Tracer la courbe sur ]−π/2, π/2[ et préciser ses asymptotes.
- **Activité 2** (p.145) : calculer lim_{x→0} (tanx)/x ; lim_{x→π/4} (tanx − 1)/(x − π/4) ; lim_{x→0} (tan²x)/x ;
  lim_{x→0} (tanx)/x³. _Complément : 1 ; 2 ; 0 ; +∞._
- **Activité 3** (p.146) : repère orthonormé direct, x ∈ [0, π/3] ; A et B points du cercle trigonométrique,
  (OA⃗, OB⃗)^ ≡ 2x [2π] ; (AT) et (BT) tangentes au cercle (figure F7). 1. Aire S(x) du secteur AOB. 2. Aire du
  quadrilatère OBTA. 3. En déduire l'aire C(x) de la partie colorée. 4. Comparer C(x) et S(x).
  _Complément : S(x) = x, aire OBTA = tanx, C(x) = tanx − x ; C(x) ≤ S(x) sur [0, π/3]._
- **Activité 4** (p.146) : courbe de f : x ↦ tan²x − 1 donnée. 1. Montrer que f est périodique et en donner une période.
  2. Coordonnées des points d'intersection éventuels de la courbe et de l'axe des abscisses. 3. Résoudre dans
  ]−3π/2, 5π/4[ l'inéquation 0 ≤ tan²x − 1.
  _Complément : période π ; points (π/4 + kπ/2, 0) ; solutions ]−3π/2, −5π/4] ∪ [−3π/4, −π/2[ ∪ ]−π/2, −π/4] ∪
  [π/4, π/2[ ∪ ]π/2, 3π/4]._

**4. Fonctions x ↦ cos(ωx) ; x ↦ sin(ωx) ; x ↦ cos(ωx + a) ; x ↦ sin(ωx + a)** (p.146)

- **Activité 1** (p.146) : f : x ↦ cos 2x et g : x ↦ sin 2x. 1. Signe de cos(2x) et sin(2x) pour x ∈ [0, π/2]. 2. [a.]
  Montrer que f est dérivable sur ℝ et déterminer sa fonction dérivée. b. Montrer que f est périodique, de période
  π. c. Parité de f. d. Variations de f sur [−π/2, π/2[. e. Représenter, repère orthonormé, la restriction de f à
  [−π, π[. 3. Reprendre la question 2 pour g.
- **Activité 2** (p.147) : f : x ↦ cos(2x − π/3), g : x ↦ sin(2x − π/4). 1. a. Une période de f. b. Etudier et représenter f.
  c. Déterminer x pour que f(x) ≤ 0. 2. Mêmes questions pour g.
- **Activité 3** (p.147) : courbe C de f : x ↦ sin(2x + φ), maximum 1 en x = 0, premier zéro positif π/4. 1. Montrer que f
  est périodique et en donner une période. 2. Utiliser le graphique pour déterminer une valeur possible de φ.
  _Complément : π ; φ = π/2._
- **Activité 4** (p.147) : ω, φ réels, ω ≠ 0 ; U(t) = U_m sin(ωt + φ), U_m tension maximale en volt, t en seconde.
  1. Justifier par le calcul que U est périodique de période T = 2π/ω. 2. Oscillogramme (figure F9) ; unités :
  abscisses 2ms/div, ordonnées 0,5 V/div. Déterminer à l'aide du graphique des valeurs possibles de T, ω, φ et U_m.
  _Complément : 2 divisions par période, donc T = 4 ms, ω = 500π rad/s, U_m = 1 V, φ = π/2 (en lisant 1, 2, 3, 4
  comme des divisions)._
- **Activité 5** (p.148) : C, C′, C″ courbes de f : x ↦ sinx, g : x ↦ sin(2x) et h = f + g (figure F10). 1. Montrer que h est
  périodique et déterminer une période. 2. Résoudre graphiquement, dans [0, 2π], h(x) = 0. 3. En déduire les solutions
  dans ℝ de sinx = −2 sinx cosx.
  _Complément : 2π ; {0, 2π/3, π, 4π/3, 2π} ; x = kπ ou x = ±2π/3 + 2kπ, k ∈ ℤ._

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.139) : « Soit f une fonction définie sur une partie D de ℝ et T un réel non nul. On dit que f est
> périodique de période T, si pour tout x ∈ D, (x + T) appartient à D et f(x + T) = f(x). »

> **Encadré** (p.139) : « Soit f une fonction définie sur D, périodique, de période T et g la restriction de f à un
> intervalle [a, a + |T| ]. La courbe représentative de f se déduit à partir de celle de g par translation de vecteur
> kT i⃗, où k appartient à ℤ. » (Figure : M d'abscisse a ↦ N d'abscisse a + T par T·i⃗ ; P d'abscisse b ↦ Q d'abscisse
> b + 2T par 2T·i⃗.)

> **Définition** (p.139) : « Le plan est muni d'un repère orthonormé direct. Soit x un réel et M le point du cercle
> trigonométrique de coordonnées (cosx, sinx). La fonction sinus est la fonction périodique, de période 2π, qui au réel
> x associe le réel sinx. On la note sin : x ↦ sinx. La fonction cosinus est la fonction périodique, de période 2π, qui
> au réel x associe le réel cosx. On la note cos : x ↦ cosx. »

> **Texte et tableau** (p.140, hors encadré) : « La fonction sinus est impaire et ses variations sur l'intervalle
> [–π, π] sont »
>
> | x | −π | | −π/2 | | 0 | | π/2 | | π |
> |---|---|---|---|---|---|---|---|---|---|
> | sin | 0 | ↘ | −1 | ↗ | 0 | ↗ | 1 | ↘ | 0 |

> **Texte et tableau** (p.140, hors encadré) : « La fonction cosinus est paire et ses variations sur l'intervalle
> [–π, π] sont »
>
> | x | −π | | −π/2 | | 0 | | π/2 | | π |
> |---|---|---|---|---|---|---|---|---|---|
> | cos | −1 | ↗ | 0 | ↗ | 1 | ↘ | 0 | ↘ | 1 [sic, lire −1] |

> **Encadré** (p.141) : « Soit a un réel. Les fonctions, x ↦ sin (x + a) et x ↦ cos (x + a) sont périodiques, de
> période 2π. »

> **Encadré, limites** (p.142), démontrées dans les activités 2 et 3 :
> « lim_{x→0} (sin x)/x = 1 ; lim_{x→0} (1 − cos x)/x = 0 ; lim_{x→0} (1 − cos x)/x² = 1/2 »

> **Théorème** (p.143), démontré dans l'activité 4 : « Les fonctions sinus et cosinus sont dérivables sur ℝ. De plus,
> pour tout x ∈ ℝ, (sin)'(x) = cos x et (cos)'(x) = –sin x. »

> **Définition** (p.145) : « On appelle fonction tangente et on note tan la fonction : x ↦ sinx/cosx. »

> **Encadré** (p.145), préparé par l'activité 1 de la partie 3 : « La fonction tangente est impaire et périodique, de
> période π. La fonction tangente est dérivable pour tout réel x, différent de π/2 + kπ, k ∈ ℤ et on a
> (tan)'(x) = 1 + tan²x, pour tout x différent de π/2 + kπ, k ∈ ℤ. »

> **Tableau** (p.145) : « Ci-dessous le tableau de variation de la fonction tangente sur l'intervalle ]−π/2, π/2[. »
>
> | x | −π/2 | | 0 | | π/2 |
> |---|---|---|---|---|---|
> | (tan)′(x) | ‖ | + | | + | ‖ |
> | tan | ‖ −∞ | ↗ | 0 | ↗ | +∞ ‖ |

> **Encadré** (p.147) : « Soit ω et φ deux réels tels que ω ≠ 0. Les fonctions f : x ↦ sin(ωx + φ) et g : x ↦ cos(ωx +φ)
> sont périodiques, de période 2π/ω. De plus, f et g sont dérivables sur ℝ et on a pour tout réel x,
> f'(x) = ωcos(ωx +φ) et g'(x) = –ω sin(ωx + φ). » (Pas de démonstration imprimée.)

### Exercices résolus

Aucun dans ce chapitre.

### Mobiliser ses compétences (p.150)

- **Situation 1** : 1. Etudier les variations de x ↦ cos x − 2/π sur [0, π/2] et en déduire son signe. 2. Montrer que
  sin x ≥ 2/π [sic, faux en x = 0 ; lire **sin x ≥ (2/π)x**], pour tout réel x de [0, π/2].
- **Situation 2** : courbe de f : x ↦ sinx + x (figure F11). 1. a. Vérifier que pour tout x ∈ ℝ, f(x + 2π) = f(x) + 2π.
  b. Achever la représentation de la restriction de f à [π, 3π] et [−3π, −π]. 2. Résoudre dans ℝ : sinx ≤ −x et
  sinx ≥ −x. 3. a. Déterminer graphiquement les coordonnées des points d'intersection éventuels de la courbe de f et
  de la droite y = x. b. Même question avec la droite y = x − 1.
  _Complément : sinx ≤ −x ⟺ x ≤ 0 ; points (kπ, kπ) ; points (−π/2 + 2kπ, −π/2 + 2kπ − 1)._
- **Situation 3** : repère orthonormé direct. 1. E est l'ensemble des points M(2 cost, sin2t) où t ∈ [0, π/2].
  a. Déterminer et construire les points de E pour t₀ = 0, t₁ = π/4 et t₂ = π/8. b. t ∈ [0, π/2] et M(2 cost, sin2t) :
  déterminer un procédé de construction du point M. 2. f définie sur [−2, 2] par f(x) = x√(1 − x²/4) ; x ∈ [−2, 2] et
  M(x, f(x)). Donner un procédé de construction de M. a. Vérifier que si t ∈ [0, π/2] alors
  sin2t = 2cost√(1 − cos²t). b. Montrer que M(x, y) ∈ E, si et seulement si, y = f(x). c. Conclure.
  _Complément : pour t ∈ [0, π/2], x = 2cost décrit [0, 2] ; 2.b n'est vraie que pour x ∈ [0, 2], la partie [−2, 0]
  s'obtient par imparité de f._

### QCM (p.149) : « Cocher la réponse exacte. » (réponses : complément du lecteur)

1. La courbe de f : x ↦ 2sin(x − π/3), repère orthonormé, admet au point d'abscisse −π/6 une tangente : ☐ horizontale
   ☐ verticale ☐ d'équation y = x + π/6. **→ horizontale** (f′(−π/6) = 2cos(−π/2) = 0).
2. lim_{x→π/4} sin(x − π/4)/(x − π/4) = ☐ 0 ☐ 1 ☐ π/4. **→ 1.**
3. f(x) = cos((π/3)x − 3) sur ℝ. Alors f est périodique, de période ☐ π/3 ☐ −3 ☐ 6. **→ 6.**
4. f(x) = sin(2x − π/2) sur ℝ. C et C′ courbes des restrictions de f à [−π/2, π/2] et [π/2, 3π/2], repère orthonormé.
   C′ est obtenue à partir de C par une translation de vecteur ☐ −πi⃗ ☐ πi⃗ ☐ (π/2)i⃗. **→ πi⃗.**
5. f définie sur ]−π/2, 3π/2[ \ {π/2} par f(x) = tanx. Sa courbe coupe l'axe des abscisses en ☐ deux points ☐ trois
   points ☐ un point. **→ deux points** (0 et π).

### Vrai ou faux (p.149) : « Répondre par vrai ou faux en justifiant la réponse. » (réponses : complément du lecteur)

1. La fonction x ↦ sin(x − 3π) est impaire. **Vrai** (= −sin x).
2. La fonction x ↦ cos(x − 3π) est paire. **Vrai** (= −cos x).
3. Si une fonction est périodique, alors elle est soit paire, soit impaire. **Faux** (x ↦ sin(x + 1)).
4. f définie sur ℝ, périodique, de période π. f(x − π) > 0, si et seulement si, f(x + π) > 0. **Vrai.**
5. f définie sur ℝ, périodique, de période 2π. f admet un minimum en x₀, si et seulement si, f admet un minimum en
   x₀ + 2π. **Vrai.**

### Exercices et problèmes (p.151-153) : 22 exercices

- **Ex. 1** (p.151) : montrer que f est bornée sur ℝ : 1. 5sinx ; 2. sinx − cosx ; 3. cosx sinx − 1.
- **Ex. 2** (p.151) : repère orthonormé ; C₁ et C₂ courbes de f(x) = −3cosx + 2 et g(x) = cosx sur [−π, π]. 1. Tracer C₁ et
  C₂. 2. h(x) = |cosx − 1| + |2cosx − 1| sur [−π, π], courbe C. a. Déterminer l'expression de h(x). b. En déduire C à
  partir de C₁ et C₂. c. Résoudre graphiquement h(x) = 1/2 et h(x) ≥ 7.
  _Complément : h = cosx si cosx ≥ 1/2, h = 2 − 3cosx sinon ; h(x) = 1/2 pour x = ±π/3 ; max h = 5, donc h(x) ≥ 7 n'a
  aucune solution._
- **Ex. 3** (p.151) : limites : lim_{x→0} 1/cos x ; lim_{x→0⁺} 1/sin x ; lim_{x→0⁻} cos(x + 3π/4)/sin x ; lim_{x→0} x³/sin³x ;
  lim_{x→0} sin(−5x)/x ; lim_{x→0} tg(3x)/x ; lim_{x→0} sin(5x)/sin(−4x) ; lim_{x→0} tg(−3x)/sin(2x).
  _Complément : 1 ; +∞ ; +∞ ; 1 ; −5 ; 3 ; −5/4 ; −3/2._ (Le manuel écrit « tg » ici, « tan » ailleurs.)
- **Ex. 4** (p.151) : dérivées de f(x) = 2 sinx ; g(x) = (3cosx + 5)/2 ; h(x) = sinx + cosx ; s(x) = 1/(cosx + 2) ;
  v(x) = x cosx ; t(x) = sinx cosx ; w(x) = sin²x ; r(x) = −3sin(−2x + π/4) ; j(x) = cos(−3x − π/3).
- **Ex. 5** (p.151) : f : [x] ↦ cos³x − sin³x. 1. Ensemble de définition. 2. Dérivabilité et dérivée. 3. Approximation
  affine de f(π/3) [sic : π/3 est une valeur exacte ; l'accroissement n'est pas donné].
- **Ex. 6** (p.151) : f : [x] ↦ cosx − 1/x. 1. Ensemble de définition. 2. Dérivabilité et dérivée. 3. Approximation affine de
  f(1.00001).
- **Ex. 7** (p.151) : f : x ↦ √(sin²x + 1). 1. Ensemble de définition. 2. Dérivabilité et dérivée. 3. Approximation affine de
  f(π/6) et f(10⁻⁴).
- **Ex. 8** (p.151) : f : x ↦ 1/tanx. 1. Ensemble de définition. 2. Dérivabilité et dérivée. 3. Approximation affine de f(π/4).
- **Ex. 9** (p.151) : repère orthonormé, C courbe de f(x) = sinx sur [0, 2π], a réel. 1. Équation de la tangente T à C au
  point d'abscisse a. 2. Etudier suivant les valeurs du réel a, la position de C et T.
- **Ex. 10** (p.151) : C et C′ courbes de sin et −sin, repère orthonormé. 1. Ensemble E des points d'intersection de C et
  C′. 2. M ∈ E d'abscisse x. Montrer que les tangentes en M à C et C′ sont perpendiculaires.
- **Ex. 11** (p.152) : f(x) = −3sin(2x + 2π/3) sur ℝ. 1. Montrer que f est périodique et préciser une période. 2. Calculer
  f′(x) et résoudre dans [0, π] f′(x) = 0. 3. Variations sur [0, π]. 4. Représenter, repère orthonormé, la restriction
  de f à [−π, 2π]. 5. Déterminer graphiquement, suivant les valeurs du réel k, le nombre de solutions sur [−π, 2π] de
  f(x) = k. _Complément : f′(x) = 0 pour x = 5π/12 (maximum 3) et x = 11π/12 (minimum −3)._
- **Ex. 12** (p.152) : f : x ↦ cos²x − 1. 1. Montrer que f est périodique et préciser une période. 2. Etudier et représenter
  f sur un intervalle période.
- **Ex. 13** (p.152) : mêmes questions pour f : x ↦ −(3/2)sin2x.
- **Ex. 14** (p.152) : mêmes questions pour f : x ↦ 2cos(−3x + π/2).
- **Ex. 15** (p.152) : f : x ↦ tanx + sin4x. 1. Ensemble de définition. 1. [sic] Montrer que f est périodique et préciser une
  période. 2. Etudier et représenter f sur un intervalle période.
  _Complément : période π ; f′(x) = 1 + tan²x + 4cos4x ne s'annule pas en des valeurs remarquables : avec c = cos²x,
  32c³ − 32c² + 4c + 1 = 0. Étude exacte impossible, à éviter telle quelle._
- **Ex. 16** (p.152) : C courbe de f(x) = tanx sur ]0, π/2[. 1. Représenter f et −f. 2. g(x) = cosx/sinx sur ]π/2, π[, courbe
  C′. a. Vérifier que g(x) = −tan(x − π/2). b. Tracer C′. c. En déduire le tableau de variation de g.
- **Ex. 17** (p.152) : courbe donnée de f(x) = cos x − (√3/2)x sur [−5, 12] (figure F12). Déterminer les extréma de f.
  _Complément : f′(x) = −sinx − √3/2 ; minimums locaux en −2π/3, 4π/3, 10π/3 ; maximums locaux en −π/3, 5π/3, 11π/3._
- **Ex. 18** (p.152) : C courbe de f(x) = xcosx sur [0, +∞[ (figure F13). Déterminer par le calcul, le plus petit extremum
  local de la courbe C à 10⁻¹ près.
  _Complément : énoncé ambigu (les minimums locaux ne sont pas minorés) ; sans doute le premier extremum positif, où
  cosx = x sinx : x ≈ 0,86, f(x) ≈ 0,56._
- **Ex. 19** (p.153) : repère orthonormé direct ; A et B points du cercle trigonométrique, (OA⃗, OB⃗)^ ≡ π/2 [2π] ;
  θ ∈ ]0, π/2[, M point du cercle tel que (OA⃗, OM⃗)^ ≡ θ [2π]. 1. a. Montrer que AM = 2 sin(θ/2). b. Montrer que
  BM = 2 sin(π/4 − θ/2). 2. Tableau de variation de f : x ↦ 2sin x + 2sin(π/4 − x) sur ]0, π/4[. 3. En déduire la valeur
  de θ pour laquelle AM + BM est maximale. _Complément : maximum en x = π/8, donc θ = π/4._
- **Ex. 20** (p.153) : courbe C de f : x ↦ x − sin x. 1. Montrer que pour tout réel x, x − 1 ≤ f(x) ≤ x + 1. 2. a. Points
  d'intersection de C avec D : y = x − 1. b. Points d'intersection avec D′ : y = x + 1. 3. Montrer que D et D′ sont
  tangentes à C en ces points.
- **Ex. 21** (p.153) : tuyau en forme de Y contre un mur rectangulaire ABCD (eaux de pluie du toit). I et H milieux de
  [AB] et [DC], M ∈ [IH] distinct de I et H, CDM̂ = α (radians), f(α) longueur du tuyau (MD + MC + MI, figure F14).
  1. Montrer que f(α) = AB/cosα − (AB/2)tanα + AD. 2. a. Variations de f sur ]0, π/2[. b. Conclure.
  _Complément : minimum pour sinα = 1/2, α = π/6 (si M reste sur [IH])._
- **Ex. 22** (p.153) : ABC isocèle de sommet principal A, inscrit dans un cercle de centre O et de rayon 1 ; H pied de la
  hauteur issue de A ; α mesure en radians de HOĈ, 0 < α < π/2. 1. a. Calculer BC et AH en fonction de α. b. En déduire
  l'aire de ABC. 2. f(α) = sinα(1 + cosα) sur [0, π/2]. a. Montrer que f′(α) = (2cosα − 1)(cosα + 1). b. Tableau de
  variation. 3. Valeur de α pour laquelle l'aire est maximale ; préciser ce maximum et la nature du triangle ABC.
  _Complément : α = π/3, aire 3√3/4, triangle équilatéral._

### Avec l'ordinateur (p.154)

Illustrer le tracé de sinus et cosinus. 1. Tracer un cercle centré sur l'axe des abscisses, y placer un point m.
2. Construire l'arc de C d'origine A(a, 0) et passant par m. 3. Mesurer l'arc et reporter la longueur sur l'axe des
abscisses (« report de mesure »). 4. Construire M, intersection de la parallèle à l'axe des abscisses en m et de la
perpendiculaire à cet axe passant par le point représentant la mesure. 5. Faire varier m, observer M avec l'outil
trace. 6. Utiliser ce procédé pour la fonction cosinus et la fonction tangente. (Figure : M(x, sinx) et M(x, cosx).)

### Math-culture (p.155)

- 1/7 a pour période 142 857 ; multiplié par 2, 3, 4, 5, 6 : 285 714, 428 571, 571 428, 714 285, 857 142 (nombres
  cycliques ; hexagone fléché 1 → 4 → 2 → 8 → 5 → 7). « Faites de même pour les quotients 1/17 ; 1/19 et 1/23. »
- Le _Boléro_ de Maurice Ravel : immense ostinato, deux thèmes répétés une dizaine de fois, formule rythmique récurrente
  dans un tempo immuable.
- L'électrocardiographie (ECG) représente le potentiel électrique généré par l'activité musculaire du cœur, recueilli
  par des électrodes à la surface de la peau ; celle d'un patient sain est périodique.

### Notations et vocabulaire du manuel

- Fonctions notées sin, cos, tan ; « sinx », « cosx », « tanx » sans parenthèses ; « tg » dans l'exercice 3 seulement.
- Dérivées : (sin)′(x), (cos)′(x), (tan)′(x). (tan)′ donnée sous la seule forme 1 + tan²x.
- Angle orienté avec chapeau : (i⃗, OM⃗)^ ≡ x [2π] ; repère « orthonormé direct » ; « cercle trigonométrique ».
- « périodique, de période T » (T réel non nul, positif ou négatif) ; « une période » ; « intervalle période » ;
  « restriction de f à l'intervalle » ; translation de vecteur kT i⃗, k ∈ ℤ.
- « approximation affine », « nombre dérivé », « extréma » [orthographe du manuel], « extremum local ».
- Paramètres ω et φ ; le titre de la partie 4 emploie a au lieu de φ. U_m : tension maximale.
- Point décimal (0.015, 0.5), virgule parfois (0,5 V/div).

### Figures

- **F1 (p.137, act. 2)** : ligne brisée (−1, −1), (−0,5 ; −1), (0,5 ; 1), (1, 1), (2, −1).
- **F2 (p.138, act. 1)** : sinusoïde d'amplitude 8,4 et de période 0,02 : −8,4 en 0 ; 0,02 ; 0,04 ; +8,4 en 0,01 ; 0,03 ;
  0,05 ; zéros en 0,005 ; 0,015 ; 0,025 ; 0,035 ; 0,045.
- **F3 (p.139-140)** : cercle trigonométrique, M et M′ (angles x < x′) dans le premier quadrant, puis dans le deuxième
  (M′ imprimé « Mi »), projections tiretées sur les axes.
- **F4 (p.140 ; p.145)** : courbes de sinus et cosinus sur [−2π, 3π]. Courbe de tangente sur ]−3π/2, 3π/2[, asymptotes
  x = −3π/2, −π/2, π/2, 3π/2, zéros −π, 0, π.
- **Figures d'aires (p.141-142)** : cercle, A(1, 0), B au premier quadrant, H pied sur [OA] ; puis C sur la tangente en A.
- **F5 (p.144, act. 8)** : A et B en haut du cercle, symétriques par rapport à (O, j⃗), angle AOB = x ; segment circulaire
  au-dessus de [AB] grisé.
- **F6 (p.144, act. 9)** : trapèze isocèle, grande base en haut, petite base a en bas, côtés a, θ au sommet supérieur gauche.
- **F7 (p.146, act. 3)** : cercle, A et B symétriques par rapport à l'axe des abscisses, tangentes en A et B sécantes en T
  sur cet axe, angle AOB = 2x ; région entre l'arc AB et les segments [AT], [BT] colorée.
- **F8 (p.146, act. 4)** : courbe paire, période π, minimum −1 en kπ, zéros ±π/4, asymptotes x = π/2 + kπ.
- **F9 (p.147, act. 4)** : sinusoïde, maximums à la graduation 2 pour t = 0, 2, 4 ; minimums à −2 pour t = 1, 3, 5.
- **F10 (p.148)** : sur [−2π, 2π], C (sin), C′ (sin 2x), C″ (somme) ; C″ : maximum ≈ 1,75 vers x ≈ 0,9.
- **F11 (p.150)** : courbe de x + sinx entre ≈ −2π et 2π, tangentes horizontales aux points (−π, −π) et (π, π).
- **F12 (p.152, ex. 17)** : courbe globalement décroissante de (−5 ; ≈ 3,9) à (12 ; ≈ −7,6), passe par (0, 1), coupe l'axe
  vers x = 0,9. **[Figure discordante : c'est la courbe de cos x − (√2/2)x, pas celle de l'énoncé ; à redessiner d'après la
  formule : f(−5) ≈ 4,61, f(12) ≈ −9,55, zéro x ≈ 0,80, f(−π/3) ≈ 1,41, f(4π/3) ≈ −4,13.]** **F13 (ex. 18)** : oscillations d'amplitude croissante sur [0, 20].
- **Ex. 20 (p.153)** : courbe de x − sin x sur ≈ [−15, 15], tangente horizontale en O.
- **F14 (p.153, ex. 21)** : rectangle ABCD, A en bas à gauche, B en bas à droite, C en haut à droite, D en haut à gauche ;
  I milieu de [AB], H milieu de [DC], M sur [IH] ; segments [MD], [MC], [MI] ; α au sommet D.

### Bornes de scope

- ✅ INCLUS : fonction périodique, courbe par translation de vecteur kTi⃗ ; sinus, cosinus, tangente (parité, période,
  variations, courbes) ; limites en 0 de sinx/x, (1 − cosx)/x, (1 − cosx)/x² ; dérivées de sin, cos, tan, sin(ωx + φ),
  cos(ωx + φ) ; approximation affine ; limites par nombre dérivé ; optimisation d'aires et de longueurs ; tension
  alternative (T, ω, φ, U_m) ; équations et inéquations trigonométriques par lecture graphique.
- ⛔ NON traité : formule de la dérivée d'une composée en général (seuls les cas ωx + φ) ; période fondamentale (plus
  petite période positive) ; transformation a cosx + b sinx = r cos(x − φ) dans ce chapitre ; fonction cotangente sous
  ce nom (x ↦ cosx/sinx en exercice) ; fonctions réciproques ; dérivées successives ; forme (tan)′ = 1/cos²x non
  encadrée ; encadré sur la tangente de période π/ω absent.

### Lecture

- Pages 136 à 155 toutes vues en image ; agrandissements p.146, 147, 150, 152.
- **Erreurs imprimées** :
  1. p.140, tableau de cos : valeur en π imprimée 1 ; juste : **−1**.
  2. p.140, question 3.b : « fonction cosinus » ; juste : **sinus**. Point M′ étiqueté « Mi » sur la figure.
  3. p.150, situation 1 : « sin x ≥ 2/π » ; juste : **sin x ≥ (2/π)x** (étudier x ↦ sinx − (2/π)x, de dérivée cosx − 2/π).
  4. p.144, act. 8 : aire (x − sinx)/2 strictement croissante sur ]0, π[ : pas de maximum. (L'aire du triangle OAB, elle,
     serait maximale pour x = π/2.)
  5. p.150, situation 3, 2.b : équivalence fausse pour x ∈ [−2, 0[.
  6. p.151, ex. 2 : h(x) ≥ 7 sans solution (max 5) ; ex. 5 et 6 : variable x omise dans « f : ↦ » ; ex. 5, 7, 8 :
     « approximation affine » en une valeur exacte.
  7. p.152, ex. 17 : la courbe tracée est celle de cos x − (√2/2)x (minimum ≈ −3,5 vers 3,9), pas de cos x − (√3/2)x ;
     ex. 15 : deux questions numérotées 1 ; ex. 18 : « le plus petit extremum » ambigu.
  8. p.146, act. 1 : « a. » manquant. p.153, ex. 19 : « ortonormé », « un réel un réel ». p.155 : « un électrocardio »
     tronqué (électrocardiogramme).
- Doutes `[?]` : aucun sur les énoncés ; valeurs graphiques marquées ≈.

## 2.9 Chapitre 9 : Suites réelles (manuel 222343P00, p.156-172)

**Page de garde (p.156)** : « Il peut n'y avoir aucun intérêt pratique à savoir que π est irrationnel, mais s'il est
possible de le savoir, il serait intolérable de ne pas le savoir. » (Titschmarsh [sic, pour Titchmarsh]).

Plan du manuel : Pour commencer (p.157) ; Cours : 1. Définition et représentation graphique d'une suite (p.158-159) ;
2. Variation d'une suite (p.159-161) ; 3. Suites géométriques (p.161-162) ; 4. Suites récurrentes (p.162-164) ; QCM –
Vrai – Faux (p.165) ; Mobiliser ses compétences (p.166-168) ; Exercices et problèmes (p.169-171) ; Avec l'ordinateur
(p.171) ; Math-culture (p.172).

### Pour commencer (p.157)

- **Activité 1** : calculer chacune des sommes : a. 100 + 102 + … + 1004 ; b. 1/√2 − 1 + √2 − 2 + … − 2¹⁰ ;
  c. cos(π/4) + cos(2π/4) + … + cos(73π/4) ; d. cos π + cos(2π) + … + cos(3000π).
  _Complément du lecteur : a. 453 termes, 250 056 ; b. 22 termes, raison −√2, somme −2047/(2 + √2) ; c. √2/2 ; d. 0._
- **Activité 2** : 1. Pour tout entier naturel n, u_n = sin nπ. Calculer u_n. 2. v_n = cos((2n + 1)π/2). Calculer v_n.
  _Complément : 0 et 0._
- **Activité 3** : représenter graphiquement l'ensemble des points : a. A(n, n²), 0 ≤ n ≤ 6 ;
  b. A(n, (n² + 1)/(n² + 3)), 0 ≤ n ≤ 10 ; c. A(n, sin n), 0 ≤ n ≤ 10.

### Cours : activités

**1. Définition et représentation graphique d'une suite** (p.158)

- **Activité 1** (p.158) : ensemble de définition des fonctions de ℕ → ℝ : u : n ↦ n² − 1 ; s : n ↦ 1/n ;
  t : n ↦ √(n² − 5) ; v : n ↦ (2n + 1)/(n² − n + 1) ; w : n ↦ cos(2n). → Définition d'une suite.
  _Complément : ℕ ; ℕ* ; n ≥ 3 ; ℕ ; ℕ._
- **Activité 2** (p.158) : entiers naturels dont le reste dans la division euclidienne par 5 est égal à 4, rangés dans
  l'ordre croissant ; u_n est le n-ième. 1. Donner u₁, u₂, u₃, u₅₀ et u₁₀₀. 2. Exprimer u_n en fonction de n.
  3. Exprimer u_{2n} et u_{2n+1}. 4. Représenter les points A_n(n, u_n), 1 ≤ n ≤ 5. 5. Calculer
  S = 4 + 9 + 14 + … + 604. _Complément : u_n = 5n − 1 ; 4, 9, 14, 249, 499 ; S = 121 termes = 36 784._
- **Activité 3** (p.158) : dans n années, le niveau moyen (en parties par million) de monoxyde de carbone dans l'air
  d'une banlieue sera g_n = 0.05n² + 0.1n + 3.4. 1. Niveau cette année, dans un an, deux ans, dix ans ? 2. Représenter
  A_n(n, g_n), 1 ≤ n ≤ 6. 3. Sur quelle courbe se trouvent les points A_n(n, g_n), n ≥ 0 ?
  _Complément : 3,4 ; 3,55 ; 3,8 ; 9,4 ; parabole y = 0,05x² + 0,1x + 3,4._
- **Activité 4** (p.158) : pour n ≥ 1, u_n est le n-ième chiffre après la virgule dans l'écriture décimale de 9/11.
  1. Calculer u₁, u₂, u₁₀₀ et u₁₀₁. 2. Déterminer pour tout entier n, u_{2n} et u_{2n+1}. 3. Représenter A_n(n, u_n),
  1 ≤ n ≤ 10. _Complément : 9/11 = 0,8181… ; u_{2n} = 1 (n ≥ 1), u_{2n+1} = 8._
- **Activité 5** (p.159) : u_n = sin(nπ/2), n ≥ 0. 1. Calculer u₀, u₁, u₃ et u₄. 2. Donner u_{4n}, u_{4n+1}, u_{4n+2} et
  u_{4n+3}. 3. Représenter A_n(n, u_n), 0 ≤ n ≤ 10. _Complément : 0, 1, 0, −1._

**2. Variation d'une suite** (p.159)

- **Activité 1** (p.159) : n semaines après le début d'expériences, le nombre d'insectes (en centaines) est
  v_n = 20 − 6/(n + 1). 1. Nombre initial ? 2. Nombre au bout d'une semaine, deux semaines, 49 semaines ? 3. Représenter,
  repère orthonormé, A_n(n, v_n), 0 ≤ n ≤ 10. 4. Décrire l'évolution de la population.
  _Complément : 1400 ; 1700 ; 1800 ; 1988 insectes._
- **Activité 2** (p.159) : un fabricant paie des frais de manutention et de transport par commande et des frais
  d'entreposage ; si chaque commande contient n unités, le coût total annuel (dinars) est c_n = n + 1600/n.
  1. Représenter, repère orthonormé, A_k(10k, c_{10k}), 1 ≤ k ≤ 8. Sur quelle courbe se trouvent-ils ? 2. Décrire
  l'évolution du coût. 3. Pour quelle valeur de n c_n est-il minimum ? _Complément : n = 40, c₄₀ = 80._
- **Activité 3** (p.159) : u_n = n² + 1, n ≥ 0 ; v_n = 1/n, n ≥ 1 ; w_n = n + 1 + (−1)ⁿ, n ≥ 0 ; t_n = cos(2nπ/3), n ≥ 0.
  1-2. Dans quel ordre sont rangés les termes de (u_n) ? de (v_n) ? 3-4. Peut-on ranger les termes de (w_n), de (t_n)
  dans l'ordre croissant ou décroissant ? → Définition (croissante, décroissante, monotone).
- **Activité 4** (p.160) : f définie sur [0, +∞[, u_n = f(n). 1. Montrer que si f est croissante sur [0, +∞[ alors u est
  croissante. 2. Montrer que si f est décroissante sur [0, +∞[ alors u est décroissante. 3. Appliquer à :
  u_n = 2n² − 3n + 5, n ≥ 1 ; v_n = √(n − 3), n ≥ 3 ; v_n [sic, pour w_n] = (n − 1)/(2n), n ≥ 1 ; k_n = sin(1/n), n ≥ 1 ;
  t_n = cos(1/n), n ≥ 1.
- **Activité 5** (p.160) : étudier les variations d'une suite arithmétique de raison r (discuter suivant le signe de r).
- **Activité 6** (p.160) : trois suites (u_n), (v_n), (t_n) représentées par les points A_n(n, u_n), B_n(n, v_n), C_n(n, t_n)
  (figure F1). 1. Donner un encadrement de u_n. 2. Un encadrement de v_n. 3. Peut-on trouver un encadrement de t_n ?
  → Définition (majorée, minorée, bornée).
- **Activité 7** (p.161) : f définie sur [0, +∞[, u_n = f(n). 1. Montrer que si f est majorée sur [0, +∞[ alors u est
  majorée. 2. Montrer que si f est minorée alors u est minorée. 3. Montrer que sont bornées : u_n = 2 − 3/(2 + n) ;
  v_n = sin(2n) ; t_n = cos(3nπ/4) − 3 (n ≥ 0).
- **Activité 8** (p.161) : w_n = √(n + 1) − √n, n ≥ 0. 1. Montrer que 0 < w_n ≤ 1, n ≥ 0. 2. Variations de (w_n).
  _Complément : décroissante (forme conjuguée)._
- **Activité 9** (p.161) : u_n = n/2ⁿ, n ≥ 1. 1. a. Comparer u_{n+1}/u_n à 1. b. En déduire les variations de (u_n).
  2. Montrer que (u_n) est majorée. 3. Montrer que 2ⁿ ≥ n, n ≥ 1. _Complément : u₁ = u₂ = 1/2, suite décroissante._

**3. Suites géométriques** (p.161)

- **Activité 1** (p.161) : trois suites géométriques (u_n), (v_n), (w_n) de raisons respectives q < 0, 0 < q′ < 1, q″ > 1,
  points A_n(n, u_n), B_n(n, v_n), C_n(n, w_n), n ≤ 5, sur trois graphiques (figure F2). Identifier ces points.
  _Complément : graphique 1 ↔ (v_n), graphique 2 ↔ (u_n), graphique 3 ↔ (w_n)._
- **Activité 2** (p.162) : 1. (u_n) géométrique de raison q > 0 et de premier terme u₀ > 0. Variations si a. q > 1 ;
  b. 0 < q < 1. 2. Que dire des variations d'une suite géométrique de raison strictement négative ? de raison égale à 1 ?
- **Activité 3** (p.162) : montrer qu'une suite géométrique de raison q telle que |q| ≤ 1 est bornée.
- **Activité 4** (p.162) : « Selon la théorie de Tibby [sic, pour Libby], publiée en 1947 », le pourcentage de carbone 14
  est le même dans l'atmosphère ; après la mort, il décroît dans l'organisme de 1.24 % en 100 ans. 1. Pourcentage de
  carbone initial contenu dans un tissu mort depuis 1000 ans, 2000 ans, 10000 ans ? 2. Exprimer en fonction de l'entier
  naturel k le pourcentage u_k contenu dans un tissu mort depuis k·10³ années. 3. Estimer l'âge d'un fossile qui ne
  contient que 10 % de ce qu'il contenait en carbone 14. 4. Variations de (u_k).
  _Complément : u_k = 100 × 0,9876^{10k} ; ≈ 88,3 % ; 77,9 % ; 28,7 % ; âge ≈ 18 450 ans._
- **Activité 5** (p.162) : 100 bactéries, population multipliée par deux toutes les heures. 1. Nombre au bout d'une heure,
  deux heures, cinq heures ? 2. Exprimer b_n (au bout de n heures). 3. Estimer le temps nécessaire pour dépasser un
  million. 4. Variations de (b_n). Est-elle bornée ? _Complément : 200, 400, 3200 ; b_n = 100·2ⁿ ; n = 14._

**4. Suites récurrentes** (p.162)

- **Activité 1** (p.162) : 1. Trois points non alignés, d₃ nombre de droites passant par deux de ces points : calculer d₃.
  2. Quatre points, trois quelconques non alignés : calculer d₄. 3. n points (n ≥ 4), trois quelconques non alignés, d_n
  droites. a. Relation entre d_{n−1} et d_n en fonction de n. b. Expression de d_n. 4. Variations de (d_n) ; est-elle
  majorée ? _Complément : 3 ; 6 ; d_n = d_{n−1} + n − 1 ; d_n = n(n − 1)/2._
- **Activité 2** (p.163) : une association garde chaque année 75 % de ses anciens adhérents et reçoit 100 nouveaux
  adhérents. u_n nombre d'adhérents au bout de n années, u₀ = 40. 1. Calculer u₁ et u₂. 2. Relation entre u_n et u_{n+1}.
  3. Graphique de f(x) = 0.75x + 100 sur ]0, +∞[ et de y = x. a. Reproduire, placer u₀ = 40 sur l'axe des abscisses.
  b. Placer sur l'axe des ordonnées u₁ = f(u₀) ; reporter u₁ sur l'axe des abscisses. c. En réitérant le procédé, placer
  sur l'axe des abscisses u₂ = f(u₁) et u₃ = f(u₂). 4. v_n = 400 − u_n. a. Calculer v₀ et vérifier que v_{n+1} = 0.75v_n.
  b. Nature de (v_n) ? c. Expression de v_n puis de u_n. d. Nombre d'adhérents au bout de 15 années ? 100 années ?
  e. Encadrement de u_n, n ≥ 0. _Complément : 130 ; 197,5 ; u_n = 400 − 360·0,75ⁿ ; ≈ 395 ; ≈ 400 ; 40 ≤ u_n < 400._
- **Activité 3 (La tour de Hanoi)** (p.163) : déplacer tous les disques de l'axe (A) vers (B) ou (C), un seul disque à la
  fois, jamais un disque sur un plus petit. x_n nombre minimum de coups pour n disques. 1. Vérifier que x₁ = 1, x₂ = 3 et
  x₃ = 7. 2. Prouver que x_{n+1} = 2x_n + 1. 3. En déduire que x_n = 2ⁿ − 1. 4. Estimer le temps pour placer 20 disques, à
  1 seconde par coup. _Complément : 1 048 575 s, environ 12 jours._
- **Activité 4** (p.164) : construire une suite de rationnels qui approximent √37. 1. En utilisant
  (√37 − 6)(√37 + 6) = 1, déterminer l'unique solution positive de x = 6 + 1/(6 + x). 2. Tracer la courbe de
  h : x ↦ 6 + 1/(6 + x) et la droite y = x. 3. x₁ = 6 ; placer sur l'axe des abscisses x₂ = 6 + 1/(6 + x₁),
  x₃ = 6 + 1/(6 + x₂), x₄ = 6 + 1/(6 + x₃) et vérifier que x₁ ≤ x₃ ≤ √37 ≤ x₄ ≤ x₂. 4. Valeur exacte de x₂, x₃ et x₄ ;
  prouver que 882/145 est une valeur approchée de √37 à 10⁻⁴ près. 5. Avec (x_n) définie par x₁ = 6 et
  x_{n+1} = 6 + 1/(6 + x_n), encadrer √37 entre deux rationnels dont la différence est inférieure à 10⁻¹³. 6. Procédé
  analogue pour √10. _Complément : x₂ = 73/12, x₃ = 882/145, x₄ = 10657/1752 ; pour √10 : x = 3 + 1/(3 + x)._
- **Activité 5** (p.164) : a > 0, suite définie par x₀ et x_{n+1} = ax_n + b. 1. Montrer que si x_n ≥ x_{n−1}, n ≥ 1, alors
  x_{n+1} ≥ x_n. 2. Discuter suivant le signe de x₁ − x₀ les variations de (x_n).

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.158) : « Une suite numérique u est une fonction de ℕ dans ℝ, définie à partir d'un certain rang n₀.
> L'image u(n) de l'entier n est notée u_n. Le terme u_{n₀} est le premier terme de la suite. Le terme u_n est le terme
> d'indice n de la suite. »

> **Définition** (p.160) : « Soit (u_n) une suite numérique définie pour tout entier n ≥ n₀ ≥ 0. La suite (u_n) est dite
> croissante si u_{n+1} ≥ u_n pour tout n ≥ n₀. Dans ce cas les termes de la suite sont rangés dans l'ordre croissant :
> u_{n₀} ≤ u_{n₀+1} ≤ ... ≤ u_n ≤ u_{n+1} ≤ ... La suite (u_n) est dite décroissante si u_{n+1} ≤ u_n pour tout n ≥ n₀.
> Dans ce cas les termes de la suite sont rangés dans l'ordre décroissant : u_{n₀} ≥ u_{n₀+1} ≥ ... ≥ u_n ≥ u_{n+1} ≥ ...
> Une suite est dite monotone lorsqu'elle est soit croissante, soit décroissante. »

> **Définition** (p.161) : « Soit (u_n) une suite numérique définie pour tout entier n ≥ p. La suite (u_n) est dite majorée
> s'il existe un réel M tel que pour tout n ≥ p, u_n ≤ M. La suite (u_n) est dite minorée s'il existe un réel m tel que pour
> tout n ≥ p, u_n ≤ m [sic ; juste : u_n ≥ m]. La suite (u_n) est dite bornée lorsqu'elle est majorée et minorée. »

Ce sont les trois seuls encadrés du chapitre. Les résultats suivants sont établis en activité, sans encadré : f croissante
(décroissante, majorée, minorée) sur [0, +∞[ ⇒ (f(n)) de même (p.160-161) ; variations d'une suite arithmétique selon r
(p.160) ; d'une suite géométrique selon q (p.162) ; géométrique avec |q| ≤ 1 bornée (p.162) ; comparaison de u_{n+1}/u_n à 1
pour une suite à termes positifs (p.161). Les suites arithmétiques et géométriques (terme général, somme) sont supposées
connues de 2ᵉ année.

### Exercices résolus

Aucun dans ce chapitre.

### Mobiliser ses compétences (p.166-168)

- **Situation 1** (p.166) : repère orthonormé, f(x) = x² + 0.5 sur [0, 1], courbe C. Encadrer l'aire A délimitée par les
  axes, C et la droite x = 1. 1. [0, 1] partagé en quatre intervalles de longueur 1/4. a. Rectangles r_i, 0 ≤ i ≤ 3 (sous la
  courbe, hauteur f(i/4)), s₄ somme de leurs aires : calculer s₄. b. Rectangles R_i (au-dessus, hauteur f((i + 1)/4)), somme
  S₄ : calculer S₄. c. En déduire un encadrement de A. Plus généralement, n ≥ 1 intervalles de longueur 1/n, r_i de hauteur
  f(i/n), R_i de hauteur f((i + 1)/n), 0 ≤ i ≤ n − 1, sommes s_n et S_n. 2. a. Figure pour n = 10. b. Nouvel encadrement de A.
  3. a. Exprimer s_n et S_n en fonction de n. b. Avec 1² + 2² + ... + n² = n(n + 1)(2n + 1)/6, n ≥ 1, montrer que
  s_n = 5/6 − 1/(2n) + 1/(6n²) et S_n = 5/6 + 1/(2n) + 1/(6n²). c. Déduire un encadrement de A à 10⁻²⁰ près.
  _Complément : s₄ = 0,71875, S₄ = 0,96875 ; s₁₀ = 0,785, S₁₀ = 0,885 ; S_n − s_n = 1/n._
- **Situation 2** (p.167-168) : encadrements de π par le périmètre d'un cercle de diamètre 1.
  **I.** Carré r₄ inscrit, carré R₄ circonscrit (tangentes aux sommets de r₄). 1. a. Calculer les périmètres p₄ et P₄. b. En
  déduire un encadrement de π. 2. [AB] un côté de r₄ ; la médiatrice de [AB] coupe le cercle en C. a. Vérifier que A, C, B
  sont trois sommets consécutifs d'un octogone régulier r₈ inscrit. b. Construire r₈ (périmètre p₈). c. Comparer
  graphiquement p₄ et p₈. 3. a. Tracer à partir de r₈ un octogone régulier R₈ circonscrit (périmètre P₈). b. Comparer
  graphiquement R₄ et P₄ [sic, pour P₈ et P₄]. 4. Nouvel encadrement de π.
  **II.** n ≥ 3, polygone régulier r_n à n côtés inscrit dans le cercle de diamètre 1, [AB] un de ses côtés ; [AC] est un côté
  de r_{2n} inscrit, [EF] un côté de R_n circonscrit (figure F4). On obtient
  p_n < p_{2n} < p_{4n} < … < π < … < P_{4n} < P_{2n} < P_n. 1. a. En remarquant que AC² = DC·HC, montrer que
  AC² = 1/2 − √(1/4 − AB²/4). b. En déduire que p_{2n} = √(2n)·√(n − √(n² − p_n²)). 2. a. En remarquant que OA·AH = AE·OH,
  montrer que EF = AB/√(1 − AB²). b. En déduire que P_n = n·p_n/√(n² − p_n²). 3. Compléter le tableau (n = 2², 2³, …, 2¹⁰ ;
  valeurs approchées de p_n et P_n à 10⁻⁸ près ; encadrement de π), vide dans le manuel.
  _Complément du lecteur :_

  | n | p_n | P_n |
  |---|---|---|
  | 4 | 2,82842712 | 4,00000000 |
  | 8 | 3,06146746 | 3,31370850 |
  | 16 | 3,12144515 | 3,18259788 |
  | 32 | 3,13654849 | 3,15172491 |
  | 64 | 3,14033116 | 3,14411839 |
  | 128 | 3,14127725 | 3,14222363 |
  | 256 | 3,14151380 | 3,14175037 |
  | 512 | 3,14157294 | 3,14163208 |
  | 1024 | 3,14158773 | 3,14160251 |

### QCM (p.165) : « Cocher la réponse exacte. » (réponses : complément du lecteur)

1. Graphique des points A_n(n, u_n), 1 ≤ n ≤ 4, (u_n) géométrique de raison q : points (1, −10), (2, −20), (3, −40), (4, −80).
   Graphiquement on a ☐ q < 0 ☐ q > 1 ☐ q < −1. **→ q > 1** (q = 2).
2. La suite u_n = sin n, n ≥ 0, ☐ est majorée ☐ n'est pas bornée ☐ est positive. **→ est majorée.**
3. La suite u_n = −2/(n² + 1), n ≥ 0, ☐ n'est pas majorée ☐ n'est pas minorée ☐ est bornée. **→ est bornée.**
4. La suite u_n = −2(5/3)ⁿ, n ≥ 0, ☐ est croissante ☐ est décroissante ☐ n'est ni croissante ni décroissante.
   **→ est décroissante.**
5. La suite u_n = (1/n)cos(1/n), n > 0, ☐ croissante ☐ décroissante ☐ n'est ni croissante ni décroissante.
   **→ décroissante** (u₁ ≈ 0,540 ; u₂ ≈ 0,439 ; x ↦ x cosx est croissante sur [0 ; 0,86]).

### Vrai ou faux (p.165) : « Répondre par vrai ou faux en justifiant la réponse. » (réponses : complément du lecteur)

1. Si une suite n'est pas bornée alors elle n'est pas majorée. **Faux** (u_n = −n).
2. Si une suite n'est pas minorée, alors elle n'est pas bornée. **Vrai.**
3. Si une suite n'est pas croissante, alors elle est décroissante. **Faux** ((−1)ⁿ).
4. Si une suite est arithmétique, alors elle est monotone. **Vrai.**
5. Si une suite est géométrique, alors elle est monotone. **Faux** (raison négative).

### Exercices et problèmes (p.169-171) : 19 exercices

- **Ex. 1** (p.169) : préciser à partir de quel rang la suite est définie, puis calculer les quatre premiers termes :
  u_n = (5n − 1)/(n² − 5) ; v_n = √(n² + n − 12) ; w_n = −1/(3ⁿ − 3) ; a_n = (n + 1)/√(n − 9) ; b_n = cos(1/(n − 3)) ;
  t_n = √(2ⁿ − 12). _Complément : rangs 0 ; 3 ; 2 ; 10 ; 4 ; 4._
- **Ex. 2** (p.169) : u_n = (¼n(n + 1))², n ≥ 1. 1. Représenter A_n(n, u_n), 1 ≤ n ≤ 3. 2. Exprimer u_{2n}, u_{2n+1}, u_{n²}.
- **Ex. 3** (p.169) : cinq premiers termes, représentation, termes d'indices n + 1, n + 2 et 2n : u_n = 3n − 1, n ≥ 0 (imprimée
  deux fois [sic]) ; w_n = √(2n + 4), n ≥ 0 ; k_n = n/2 si n est pair, (n + 1)/2 si n est impair ; s₀ = 1 et s_{n+1} = 2s_n,
  n ≥ 0 ; t_n = sin(2nπ/3), n ≥ 0.
- **Ex. 4** (p.169) : repère orthonormé. 1. Terme général de (u_n)_{n≥0}, u_n étant l'aire du domaine compris entre l'axe des
  abscisses, la droite y = x + 1 et les verticales d'abscisses n et n + 1. 2. En déduire l'aire du domaine D des points
  M(x, y) tels que 0 ≤ x ≤ 10 et 0 ≤ y ≤ x + 1. _Complément : u_n = n + 3/2 ; 60._
- **Ex. 5** (p.169) : (u_n)_{n≥0} telle que u_{n+1} = 2^{4n+2}. 1. Déterminer u_n en fonction de n. 2. Montrer que (u_n) est
  géométrique, préciser sa raison et son premier terme. _Complément : u_n = 2^{4n−2}, raison 16, u₀ = 1/4._
- **Ex. 6** (p.169) : « On admet, en première approximation, que la pression atmosphérique diminue de 1% de sa valeur initiale
  chaque fois que l'altitude de l'observateur augmente de 100 mètres. » P(0) pression en un lieu, P(n) celle n centaines de
  mètres plus haut. 1. Relation entre P(n + 1) et P(n). 2. P(n) en fonction de n et de P(0). 3. Un promeneur part du bord de
  la mer, 1000 millibars ; il arrive à 400 mètres : valeur du baromètre ? 4. Au sommet, 894 millibars : altitude à 100
  mètres près. _Complément : modèle géométrique P(n) = 0,99ⁿP(0) : ≈ 960,6 mb, ≈ 1100 m. (« de sa valeur initiale » pris à
  la lettre donnerait une suite arithmétique : 960 mb, ≈ 1060 m ; énoncé ambigu.)_
- **Ex. 7** (p.169) : variations de u_n = 2n/(n² + 3) ; v_n = 2n/√(n + 1) ; w_n = 2ⁿ√n/3ⁿ (n ≥ 0).
  _Complément : (u_n) croît jusqu'à n = 2 puis décroît ; (v_n) croissante ; (w_n) décroissante à partir de n = 1 (w₀ = 0)._
- **Ex. 8** (p.169) : montrer que sont bornées u_n = 3 + 2n/(n² + 1), n ≥ 0 ; v_n = 3 − 2cos(4n − 1), n ≥ 0 ;
  w_n = 1 + (−5)ⁿ/(6ⁿ√n), n > 0.
- **Ex. 9** (p.170) : u₀ = 0, u_{n+1} = 2u_n + 1, n ≥ 0. 1. Montrer que (u_n) est positive. 2. Montrer que (u_n) est croissante.
- **Ex. 10** (p.170) : variations ; dire si la suite est majorée, minorée ou bornée : 1. (2n − 1)/(n + 3), n ≥ 0 ;
  2. (−3n + 1)/(2n − 4), n ≥ 3 ; 3. −3n + 1, n ≥ 0 ; 4. √(3n + 2), n ≥ 0 ; 5. u₀ = 1, u_{n+1} = (2/3)u_n ; 6. u₀ = 1,
  u_{n+1} = −(2/3)u_n.
- **Ex. 11** (p.170) : u_n = 3n + cos n, n ≥ 0. Montrer que (u_n) est croissante.
- **Ex. 12** (p.170) : u_n = 1 + 1/2² + 1/3² + ... + 1/n², n ≥ 1. Montrer que (u_n) est croissante.
- **Ex. 13** (p.170) : u_n = cos(π/n), n ≥ 1. Montrer que (u_n) est croissante.
- **Ex. 14** (p.170) : u_n = (3n + 1)/(n + 2), n ≥ 0. 1. Variations. 2. Montrer que (u_n) est majorée par 3. 3. Déterminer un
  entier k tel que pour tout n > k, 2.9999 < u_n. _Complément : k = 49 998._
- **Ex. 15** (p.170) : u_n = 3n² − 6n − 10, n ≥ 1. 1. Variations. 2. Déterminer un entier k tel que pour tout n > k, u_n > 10⁴.
  3. La suite est-elle minorée ? majorée ? _Complément : k = 58 ; minorée par −13, non majorée._
- **Ex. 16** (p.170) : u_n = Σ_{k=0}^{n} 1/k!, n ≥ 0. 1. Montrer que (u_n) est croissante. 2. Montrer que pour tout entier k > 1,
  k! ≥ 2^{k−1}. 3. Montrer que (u_n) est majorée par 3.
- **Ex. 17** (p.170) : a réel, u_n = (n + a)/(a − n − 1), n > a ; v_n = 1/(u_n − u_{n−1}) − 1/(u_{n−1} − u_{n−2}), n ≥ 2.
  1. Montrer que (v_n) est arithmétique. 2. Pour quelles valeurs de a (v_n) est-elle croissante ? décroissante ?
  _Complément : v_n = 2(n − a)/(2a − 1), raison 2/(2a − 1), avec a ≠ 1/2 et n − 2 > a (conditions omises par le manuel) ;
  croissante si a > 1/2, décroissante si a < 1/2._
- **Ex. 18** (p.170) : repère orthonormé. 1. Tracer l'hyperbole H : y = 1/x, x ≠ 0, placer A₀(1, 1). Points A_n et B_n de H tels
  que, pour tout n ≥ 0, le segment [A_nB_n] a pour coefficient directeur 2 et [A_{n+1}B_n] a pour coefficient directeur 3/4.
  2. Placer B₀ et A₁, déterminer leurs coordonnées. a_n abscisse de A_n, b_n abscisse de B_n. 3. Relation entre a_n et b_n,
  puis entre a_{n+1} et b_n. 4. Montrer que (a_n) et (b_n) sont géométriques. 5. Coordonnées de A_n et B_n en fonction de n.
  _Complément : B₀(−1/2, −2), A₁(8/3, 3/8) ; a_nb_n = −1/2, a_{n+1}b_n = −4/3 ; a_n = (8/3)ⁿ, b_n = −½(3/8)ⁿ._
- **Ex. 19** (p.171) : [AB] côté d'un polygone régulier à n côtés, de périmètre 2, inscrit dans un cercle de rayon r_n
  (r_n = OA) ; r′_n rayon du cercle inscrit (r′_n = OH). C et D milieux de [AI] et [BI] : [CD] est un côté d'un polygone régulier
  à 2n côtés, de même périmètre, inscrit dans un cercle de rayon r_{2n} (r_{2n} = OC) [imprimé r′_{2n}, sic] et circonscrit à un
  cercle de rayon r′_{2n} (r′_{2n} = OK) (figure F5). On obtient 1/r_n < 1/r_{2n} < … < π < … < 1/r′_{2n} < 1/r′_n.
  1. Calculer r₄ et r′₄ puis encadrer π. 2. Remarquer que OK = (OI + OH)/2, en déduire r′_{2n} = (r′_n + r_n)/2. 3. Remarquer
  que OC² = OI·OK, en déduire r_{2n} = √(r_n r′_{2n}) [membre de gauche imprimé r′_{2n}, sic]. 4. Valeurs approchées à 10⁻⁹ près de
  1/r₆₄ et 1/r′₆₄, puis nouvel encadrement de π.
  _Complément : r₄ = √2/4, r′₄ = 1/4, 2√2 < π < 4 ; 1/r₆₄ ≈ 3,140331157, 1/r′₆₄ ≈ 3,144118385._

### Avec l'ordinateur (p.171)

- **Séquence 1** (tableur, titre absent) : variations d'une suite récurrente U_{n+1} = aU_n + b. K1 : a, K2 : b, K3 : U₀. A4 : 0,
  A5 : =A4+1 (recopier jusqu'à A100). B4 : =K3, B5 : =$K$1*B4+$K$2 (jusqu'à B100). C5 : =B5-B4 (jusqu'à C100). Représenter les
  termes par un graphique du type courbe, plage B4:B10. Copie d'écran : a = −2, b = 1, U₀ = 3 : 3, −5, 11, −21, 43, −85, 171…
- **Séquence 2** (CABRI) : U₀ ∈ [−6, +∞[, U_{n+1} = √(U_n + 6). 1. Écrire l'expression (x+6)^0.5 et l'appliquer pour représenter
  la fonction. 2. Droite y = x. 3. Créer un point A sur l'axe des abscisses. « On désignera par l'abscisse de A » [sic : U₀
  manque]. 4. Construire U₁, …, U₅. 5. Comment semblent les variations de (U_n) ? 6. Déplacer A, conjecturer les variations
  selon U₀. 7. Démontrer cette conjecture. _Complément : point fixe 3 ; croissante si U₀ ≤ 3, décroissante si U₀ ≥ 3._

### Math-culture (p.172)

- Leonardo Fibonacci (fils de Bonaccio) : lien entre les mathématiques arabes et celles de la Renaissance ; introduction des
  nombres arabes en Occident.
- Cœur du tournesol : deux familles de spirales, en nombres adjacents de la suite de Fibonacci (55 et 89, 34 et 55).
- La notion de suite apparaît avec les procédés illimités de calcul : mathématique babylonienne, Archimède (aires et volumes),
  Héron d'Alexandrie (Égypte, 1ᵉʳ siècle, extraction d'une racine carrée).
- Citation en arabe d'Ibn Khaldoun sur l'arithmétique (الأرتماطيقي) : propriétés des nombres rangés en progression par
  addition ou par doublement ; la somme des deux extrêmes égale celle de deux termes à égale distance des extrêmes.

### Notations et vocabulaire du manuel

- Suite : u, (u_n), (u_n)_{n≥0}, (u_n)_{n≥1} ; « suite numérique » dans les définitions, « suites réelles » dans le titre.
- « premier terme », « terme d'indice n », « à partir d'un certain rang n₀ », « n-ième » imprimé nᵉᵐᵉ.
- « croissante », « décroissante » (sens large), « monotone », « majorée », « minorée », « bornée ». « variations d'une suite ».
- « suite récurrente » ; écriture en accolade {x₁ = 6 ; x_{n+1} = 6 + 1/(6 + x_n)}. « raison ».
- Σ_{k=0}^{n} et k! apparaissent dans l'exercice 16. Point décimal (0.75, 2.9999).
- Points représentatifs A_n(n, u_n) : la représentation est un nuage de points, non relié.

### Figures

- **F1 (p.160)** : (u_n) : u₀ = 5, décroissante, points au-dessus de la droite y = 1 (u₁ ≈ 3,8 ; u₂ ≈ 3 ; … ; u₁₀ ≈ 1,4) ;
  encadrement 1 ≤ u_n ≤ 5. (v_n) : oscillante, v₁ ≈ 3,6 ; v₂ ≈ 2,3 ; v₃ = 0 ; v₅ ≈ −1,5 ; v₇ ≈ 1,6 ; toutes les valeurs entre
  −2 et 4. (t_n) : t₀ = 0, croissante, allure parabolique, non majorée.
- **F2 (p.161)** : graphique 1 : (0, 5), (1 ; ≈ 3), (2 ; ≈ 1,7), (3 ; ≈ 1), (4 ; ≈ 0,6), (5 ; ≈ 0,3). Graphique 2 : signes alternés,
  amplitudes croissantes (≈ 0,1 ; −0,3 ; 0,4 ; −0,9 ; 1,8 ; −2,5). Graphique 3 : ≈ 0,1 ; 0,4 ; 1 ; 2 ; 4 ; 8.
- **F3 (p.163)** : droites y = 0,75x + 100 et y = x, sécantes en (400, 400), axes gradués de 0 à 500.
- **Aires (p.166)** : courbe C de (0 ; 0,5) à (1 ; 1,5) ; quatre rectangles inscrits, quatre circonscrits ; rectangle d'indice i entre
  les abscisses i/n et (i + 1)/n.
- **F4 (p.167)** : cercle de centre O, diamètre [DC] perpendiculaire à [AB] en H ; tangente en A coupant la droite (DC) en E ; F
  symétrique de E par rapport à A.
- **F5 (p.171)** : cercle de centre O, corde [AB], H son milieu, I sur le cercle au-dessus, C et D milieux de [AI] et [BI], K milieu de
  [HI] et de [CD].

### Bornes de scope

- ✅ INCLUS : définition d'une suite, premier terme, indice ; représentation par points ; suite u_n = f(n) ; sens de variation
  (différence, quotient, fonction) ; suites majorées, minorées, bornées ; variations des suites arithmétiques et géométriques ;
  suites récurrentes x_{n+1} = ax_n + b et construction graphique avec y = x ; suite auxiliaire géométrique ; encadrements de
  √37, de π et d'une aire.
- ⛔ NON traité dans ce chapitre : limite et convergence (chapitre 10) ; encadré du principe de récurrence (la récurrence est
  employée implicitement, « montrer que pour tout n ») ; rappel encadré des formules des suites arithmétiques et
  géométriques ; suites adjacentes ; « strictement croissante » non définie ; intégrale (l'aire n'est qu'encadrée).

### Lecture

- Pages 156 à 172 toutes vues en image ; agrandissements p.160, 161, 169, 171.
- **Erreurs imprimées** :
  1. **p.161, définition de « minorée »** : « u_n ≤ m » ; juste : **u_n ≥ m**. Encadré officiel fautif, à corriger dans la leçon.
  2. p.160, act. 4 : deux suites nommées v_n ; la seconde, (n − 1)/(2n), est w_n.
  3. p.162, act. 4 : « Tibby » ; juste : **Libby** (Willard Libby). p.156 : « Titschmarsh » pour Titchmarsh.
  4. p.167, I.3.b : « R₄ et P₄ » pour **P₈ et P₄**. p.167 : « carrées » pour carrés.
  5. p.169, ex. 3 : u_n = 3n − 1 imprimée deux fois. Ex. 6 : « de sa valeur initiale » ambigu.
  6. p.171, ex. 19 : r′_{2n} au lieu de **r_{2n}** pour OC, et dans l'égalité de la question 3.
  7. p.171, séquence 2 : « On désignera par l'abscisse de A » : U₀ manquant.
- Doutes `[?]` : aucun sur les énoncés ; valeurs graphiques marquées ≈.

## 2.10 Chapitre 10 : Limites de suites réelles (manuel 222343P00, p.173-191)

**Page de garde (p.173)** : « Les mathématiques ne sont pas une moindre immensité que la mer. » (Hugo).

Plan du manuel : Pour commencer (p.174) ; Cours : 1. Limite finie d'une suite (p.175-176) ; 2. Opérations sur les limites
finies de suites (p.177) ; 3. Limite infinie d'une suite (p.177-179) ; 4. Opérations sur les limites (finies ou infinies) de
suites (p.179-180) ; 5. Limite d'une suite géométrique (p.180-183) ; QCM – Vrai – Faux (p.184) ; Mobiliser ses compétences
(p.185) ; Exercices et problèmes (p.186-189) ; Avec l'ordinateur (p.190) ; Math-culture (p.191).

### Pour commencer (p.174)

- **Activité 1** : 1. u_n = 3ⁿ + (1/3)ⁿ. Valeur approchée à 0.0001 près de u₁₀ et u₂₀. 2. v_n = 3ⁿ + (−1/3)ⁿ. Valeur approchée
  à 0.0001 près de v₁₀ et v₂₀. Que remarque-t-on ? _Complément du lecteur : 59 049 et 3 486 784 401 dans les deux cas._
- **Activité 2** : u₀ = 4 et u_{n+1} = ½u_n − 0.71. Calculer u₅, u₁₀ et u₂₀.
  _Complément : u_n = −1,42 + 5,42/2ⁿ ; ≈ −1,2506 ; −1,4147 ; −1,419995._

### Cours : activités

**1. Limite finie d'une suite** (p.175)

- **Activité 1** (p.175) : temps (en minute) mis par un rat pour parcourir un labyrinthe au n-ième essai : t_n = 3 + 12/n.
  1. Représenter A_n(n, t_n), 1 ≤ n ≤ 10. 2. Temps (arrondi à la seconde près) lors du 30ᵉ, 50ᵉ, 100ᵉ, 1000ᵉ, 10000ᵉ essai ?
  3. A partir de quel essai t_n est-il une valeur approchée de 3 à 10⁻⁶ près, 10⁻⁹ près, 10⁻¹⁵ près et 10⁻²⁵ près ?
  4. Interpréter. _Complément : 3 min 24 s ; 3 min 14 s ; 3 min 7 s ; 3 min 1 s ; 3 min ; n ≥ 12·10⁶, etc._
- **Activité 2** (p.175) : h : x ↦ (3 + 2x)/(2 + x). 1. Solution positive de h(x) = x. 2. On a représenté la droite y = x et les
  trois premiers points de la suite (x_n), x_{n+1} image par h de x_n, x₀ = 0 (figure F1). a. Exprimer x_{n+1} en fonction de
  x_n. b. Expliquer la construction de x₁ et x₂. 3. Valeur exacte puis approchée à 10⁻⁶ de x_n, n ≤ 6. 4. A partir de quel
  entier n a-t-on |√3 − x_n| ≤ 10⁻² ? ≤ 10⁻³ ? ≤ 10⁻⁵ ?
  _Complément : x₁ = 3/2, x₂ = 12/7, x₃ = 45/26, x₄ = 168/97, x₅ = 627/362, x₆ = 2340/1351 ; n = 3 ; 4 ; 5._
- **Activité 3** (p.175-176) : u_n = 1 + (−1)ⁿ/n, n ≥ 1 (figure F2). 1. Valeur exacte de u_{10^k}, k ≤ 10. 2. A partir de quel
  entier n a-t-on |1 − u_n| ≤ 10⁻⁸ ? ≤ 10⁻⁵⁰ ? ≤ 10⁻¹⁰⁰⁰ ? ≤ 10^{−k}, k entier positif ? → Définition de la convergence.
- **Activité 4** (p.176) : f définie sur [0, +∞[, u_n = f(n). 1. Montrer que si lim_{x→+∞} f(x) = a alors lim_{n→+∞} u_n = a.
  2. Appliquer à u_n = 1/n, n ≥ 1 ; v_n = (2n + 1)/(3n − 1), n ≥ 1 ; t_n = 5 − 3/(2n + 1), n ≥ 0 ;
  w_n = 5 − (3n⁴ − 1)/(−2n⁴ − 1), n ≥ 0. _Complément : 0 ; 2/3 ; 5 ; 13/2._
- **Activité 5** (p.176) : 1. On suppose qu'il existe un entier N tel que 0 ≤ |u_n| ≤ v_n, n ≥ N. Montrer que si
  lim v_n = 0 alors lim u_n = 0. 2. Appliquer à u_n = 1/n!, n ≥ 0 ; v_n = cos(n)/(n + 1), n ≥ 0 ; t_n = 1/√(n² + 1), n ≥ 0 ;
  w_n = (−1)ⁿ/n, n ≥ 1. (Résultat non encadré.)

**2. Opérations sur les limites finies de suites** (p.177)

- **Activité 1** (p.177) : limites de u_n = 1/(2 + (cosn)/n) ; v_n = (3n² [signe manquant] 1)/(n² + 1) − 200(−1)ⁿ/n ;
  t_n = (−(2n + 1)/(3n − 1))·(sin(4n³)/(n² + 1) + 3), n ≥ 1. _Complément : 1/2 ; 3 (quel que soit le signe) ; −2._

**3. Limite infinie d'une suite** (p.177)

- **Activité 1** (p.177) : déchets solides dans n années : Q_n = 10⁴(n² + 15n + 70) tonnes. 1. Représenter A_n(n, Q_n),
  1 ≤ n ≤ 10. 2. Quantité après 20, 30, 50 et 100 ans ? 3. Au bout de combien d'années aura-t-on plus de a. 10⁶ tonnes ?
  b. 10⁹ ? c. 10¹² ? d. N tonnes, N réel positif ?
  _Complément : 7,7·10⁶ ; 1,42·10⁷ ; 3,32·10⁷ ; 1,157·10⁸ t ; n = 2 ; 309 ; 9993._
- **Activité 2** (p.178) : n points (n ≥ 3), trois quelconques non alignés, d_n droites passant par deux d'entre eux.
  1. Expression de d_n. 2. Représenter les points (10k, d_{10k}), 1 ≤ k ≤ 3. 3. Calculer d_{10^p}, 1 ≤ p ≤ 5. 4. Comment choisir
  l'entier N pour avoir, pour tout n ≥ N, a. d_n ≥ 10⁶ ? b. d_n ≥ 10⁹ ? c. d_n ≥ 10²⁰⁰⁰ ? d. A réel positif : peut-on trouver
  N tel que si n ≥ N, alors d_n ≥ A ? _Complément : d_n = n(n − 1)/2 ; N = 1415 convient pour 10⁶._
- **Activité 3** (p.178) : « En 1228, […] Léonard de Pise (surnommé Fibonacci) publiait dans un recueil intitulé Liber Abaci le
  problème suivant : "On place dans un enclos un couple (mâle et femelle) de lapereaux. Chaque couple âgé de deux mois donne
  naissance chaque mois à un nouveau couple (mâle et femelle). Si aucun lapin ne meurt, combien y aura-t-il de couples le nème
  mois ?" » F_n nombre cherché. 1. Vérifier F₁ = 1, F₂ = 1, F₃ = 2 et F₄ = 3. 2. Vérifier F_{n+2} = F_{n+1} + F_n, n ≥ 1.
  3. Calculer F_n, n ≤ 10. 4. Montrer que (F_n) est strictement positive. 5. Variations de (F_n). 6. Montrer que F_n ≥ n,
  n ≥ 5. 7. Comment choisir N pour que, pour tout n ≥ N, a. F_n ≥ 10¹⁰⁰ ? b. F_n ≥ 10¹⁰⁰⁰⁰ ? c. F_n ≥ 10^(10²⁵) ? d. A réel
  positif, peut-on trouver N tel que si n ≥ N, alors F_n ≥ A ? _Complément : 1, 1, 2, 3, 5, 8, 13, 21, 34, 55._
- **Activité 4** (p.179) : f définie sur [0, +∞[, u_n = f(n). 1. Montrer que si lim_{x→+∞} f(x) = +∞ alors lim u_n = +∞ et que
  si lim_{x→+∞} f(x) = −∞ alors lim u_n = −∞. 2. Appliquer à u_n = √n ; v_n = 3n² − 2n + 3 ; t_n = 2n − 1/n, n ≥ 1.
- **Activité 5** (p.179) : 1. Il existe N tel que v_n ≤ u_n, n ≥ N : montrer que si lim v_n = +∞ alors lim u_n = +∞. 2. Il existe
  N tel que u_n ≤ v_n, n ≥ N : montrer que si lim v_n = −∞ alors lim u_n = −∞. → Théorème de comparaison.
- **Activité 6** (p.179) : appliquer à u_n = n!, n ≥ 0 ; v_n = −2n(2 + cos n), n ≥ 0 ; t_n = n^{n+1}, n ≥ 1.
  _Complément : +∞ ; −∞ ; +∞._

**4. Opérations sur les limites (finies ou infinies) de suites** (p.179)

- **Activité 1** (p.179-180) : 1. Montrer le théorème (inverse). 2. Appliquer à u_n = 1/(2n² + 2n + 5), n ≥ 0 ;
  v_n = 1/√(4n² + n), n ≥ 1 ; t_n = −1/n!, n ≥ 0.
- **Activité 2** (p.180) : limite de (u_n) : a. (1/n²)sin n + 1/(2 + 1/√n), n > 0 ; b. −n⁵/(n² − π) + (sin n)/n, n > 0 ;
  c. (2n² − n cos²n)(−4 + 2/n!), n ≥ 0. _Complément : 1/2 ; −∞ ; −∞._

**5. Limite d'une suite géométrique** (p.180)

- **Activité 1** (p.180) : ABC triangle équilatéral de côté 1 [T₁]. T₂ s'obtient en reliant les milieux des côtés ; on répète le
  procédé indéfiniment, T_n triangle de l'étape n, de périmètre p_n et d'aire a_n. 1. Calculer p₂, …, p₅ et a₂, …, a₅.
  2. Nature de (p_n) et (a_n) ? 3. Expressions en fonction de n. 4. Variations. 5. Valeur approchée de p₁₀₀ et a₁₀₀ à 10⁻⁶
  près. _Complément : p_n = 3(1/2)^{n−1}, a_n = (√3/4)(1/4)^{n−1} ; 0 et 0._
- **Activité 2** (p.181) : taux de croissance annuel de la population mondiale d'environ 2 %. 1. P₀ = 6.2 milliards en 2000 :
  population en 2100, 2200 ? 2. Si la surface habitable de la terre est d'environ 20 × 10⁶ hectares [sic, invraisemblable],
  densité en 2200 ? 3. Déterminer P_n, n années après l'an 2000. 4. A partir de quelle année dépassera-t-elle a. 10 milliards ?
  b. 100 milliards ? c. un billion ?
  _Complément : P_n = 6,2 × 1,02ⁿ ; ≈ 44,9 et 325 milliards ; ≈ 16 270 hab/ha ; 2025 ; 2141 ; 2257 (billion = 10¹²)._
- **Activité 3** (p.181) : 1. u_n = (−1/2)ⁿ. a. Représenter A_n(n, u_n), 0 ≤ n ≤ 4. b, c, d. À la calculatrice, entier N tel que
  pour tout n ≥ N, |(−1/2)ⁿ| ≤ 10⁻³ ; ≤ 10⁻⁵ ; ≤ 10⁻⁸. 2. v_n = (−1)ⁿ. a. Représenter pour 0 ≤ n ≤ 20. b. Convergente ?
  3. w_n = (−2)ⁿ. a. Représenter pour 0 ≤ n ≤ 8. b. Convergente ? _Complément : N = 10 ; 17 ; 27 ; non ; non._
- **Activité 4** (p.181) : 1. a réel positif. Montrer que pour tout entier n, (1 + a)ⁿ ≥ 1 + na. 2. q > 1, u_n = qⁿ. En écrivant
  q = 1 + (q − 1), montrer que lim u_n = +∞. 3. |q| < 1, u_n = qⁿ. Déterminer lim u_n (distinguer q = 0 et q ≠ 0). → Théorème.
- **Activité 5** (p.182) : limites de (1/3)ⁿ ; (−3/√6)ⁿ ; (√2)ⁿ ; 5(√3)ⁿ ; 3(√2/4)ⁿ ; −10(−11/9)ⁿ.
  _Complément : 0 ; divergente ; +∞ ; +∞ ; 0 ; divergente._
- **Activité 6** (p.182) : u_n = n³/3ⁿ, n ≥ 3. 1. Calculer u_{n+1}/u_n. 2. Montrer que u_{n+1}/u_n ≤ 64/81, n ≥ 3. 3. En déduire que
  u_{n+1} ≤ (64/81)^{n−2}. 4. Montrer que (u_n) est convergente et calculer sa limite. _Complément : u₃ = 1 ; limite 0._
- **Activité 7** (p.182) : 1. a₁ = 0.3 ; a₂ = 0.33 ; a_n = 0.3…33 (n chiffres). En écrivant a_n = 3(10⁻¹ + 10⁻² + … + 10⁻ⁿ),
  montrer que (a_n) converge vers un rationnel que l'on déterminera. 2. 9/11 : a. valeur approchée à 10⁻², 10⁻⁴, 10⁻⁶, 10⁻¹²
  près ; b. a₁ = 0,81 ; a₂ = 0,8181 ; a_n = 0.8181…81 (2n chiffres) : montrer que (a_n) converge vers 9/11. 3. Procédé analogue
  pour une suite de décimaux convergente vers 50/111. _Complément : 1/3 ; 50/111 = 0,450450…_
- **Activité 8** (p.183) : cent fumeurs suivent un protocole. 30 % des personnes qui fument un jour ne fument pas le lendemain et
  10 % des personnes qui ne fument pas un jour fument le lendemain. P_n nombre de fumeurs le n-ième jour. 1. Calculer P₁, P₂,
  P₃. 2. Montrer que P₁ = 100 et P_{n+1} = 0.6P_n + 10. 3. Réel α tel que α = 0.6α + 10. 4. g_n = P_n − 25, n ≥ 1. a. Montrer que
  (g_n) est géométrique. b. Expression de P_n. c. lim P_n ; interpréter.
  _Complément : 100, 70, 52 ; α = 25 ; P_n = 25 + 75·0,6^{n−1} ; limite 25._

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.176) : « Soit (u_n) une suite numérique définie pour tout entier n ≥ p. On dit que la suite (u_n) converge
> vers un nombre réel L si pour tout ε > 0, il existe un entier naturel N tel que si n ≥ N alors |u_n – L| < ε. »

> **Théorème (admis)** (p.176) : « Si (u_n) converge vers un réel L alors ce réel est unique. »

> **Conséquence** (p.176) : « Une suite (u_n) converge vers un nombre réel L, si et seulement si, la suite (|u_n – L|) converge
> vers zéro. »

> **Notation et vocabulaire** (p.176, hors encadré) : « Si une suite (u_n) converge vers un nombre réel L, on écrit
> lim_{n→+∞} u_n = L ou lim_n u_n = L et on dit que L est la limite de la suite (u_n). Une suite qui ne converge pas est dite
> divergente. »

> **Théorème (admis)** (p.176) : « Soit une suite réel [sic] (u_n) convergente vers un réel non nul. Alors il existe un entier p
> tel que pour tout n ≥ p, u_n ≠ 0. »

« On peut, comme dans le cas des fonctions additionner et multiplier des suites. » (p.177)

> **Théorème (admis)** (p.177) : « Soit deux suites réelles (u_n) et (v_n) convergentes respectivement vers L et L'. Soit a et b
> deux réels. Alors • la suite (au_n + bv_n) converge vers aL + bL', • la suite (u_n v_n) converge vers LL'. »

> **Théorème (admis)** (p.177) : « Soit une suite réelle (u_n) convergente vers un réel non nul L. Alors la suite (1/u_n)
> converge vers 1/L. »

> **Définition** (p.178) : « Soit (u_n) une suite numérique définie pour tout entier n ≥ p. On dit que la suite (u_n) tend vers
> +∞ si pour tout A > 0, il existe un entier naturel N tel que si n ≥ N, alors u_n > A. On dit que la suite (U_n) tend vers –∞
> si pour tout A < 0, il existe un entier naturel N tel que si n ≥ N, alors u_n < A. Si une suite (u_n) tend vers +∞, on écrit
> lim_{n→+∞} u_n = +∞. Si une suite (u_n) tend vers –∞, on écrit lim_{n→+∞} u_n = −∞. »

> **Théorème** (p.179), démontré dans l'activité 5 : « Soit deux suites réelles (u_n) et (v_n). • S'il existe un entier N tel que
> v_n ≤ u_n, n ≥ N et si lim_{n→+∞} v_n = +∞ alors lim_{n→+∞} u_n = +∞. • S'il existe un entier N tel que u_n ≤ v_n, n ≥ N et si
> lim_{n→+∞} v_n = −∞ alors lim_{n→+∞} u_n = −∞. »

> **Théorème** (p.179), à démontrer dans l'activité 1 de la partie 4 : « Soit une suite réelle (u_n)_{n≥p} telle que u_n > 0,
> n ≥ p. lim_{n→+∞} u_n = +∞, si et seulement si, lim_{n→+∞} (1/u_n) = 0. Soit une suite réelle (u_n)_{n≥p} telle que u_n < 0,
> n ≥ p. lim_{n→+∞} u_n = −∞, si et seulement si, lim_{n→+∞} (1/u_n) = 0. »

> **Tableau** (p.180), admis : « Nous admettrons les règles suivantes qui nous donnent les limites de la somme et du produit de
> deux suites. »
>
> | lim u_n | lim v_n | lim (u_n + v_n) | lim (u_n v_n) |
> |---|---|---|---|
> | L | L′ | L + L′ | LL′ |
> | +∞ | L′ ≠ 0 | +∞ | ∞ (et on applique la règle des signes) |
> | +∞ | +∞ | +∞ | +∞ |
> | −∞ | −∞ | −∞ | +∞ |
> | +∞ | −∞ | (case vide) | −∞ |

> **Théorème** (p.182), démontré dans l'activité 4 (sauf q ≤ −1) : « Soit (u_n) une suite géométrique définie par u_n = qⁿ,
> n ≥ 0. • Si q > 1 alors lim_{n→+∞} u_n = +∞. • Si |q| < 1 alors lim_{n→+∞} u_n = 0. • Si q ≤ –1 alors la suite (u_n) est
> divergente. » (Le cas q = 1, suite constante, n'est pas mentionné.)

Résultats établis en activité, sans encadré : u_n = f(n) hérite de la limite de f en +∞ (p.176, 179) ; si 0 ≤ |u_n| ≤ v_n à partir
d'un rang et lim v_n = 0 alors lim u_n = 0 (p.176) ; (1 + a)ⁿ ≥ 1 + na (p.181).

### Exercices résolus

Aucun dans ce chapitre.

### Mobiliser ses compétences (p.185)

- **Situation 1** (seule situation) : encadrer le volume d'une boule de rayon 1 en encadrant celui de la demi-boule par deux
  empilements de cylindres de même hauteur (figure F3). 1. Hauteur 1/4. a. Rayons des cylindres C₁, C₂, C₃, C₄ et c₁, c₂, c₃.
  b. Volume de chacun. c. Volumes des empilements S₄ et s₄. d. Encadrement du volume de la boule. 2. n ≥ 5, hauteur 1/n, S_n
  contient la demi-boule, s_n est contenu dans la demi-boule. a. Rayons de C₁, …, C_n ; en déduire le volume V_n de S_n. b. Rayons
  de c₁, …, c_{n−1} ; en déduire le volume v_n de s_n. c. Encadrement du volume de la boule. 3. a. Etablir que
  1² + 2² + 3² + ... + n² = n(n + 1)(2n + 1)/6. b. En déduire que v_n = πn(n − 1)(4n + 1)/(6n³) et V_n = πn(n + 1)(4n − 1)/(6n³).
  c. Limites de (V_n) et (v_n). Que remarque-t-on ? Que peut-on conjecturer sur le volume de la boule ?
  _Complément : rayons C_k : √(1 − ((k − 1)/n)²), c_k : √(1 − (k/n)²) ; S₄ : 25π/32, s₄ : 17π/32 ; donc
  17π/16 ≤ V(boule) ≤ 25π/16 ; limite commune 2π/3 ; boule 4π/3._

### QCM (p.184) : « Cocher la réponse exacte. » (réponses : complément du lecteur)

1. v_n = (−3/√600000)ⁿ, n ≥ 0 : ☐ est convergente ☐ tend vers −∞ ☐ n'a pas de limite. **→ est convergente** (vers 0).
2. (v_n) arithmétique de raison positive : ☐ est convergente ☐ tend vers +∞ ☐ n'a pas de limite. **→ tend vers +∞** (raison
   strictement positive).
3. v_n = nⁿ/(2n), n ≥ 1 : ☐ tend vers 0.5 ☐ tend vers 0 ☐ tend vers +∞. **→ tend vers +∞.**
4. v_n = cos(n²π), n ≥ 1 : ☐ est convergente ☐ est bornée ☐ tend vers +∞. **→ est bornée** (v_n = (−1)ⁿ).
5. v_n = tan(n²π)/(2n), n ≥ 1 : ☐ est constante ☐ tend vers +∞ ☐ tend vers 0. **→ deux réponses justes** : v_n = 0 pour tout n,
   donc elle est constante et tend vers 0. Question à ne pas reprendre telle quelle.

### Vrai ou faux (p.184) : « Répondre par vrai ou faux en justifiant la réponse. » (réponses : complément du lecteur)

1. Si une suite est bornée alors elle est convergente. **Faux** ((−1)ⁿ).
2. Si une suite n'est pas convergente, alors elle tend vers l'infini. **Faux** ((−1)ⁿ).
3. Si une suite tend vers +∞, alors elle est positive à partir d'un certain rang. **Vrai.**
4. Si une suite est strictement positive et convergente, alors sa limite est non nulle. **Faux** (1/n).
5. Si une suite est convergente, alors son inverse est convergente. **Faux** (1/n a pour inverse n).

### Exercices et problèmes (p.186-189) : 20 exercices

- **Ex. 1** (p.186) : déterminer lim u_n : 1. −πn + 1 ; 2. (2n − 1)/(n + 3) ; 3. (−3n + 1)/(2n − 4), n ≥ 3 ; 4. −3n² + 5n ;
  5. −2 + √(3n) ; 6. u₀ = 1, u_{n+1} = −(2/π)u_n ; 7. (−1/3)ⁿ + 3ⁿ ; 8. n³/(−0.3)ⁿ, n ≥ 0.
  _Complément : −∞ ; 2 ; −3/2 ; −∞ ; +∞ ; 0 ; +∞ ; pas de limite (signes alternés, |u_n| → +∞)._
- **Ex. 2** (p.186) : lim u_n : 1. cos(n)/(n + 3) ; 2. sin(n²)/√(n⁴ + 1) ; 3. √(4n² + 1) − n ; 4. (19ⁿ + 2)/(5ⁿ − 17), n ≥ 0.
  _Complément : 0 ; 0 ; +∞ ; +∞._
- **Ex. 3** (p.186) : u_n = (2/3)^{n+2}, n ≥ 0. 1. Montrer qu'elle est convergente, calculer sa limite. 2. a_n = u₀ + u₁ + ... + u_n,
  n ≥ 1. a. Exprimer a_n. b. lim a_n. _Complément : a_n = (4/3)(1 − (2/3)^{n+1}) ; 4/3._
- **Ex. 4** (p.186) : 1. u_n = 2ⁿ − n, n ≥ 0. a. Montrer qu'elle est croissante. b. En déduire que 2ⁿ ≥ n + 1, n ≥ 0.
  2. v_n = 2ⁿ − ½n. Montrer que lim v_n = +∞.
- **Ex. 5** (p.186) : u_n = (n/10 − 1)ⁿ, n ≥ 0. 1. Calculer les onze premiers termes. Quelle conjecture sur la convergence ?
  2. Montrer que pour tout n > 100, u_n > 9ⁿ. 3. En déduire la limite. _Complément : u₁₀ = 0, mais limite +∞._
- **Ex. 6** (p.186) : u_n = (5ⁿ + 2ⁿ)/(5ⁿ − 2ⁿ), n ≥ 1. 1. Montrer que (u_n) est décroissante et minorée par 1. 2. Montrer que sa
  limite est 1. 3. Déterminer un entier k tel que pour tout n > k, u_n < 1.0001. _Complément : k = 10._
- **Ex. 7** (p.186) : u₀ = −1, u_{n+1} = 5u_n + 3. 1. Réel α tel que α = 5α + 3. 2. v_n = u_n − α. a. Montrer que (v_n) est
  géométrique. b. Exprimer v_n puis u_n. c. lim u_n. _Complément : α = −3/4 ; u_n = −3/4 − (1/4)5ⁿ ; −∞._
- **Ex. 8** (p.186) : u₀ = 2, u_{n+1} = −0.2u_n + 1. Mêmes questions (α = −0.2α + 1).
  _Complément : α = 5/6 ; u_n = 5/6 + (7/6)(−0,2)ⁿ ; 5/6._
- **Ex. 9** (p.187) : (u_n) positive, v_n = u_n/(1 + u_n). 1. Montrer que 0 ≤ v_n ≤ 1. 2. Montrer que (u_n) est croissante, si et
  seulement si, (v_n) est croissante. 3. Montrer que si (u_n) est convergente alors (v_n) est convergente. 4. Si (v_n) est
  convergente a-t-on que (u_n) est convergente ? _Complément : non (u_n = n)._
- **Ex. 10** (p.187) : u_n = n²(0.8)ⁿ, v_n = (0.9)ⁿ, n ≥ 1, a_n = u_n/v_n. 1. Calculer a_{n+1}/a_n et montrer que a_{n+1}/a_n ≤ 1,
  n ≥ 17. 2. En déduire un réel c tel que pour tout n ≥ 17, 0 ≤ u_n ≤ c(0.9)ⁿ. 3. Limite de (u_n). _Complément : 0._
- **Ex. 11** (p.187) : 1. Montrer que pour tout x ≥ 0 et tout entier naturel n, (1 + x)ⁿ ≥ 1 + nx. 2. a_n = n!/nⁿ, n ≥ 1. Montrer que
  a_n/a_{n+1} ≥ 2. 3. En déduire que (a_n) est décroissante. 4. Montrer que pour tout n ≥ 1, a_{n+1} ≤ a_n ≤ 1/2^{n−1}. 5. Limite.
- **Ex. 12** (p.187) : u_n = √(n² + 4n) − n − 2, n ≥ 0. 1. Montrer que u_n = 4/(√(n² + 4n) + n + 2) **[sic, signe faux : lire
  −4/(√(n² + 4n) + n + 2)]**. 2. Limite de (u_n). _Complément : 0._
- **Ex. 13** (p.187) : 1. Montrer que pour tout entier non nul n, √(n + 1) − √n ≤ 1/(2√n). 2. S_n = 1/√1 + 1/√2 + ... + 1/√n. a. Valeur
  approchée à 0.001 près des cinq premiers termes. b. Montrer que S_n ≥ 2(√(n + 1) − 1). c. Limite de (S_n).
  _Complément : 1 ; 1,707 ; 2,284 ; 2,784 ; 3,232 ; +∞._
- **Ex. 14** (p.187) : marché divisé en périodes ; d_n, o_n, p_n indices de demande, d'offre et de prix : o_n = 0.5p_n + 50 ;
  d_n = −0.3p_n + 162 ; p_n = 1.05p_{n−1} + 0.5(d_n − o_n) ; p₀ = 100. 1. Calculer o₀ et d₀ puis o₁, d₁, p₁, o₂, d₂ et p₂.
  2. Vérifier que pour tout n ≥ 1, p_n = (3/4)p_{n−1} + 40. 3. Calculer p₃, p₄, ..., p₁₀, représenter A_i(i, p_i), 0 ≤ i ≤ 10.
  Conjecture sur la limite de (u_n) [sic, pour (p_n)] ? 4. a. Réel α tel que α = (3/4)α + 40. u_n = p_n − α. b. Montrer que (u_n)
  est géométrique. c. Exprimer u_n puis p_n. d. En déduire que (p_n) converge vers α, « prix d'équilibre de la denrée étudiée ».
  e. Valeurs des indices O et D à ce prix. _Complément : o₀ = 100, d₀ = 132, p₁ = 115, o₁ = 107,5, d₁ = 127,5, p₂ = 126,25,
  o₂ = 113,125, d₂ = 124,125 ; α = 160 ; p_n = 160 − 60(3/4)ⁿ ; O = 130, D = 114._
- **Ex. 15** (p.188) : droite 𝒟 munie d'un repère (O, i⃗) ; A₀ et A₁ d'abscisses 0 et 1 ; pour tout n ≥ 0, A_{n+2} milieu de
  [A_nA_{n+1}] ; a_n abscisse de A_n. 1. Placer A_n, n ≤ 5, déterminer leurs abscisses. x_n = a_n − a_{n−1}, n ≥ 1. 2. Vérifier que
  x₁ + x₂ + ... + x_n = a_n. 3. Montrer que (x_n) est géométrique. 4. En déduire a_n. 5. lim a_n. 6. Conclure.
  _Complément : 0, 1, 1/2, 3/4, 5/8, 11/16 ; raison −1/2 ; a_n = (2/3)(1 − (−1/2)ⁿ) ; 2/3._
- **Ex. 16** (p.188) : carré de côté 1, coloriage par carrés le long d'une diagonale (figure F4) ; u_n aire coloriée après le n-ième
  carré. 1. Quatre premiers termes. 2. u_n en fonction de n. 3. lim u_n.
  _Complément : 1/4, 5/16, 21/64, 85/256 ; u_n = (1/3)(1 − (1/4)ⁿ) ; 1/3._
- **Ex. 17, Le tamis de Sierpinski** (p.188) : carré de côté 1 divisé en neuf carrés égaux, on colorie le central, puis on recommence
  dans chacun des huit autres, etc. u_n aire coloriée après la n-ième étape. 1. Trois premiers termes. 2. Montrer que
  u_{n+1} = u_n + (1/9)(1 − u_n). 3. v_n = u_n − 1, n ≥ 1. a. Montrer que (v_n) est géométrique. b. lim v_n. c. lim u_n.
  _Complément : 1/9, 17/81, 217/729 ; u_n = 1 − (8/9)ⁿ ; 1._
- **Ex. 18** (p.188-189) : carré ABCD de côté 1, quart de cercle 𝒞₁ de centre B, d'extrémités A et C. B′ milieu de [BC], carré B′CO′C′,
  quart de cercle 𝒞₂ de centre B′, d'extrémités C et C′ (figure F5) ; on réitère. u_n longueur de 𝒞_n, v_n longueur de la spirale
  après 𝒞_n, a_n somme des aires des n premiers carrés. 1. a. Quatre premiers termes de (u_n). b. u_n. c. lim u_n. 2. a. v_n.
  b. lim v_n. 3. a. a_n. b. lim a_n.
  _Complément : u_n = (π/2)(1/2)^{n−1}, 0 ; v_n = π(1 − (1/2)ⁿ), π ; a_n = (4/3)(1 − (1/4)ⁿ), 4/3._
- **Ex. 19, Les flocons de Von Koch** (p.189) : flocon 1, triangle équilatéral de côté 1. Du flocon n au flocon n + 1 : chaque côté
  partagé en 3 segments isométriques, segment central remplacé par deux segments formant avec lui un triangle équilatéral
  (figure F6). c_n nombre de côtés, x_n longueur d'un côté, p_n périmètre, a_n aire. 1. a. Montrer que c₁ = 1 **[sic, lire
  c₁ = 3]** et c_{n+1} = 4c_n. b. c_n. 2. x_n. 3. a. Montrer que (p_n) est géométrique. b. Variations. c. lim p_n. 4. a. Calculer a₁
  et a₂. b. On ajoute sur chaque côté du flocon n un triangle équilatéral de côté x_{n+1} : établir
  a_{n+1} = a_n + (3√3/16)(4/9)ⁿ. 5. a. En déduire que pour tout n ≥ 1,
  a_n = √3/16 + (3√3/16)(1 + 4/9 + ... + (4/9)^{n−1}). b. lim a_n.
  _Complément : c_n = 3·4^{n−1}, x_n = (1/3)^{n−1}, p_n = 3(4/3)^{n−1} → +∞, a₁ = √3/4, a₂ = √3/3, lim a_n = 2√3/5._
- **Ex. 20** (p.189) : f : x ↦ (1 − x^{n+1})/(1 − x). 1. Montrer que f(x) = 1 + x + x² + ... + xⁿ, x ≠ 1. 2. a. Vérifier que f est dérivable
  pour tout réel x différent de 1. b. Calculer de deux façons f′(x). 3. En déduire
  S_n = 1 + 2·½ + 3·(½)² + 4·(½)³ + ... + n·(½)^{n−1}. 4. Pour lim S_n : u_n = n(½)^{n−1}, n ≥ 0. a. Montrer que u_{n+1} ≤ (3/4)u_n, n ≥ 2.
  b. En déduire que u_{n+1} ≤ (3/4)^{n−1}u₂, n ≥ 2. c. Calculer lim S_n. _Complément : S_n = 4 − (n + 2)/2^{n−1} ; 4._

### Avec l'ordinateur (p.190)

Texte imprimé : f(x) = √(4 − x²) sur [−2, 2], courbe 𝒞, repère orthonormé (O, OI⃗, OJ⃗), 𝒟 domaine entre 𝒞 et l'axe des abscisses, d'aire
𝒜 (unité : aire du carré OIKJ). [−2, 2] subdivisé en n intervalles de longueur 1/n ; fonctions paires g et h, égales sur
[k/n, (k + 1)/n[ à √(4 − (k/n)²) et √(4 − ((k + 1)/n)²). s_n et S_n sommes des aires des rectangles sous g et sous h.
a) Calculer s_n et S_n pour n = 4 et n = 10 ; en déduire 57/200 ≤ 𝒜 ≤ 77/200. b) Expliquer s_n ≤ 𝒜 ≤ S_n. c) Démontrer
s_n = (1/n³)(1² + 2² + ... + (n − 1)²) et S_n = (1/n³)(1² + 2² + ... + n²). A. u_n = 1² + 2² + ... + n² : représenter pour n de 1 à 12 ;
démontrer par récurrence u_n = n(n + 1)(2n + 1)/6. B. 1. Démontrer s_n = n(n − 1)(2n − 1)/(6n³) et S_n = n(n + 1)(2n + 1)/(6n³).
2. Représenter s_n et S_n pour n de 1 à 100 (tableur ou calculatrice graphique), conjecturer la limite commune ; valeur de 𝒜 ?

**[Activité incohérente]** : toutes les formules et 57/200, 77/200 (n = 10) correspondent à **f(x) = x² sur [0, 1]** (𝒜 = 1/3), pas au
demi-disque de rayon 2 (𝒜 = 2π). Ne reprendre qu'avec x² sur [0, 1].

### Math-culture (p.191)

- Paradoxe de Zénon d'Elée : Achille court à 10 m/s, la tortue à 1 m/s avec 100 m d'avance. Durée avant de la rattraper :
  10 + 1 + 1/10 + 1/100 + 1/1000 + ... secondes : somme d'une infinité de termes, mais de valeur finie.
  _Complément : 100/9 ≈ 11,1 s._
- Modèle logistique (démographie) : x_{n+1} = μx_n(1 − x_n), μ réel positif, taux combiné de reproduction et de famine. Trois graphiques
  (μ = 0,95 ; 1,60 ; 2,80) : construction en escalier ou en spirale entre la parabole et la droite y = x.

### Notations et vocabulaire du manuel

- lim_{n→+∞} u_n = L, ou lim_n u_n = L. Limites notées L, L′ (ou a dans l'activité 4).
- « converge vers », « convergente », « divergente » (= qui ne converge pas, donc aussi une suite qui tend vers ±∞), « tend vers +∞ ».
- « à partir d'un certain rang », « il existe un entier naturel N tel que si n ≥ N ». ε pour une limite finie, A pour une limite infinie.
- « règle des signes » ; n! ; (u_n)_{n≥p}. « un billion » = 10¹². Point décimal, virgule parfois (0,81).

### Figures

- **F1 (p.175, act. 2)** : droite y = x, courbe C_h croissante passant par (0 ; 1,5), sécantes vers 1,73 ; x₀ = 0, x₁ = 1,5, x₂ ≈ 1,71 sur les
  axes, tiretés. Le texte dit « les trois premiers points A_n(n, x_n) », la figure montre en fait la construction en escalier.
- **F2 (p.175, act. 3)** : points (n, u_n), 1 ≤ n ≤ 14, alternés autour de y = 1 : (1, 0), (2 ; 1,5), (3 ; 0,67), (4 ; 1,25)…
- **Triangles (p.180)** : ABC équilatéral, T₂ triangle des milieux.
- **F3 (p.185)** : demi-disque de rayon 1 ; à gauche c₁, c₂, c₃ intérieurs ; à droite C₁ à C₄ extérieurs ; hauteur 1/4 chacun.
- **F4 (p.188, ex. 16)** : carrés coloriés de côtés 1/2, 1/4, 1/8, 1/16, successifs le long de la diagonale depuis le coin inférieur droit.
- **Ex. 17 (p.188)** : étape 1, carré central de côté 1/3 ; étape 2, plus huit carrés de côté 1/9.
- **F5 (p.188, ex. 18)** : A en haut à gauche, B en haut à droite, C en bas à droite, D en bas à gauche ; carré B′CO′C′ de côté 1/2 à
  droite de [B′C] ; puis B″ milieu de [B′C′] et carré de côté 1/4 au-dessus de [B″C′] ; quarts de cercle formant une spirale.
- **F6 (p.189, ex. 19)** : flocons 1 (triangle), 2 (étoile à 6 branches), 3 ; schéma du remplacement du segment central.

### Bornes de scope

- ✅ INCLUS : définitions formelles (ε, N) et (A, N) ; unicité ; limite de f(n) ; majoration |u_n| ≤ v_n → 0 ; comparaison pour les limites
  infinies ; opérations (combinaison linéaire, produit, inverse, tableau) ; limite de qⁿ ; suites arithmético-géométriques avec
  suite auxiliaire ; sommes géométriques et limites ; inégalité (1 + a)ⁿ ≥ 1 + na ; écriture décimale périodique ; fractales.
- ⛔ NON traité dans ce chapitre : théorème « toute suite croissante majorée converge » ; suites adjacentes ; théorème des gendarmes en
  forme générale (seulement |u_n| ≤ v_n → 0) ; limite et point fixe d'une suite u_{n+1} = f(u_n) par continuité ; passage à la limite dans
  une inégalité ; liste nommée des formes indéterminées (la case +∞ − ∞ est vide, 0 × ∞ exclu par L′ ≠ 0) ; croissances
  comparées générales.

### Lecture

- Pages 173 à 191 toutes vues en image ; agrandissements p.177, 180, 187, 189, 191.
- **Erreurs imprimées** :
  1. **p.187, ex. 12** : u_n = 4/(…) ; juste : **−4/(√(n² + 4n) + n + 2)** (u₀ = −2).
  2. **p.189, ex. 19** : c₁ = 1 ; juste : **c₁ = 3**.
  3. **p.190** : fonction √(4 − x²) incompatible avec toutes les formules (qui sont celles de x² sur [0, 1]) ; « (n–1²) » pour (n − 1)².
  4. p.177, act. 1 : signe manquant au numérateur de v_n (« 3n² 1 ») ; sans effet sur la limite.
  5. p.184, QCM 5 : deux réponses justes. p.187, ex. 14 : « limite de (u_n) » pour (p_n).
  6. p.181, act. 2 : surface habitable « 20 × 10⁶ hectares » invraisemblable (les terres émergées font environ 15 × 10⁹ ha).
  7. p.176 : « suite réel ». p.178 : (U_n) pour (u_n) ; Liber Abaci daté de 1228 (date de la 2ᵉ version ; la première est de 1202).
     p.186 : « Déteminer ». p.182 : « a_n = ; » superflu.
- Doutes `[?]` : p.177, signe de v_n (non imprimé) ; p.191, valeurs de μ lues sur une image très dégradée.

## 2.11 Chapitre 11 : Statistiques (manuel 222343P00, p.192-220)

**Page de garde (p.192)** : « Il n'y a pas de place durable dans le monde pour les mathématiques laides. » (Hardy).

Plan du manuel : page d'introduction (p.193, pas de « Pour commencer ») ; Cours : 1. Médiane et quartiles (1.1 Définition,
p.194-195 ; 1.2 Propriétés de la médiane et des quartiles, p.195-196 ; 1.3 Comparaison de deux séries statistiques, p.196-197) ;
2. Moyenne et écart-type (2.1 Définition, p.197-198 ; 2.2 Propriétés de la moyenne et de l'écart-type, p.198 ; 2.3 Distribution
normale, p.199-201 ; 2.4 Comparaison de deux séries statistiques, p.201-203) ; 3. Comparaison de séries chronologiques
(p.203-204) ; 4. Série statistique à deux variables (4.1 Définition, p.204-209) ; QCM – Vrai – Faux (p.210) ; Mobiliser ses
compétences (p.211) ; Exercices et problèmes (p.212-218) ; Avec l'ordinateur (p.219) ; Math-culture (p.220).

### Introduction (p.193), VERBATIM

> « L'information chiffrée sert à expliquer des phénomènes, à prendre des décisions et à faire des projections. Les données
> numériques sont soit discrètes, soit continues. Dans le cas où les données sont discrètes, le nombre de fois où l'on retrouve
> la même valeur s'appelle effectif de cette valeur. Si cet effectif est exprimé en pourcentage, on parle de fréquence de cette
> valeur. Dans le cas où les données sont continues, on les répartit en classes de même amplitude ou d'amplitudes différentes, on
> prend le centre des classes et on procède comme dans le cas des données discrètes.
> Pour analyser les données dont on dispose : • On représente graphiquement les données à l'aide d'un histogramme, d'un diagramme
> en boite, d'un diagramme en bâtons, d'un diagramme circulaire, d'un polygone des effectifs ou des fréquences etc. • On cherche à
> déterminer les valeurs centrales (ou paramètres de position) de la série ( mode, moyenne, médiane, quartiles). • On cherche à
> déterminer les paramètres de dispersion qui indiquent la tendance qu'ont les valeurs de la distribution d'un caractère à se
> disperser, ou à se regrouper de part et d'autre d'une valeur centrale.
> A chaque valeur centrale, on peut associer des paramètres de dispersion. Le tableau ci-dessous décrit la relation entre
> paramètres de position et paramètres de dispersion. »
>
> | Paramètre de position | Paramètre de dispersion |
> |---|---|
> | Mode, classe modale. | Etendue |
> | Médiane, quartiles. | Ecart interquartile |
> | Moyenne. | Ecart-type, variance. |

### Cours : activités

**1.1 Définition (médiane et quartiles)** (p.194)

- **Activité 1** (p.194) : températures minimales (°C) relevées en 2000 dans plusieurs villes tunisiennes :
  3.5 ; 1.9 ; 1.0 ; 0.7 ; 0.8 ; 0.8 ; 0.6 ; 2.5 ; 1.2 ; 4.3 ; 4.5 ; 3.6 ; 5.5 ; 1.1 ; 0.8 ; 1.4 ; 5.8 ; 1.7 ; 0.1 ; 3.3 ; 2.6 ; 1.5 ;
  2.4 ; 1.0 ; 0.1 ; 1.1. 1. Ranger dans l'ordre croissant. 2. a. Médiane, premier quartile Q₁, troisième quartile Q₃. b. En déduire
  Q₃ − Q₁. 3. Diagramme en boite, interprétation.
  _Complément du lecteur : N = 26 ; Q₁ = x₇ = 0,8 ; médiane x₁₄ = 1,5 ; Q₃ = x₂₀ = 3,3 ; écart 2,5 ; extrêmes 0,1 et 5,8._
- **Activité 2** (p.195) : degré de motivation de 20 élèves (1 = très peu motivé, 2 = peu motivé, 3 = motivé, 4 = très motivé).

  | Modalités | 1 | 2 | 3 | 4 |
  |---|---|---|---|---|
  | Effectifs | 5 | 7 | 6 | 2 |

  1. Médiane, Q₁, Q₃, écart interquartile. 2. Diagramme en boite, interprétation.
  _Complément : Q₁ = x₆ = 2 ; médiane x₁₁ = 2 ; Q₃ = x₁₆ = 3 ; écart 1._
- **Activité 3** (p.195) : âge de 59 patients d'une clinique.

  | Classe | 21-27 | 28-34 | 35-41 | 42-48 | 49-55 | 56-62 | 63-69 |
  |---|---|---|---|---|---|---|---|
  | Effectif | 3 | 7 | 12 | 15 | 12 | 7 | 3 |

  1. Polygone des fréquences cumulées croissantes. 2. En déduire la médiane, Q₁ et Q₃. 3. Écart interquartile, interprétation.
  _Complément, classes lues [21, 28[, [28, 35[… : Q₁ ≈ 37,8 ; médiane = 45,5 ; Q₃ ≈ 53,2 ; écart ≈ 15,5._

**1.2 Propriétés de la médiane et des quartiles** (p.195)

- **Activité 1** (p.195) : salaires (dinars) : minimum 350 ; premier quartile 400 ; médiane 430 ; troisième quartile 600 ;
  maximum 1200. Tous les salaires sont augmentés de 2 % et une indemnité mensuelle de 20 dinars est accordée. Calculer le salaire
  minimum, Q₁, Q₃ et la médiane de la nouvelle série. Que remarque-t-on ?
  _Complément : x ↦ 1,02x + 20 : 377 ; 428 ; 632 ; médiane 458,6 (maximum 1244)._

**1.3 Comparaison de deux séries statistiques** (p.196)

- **Activité 1** (p.196) : taux de caféine de boissons. Série 1 : 0.04 ; 1.09 ; 2.1 ; 1.9 ; 2.9 ; 0.059 ; 0.06 ; 1.87 ; 2.81 ; 2.23 ;
  3.1 ; 5. Série 2 : 0.06 ; 3.32 ; 2.9 ; 3.06 ; 3 ; 2.3 ; 0.9 ; 3.3 ; 1.11 ; 1.88 ; 1.05 ; 3.21. 1. Diagrammes en boite. 2. En
  comparant médiane et écart interquartile, citer la série qui contient les boissons ayant constamment un taux plus élevé.
  _Complément : série 1 : Q₁ = 1,09, médiane 2,1, Q₃ = 2,9 ; série 2 : 1,11 ; 2,9 ; 3,21._
- **Activité 2** (p.196) : relevés pluviométriques (mm) de 25 stations tunisiennes.
  Année 2000 : 741.1 ; 436.4 ; 345.5 ; 476.3 ; 454 ; 335.1 ; 311.0 ; 390.6 ; 425.9 ; 490.0 ; 261.4 ; 1822 ; 1422 ; 1327 ; 270.9 ;
  94.6 ; 93.1 ; 104.1 ; 80.6 ; 28.5 ; 97.8 ; 51.3 ; 59.2 ; 37.5 ; 74.7.
  Année 2001 : 928.3 ; 489.2 ; 416.1 ; 402.8 ; 403.1 ; 320.2 ; 304.2 ; 324.8 ; 325.1 ; 401.8 ; 316.8 ; 113.1 ; 258.8 ; 231.7 ; 200.2 ;
  220.3 ; 107.9 ; 86.5 ; 107.1 ; 27.7 ; 74.7 ; 58.0 ; 25.5 ; 43.0 ; 81.0.
  1. Regrouper en classes d'amplitude 300. 2. Centres des classes. 3. Polygone des fréquences cumulées croissantes. 4. Diagrammes en
  boites des deux séries, interprétation.
  _Complément, classes [0, 300[, [300, 600[… : 2000 : 12, 9, 1, 0, 2, 0, 1 ; 2001 : 14, 10, 0, 1. Données brutes : 2000 : Q₁ = 93,1,
  médiane 311, Q₃ = 454 ; 2001 : 86,5 ; 231,7 ; 325,1._
- **Activité 3** (p.197) : poids (kg) de pères et de leurs fils aînés âgés entre trois et quatre ans.
  Pères : 77 ; 93 ; 100 ; 89 ; 84 ; 93 ; 84 ; 84 ; 72 ; 92 ; 96 ; 99 ; 88 ; 73 ; 88 ; 82 ; 85 ; 95 ; 77 ; 73 ; 87 ; 82 ; 79 ; 86 ; 88 ; 86 ; 79 ;
  86 ; 84 ; 77 ; 87 ; 84. Fils : 17.8 ; 18.5 ; 18.5 ; 17.8 ; 18.5 ; 18.5 ; 18 ; 17.8 ; 17.3 ; 17.8 ; 19.1 ; 18.8 ; 18.3 ; 17.3 ; 18.5 ;
  17.8 ; 17.5 ; 18.8 ; 18 ; 17.8 ; 19.1 ; 18.5 ; 18 ; 18.3 ; 18 ; 17.8 ; 17.5 ; 17.8 ; 18 ; 18 ; 18.5 ; 17.8.
  1. Diagrammes en boite. 2. m₁, e₁ (m₂, e₂) médiane et écart interquartile de la série 1 (2). a. Calculer e₁/m₁ et e₂/m₂.
  b. Comparer les dispersions, interpréter.
  _Complément : pères 82 ; 86 ; 89, e₁/m₁ ≈ 8,1 % ; fils 17,8 ; 18 ; 18,5, e₂/m₂ ≈ 3,9 %._

**2.1 Définition (moyenne et écart-type)** (p.197)

- **Activité 1** (p.197) : diamètre (au centième de millimètre) de 100 pièces.

  | Diamètre | 60.56 | 60.57 | 60.58 | 60.59 | 60.60 | 60.61 | 60.62 |
  |---|---|---|---|---|---|---|---|
  | Effectif | 25 | 20 | 19 | 11 | 10 | 9 | 6 |

  1. Moyenne. 2. σ écart-type ; un réglage de la machine s'impose dès que σ > 0.13. Faut-il régler la machine ?
  _Complément : moyenne 60,5812 ; σ ≈ 0,0186 : non avec 0,13 (seuil sans doute voulu : 0,013, qui donnerait oui)._
- **Activité 1** [sic, seconde activité 1] (p.198) : « Le tableau ci-dessous donne la répartition de 220 employés d'une entreprise en
  fonction de leur charge horaire durant une semaine. » **[Tableau erroné : le manuel imprime par erreur celui de la fluorescence
  (p.199), d'effectif total 80 ; les données des 220 employés manquent.]** 1. Centre des classes, polygone des effectifs. 2. Moyenne
  et écart-type σ.

**2.2 Propriétés de la moyenne et de l'écart-type** (p.198)

- **Activité 1** (p.198) : prix de vente (dinars) : minimum 28 ; premier quartile 89 ; médiane 173 ; troisième quartile 212 ; maximum 310
  (la case d'angle porte un « 3.5 » sans objet). Augmentation de 2 % puis majoration de 3 dinars. 1. Calculer le prix de vente moyen et
  l'écart type de la nouvelle série. 2. Que remarque-t-on ? **[Énoncé incomplet : moyenne et écart-type de départ non donnés ; on peut
  seulement écrire Y̅ = 1,02X̅ + 3 et σ′ = 1,02σ.]**

**2.3 Distribution normale** (p.199)

- **Activité 1** (p.199) : fluorescence de la chlorophylle (millivolts) dans un océan.

  | Fluorescence | [15, 20[ | [20, 25[ | [25, 30[ | [30, 35[ | [35, 40[ | [40, 45[ |
  |---|---|---|---|---|---|---|
  | Effectif | 8 | 13 | 21 | 20 | 14 | 4 |

  1. Centres, polygone des effectifs. 2. Moyenne et écart-type σ. 3. Pourcentage de chlorophylle dont la fluorescence appartient à
  a. [X̅ − σ, X̅ + σ] ; b. [X̅ − 2σ, X̅ + 2σ] ; c. [X̅ − 3σ, X̅ + 3σ]. _Complément : N = 80 ; X̅ ≈ 29,44 ; σ ≈ 6,73._
- **Activité 2** (p.199) : histogramme des tailles (cm) de 39 élèves (figure F1). 1. Moyenne et écart-type. 2. Intervalles centrés en X̅
  dans lesquels se situent 68 %, 95 % et 99 % des élèves.
  _Complément : effectifs 3, 5, 9, 11, 5, 4, 2 ; X̅ ≈ 147,4 ; σ ≈ 13,9 (dernier centre pris à 176,5)._
- **Activité 3** (p.200) : histogramme des durées de 95 communications (minute) d'un abonné pendant un mois (figure F2). 1. Tableau :
  classes, centres, effectifs, fréquences. 2. a. Durée moyenne ? b. Durée la plus fréquente ? 3. Écart-type σ. 4. a. Distribution
  normale ? b. Etait-il possible de répondre à partir de l'histogramme ?
  _Complément : [0, 1[ 7 ; [1, 3[ 12 ; [3, 5[ 16 ; [5, 10[ 25 ; [10, 15[ 15 ; [15, 18[ 12 ; [18, 20[ 8 ; X̅ ≈ 8,59 ; σ ≈ 5,80 ; classe modale
  [3, 5[ (plus haut rectangle) ; non normale._
- **Activité 4** (p.200) : QI de 1200 élèves, moyenne 100, écart-type 15, distribution normale. Pourcentage des élèves ayant un QI
  1. entre 85 et 115 ; 2. entre 70 et 130 ; 3. entre 55 et 145 ; 4. inférieur à 55 ou supérieur à 145 ; 5. inférieur à 145.
  _Complément : 68 % ; 95 % ; 99 % ; 1 % ; 99,5 %._
- **Activité 5** (p.201) : taux de cholestérol et de glycémie, distributions normales. 1. Cholestérol : 95 % des taux entre 0.5 et 1.5 g/l.
  a. Moyenne et écart-type. b. Intervalle contenant 99 % des taux ? 2. Glycémie : moyenne 0.97 g/l, écart-type 0.09 g/l. Pourcentage
  des individus dont le taux est compris entre a. 0.88 et 1.06 ; b. 0.79 et 1.15 ; c. 0.7 et 1.24.
  _Complément : 1 et 0,25 ; [0,25 ; 1,75] ; 68 % ; 95 % ; 99 %._

**2.4 Comparaison de deux séries statistiques** (p.201)

- **Activité 1** (p.201) : structure de la population tunisienne par tranches d'âge (%).

  | Tranche d'âge | 0-4 ans | 5-14 ans | 15-59 ans | 60-95 ans | Total |
  |---|---|---|---|---|---|
  | Année 1990 | 12.4 | 24.3 | 55.6 | 7.7 | 100 |
  | Année 2000 | 8.6 | 21.3 | 61.0 | 9.1 | 100 |

  1. Moyenne d'âge et écart-type de chaque série. 2. a. Comparer la dispersion autour de la moyenne. b. Commenter. 3. Peut-on prévoir la
  structure de la population dans 10 ans ?
  _Complément, centres 2,5 ; 10 ; 37,5 ; 78 : 1990 : ≈ 29,6 et σ ≈ 20,0 ; 2000 : ≈ 32,3 et σ ≈ 19,7._
- **Activité 2** (p.201) : échantillon A : 4, 6, 8, 10, 12, 14, 16 ; échantillon B : 4, 7, 9, 10, 11, 13, 16. 1. Moyenne et écart-type.
  2. Lequel présente les mesures les moins dispersées ? _Complément : 10 et 4 ; 10 et ≈ 3,63 ; B._
- **Activité 3** (p.202) : temps de cinq athlètes.

  | | 1500 m | 5000 m |
  |---|---|---|
  | Coureur 1 | 3′58″17 | 14′58″12 |
  | Coureur 2 | 4′05″48 | 14′47″08 |
  | Coureur 3 | 4′12″97 | 15′37″85 |
  | Coureur 4 | 4′08″29 | 13′57″70 |
  | Coureur 5 | 4′00″12 | 14′48″34 |

  1. a. Pour chaque série, quotient de l'écart-type par la moyenne. b. Laquelle des courses a les temps les plus dispersés autour de la
  moyenne ? 2. a. Médiane, Q₁, Q₃ de chaque série. b. Écarts interquartiles relatifs ; peut-on les utiliser pour répondre à 1.b ?
  _Complément : 1500 m : 245,01 s, σ ≈ 5,39, 2,2 % ; 5000 m : 889,82 s, σ ≈ 31,94, 3,6 % (le plus dispersé) ; écarts interquartiles
  relatifs ≈ 3,3 % et 1,2 % : ordre inverse, donc non._
- **Activité 4** (p.202) : pourcentage de la population active occupée en Tunisie.

  | | 1994 | 1997 | 1999 | 2000 | 2001 | 2002 | 2003 | 2004 |
  |---|---|---|---|---|---|---|---|---|
  | X : Agriculture et Pêche | 21.9 | 22.0 | 22.7 | 22.1 | 22.0 | 21.0 | 21.4 | 16.3 |
  | Y : Industrie, Mines, Energie, Bâtiment et travaux public | 35.0 | 34.0 | 33.8 | 33.2 | 33.9 | 33.9 | 33.3 | 34.3 |

  Dans quel secteur les pourcentages sont-ils les moins dispersés autour de la moyenne ?
  _Complément : X : 21,175, σ ≈ 1,90 (9,0 %) ; Y : 33,925, σ ≈ 0,53 (1,6 %) ; Y._
- **Activité 5** (p.203) : un élève a 12 en mathématiques (moyenne de la classe 10, σ₁ = 1) et 16 en histoire (moyenne 14, σ₂ = 2). Dans
  quelle matière est-il le mieux classé ? _Complément : écarts réduits 2 et 1 ; mathématiques._

**3. Comparaison de séries chronologiques** (p.203)

- **Activité 1** (p.203) : trois courbes du taux de scolarisation des 6-12 ans (filles, garçons, total), 1970-1971 à 2000-2001 (figure F3).
  1. Coefficients multiplicateurs, arrondis au dixième, de 1980-1981 à 1990-1991. 2. Même question de 1990-1991 à 2000-2001. 3. Peut-on
  prévoir l'évolution du taux dans dix années ?
  _Complément : l'axe porte « 1989-1990 » et non 1990-1991 ; lecture ≈ : filles 59 → 84 (1,4), garçons 78 → 92 (1,2), total 68 → 88
  (1,3) ; puis 91 pour les trois (1,1 ; 1,0 ; 1,0)._
- **Activité 2** (p.203-204) : effectifs des élèves suivant leur orientation.

  | | Scientifiques | Techniques | Lettres | Economie-Gestion |
  |---|---|---|---|---|
  | 1975-1976 | 7945 | 1264 | 3376 | – |
  | 1980-1981 | 10552 | 2045 | 7101 | – |
  | 1985-1986 | 21077 | 2755 | 16895 | – |
  | 1990-1991 | 23261 | 2637 | 22458 | – |
  | 1994-1995 | 20234 | 6642 | 14614 | 8028 |
  | 1997-1998 | 29891 | 9338 | 18421 | 10105 |
  | 1998-1999 | 33046 | 10425 | 19080 | 12030 |
  | 2000-2001 | 33967 | 10874 | 17438 | 13859 |

  1. Courbes d'évolution des sections sciences, techniques et lettres sur un même graphique (indice 100 en 1975-1976). 2. a. En quelle
  année scolaire y a-t-il eu une baisse de l'effectif en lettres ? b. Durant cette même année, baisse en mathématiques et sciences ? en
  techniques ? 3. Pourcentages d'augmentation de 1994-1995 à 2000-2001. 4. Section économie et gestion, introduite en 1994-1995. a. Compléter
  le tableau (effectif ; coefficient multiplicateur arrondi au centième, 1 en 1994-1995 ; indice, 100 en 1994-1995) pour 1994-1995,
  1997-1998, 1998-1999, 2000-2001. b. Sections les plus demandées à partir de 1994-1995 ?
  _Complément : baisse en 1994-1995 (et de nouveau en 2000-2001) ; sciences en baisse, techniques en hausse en 1994-1995 ; +67,9 % ;
  +63,7 % ; +19,3 % ; coefficients 1 ; 1,26 ; 1,50 ; 1,73 ; indices 100 ; 126 ; 150 ; 173._
- **Activité 3** (p.204) : dosage de l'ADN (unité arbitraire) dans le noyau d'une cellule au cours de sa division.

  | Temps | 0h | 1h | 1h45 | 1h50 | 3h | 5h50 | 7h | 9h | 10h | 12h | 13h45 | 13h50 | 15h |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Quantités d'ADN | 8 | 8 | 8 | 4 | 4 | 4 | 5 | 7 | 8 | 8 | 8 | 4 | 4 |

  1. Courbe d'évolution. 2. Interpréter les variations.

**4.1 Définition (série statistique à deux variables)** (p.204)

- **Activité 1** (p.205) : classe de 3ᵉ année, 30 élèves ; X moyenne en mathématiques au deuxième trimestre, Y au troisième. Couples (X ; Y),
  élèves 1 à 30 : (8.5 ; 13.25), (14.5 ; 16.5), (10.25 ; 8.75), (17.25 ; 19.25), (9.25 ; 16.25), (10 ; 9.5), (3.25 ; 7.25), (11.5 ; 15.25),
  (8.5 ; 12.25), (12.75 ; 15.75), (7.5 ; 10.75), (6.25 ; 6.25), (1 ; 6.5), (3 ; 7.25), (9 ; 10.25), (13.5 ; 15), (14.75 ; 14.25),
  (16.75 ; 15.25), (7.5 ; 12), (10.25 ; 6.75), (12.5 ; 12), (9.5 ; 9.5), (11 ; 8.5), (15.25 ; 14), (7 ; 6), (5 ; 5.5), (2.25 ; 2),
  (15.5 ; 14), (12 ; 13.5), (4.5 ; 6.75).
  1. a. X̅ et σ_X. b. Y̅ et σ_Y. c. Comparer les dispersions. 2. a. Représenter, repère orthogonal, les points M(X, Y). b. Placer G(X̅, Y̅).
  c. Que dire de l'affirmation : « les points du nuage se répartissent sensiblement autour d'une droite passant par le point G » ?
  _Complément : X̅ ≈ 9,66, σ_X ≈ 4,33 ; Y̅ = 11, σ_Y ≈ 4,10._
- **Activité 2** (p.206) : X âge (années), Y consommation maximale de dioxygène VO₂max ; nuage, G et droite D : y = −0.42x + 52.9 (figure F4).
  1. Comment se répartissent les points autour de D ? 2. Estimer la VO₂max d'un sujet de 17 ans. 3. Estimer l'âge quand la VO₂max vaut
  30 mL.min⁻¹.Kg⁻¹. _Complément : ≈ 45,8 ; ≈ 54,5 ans._
- **Activité 3** (p.206-207) : masse X (kg) et surface corporelle Y (m²) de 15 sujets.

  | X | 15 | 20 | 25 | 29 | 34 | 39 | 44 | 50 | 55 | 60 | 65 | 70 | 74 | 80 | 85 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Y | 0.58 | 0.7 | 0.8 | 0.9 | 1 | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 | 1.56 | 1.64 | 1.74 | 1.8 | 1.9 |

  1. a. X̅ et σ_X. b. Y̅ et σ_Y. 2. Nuage donné. a. Placer G. b. Partie (I) : sujets 1 à 8 ; partie (II) : sujets 9 à 15 ; G₁ et G₂ points
  moyens. Vérifier que G, G₁ et G₂ sont alignés et tracer (G₁G₂). c. Répartition des points autour de (G₁G₂) ? 3. Estimer la surface
  corporelle d'un sujet qui pèse 61 KG.
  _Complément : X̅ ≈ 49,67, σ_X ≈ 21,68 ; Y̅ ≈ 1,275, σ_Y ≈ 0,405 ; G₁(32 ; 0,9475), G₂(≈ 69,86 ; ≈ 1,649) ; y ≈ 0,0185x + 0,355 ; ≈ 1,48 m²._
- **Activité 4** (p.208) : la quantité offerte (milliers d'unités) est proportionnelle au prix unitaire (dinars). 1. a. Compléter le tableau
  sachant que pour 2.5 dinars la quantité offerte est 280000 unités (prix : 2.15 ; 2.26 ; 2.40 ; 2.57 ; 2.63 ; 2.75 ; 2.82 ; 2.90). b. Ajustement
  affine D de (X, Y). 2. Quantités demandées (milliers), mêmes prix : 360 ; 345 ; 325 ; 300 ; 290 ; 275 ; 265 ; 250. Ajustement affine D′ de
  (X′, Y′). 3. Déterminer graphiquement le prix d'équilibre (offre égale à la demande).
  _Complément : y = 112x : 240,8 ; 253,12 ; 268,8 ; 287,84 ; 294,56 ; 308 ; 315,84 ; 324,8 ; D′ (4 + 4 points) : y ≈ −145,35x + 673,34 ; prix
  d'équilibre ≈ 2,62 dinars._
- **Activité 5** (p.208) : population scolaire de 3ᵉ année secondaire : 1997 : 67755 ; 1998 : 74581 ; 1999 : 79266 ; 2000 : 76138 ; 2001 : 80123 ;
  2002 : 90087. 1. Ajustement affine. 2. Estimation en octobre 2010.
  _Complément : G₁(1998 ; ≈ 73 867), G₂(2001 ; 82 116) ; pente ≈ 2749,6 ; ≈ 106 862 élèves._
- **Activité 6** (p.209) : étudiants dans trois universités, 2002-2003.

  | Y : Université \ X : Secteur | Sciences fondamentales | Lettres, arts, sciences humaines et islamiques | Sciences médicales et biologiques | Sciences juridiques, économiques et gestion | Sciences techniques |
  |---|---|---|---|---|---|
  | Tunis - El-Manar | 10044 | 3814 | 6292 | 19752 | 3284 |
  | Université du centre | 6335 | 17398 | 6378 | 15393 | 4814 |
  | Université du sud | 10730 | 11191 | 2240 | 17540 | 5298 |

  1. Tableau de chacune des distributions marginales de X et Y. 2. a. Histogramme en bâtons de la distribution marginale de X. b. Diagramme
  circulaire de celle de Y. 3. a. Secteur le plus demandé ? b. Université qui accueille le plus d'étudiants ?
  _Complément : X : 27 109 ; 32 403 ; 14 910 ; 52 685 ; 13 396 ; Y : 43 186 ; 50 318 ; 46 999 ; total 140 503._
- **Activité 7** (p.209) : dix personnes jettent 5 pièces de monnaie identiques, on compte le nombre de « face » ; 1000 jets.

  | Y : Nombre de faces \ X : Numéro de la personne | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Totaux |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | 0 | 4 | 3 | 5 | 3 | 4 | 3 | 5 | 4 | 4 | 3 | 38 |
  | 1 | 15 | 12 | 17 | 14 | 15 | 13 | 16 | 15 | 14 | 13 | 144 |
  | 2 | 34 | 29 | 39 | 32 | 35 | 34 | 38 | 37 | 34 | 30 | 342 |
  | 3 | 29 | 24 | 32 | 27 | 29 | 29 | 32 | 31 | 28 | 26 | 287 |
  | 4 | 16 | 15 | 18 | 16 | 17 | 16 | 18 | 18 | 16 | 14 | 164 |
  | 5 | 3 | 2 | 3 | 2 | 3 | 2 | 3 | 3 | 2 | 2 | 25 |
  | Totaux (imprimés) | 100 | 85 | 113 | 95 | 102 | 98 | 112 | 108 | 99 | 88 | 1000 |

  **[Totaux de colonnes faux]** : les sommes réelles sont 101, 85, 114, 94, 103, 97, 112, 108, 98, 88 (total 1000).
  1. a. Polygone des fréquences cumulées croissantes de la distribution marginale de Y. b. Pourcentage de jets avec moins de deux faces ?
  2. a. Tableau de la distribution marginale de X. b. X̅ et σ_X. 3. a. Nuage de points de (X, Y) et point moyen. b. Est-il possible de donner
  un ajustement affine ? _Complément : 18,2 % ; X̅ ≈ 5,50, σ_X ≈ 2,82 ; Y̅ = 2,47._

### Cours : résultats à retenir (VERBATIM)

Le manuel distingue des encadrés saumon (cours) et des encadrés bleus en marge (aide). Aucune démonstration n'est imprimée.

> **Encadré** (p.194) : « Soit X une série statistique de valeurs (x₁, …, x_N) rangées dans l'ordre croissant.
> Le réel x_{[N/4]+1} (où [N/4] est la partie entière de N/4) est dit premier quartile de X.
> Le réel x_{[N/2]+1} (où [N/2] est la partie entière de N/2) est dit médiane de X.
> Le réel x_{[3N/4]+1} (où [3N/4] est la partie entière de 3N/4) est dit troisième quartile de X. »

> **Encadré** (p.194) : « Soit X une série statistique de valeurs (x₁, …, x_N) rangées dans l'ordre croissant. Soit Q₁ le premier quartile et
> Q₃ le troisième quartile. On appelle écart interquartile la différence Q₃ – Q₁. »

> **Marge** (p.194) : « Soit une série statistique X dont les valeurs sont rangées dans l'ordre croissant. La médiane de X est telle que au
> moins 50% des valeurs lui sont inférieures et au moins 50% des valeurs lui sont supérieures. Le premier quartile de X est tel que au moins
> 25% des valeurs lui sont inférieures et au moins 75% des valeurs lui sont supérieures. Le troisième quartile de X est tel que au moins 75%
> des valeurs lui sont inférieures et 25% des valeurs lui sont supérieures. L'écart interquartile est l'étendue de la distribution sur laquelle
> se trouve concentrée la moitié des éléments dont les valeurs de X sont les moins différentes de la médiane. On exclut alors de la
> distribution les 25% des valeurs les plus faibles et les 25% des valeurs les plus élevées. »

> **Marge** (p.194) : « Le diagramme en boite est un moyen de résumer une série statistique à l'aide de cinq valeurs : la valeur la plus faible,
> la valeur la plus élevée, le premier quartile, la médiane et le troisième quartile. »

> **Marge** (p.195) : « Soit une série statistique X dont les valeurs sont groupées en classes. L'abscisse du point de la courbe des fréquences
> cumulées croissantes d'ordonnée 0.5 est une valeur convenable de la médiane de X. L'abscisse du point de la courbe des fréquences cumulées
> croissantes d'ordonnée 0.25 est une valeur convenable du premier quartile de X. L'abscisse du point de la courbe des fréquences cumulées
> croissantes d'ordonnée 0.75 est une valeur convenable du troisième quartile de X. »

> **Encadré** (p.196) : « Soit X une série statistique de valeurs (x₁ , ..., x_N) rangées dans l'ordre croissant, de médiane m et de quartiles
> Q₁ et Q₃. Soit a et b deux réels tels que a > 0 et Y la série statistique de valeurs (ax₁ + b, …, ax_N + b). Alors Y est de médiane am + b et
> de quartiles aQ₁ + b et aQ₃ + b. »

> **Marge** (p.196) : « Pour comparer deux séries statistiques, on représente le diagramme en boite de chacune d'elles et on les lit à la même
> échelle. »

> **Marge** (p.197) : « L'écart interquartile relatif d'une série statistique à une variable quantitative est égal au quotient de l'écart
> interquartile par la médiane de la série. C'est un nombre sans unité qui peut être exprimé en pourcentage. On utilise l'écart interquartile
> relatif lorsqu'on veut comparer les dispersions autour de la médiane de deux séries statistiques dont les valeurs respectives ont des ordres
> de grandeur différents. Plus l'écart interquartile relatif est faible, plus la dispersion autour de la médiane est faible. »

> **Marge** (p.197) : « L'écart-type est une mesure de dispersion qu'on utilise pour mesurer la dispersion des valeurs d'une variable statistique
> à variable quantitative autour de la moyenne de cette série. »

> **Encadré** (p.198) : « Soit X une série statistique de valeurs x₁, …, x_p d'effectifs respectifs n₁,…, n_p. On désigne par N l'effectif total
> (c'est à dire N = n₁ + n₂ +…+ n_p). Le réel X̅ = (1/N) Σ_{i=1}^{p} n_i x_i est la moyenne de la série. Le réel
> V = (1/N) Σ_{i=1}^{p} n_i x_i² – X̅² est la variance de la série. Le réel σ = √V est l'écart-type de la série. »

> **Encadré** (p.198) : « Soit X une série statistique de valeurs (x₁, …, x_N) de moyenne X̅ et d'écart-type σ. Soit a et b deux réels et Y la
> série statistique de valeurs (ax₁+ b, …, ax_N + b). On désigne par Y̅ et σ' la moyenne et l'écart-type de Y. Alors Y̅ = aX̅ + b et
> σ' = |a| σ. »

> **Encadré** (p.200) : « Soit X une série statistique de moyenne X̅ et d'écart-type σ. On dit que X est une distribution normale ou gaussienne
> lorsque le polygone des effectifs est tel que environ • 68% des effectifs sont situés dans l'intervalle [X̅ − σ, X̅ + σ], • 95% des effectifs
> sont situés dans l'intervalle [X̅ − 2σ, X̅ + 2σ], • 99% des effectifs sont situés dans l'intervalle [X̅ − 3σ, X̅ + 3σ]. Dans ce cas, le polygone
> des effectifs a la forme d'une cloche symétrique par rapport à la moyenne. »

> **Marge** (p.200) : « Le QI est le quotient intellectuel, il est égal au quotient de l'âge mental par l'âge exact exprimé sous forme d'un
> pourcentage. »

> **Marge** (p.201) : « Soient X et Y deux séries statistiques dont les valeurs ont le même ordre de grandeur et d'écarts- type respectifs σ et
> σ'. Plus l'écart- type est faible, plus la dispersion autour de la moyenne est faible. »

> **Encadré** (p.202) : « Soit X une série statistique de moyenne X̅ et d'écart-type σ. Le réel σ/X̅ est dit écart-type relatif de X. Il peut-être
> [sic] exprimé en pourcentage. »

> **Marge** (p.202) : « Pour comparer deux séries statistiques qui n'ont pas le même ordre de grandeur, on peut comparer leurs écarts-type
> relatifs respectifs. Plus l'écart-type relatif est faible, plus la dispersion autour de la moyenne est faible. »

> **Marge** (p.203) : « Soit une série à variable statistique X de moyenne X̅ et d'écart-type σ. L'écart d'une valeur x de la variable par rapport
> à la moyenne en unités d'écarts-type est égale à (x − X̅)/σ. On l'utilise pour comparer la dispersion de deux valeurs prises par deux variables
> statistiques, par rapport à leurs moyennes respectives. »

« Il arrive que l'on soit amené à effectuer deux séries de mesure sur un même échantillon et que l'on s'interroge sur les relations possibles
entre ces mesures. On dit alors que l'on a une série statistique à deux variables. » (p.204)

> **Encadré** (p.204) : « On dit qu'un couple (X, Y) de variables statistiques définit une série double si les deux variables X et Y sont
> observées simultanément sur une même population. Dans le cas où X et Y sont quantitatives, la série double correspondante est l'ensemble des
> couples de valeurs numériques prises respectivement par X et Y. »

> **Encadré** (p.204) : « Soit (X, Y) une série statistique double. La distribution marginale de la variable X est la distribution des
> différentes valeurs prises par la variable X. La distribution marginale de la variable Y est la distribution des différentes valeurs prises
> par la variable Y. »

> **Encadré** (p.206) : « Le plan est muni d'un repère. Soit (X, Y) une série statistique double. Le nuage de points représentant la série (X, Y)
> est l'ensemble des points M(x, y) où (x, y) est un couple de valeurs numériques prises respectivement par X et Y. Si on désigne par X̅ et Y̅ les
> moyennes respectives des séries X et Y alors le point G (X̅, Y̅) est appelé point moyen du nuage de points. »

> **Marge** (p.206) : « La droite D est un ajustement affine du nuage de points de la série double (X , Y). »

> **Marge** (p.206) : « Soit (X, Y) une série double et D un ajustement affine du nuage de points. Si x est une valeur donnée de la variable X
> alors l'ordonnée du point de D d'abscisse x est une estimation de la valeur de la variable Y correspondante. Si y est une valeur donnée de la
> variable Y alors l'abscisse du point de D d'ordonnée y est une estimation de la valeur de la variable X correspondante. »

> **Encadré** (p.208) : « Soit (X, Y) une série statistique double et G son point moyen. On scinde le nuage de point [sic] de (X, Y) en deux
> parties contenant à peu près le même nombre de points obtenant ainsi deux nuages de points. On désigne par G₁ et G₂ les points moyens de ces deux
> nuages. La droite (G₁G₂) passe par le point G et définit un ajustement affine du nuage de points représentant la série statistique double
> (X, Y). »

### Exercices résolus

Aucun dans ce chapitre.

### Mobiliser ses compétences (p.211)

- **Situation 1 : Variable centrée réduite** : X série de valeurs x₁, …, x_n, moyenne X̅, écart-type σ. Z série de valeurs z_i = (x_i − X̅)/σ,
  i ∈ {1, 2, …, n} (z_i est appelé variable centrée réduite en x_i). Vérifier que Z a pour moyenne 0 et pour écart-type 1.
- **Application 1** : trois groupes de candidats ingénieurs I, II, III ; moyennes des scores 82, 93, 24 ; écarts-type 7, 2, 9. A, B, C (groupes
  I, II, III) ont obtenu 76, 89, 21. Laquelle est la plus performante dans son groupe ?
  _Complément : z ≈ −0,86 ; −2 ; −0,33 : C._
- **Application 2** : QI de 480 élèves.

  | Centre | 70 | 74 | 78 | 82 | 86 | 90 | 94 | 98 | 102 | 106 | 110 | 114 | 118 | 122 | 126 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Effectif | 4 | 9 | 16 | 28 | 45 | 66 | 85 | 72 | 54 | 38 | 27 | 18 | 11 | 5 | 2 |

  1. X̅ et σ. 2. Remplir la ligne z = (x − X̅)/σ. a. Polygone des effectifs en fonction de la variable centrée réduite. b. Distribution normale ?
  _Complément : X̅ ≈ 95,97 ; σ ≈ 10,47 ; en comptant les centres : 75 % à ±σ, 93,5 % à ±2σ, 100 % à ±3σ ; allure en cloche, à peu près normale._

### QCM (p.210) : « Cocher la réponse exacte. » (réponses : complément du lecteur)

1. Diagramme en boite : minimum 5, Q₁ = 17, médiane 26, Q₃ = 28, maximum 32. 50 % des valeurs appartiennent à : ☐ [17, 28] ☐ [5, 32]
   ☐ [17, 26]. **→ [17, 28].**
2. Série (x₁, ..., x_N) de médiane m_e et de quartiles Q₁ et Q₃. La série (2x₁+5, …, 2x_N+5) a respectivement pour médiane, premier quartile et
   deuxième quartile [sic, pour troisième] : ☐ 2m_e+5, 2Q₁+5 et 2Q₃+5 ☐ 2m_e+5, 2Q₃+5 et 2Q₁+5 ☐ 2m_e+5, Q₁ et Q₃. **→ la première.**
3. Série de moyenne m et d'écart-type σ. La série (–x₁+100, ..., –x_N+100) a pour moyenne et écart type : ☐ –m+100 et –σ+100 ☐ m+100 et σ+100
   ☐ –m+100 et σ. **→ –m+100 et σ.**
4. Distribution gaussienne de moyenne 12.5 et d'écart-type 1 ; 68 % des valeurs appartiennent à : ☐ [10.5, 14.5] ☐ [9.5, 12.5] ☐ [11.5, 13.5].
   **→ [11.5, 13.5].**
5. X : 15, 20, 10, 11 ; Y : 5, 5, 4, 2. Le point moyen a pour coordonnées : ☐ (20, 5) ☐ (14, 4) ☐ (21, 8). **→ (14, 4).**

### Vrai ou faux (p.210) : « Répondre par vrai ou faux en justifiant la réponse. » (réponses : complément du lecteur)

1. Il existe un réel tel que 50 % des valeurs d'une variable statistique lui sont inférieures et 50 % de ses valeurs lui sont supérieures.
   **Vrai** (la médiane, « au moins 50 % »).
2. La médiane d'une série ne change pas lorsqu'on change la valeur la plus faible ou la valeur la plus élevée. **Vrai** si la valeur changée reste
   la plus faible (ou la plus élevée) ; énoncé imprécis.
3. Si X est une distribution gaussienne alors 50 % des valeurs de X sont inférieures à la moyenne. **Vrai** (symétrie, « environ »).
4. Si la droite D est un ajustement affine d'une série double alors tout point du nuage appartient à D. **Faux.**
5. Toute série statistique double possède au moins un ajustement affine. **[?]** Avec l'encadré p.208, (G₁G₂) existe presque toujours (vrai) ; avec
   l'activité 7 p.209, un ajustement n'a pas toujours de sens (faux). Ne pas reprendre telle quelle.

### Exercices et problèmes (p.212-218) : 21 exercices

- **Ex. 1** (p.212) : moyennes générales, arrondies à l'unité, de deux classes de 3ᵉ Sciences.

  | Moyenne générale | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Effectifs 3S1 | 0 | 3 | 4 | 4 | 5 | 7 | 3 | 4 | 2 | 1 | 0 | 0 |
  | Effectifs 3S2 | 2 | 4 | 3 | 3 | 3 | 4 | 3 | 2 | 2 | 3 | 1 | 2 |

  1. a. Vérifier que les deux médianes sont égales à 10. b. Q₁ et Q₃ de chaque série. 2. a. Diagrammes en boites. b. Que dire de « les deux classes
  ont le même profil puisque dans les deux cas, la médiane est égale à 10 » ? _Complément : 3S1 (33 élèves) : 8 et 11 ; 3S2 (32) : 7 et 13._
- **Ex. 2** (p.212) : 45 nombres aléatoires de 1 à 20 (par lignes) : 1, 2, 5, 7, 9, 11, 13, 15, 18 / 1, 3, 5, 8, 9, 11, 14, 15, 19 / 1, 4, 5, 8, 10, 12,
  14, 16, 19 / 1, 4, 6, 8, 10, 12, 14, 16, 19 / 2, 5, 6, 9, 11, 12, 14, 17, 20. 1. Tableau statistique à deux lignes. 2. Médiane, Q₁, Q₃. 3. a. Diagramme
  en boite. b. Commenter. _Complément : Q₁ = 5, médiane 10, Q₃ = 14._
- **Ex. 3** (p.212) : médecins en Tunisie, 1990 à 2003 : 4425 ; 4500 ; 5099 ; 5257 ; 5344 ; 5965 ; 6177 ; 6464 ; 6819 ; 7149 ; 7444 ; 7767 ; 7964 ; 8189.
  1. Médiane, Q₁, Q₃. 2. Diagramme en boite, commentaire. _Complément : 6464 ; 5257 ; 7444._
- **Ex. 4** (p.213) : moyennes des températures (°C) dans 25 stations. 2000 : 20.4 ; 20.2 ; 21.4 ; 21.5 ; 19.7 ; 21 ; 16.6 ; 20.7 ; 20 ; 20.4 ; 21.9 ; 22.1 ;
  21.5 ; 22.7 ; 19.6 ; 19.7 ; 21.3 ; 20.4 ; 20.6 ; 23.2 ; 21.6 ; 22.2 ; 21.1 ; 23.3 ; 23.6. 2001 : 19.8 ; 19.6 ; 21.3 ; 21.1 ; 19.4 ; 20.7 ; 16.6 ; 20.7 ;
  20.2 ; 20.3 ; 21.3 ; 22.7 ; 21.8 ; 23.1 ; 20.1 ; 20.1 ; 20.7 ; 22.1 ; 21.9 ; 24.6 ; 23.1 ; 23.2 ; 23 ; 23.2 ; 24.1. Diagrammes en boites, commentaire.
  _Complément : 2000 : 16,6 ; 20,4 ; 21,1 ; 21,9 ; 23,6. 2001 : 16,6 ; 20,2 ; 21,3 ; 23 ; 24,6._
- **Ex. 5** (p.213) : deux tireurs, 30 tirs chacun. Points 50, 30, 20, 10, 0 ; tireur A : 8, 9, 8, 4, 1 ; tireur B : 6, 16, 3, 3, 2. 1. Moyenne et écart-type.
  2. Comparer ; lequel est le plus régulier ? _Complément : 29 et σ ≈ 14,69 ; 29 et σ ≈ 13,75 ; B._
- **Ex. 6** (p.213) : 40 candidats, moyenne 9.5, écart-type 2. Ajustement affine f(x) = ax + b des notes pour obtenir une moyenne de 10 et un écart-type de
  3. Déterminer a et b. _Complément : a = 1,5, b = −4,25 (a > 0 pour garder l'ordre)._
- **Ex. 7** (p.213) : groupe A : notes 5, 7, 8, 9, 10, 11, 16 ; effectifs 1, 2, 1, 3, 2, 3, 1. Groupe B : notes 6, 7, 9, 10, 11, 13, 14, 16 ; effectifs
  2, 1, 2, 2, 1, 3, 2, 1. 1. Lequel a obtenu en moyenne de meilleurs résultats ? 2. Comparer la dispersion.
  _Complément : A : 9,46, σ ≈ 2,56 ; B : 10,79, σ ≈ 3,05 ; relatifs 27,1 % et 28,3 %._
- **Ex. 8** (p.213) : élève A : 10, 15, 16, 13, 8, 11, 12, 12, 13, 15 ; élève B : 11, 9, 9, 10, 15, 7, 12, 12, 14, 13. Lequel a les résultats les moins
  dispersés ? _Complément : A : 12,5, σ ≈ 2,33 ; B : 11,2, σ ≈ 2,36 ; A._
- **Ex. 9** (p.214) : polygone des fréquences cumulées croissantes des tailles (cm) de 40 élèves, classes d'amplitude 9, valeur la plus faible 118 (figure
  F5). 1. Tableau des classes et effectifs. 2. a. Médiane, Q₁, Q₃. b. Diagramme en boite. 3. Moyenne et écart-type. 4. Distribution normale ?
  _Complément : fréquences cumulées 0,075 ; 0,2 ; 0,425 ; 0,725 ; 0,85 ; 0,95 ; 1 ; effectifs 3, 5, 9, 12, 5, 4, 2 ; X̅ ≈ 147,5 ; σ ≈ 13,7._
- **Ex. 10** (p.214) : lancement d'un logiciel en juillet 2006 ; courbes, juillet à décembre, des dépenses de publicité et des ventes (en % du total)
  (figure F6). 1. Comparer les variations. 2. Une augmentation du budget de publicité implique-t-elle une augmentation des ventes ? 3. Expliquer la baisse
  des ventes à partir de septembre.
- **Ex. 11** (p.215) : indices, 1995 à 2001 : électricité 100, 103, 110, 118, 130, 138, 148 ; eau 100, 99, 102, 104, 108, 112, 120. 1. Coefficient
  multiplicateur de 1995 à 2001. 2. Eau en 2001 : 373·10⁶ m³ ; production en 2000 ? 3. Électricité en 2001 : 10853·10⁶ KWH ; production en 2000 ?
  4. Estimer les productions en 2010. _Complément : 1,48 et 1,20 ; ≈ 348·10⁶ m³ ; ≈ 10 120·10⁶ kWh._
- **Ex. 12** (p.215) : popularité d'un directeur (%), 1996 à 2002 (figure F7). 1. Additionner chaque année bonne et mauvaise ; a-t-on 100 % ? Explication ?
  2. Année de plus forte popularité ? _Complément : 1996 ; le reste est sans opinion._
- **Ex. 13** (p.216) : 14 ans à partir de 1990, X population (milliers), Y nombre de dentistes ; droite D : y = 0.42x − 2665.5 passant par G (figure F8).
  1. Répartition des points autour de D ? 2. Nombre de dentistes pour 9 millions d'habitants ? 3. Population pour au moins 1600 dentistes ?
  _Complément : ≈ 1115 ; ≈ 10 156 milliers._
- **Ex. 14** (p.216) : commerce extérieur (millions de dinars).

  | Année | X : Importations | Y : Exportations |
  |---|---|---|
  | 1990 | 4826.4 | 3087.4 |
  | 1991 | 4788.9 | 3417.1 |
  | 1992 | 5688.8 | 3549.7 |
  | 1993 | 6172.1 | 3760 |
  | 1994 | 6647.3 | 4696.6 |
  | 1995 | 7464.3 | 5172.5 |
  | 1996 | 7498.8 | 5372 |
  | 1997 | 8793.5 | 6147.9 |
  | 1998 | 9489.5 | 6518.3 |
  | 1999 | 10070.5 | 6966.9 |
  | 2000 | 11738 | 8004.8 |
  | 2001 | 13697.3 | 9536.2 |
  | 2002 | 13510.9 | 9748.6 |
  | 2003 | 14038.9 | 10342.6 |
  | 2004 | 15960.3 | 12054.9 |

  1. X̅, σ_X, Y̅, σ_Y. 2. Comparer les dispersions. 3. a. Placer G. b. Ajustement affine. c. Exportations pour 17000 millions d'importations.
  _Complément : X̅ ≈ 9359,0, σ_X ≈ 3535,5 ; Y̅ ≈ 6558,4, σ_Y ≈ 2727,6 ; avec 8 + 7 points : y ≈ 0,751x − 468,9 ; ≈ 12 296._
- **Ex. 15** (p.217) : âge X et tension artérielle maximale Y de 6 femmes : (36 ; 11.8), (42 ; 14), (48 ; 12.6), (54 ; 15), (60 ; 15.5), (66 ; 15.1). 1. Nuage.
  2. Ajustement affine. 3. Tension à 25 ans ? _Complément : G₁(42 ; 12,8), G₂(60 ; 15,2), y = (2/15)x + 7,2 ; ≈ 10,5._
- **Ex. 16** (p.217) : poids X de 12 pères et Y de leurs fils aînés : (65, 68), (63, 66), (67, 68), (64, 65), (68, 69), (62, 66), (70, 68), (66, 65), (68, 71),
  (67, 67), (69, 68), (71, 70). Poids du fils aîné d'un homme de 87 Kg ?
  _Complément, points rangés selon X, 6 + 6 : y ≈ 0,654x + 24,0 ; ≈ 81 kg (résultat sensible au découpage)._
- **Ex. 17** (p.217) : intensité de travail X (kJ/min) et fréquence cardiaque Y : (9.6, 70), (12.8, 86), (18.4, 90), (31.2, 104), (36.8, 120), (47.2, 128),
  (49.6, 144), (56.8, 154). Fréquence pour 28.1 kJ/min ? _Complément : y ≈ 1,655x + 57,7 ; ≈ 104._
- **Ex. 18** (p.217) : nuage (X surface corporelle en m², Y taille en cm) de 15 sujets (figure F9). Taille pour une surface de 1.24 m² ?
  _Complément : ≈ 128 cm (lecture)._
- **Ex. 19** (p.217) : chiffre d'affaires (milliers de dinars) 1995 à 2004 : 200, 205, 211, 216, 220, 225, 240, 260, 280, 300. Deux méthodes pour l'estimer
  dans 10 ans. _Complément : ajustement (G₁G₂), y = 10,12x − 19 999,24, ≈ 382 en 2014 ; ou coefficient multiplicateur moyen, 1,5 en neuf ans._
- **Ex. 20** (p.218) : 100 voitures, X kilomètres (sans doute en milliers) avant la première grande panne, Y puissance fiscale.

  | Y \ X | Moins de 60 | [60,100] | [100,140[ | [140,180[ | [180,220[ | 220 et plus |
  |---|---|---|---|---|---|---|
  | 5 | 1 | 2 | 5 | 6 | 1 | 0 |
  | 6 | 1 | 3 | 3 | 8 | 4 | 1 |
  | 7 | 1 | 1 | 2 | 5 | 8 | 3 |
  | 8 | 0 | 1 | 2 | 5 | 5 | 2 |
  | 9 | 0 | 0 | 1 | 6 | 8 | 5 |
  | 10 et plus | 0 | 0 | 1 | 2 | 4 | 3 |

  1. Nuage. 2. Point moyen G. 3. Ajustement affine possible ? 4. Distributions marginales. 5. Dispersion de X.
  _Complément : X : 3, 7, 14, 32, 30, 14 ; Y : 15, 20, 20, 15, 20, 10. Avec les centres 40, 80, …, 240 et 5, …, 10 : G(168,4 ; 7,35)._
- **Ex. 21** (p.218) : naissances en 2001 suivant l'âge de la mère.

  | Y : Région \ X | [15,20] | [20,25] | [25,30] | [30,35] | [35,40] | [40,45] | [45,50] |
  |---|---|---|---|---|---|---|---|
  | District de Tunis | 298 | 2983 | 6256 | 6505 | 3761 | 722 | 33 |
  | Nord-Est | 523 | 4073 | 6191 | 5303 | 2721 | 493 | 61 |
  | Nord-Ouest | 265 | 2492 | 4545 | 4124 | 2325 | 500 | 67 |
  | Centre-Ouest | 657 | 4479 | 7645 | 6812 | 4605 | 1395 | 195 |
  | Centre-Est | 1060 | 8437 | 12641 | 9858 | 5486 | 1132 | 194 |
  | Sud-Ouest | 164 | 1436 | 2803 | 2843 | 1898 | 543 | 73 |
  | Sud-Est | 245 | 2592 | 4718 | 4074 | 2536 | 720 | 67 |

  1. Distributions marginales. 2. a. Histogramme en bâtons de celle de Y. b. Région au plus grand nombre de naissances ? 3. a. Moyenne de X,
  interpréter. b. Polygone des effectifs de X. c. Distribution normale ?
  _Complément : X : 3212, 26 492, 44 799, 39 519, 23 332, 5505, 690 (total 143 549) ; Y : 20 558, 19 365, 14 318, 25 788, 38 808, 9760, 14 952 ;
  moyenne ≈ 30,0 ans, σ ≈ 5,8 ; Centre-Est._

### Avec l'ordinateur (p.219)

Chiffre d'affaires d'un magasin selon ses frais de publicité (dinars), tableur Excel.

| Frais de publicité | 600 | 650 | 650 | 700 | 800 | 900 | 1000 | 1 100 | 1 100 [sic] | 1 150 [sic] |
|---|---|---|---|---|---|---|---|---|---|---|
| Chiffre d'affaires | 22 000 | 22 200 | 22 800 | 24 000 | 24 400 | 24 600 | 25 000 | 25 900 | 26 800 | 26 200 |

La copie d'écran porte 1150 et 1200 aux deux dernières colonnes, avec total 8750 et moyenne 875 ; chiffre d'affaires : total 243900, moyenne 24390.
1. Saisir les données. 2. Nuage de points : « Assistant graphique », « Nuage de points », titres des axes. 3. Point moyen : « ∑ », puis I5 = C12/10 et
I7 = D12/10. 4. Courbe de tendance : clic droit, « Ajouter une courbe de tendance », droite, « Afficher une équation ». 5. Frais de 1 300 dinars :
déterminer le chiffre d'affaires. _Complément, avec 1150 et 1200 : y ≈ 7,04x + 18 229 ; ≈ 27 380 dinars._

### Math-culture (p.220)

À la fin du XVIIᵉ siècle, John Graunt et William Petty (Angleterre) et Witt (Hollande) créent une science « dont les opérations ont pour but des
recherches utiles à l'art de gouverner les peuples » (Diderot, L'Encyclopédie) : nombre des hommes, nourriture, travail, durée de vie, fertilité des
terres, naufrages. Aujourd'hui elle sert à estimer l'influence de facteurs économiques sur la politique d'un État. Illustration : graphique ancien des
importations et exportations de l'Angleterre.

### Notations et vocabulaire du manuel

- Série X de valeurs (x₁, …, x_N) ; moyenne X̅ ; variance V ; écart-type σ (σ_X, σ_Y) ; quartiles Q₁, Q₃ ; médiane m (ou m_e au QCM) ; effectifs n_i ; effectif
  total N ; [N/4] partie entière.
- **Médiane du manuel : x_{[N/2]+1}, toujours une valeur de la série.** Pour N pair, ce n'est pas la demi-somme des deux valeurs centrales. De même
  Q₁ = x_{[N/4]+1}, Q₃ = x_{[3N/4]+1}.
- « diagramme en boite » (sans accent), « écart interquartile », « écart interquartile relatif », « écart-type relatif » (σ/X̅), « distribution normale ou
  gaussienne », « variable centrée réduite », « coefficient multiplicateur », « indice (100 en …) », « série chronologique ».
- « série double », « distribution marginale », « nuage de points », « point moyen G(X̅, Y̅) », « ajustement affine » ; la méthode des deux demi-nuages n'est pas
  nommée (c'est la méthode de Mayer).
- Point décimal dans tous les tableaux.

### Figures

- **Boites (p.196)** : deux boites superposées au-dessus d'un même axe gradué. **QCM 1 (p.210)** : axe gradué de 5 à 30, traits en 5 et 32, boite de 17 à 28,
  médiane en 26.
- **F1 (p.199)** : classes 118-127, 127-136, 136-145, 145-154, 154-163, 163-172, 172-180 [sic, amplitude 8] ; hauteurs 3, 5, 9, 11, 5, 4, 2.
- **F2 (p.200)** : classes 0-1, 1-3, 3-5, 5-10, 10-15, 15-18, 18-20 ; hauteurs 7, 6, 8, 5, 3, 4, 4 ; un petit carré (1 × 1) = 1 effectif : l'effectif est l'aire.
- **Cloche (p.200)** : courbe symétrique sur [−3, 3], maximum 0,4 en 0, tracée sur un histogramme de trois rectangles de bases [−3, −1], [−1, 1], [1, 3],
  de hauteurs ≈ 0,04 ; 0,4 ; 0,06 ; segments 68 %, 95 %, 99 %.
- **F3 (p.203)** : lecture ≈ (1970-71 ; 75-76 ; 80-81 ; 85-88 [sic] ; 89-90 ; 95-96 ; 2000-01). Garçons : 85, 78, 78, 91, 92, 94, 91. Total : 72, 64, 68, 85, 88,
  92, 91. Filles : 59, 50, 59, 78, 84, 90, 91.
- **F4 (p.206)** : points ≈ (11, 49), (18, 44), (25, 43), (36, 38), (45, 34), (56, 32), (67, 23) ; G ≈ (37,5 ; 37,3) ; D décroissante.
- **F5 (p.214, ex. 9)** : abscisses 122,5 ; 131,5 ; 140,5 ; 149,5 ; 158,5 ; 167,5 ; 178,5 [sic, 176,5] ; tiretés aux ordonnées 0,25 ; 0,5 ; 0,75, abscisses ≈ 133 ; 142,5 ;
  151,5. Le manuel place les fréquences cumulées aux **centres** des classes ; aux bornes supérieures, tout serait décalé de 4,5.
- **F6 (p.214, ex. 10)** : publicité ≈ 1 ; 9,8 ; 9 ; 5 ; 3 ; 2. Ventes ≈ 2 ; 6 ; 5,8 ; 5,7 ; 5,5 ; 4 (juillet à décembre).
- **Ex. 11 (p.215)** : valeurs écrites sur les courbes, points décalés par rapport aux étiquettes d'années.
- **F7 (p.215, ex. 12)** : 1996, 1997, 1998, 1999, 2001, 2002 : mauvaise ≈ 38, 50, 42, 38, 45, 52 ; bonne ≈ 60, 45, 50, 44, 48, 40 (pas de point en 2000).
- **F8 (p.216, ex. 13)** : nuage de (≈ 8150, 805) à (≈ 9780, 1395), G ≈ (9070, 1140).
- **F9 (p.217, ex. 18)** : points ≈ (0,58 ; 86), (0,62 ; 90), (0,7 ; 96), (0,8 ; 102), (0,9 ; 109), (1 ; 115), (1,1 ; 121), (1,2 ; 126), (1,3 ; 132), (1,4 ; 138), (1,5 ; 142),
  (1,6 ; 147), (1,74 ; 155), (1,84 ; 160), (1,98 ; 165), (2,08 ; 170), (2,2 ; 175) : 17 points, le texte annonce 15 sujets.

### Bornes de scope

- ✅ INCLUS : médiane et quartiles (rang [N/4] + 1, etc., et lecture sur les fréquences cumulées), écart interquartile absolu et relatif, diagramme en boite ;
  moyenne, variance, écart-type absolu et relatif ; effet de x ↦ ax + b ; distribution normale (règle 68-95-99) ; variable centrée réduite ; séries
  chronologiques (coefficient multiplicateur, indice) ; séries doubles, distributions marginales, nuage, point moyen, ajustement affine par deux
  demi-nuages, estimation.
- ⛔ NON traité : méthode des moindres carrés, covariance, coefficient de corrélation, droites de régression ; densité et loi normale ; distributions
  conditionnelles et fréquences marginales sous ces noms ; déciles ; ajustement non affine.

### Lecture

- Pages 192 à 220 toutes vues en image ; tableaux recoupés avec la couche texte (p.196, 197, 205, 209, 218) ; agrandissements p.199, 200, 203, 206, 214, 217. Tous
  les compléments chiffrés ont été calculés par programme.
- **Erreurs imprimées** :
  1. p.198, act. 1 (220 employés) : tableau de la fluorescence imprimé à la place des charges horaires ; données perdues.
  2. p.198, partie 2.2, act. 1 : moyenne et écart-type initiaux absents, « 3.5 » parasite ; question insoluble.
  3. p.209, act. 7 : totaux des colonnes 1, 3, 4, 5, 6, 9 faux ; justes : 101, 114, 94, 103, 97, 98.
  4. p.197, act. 1 : seuil 0.13 sans rapport avec σ ≈ 0,0186 (0,013 probable).
  5. p.219 : frais 1 100 et 1 150 dans le tableau, 1150 et 1200 sur la copie d'écran (seules valeurs compatibles avec la moyenne 875).
  6. p.199 : borne 180 (attendu 181). p.214 : 178,5 (attendu 176,5) ; fréquences cumulées placées aux centres des classes.
  7. p.210, QCM 2 : « deuxième quartile » pour troisième. p.203 : « 1985-1988 » et « 1989-1990 » sur l'axe, 1990-1991 dans le texte. p.217, ex. 18 : 17
     points pour 15 sujets. p.218, ex. 20 : [60,100] fermé, unité de X absente (milliers de km probables).
- Doutes `[?]` : Vrai-Faux 5 ; valeurs lues sur les graphiques marquées ≈.

## 2.12 Chapitre 12 : Probabilité (manuel 222343P00, p.221-238)

**Page de garde (p.221)** : titre imprimé au singulier, « Probabilité ». « Calculer la probabilité d'un événement n'a aucun sens une
fois que l'on sait qu'il s'est produit. » (Jacquard).

Plan du manuel : Pour commencer (p.222) ; Cours : 1. Définition d'une probabilité (p.223-225) ; 2. Loi uniforme (p.225-227) ;
3. Epreuves successives et événements indépendants (p.227-228) ; 4. Epreuves successives et événements dépendants (p.229-230) ;
QCM – Vrai – Faux (p.231) ; Mobiliser ses compétences (p.232-233) ; Exercices et problèmes (p.234-236) ; Avec l'ordinateur
(p.237) ; Math-culture (p.238).

### Pour commencer (p.222)

- **Activité 1** : la touche Random d'une calculatrice affiche un nombre de [0, 1[, souvent avec trois décimales, chacun ayant la même
  chance d'apparaître : trois chiffres aléatoires à chaque fois. Exemples : 0.268 donne 2, 6 et 8 ; 0.420 donne 4, 2 et 0. Obtenir
  50 chiffres aléatoires.
- **Activité 2** : simuler 500 lancers d'une pièce. 1. Obtenir 500 chiffres aléatoires ; noter P pour un chiffre pair, F pour un chiffre
  impair ; remplir le tableau (issue P, F ; fréquence). 2. A-t-on autant de chances de voir apparaître P que F ?
- **Activité 3** : simulation de 10000 lancers d'une pièce.

  | Nombre de lancers | 100 | 500 | 1000 | 2000 | 3000 | 4000 | 5000 | 6000 | 7000 | 8000 | 9000 | 10000 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Nombre d'apparitions de pile | 52 | 242 | 502 | 1002 | 1513 | 2034 | 2513 | 3035 | 3544 | 4020 | 4518 | 5008 |

  1. Fréquence de « pile ». 2. Tracer dans un même repère la courbe de fréquence et la droite y = 0.5. 3. Vers quelle valeur la
  fréquence tend-elle à se stabiliser ?
  _Complément du lecteur : 0,52 ; 0,484 ; 0,502 ; 0,501 ; 0,504 ; 0,509 ; 0,503 ; 0,506 ; 0,506 ; 0,503 ; 0,502 ; 0,501 ; vers 0,5._

### Cours : activités

**1. Définition d'une probabilité** (p.223)

- **Activité 1** (p.223) : un sac contient 1000 jetons numérotés de 1 à 1000 ; on tire un jeton au hasard. 1. Nombre d'issues possibles ?
  2. Dénombrer A « numéro qui commence par 1 », B « numéro qui finit par 2 », C « numéro impair qui commence par 2 ». 3. a. Montrer que A et
  C sont incompatibles. b. Montrer que B et C sont incompatibles. 4. Chaque issue apparaît avec la fréquence 1/1000. Fréquence de A, A̅, B, C,
  A ∩ B, A̅ ∩ B, A ∪ B, A ∪ B ∪ C.
  _Complément : card A = 112, B = 100, C = 55 ; fréquences 0,112 ; 0,888 ; 0,1 ; 0,055 ; 0,011 ; 0,089 ; 0,201 ; 0,256._
- **Activité 2** (p.223) : cible de quatre zones concentriques 1, 2, 3, 4, cercles de rayons 10 cm, 20 cm, 30 cm, 40 cm ; on envoie une
  fléchette. Fréquences simulées : zone 1 : 0.1 ; zone 2 : 0.15 ; zone 3 : 0.2 ; zone 4 : 0.25. Fréquence de : 1. « n'atteindre aucune zone » ;
  2. « atteindre la zone 1 ou 2 » ; 3. « ne pas atteindre la zone 1 ». _Complément : 0,3 ; 0,25 ; 0,9._
- **Activité 3** (p.224) : dé cubique, faces 1 à 6. 1. Ensemble des issues. 2. La probabilité d'apparition d'un nombre impair est le double de la
  probabilité q d'apparition d'un nombre pair. Montrer que 9q = 1, puis probabilité de chaque événement élémentaire. 3. Probabilités de
  A « nombre pair », B « nombre impair inférieur ou égal à 3 », C « nombre pair strictement supérieur à 3 », D « multiple de 3 ou nombre pair ».
  _Complément : pair 1/9, impair 2/9 (chaque face) ; 1/3 ; 4/9 ; 2/9 ; 5/9._
- **Activité 4** (p.224) : E fini, p probabilité sur E. 1. A̅ événement complémentaire de A ; montrer que p(A̅) = 1 − p(A). 2. A et B incompatibles ;
  montrer que p(A ∪ B) = p(A) + p(B). 3. A et D non incompatibles ; C ensemble des éléments de D qui n'appartiennent pas à A. a. Montrer que
  A ∪ D = A ∪ C et que D = C ∪ (A ∩ D). b. En déduire que p(A ∪ D) = p(A) + p(D) − p(A ∩ D).
- **Activité 5** (p.224-225) : jetons non identiques numérotés de 10 à 19 ; on tire un jeton.

  | aᵢ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | pᵢ | 0.2 | 0.1 | 0.05 | 0.06 | 0.04 | 0.1 | 0.1 | 0.15 | 0.15 | 0.05 |

  Probabilité que « le chiffre obtenu » [sic, le nombre] soit : 1. pair ; 2. un carré parfait ; 3. un multiple de 3 ou de 4 ; 4. pas un carré
  parfait ; 5. ni un multiple de 3, ni un multiple de 4. _Complément : 0,54 ; 0,1 ; 0,4 ; 0,9 ; 0,6._

**2. Loi uniforme** (p.225)

- **Activité 1** (p.225) : on tire simultanément trois cartes d'un jeu de 52. Probabilité de A « trois cartes rouges », B « trois cartes de même
  couleur », C « trois as », D « au moins un as », E « aucun as ».
  _Complément : 2/17 ; 4/17 (couleur = rouge ou noir ; 22/425 si couleur = pique, cœur…) ; 1/5525 ; 1201/5525 ; 4324/5525._
- **Activité 2** (p.225) : jetons indiscernables numérotés de 10 à 59, un tirage. Probabilité que le numéro 1. commence par 2 ; 2. soit supérieur ou
  égal à 30 ; 3. ne finisse pas par un chiffre pair ; 4. ne finisse pas par un chiffre impair ; 5. soit divisible par 3 et comporte des chiffres
  distincts. _Complément : 1/5 ; 3/5 ; 1/2 ; 1/2 ; 15/50 = 3/10._
- **Activité 3** (p.225) : trois paires de chaussures de couleurs différentes ; on en tire deux au hasard. Probabilité de A « même paire » et de B « un
  pied droit et un pied gauche ». _Complément : 1/5 ; 3/5._
- **Activité 4** (p.226) : deux dés, somme des chiffres. Probabilité : 1. somme 8 ; 2. paire ; 3. impaire ; 4. supérieure ou égale à 11 ; 5. inférieure
  ou égale à 10. _Complément : 5/36 ; 1/2 ; 1/2 ; 1/12 ; 11/12._
- **Activité 5** (p.226) : 1. On range quatre livres sur trois étagères. Probabilité que a. tous soient sur la même étagère ; b. chaque livre soit sur une
  étagère différente ; c. au moins deux livres soient sur une même étagère ; d. « seulement deux livres soient rangés sur la même étagère ». 2. Même
  question avec quatre livres et cinq étagères.
  _Complément, livres distincts placés indépendamment : 1/27 ; 0 ; 1 ; 4/9. Puis 1/125 ; 24/125 ; 101/125 ; 72/125. d. est lu « une seule étagère à deux
  livres, les deux autres livres isolés » ; énoncé ambigu si l'on accepte deux paires._
- **Activité 6** (p.226) : sondage auprès de 500 téléspectateurs. 150 n'aiment ni les films policiers, ni la science fiction ; 120 n'aiment pas la science
  fiction et aiment les films policiers ; 200 aiment les films policiers et n'aiment pas les dessins animés ; 180 n'aiment ni les films policiers, ni
  les dessins animés. Un téléspectateur au hasard : probabilité qu'il 1. aime les films policiers ou la science fiction ; 2. a. n'aime pas la science
  fiction ; b. l'aime ; 3. a. n'aime pas les dessins animés ; b. les aime. _Complément : 0,7 ; 0,54 ; 0,46 ; 0,76 ; 0,24._
- **Activité 7** (p.226-227) : arrivées des trains toutes les heures de midi à minuit ; chaque train reste deux heures puis repart et ne revient que le
  lendemain. a et b sont les heures d'arrivée des trains A et B. 1. a. Vérifier que E = {(a, b) où a et b sont des entiers compris entre 12 et 24}. b. Cardinal
  de E. 2. a. A arrive à 17 heures : heures d'arrivée de B pour qu'ils se rencontrent ? b. A arrive à 23 heures : même question. 3. G ensemble des points
  M(a, b) tels que A et B se rencontrent. a. Représenter G. b. Cardinal de G ? c. En déduire la probabilité que A et B se rencontrent. c. [sic, d.] A arrive à
  midi : heures possibles d'arrivée de B ?
  _Complément : card E = 169. Si une arrivée à l'instant du départ compte comme rencontre (|a − b| ≤ 2) : 15 à 19 h ; 21 à 24 h ; card G = 59, 59/169 ;
  12, 13, 14 h. Sinon (|a − b| ≤ 1) : 37/169. Le manuel ne tranche pas._

**3. Epreuves successives et événements indépendants** (p.227)

- **Activité 1** (p.227) : pièce bien équilibrée, P ou F. 1. Probabilité d'obtenir pile ? 2. Deux lancers ; A₁ événement du premier, A₂ du deuxième. a. La
  réalisation de A₁ influe-t-elle sur celle de A₂ ? b. Arbre de choix, dénombrer l'ensemble E des issues. c. Probabilité d'un événement élémentaire.
  d. Probabilités de A « pile au premier lancer », B « face au deuxième lancer », C « face au premier et pile au deuxième ». e. Probabilités de A̅, A ∩ B,
  A̅ ∩ B, A ∪ B et A ∪ B ∪ C. _Complément : 1/2 ; 4 issues, 1/4 chacune ; 1/2, 1/2, 1/4 ; 1/2, 1/4, 1/4, 3/4, 1._
- **Activité 2** (p.227-228) : urne de deux boules blanches et huit rouges. 1. Probabilité de tirer a. une blanche ; b. une rouge. 2. Trois tirages **avec
  remise** ; arbre de choix, puis probabilités : a. première boule blanche ; b. deuxième rouge ; c. dernière blanche ; d. aucune blanche ; e. au moins une
  blanche. _Complément : 1/5 ; 4/5 ; 1/5 ; 4/5 ; 1/5 ; 64/125 ; 61/125._
- **Activité 3** (p.228) : probabilité qu'un homme soit vivant dans 25 ans 3/5, que sa femme le soit 2/3 (arbre fourni, sans probabilités). Probabilité que
  a. les deux soient vivants ; b. seulement l'homme ; c. seulement la femme ; d. au moins l'un des deux. _Complément : 2/5 ; 1/5 ; 4/15 ; 13/15._
- **Activité 4** (p.228) : trois élèves A, B, C travaillent indépendamment sur un problème ; probabilités de le résoudre 0.5, 1/3, 0.4. 1. Arbre. 2. Probabilité
  que le problème ne soit pas résolu. 3. Probabilité qu'il le soit. _Complément : 0,2 ; 0,8._
- **Activité 5** (p.228) : 10 % des ampoules sont défectueuses ; on en choisit 10. Probabilité que a. aucune ; b. au moins une ; c. exactement une ; d. au moins
  deux soient défectueuses. _Complément : 0,9¹⁰ ≈ 0,349 ; ≈ 0,651 ; ≈ 0,387 ; ≈ 0,264._
- **Activité 6** (p.228) : garçon et fille équiprobables. « Parmi 500 familles à 4 enfants chacune », probabilité qu'une famille a. n'ait aucune fille ; b. ait au
  moins un garçon ; c. exactement deux filles ; d. au moins deux garçons. _Complément : 1/16 ; 15/16 ; 3/8 ; 11/16 (le 500 ne sert pas)._

**4. Epreuves successives et événements dépendants** (p.229)

- **Activité 1** (p.229) : même urne (deux blanches, huit rouges). 1. Probabilité d'une blanche, d'une rouge. 2. Deux tirages **sans remise** ; arbre, puis a. première
  blanche ; b. deuxième rouge ; c. dernière blanche ; d. aucune blanche ; e. au moins une blanche.
  _Complément : 1/5 ; 4/5 ; 1/5 ; 28/45 ; 17/45._
- **Activité 2** (p.229) : un lapin choisit entre quatre portes identiques, 1 à 4. Porte 1 : l'expérience s'arrête ; sinon il revient au départ et fait un autre
  essai. 1. Il ne se souvient pas de l'essai précédent : probabilité qu'il choisisse la porte 1 A au premier, B au deuxième, C au sixième essai. 2. Il évite la porte
  choisie auparavant et choisit entre celles qu'il n'a pas testées : A au premier, B au troisième, C au cinquième essai.
  _Complément : 1/4 ; 3/16 ; (3/4)⁵ × 1/4 ≈ 0,059. Puis 1/4 ; 1/4 ; 0._
- **Activité 3** (p.230) : trois boîtes identiques à deux tiroirs : un collier en or dans chaque tiroir de la première, en argent dans chaque tiroir de la deuxième, un en or
  et un en argent dans la troisième. Une boîte au hasard : probabilité a. qu'au moins un tiroir contienne un collier en or ; b. qu'un seul tiroir contienne un
  collier en argent. _Complément : 2/3 ; 1/3._
- **Activité 4** (p.230) : un élève tire successivement et au hasard trois questions parmi 27 : 9 d'analyse, 9 de géométrie, 5 de probabilité, 4 de statistiques. Probabilités :
  1. trois questions d'analyse ; 2. aucune d'analyse ; 3. au moins une de probabilité et une seule de statistiques ; 4. que des questions de géométrie et de
  probabilité. _Complément, sans remise : 28/975 ; 272/975 ; 400/2925 = 16/117 ; 364/2925 = 28/225 (270/2925 si l'on exige les deux thèmes)._

### Cours : résultats à retenir (VERBATIM)

> **Marge** (p.222) : « Lorsqu'on tire au sort un nombre, ou qu'on lance une pièce de monnaie ou un dé, il est impossible de prévoir le résultat, car ce résultat est
> soumis au hasard. On dit alors que le résultat est aléatoire. Les expériences telles que tirer au sort une question dans un examen, tirer au sort un nombre, lancer un
> dé non truqué ou une pièce de monnaie sont appelées expériences aléatoires ou épreuves. »

> **Marge** (p.223) : « Lorsqu'on fait une expérience aléatoire, un résultat est appelé issue. L'ensemble des issues possibles est appelé univers des possibles. Un
> événement est une partie de l'univers des possibles. Un événement qui se réduit à une seule issue est appelé événement élémentaire. Deux événements sont dits
> incompatibles, si leur intersection est vide. »

> **Définition** (p.223) : « Soit E l'ensemble des issues d'une expérience aléatoire et P(E) l'ensemble des événements de E. On appelle probabilité sur E, toute application
> p, de P(E) dans [0, 1] telle que • p(E) = 1, • l'image p(A) d'un événement A, est la somme des images des évènements élémentaires de A, • l'image p(∅) de l'ensemble vide
> est égale à 0. »

> **Vocabulaire** (p.224) : « Soit E = {a₁, a₂, ..., aₙ} l'ensemble des issues et p une probabilité sur E. L'événement E est appelé événement certain. L'événement vide est
> appelé événement impossible. L'image p(A) d'un événement A est appelée probabilité de A. »

> **Encadré** (p.224) : « Soit E = {a₁, a₂, ..., aₙ} l'ensemble des issues et p une probabilité sur E. La probabilité d'un événement élémentaire {aᵢ} est notée p(aᵢ) et on a
> Σ_{i=1}^{n} p(aᵢ) = 1. »

> **Marge** (p.224) : « L'événement complémentaire d'un évènement A est dit l'évènement contraire de A. »

> **Encadré** (p.224) : « Soit E un ensemble fini et p une probabilité sur E. • Pour tout événement A, p(A̅) = 1 – p(A). • Pour tous événements A et B,
> p(A ∪ B) = p(A) + p(B) – p(A ∩ B). • Pour tous événements incompatibles A et B, p(A ∪ B) = p(A) + p(B). »
> (Démontré par l'élève : activité 4, p.224.)

« Lorsque dans une expérience aléatoire toutes les issues ont la même probabilité d'apparaître, on dit qu'il y a équiprobablité [sic]. C'est le cas, par exemple, lorsqu'on lance
une pièce de monnaie bien équilibrée, on jette un dé non pipé ou on effectue un tirage au hasard. » (p.225)

> **Encadré** (p.225) : « Soit E un ensemble fini des issues dans une situation d'équiprobabilté [sic]. Si le cardinal de E est égal à N et si p est la probabilité sur E, on a
> • pour tout événement élémentaire aᵢ, p(aᵢ) = 1/N, • pour tout événement A, p(A) = card A / N. » (Énoncé sans démonstration.)

> **Encadré** (p.227) : « On considère une expérience, constituée de n épreuves successives. Soit A₁ un événement réalisé avec la probabilité p₁ lors de la première épreuve, A₂ un
> événement réalisé avec la probabilité p₂ lors de la deuxième épreuve, et Aₙ est un évènement réalisé avec la probabilité pₙ lors de la nème épreuve. On dit que les événements
> sont indépendants si la réalisation de l'un n'influe pas sur la réalisation du suivant. Dans ce cas la probabilité pour que les évènements A₁, A₂, …, Aₙ soient
> successivement réalisés est égale à p₁ × p₂ × ... × pₙ. » (Énoncé sans démonstration.)

> **Encadré** (p.229) : « On considère une expérience, constituée de n épreuves successives. Soit A₁ un événement réalisé lors de la première épreuve, A₂ un événement réalisé lors de
> la deuxième épreuve et Aₙ est un événement réalisé lors de la nème épreuve. On dit que les événements sont dépendants si la réalisation de l'un influe sur la réalisation du
> suivant. Soit p₁ la probabilité de A₁, p₂ la probabilité de A₂ si A₁ se réalise, et pₙ la probabilité de Aₙ si Aₙ₋₁ se réalise. Alors la probabilité pour que les événements
> A₁, A₂, …, Aₙ se réalisent successivement est égale à p₁ × p₂ × ... × pₙ. » (Énoncé sans démonstration. En toute rigueur, pₙ se prend sachant A₁, …, Aₙ₋₁ **tous** réalisés.)

### Exercices résolus

Aucun dans ce chapitre.

### Mobiliser ses compétences (p.232-233)

- **Situation 1** (p.232) : un singe frappe au hasard 4 fois sur les 50 touches d'un clavier ; événement « le singe écrit le mot MATH ». 1. a. Probabilité de cet événement.
  b. Probabilité du contraire. 2. On répète l'expérience n fois, n ≥ 1. a. Probabilité que l'événement se produise au moins une fois. b. Valeurs approchées à 10⁻⁸ près de
  p₁₀₀, p₁₀₀₀, p_{10⁵}, p_{10⁶}, p_{10⁷}, p_{10⁸}, p_{10⁹}. c. Interpréter.
  _Complément : 1/50⁴ = 1,6 × 10⁻⁷ ; pₙ = 1 − (1 − 1,6 × 10⁻⁷)ⁿ ; ≈ 0,00001600 ; 0,00015999 ; 0,01587268 ; 0,14785622 ; 0,79810351 ; 0,99999989 ; 1._
- **Situation 2** (p.232-233) : probabilité que, lors du dépouillement d'un scrutin, le vainqueur soit toujours en tête (dépouillements équiprobables).
  **I.** 10 votants, 6 pour A et 4 pour B ; exemple ABBABAAABA. 1. Nombre de dépouillements possibles. 2. Repère (O, i⃗, j⃗) ; on part de O, bulletin A : translation de vecteur
  i⃗ + j⃗ ; bulletin B : translation de vecteur i⃗ − j⃗. a. Tracer deux autres chemins ; en quel point se terminent-ils ? b. Vérifier que dénombrer les dépouillements où A reste
  strictement en tête revient à dénombrer les chemins commençant par une montée et ne rencontrant plus l'axe des abscisses (« bons chemins »). 3. « Mauvais chemin » : commence par
  une montée et rencontre l'axe des abscisses. À un mauvais chemin C qui rencontre l'axe la première fois en un point d'abscisse a, on associe un chemin C′ commençant par une
  descente (partie avant a remplacée par sa symétrique, cf. figure). a. Tracer un autre mauvais chemin et son associé. b. Tracer un C′ et le chemin C auquel il est associé. « On
  remarque qu'on a autant de mauvais chemins que de chemins commençant par une descente. » c. Montrer que le nombre de chemins commençant par une descente est C₉³. 4. a. Montrer
  que le nombre de bons chemins est C₁₀⁴ − 2C₉³. b. En déduire la probabilité que A reste toujours strictement en tête.
  **II.** Avec n bulletins pour A et m pour B (n > m), montrer que cette probabilité est (n − m)/(m + n).
  _Complément : 210 dépouillements ; point (10, 2) ; C₉³ = 84 ; 210 − 168 = 42 ; 42/210 = 1/5 = (6 − 4)/10._

### QCM (p.231) : « Cocher la réponse exacte. » (réponses : complément du lecteur)

1. Mots de trois lettres distinctes avec Q, C et M ; probabilité d'obtenir QCM : ☐ 1/27 ☐ 1/6 ☐ 1/3. **→ 1/6.**
2. On tire simultanément deux jetons d'un sac de trois blancs et trois rouges ; probabilité de deux blancs : ☐ 0.5 ☐ 1/5 ☐ 2/3. **→ 1/5.**
3. On tire simultanément trois jetons d'un sac de deux blancs et trois rouges ; p probabilité de n'avoir que des blancs, q que des rouges. Alors ☐ p < q ☐ p > q ☐ q = 2/3.
   **→ p < q** (p = 0, q = 1/10).
4. Deux lancers de suite d'une pièce non truquée ; probabilité de pile au second lancer : ☐ 1/2 ☐ 1/4 ☐ 1/3. **→ 1/2.**
5. On lance simultanément deux pièces identiques non truquées ; probabilité d'obtenir pile et face : ☐ 1/4 ☐ 1/3 ☐ 1/2. **→ 1/2.**

### Vrai ou faux (p.231) : « Répondre par vrai ou faux en justifiant la réponse. » (réponses : complément du lecteur)

1. La probabilité de la réunion de deux événements est la somme des probabilités de ces événements. **Faux** (seulement s'ils sont incompatibles).
2. La probabilité de l'intersection de deux événements est le produit des probabilités de ces événements. **Faux** (seulement s'ils sont indépendants).
3. La probabilité de la réunion de deux événements élémentaires est la somme des probabilités de ces événements. **Vrai** (s'ils sont distincts).
4. Si un événement A est inclus dans un événement B alors la probabilité de A est inférieure ou égale à celle de B. **Vrai.**
5. Si un événement A est incompatible avec un événement B alors la probabilité de l'intersection de A et B est nulle. **Vrai.**

### Exercices et problèmes (p.234-236) : 20 exercices

- **Ex. 1** (p.234) : dé équilibré, deux faces 4, trois faces 3, une face 6 ; un lancer. 1. Univers E et probabilité de chaque chiffre. 2. Probabilité d'un chiffre pair ? 3. De 4 ou
  6 ? _Complément : p(3) = 1/2, p(4) = 1/3, p(6) = 1/6 ; 1/2 ; 1/2._
- **Ex. 2** (p.234) : dé pipé, probabilité d'un chiffre proportionnelle à ce chiffre. 1. Univers et probabilités. 2. Chiffre pair ? 3. Multiple de 3 ? 4. Strictement supérieur à 2 ?
  _Complément : k/21 ; 12/21 = 4/7 ; 9/21 = 3/7 ; 18/21 = 6/7._
- **Ex. 3** (p.234) : E = {a₁, a₂, a₃, a₄}, p(a₁) = 0.04, p(a₂) = (p(a₁) + p(a₂))/2 [sic] et p(a₃) = (p(a₂) + p(a₄))/2. Déterminer p.
  _Complément : tel quel, p(a₂) = p(a₁) = 0,04, puis p(a₄) = 0,6 et p(a₃) = 0,32. Coquille probable pour p(a₂) = (p(a₁) + p(a₃))/2 : on aurait 0,04 ; 0,18 ; 0,32 ; 0,46._
- **Ex. 4** (p.234) : urne de deux blanches, trois rouges, cinq noires. 1. Univers et probabilité de chaque couleur. Deux tirages avec remise : probabilité de 2. deux rouges ;
  3. deux noires ; 4. deux boules de même couleur ; 5. de couleurs différentes ; 6. une blanche et une rouge ; 7. au moins une blanche.
  _Complément : 0,2 ; 0,3 ; 0,5 ; puis 0,09 ; 0,25 ; 0,38 ; 0,62 ; 0,12 ; 0,36._
- **Ex. 5** (p.234) : groupes sanguins des habitants d'une ville.

  | | O | A | B | AB |
  |---|---|---|---|---|
  | R₊ | 39% | 36% | 9.1% | 2.8% |
  | R₋ | 5.1% | 4.9% | 1.4% | 1.7% |

  Un couple au hasard ; probabilités : 1. l'homme est OR₊ et la femme BR₋ ; 2. l'homme est A et la femme AB ; 3. les deux sont A ; 4. l'homme est A et la femme n'est pas A ;
  5. l'homme ou la femme est A ; 6. les deux sont R₊ ; 7. l'homme ou la femme est R₋ ; 8. Rhésus différents.
  _Complément, indépendance supposée : 0,00546 ; ≈ 0,0184 ; ≈ 0,167 ; ≈ 0,242 ; ≈ 0,651 ; ≈ 0,755 ; ≈ 0,245 ; ≈ 0,228._
- **Ex. 6** (p.234) : lapins, deux fois moins de mâles que de femelles ; 4 % des mâles et 0.26 % des femelles sont albinos. 1. Probabilité qu'une femelle ne soit pas albinos ?
  2. Qu'un lapin soit albinos ? 3. Qu'un lapin albinos soit un mâle ? _Complément : 0,9974 ; ≈ 0,0151 ; ≈ 0,885 (probabilité conditionnelle, non définie dans le cours ; se fait par effectifs)._
- **Ex. 7** (p.234-235) : cible de trois cercles concentriques de rayons 10, 20, 30 cm ; disque central 100 points, couronne restante 50, couronne extérieure 20. Probabilités : 100 points
  1/18 ; 50 points 1/9 ; 20 points 5/18. 1. Ne pas atteindre la cible. 2. Au moins 50 points. 3. Au plus 50 points.
  _Complément : 5/9 ; 1/6 ; 17/18 en comptant 0 point (cible manquée), 7/18 sinon._
- **Ex. 8** (p.235) : urne de quatre boules numérotées 6 et cinq numérotées −3 ; deux boules tirées simultanément. 1. Deux nombres différents ? 2. Le même nombre ? 3. S somme des deux.
  a. Valeurs possibles. b. Probabilité de chacune. c. S positive ? d. S paire ?
  _Complément : 5/9 ; 4/9 ; S = 12 (1/6), 3 (5/9), −6 (5/18) ; 13/18 ; 4/9._
- **Ex. 9** (p.235) : droite de repère (O, i⃗), A d'abscisse 10. M et N au hasard, d'abscisses entières, sur [OA] \ {O, A} ; trois segments de longueurs x, y, z ; probabilité de pouvoir
  construire un triangle de côtés x, y, z. 1. a. Justifier que E = {(x, y) où x et y sont des entiers compris entre 0 et 10 tels que x + y ≤ 10}. b. Représenter E. c. Cardinal de E.
  2. a. Montrer que l'événement correspond à A = {(x, y) ∈ E tels que x < 5, y < 5 et x + y > 5}. b. Représenter A. c. Cardinal de A ? d. Conclure.
  _Complément : card A = 6. **Énoncé incohérent** : E tel qu'imprimé a 66 éléments (réponse 1/11), mais O et A sont exclus ; avec trois longueurs non nulles, 36 couples et 6/36 = 1/6. À
  corriger avant toute reprise._
- **Ex. 10** (p.235) : classe de 20 filles et 18 garçons ; trois élèves différents interrogés l'un après l'autre au hasard. 1. Trois filles. 2. Trois élèves de même sexe. 3. Une fille et deux
  garçons. 4. Le troisième est une fille. _Complément : 5/37 ; 163/703 ; 255/703 ; 10/19._
- **Ex. 11** (p.235) : 100 lancers d'une pièce équilibrée. 1. 100 fois pile ? 2. Au moins une fois pile ? 3. Exactement 50 fois pile ?
  _Complément : 1/2¹⁰⁰ ; 1 − 1/2¹⁰⁰ ; C₁₀₀⁵⁰/2¹⁰⁰ ≈ 0,0796._
- **Ex. 12** (p.235) : deux dés non truqués, un vert (résultat p) et un bleu (résultat q) ; équation (E) : x² + px − q = 0. Probabilité que 1. 0 soit solution ; 2. 1 soit solution ; 3. −1 et 1 soient
  solutions ; 4. deux solutions distinctes ; 5. une solution double ; 6. pas de solution. _Complément : 0 ; 5/36 ; 0 ; 1 ; 0 ; 0 (Δ = p² + 4q > 0)._
- **Ex. 13** (p.235) : classe de 36 élèves, aucun né un 29 février. Est-il plus raisonnable de parier que deux élèves au moins ont leur anniversaire le même jour que sur le contraire ?
  _Complément : oui, probabilité ≈ 0,832._
- **Ex. 14** (p.235) : expliquer pourquoi, avec trois dés discernables, on obtient plus souvent la somme 10 que la somme 9, bien que chacune s'obtienne de six façons.
  _Complément : 27/216 contre 25/216._
- **Ex. 15** (p.235) : octogone régulier ABCDEFGH. 1. Nombre de triangles ayant pour sommets trois sommets de l'octogone. 2. Urne de 8 boules A à H, trois tirées simultanément : probabilité d'un
  triangle a. isocèle ; b. non isocèle ; c. équilatéral ; d. rectangle ; e. rectangle et isocèle. _Complément : 56 ; 3/7 ; 4/7 ; 0 ; 3/7 ; 1/7._
- **Ex. 16** (p.236) : le chevalier de Méré pariait obtenir au moins un six en 4 coups avec un dé, puis au moins un double six en 24 coups avec deux dés. 1. Probabilité d'au moins un six en 4 coups. 2. En
  déduire pourquoi il gagnait plus souvent. 3. Expliquer pourquoi il commençait à perdre avec le double six en 24 coups. 4. Et en 25 coups ?
  _Complément : 1 − (5/6)⁴ ≈ 0,518 ; 1 − (35/36)²⁴ ≈ 0,491 ; 1 − (35/36)²⁵ ≈ 0,506._
- **Ex. 17** (p.236) : X gagne une partie d'échec avec la probabilité 0.6 ; quatre parties. 1. X gagne la première et la troisième et perd les deux autres. 2. Au moins une. 3. Exactement une. 4. Au moins
  deux. 5. Au moins quatre. _Complément : 0,0576 ; 0,9744 ; 0,1536 ; 0,8208 ; 0,1296._
- **Ex. 18** (p.236) : A, B, C visent une cible, une seule fois chacun, dans l'ordre alphabétique, probabilités 1/4, 1/3, 1/2. 1. Aucun ne l'atteint ? 2. Au moins un ? 3. Probabilité de chacun d'atteindre le
  premier la cible ? _Complément : 1/4 ; 3/4 ; 1/4 pour chacun._
- **Ex. 19** (p.236) : dé équilibré. Résultat pair : le jeu s'arrête, S est le résultat ; sinon on tire un jeton (1, 2 ou 3) et S est la somme du dé et du jeton. Probabilité que 1. S = 4 ; 2. S soit pair ;
  3. S ≤ 7. _Complément : 5/18 ; 5/6 ; 17/18._
- **Ex. 20** (p.236) : jeu du lièvre et de la tortue. On lance un dé équilibré : sur un 6, le « lièvre » atteint l'arrivée et gagne ; sinon la « tortue » avance d'une case (parcours : départ, 1, 2, 3,
  arrivée). On continue jusqu'à un gagnant. Quelle situation est la plus enviable ?
  _Complément : la tortue doit avancer 4 fois : (5/6)⁴ ≈ 0,482 ; lièvre ≈ 0,518._

### Avec l'ordinateur (p.237)

**Lancer de deux dés** : simuler au tableur 50, 100 et 200 lancers, calculer la fréquence de chaque somme. 1. Simulation : A1 et B1 : =ENT(ALEA()*6+1) ; C1 : =A1+B1 ; recopier jusqu'à la ligne 200. 2. Fluctuation des
fréquences : H8 : =NB.SI($C$1 :$C$50 ;H7)/50 ; H9 : =NB.SI($C$1 :$C$100 ;H7)/100 ; H10 : =NB.SI($C$1 :$C$200 ;H7)/200 ; recopier jusqu'à la colonne R. F9 relance la simulation. Copie d'écran :

| Somme obtenue | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 50 lancers | 0 | 0,1 | 0,02 | 0,12 | 0,08 | 0,24 | 0,08 | 0,12 | 0,06 | 0,14 | 0,04 |
| 100 lancers | 0,03 | 0,05 | 0,08 | 0,1 | 0,08 | 0,2 | 0,1 | 0,13 | 0,12 | 0,09 | 0,02 |
| 200 lancers | 0,025 | 0,065 | 0,06 | 0,13 | 0,13 | 0,19 | 0,12 | 0,12 | 0,09 | 0,07 | 0,01 |

### Math-culture (p.238)

Premières références publiées sur les chances au jeu : Cardan (1501-1576), « De Ludo Alae » [sic, Aleae], puis Kepler et Galilée. Le sujet se développe avec Pascal (1623-1662) et Fermat (1601-1665), vers 1650, comme un
calcul combinatoire ; suivent Huyghens, Bernoulli, De Moivre, Euler, Gauss, puis Laplace et son « Traité analytique des probabilités » (1812). Les jeux de hasard seraient apparus au troisième millénaire avant notre
ère, en Extrême Orient et en Égypte. Citation de Musset : « Je parle beaucoup au hasard, c'est mon plus cher confident ».

### Notations et vocabulaire du manuel

- E univers des possibles ; P(E) ensemble des événements ; p probabilité ; p(aᵢ) pour p({aᵢ}) ; A̅ événement contraire (ou complémentaire) ; card A ; C₁₀⁴ (combinaisons, notation Cₙᵖ).
- « expérience aléatoire » ou « épreuve », « issue », « événement élémentaire », « certain », « impossible », « incompatibles », « équiprobabilité », « loi uniforme », « arbre de choix », « événements indépendants » et
  « dépendants » (définis seulement pour des épreuves successives). Le manuel écrit tantôt « événement », tantôt « évènement ».
- Décimaux avec un point.

### Figures

- **Cibles (p.223 et p.234)** : disques concentriques ; zones 1, 2, 3, 4 du centre vers l'extérieur ; ex. 7 : 100, 50, 20 du centre vers l'extérieur.
- **Arbre (p.228, act. 3)** : deux branches (homme vivant / mort dans 25 ans), puis chacune deux branches (femme vivante / morte dans 25 ans) ; aucune probabilité inscrite.
- **Chemins (p.232)** : premier : (0, 0), (1, 1), (2, 0), (3, −1), (4, 0), (5, −1), (6, 0), (7, 1), (8, 2), (9, 1), (10, 2), conforme à ABBABAAABA. Second : C monte à (2, 2), redescend en a = (4, 0) ; C′ symétrique par
  (2, −2) ; partie commune (5, −1), (6, 0), (7, −1), (8, 0), (9, 1), (10, 2).
- **Jeu (p.236, ex. 20)** : lièvre : une flèche du départ à l'arrivée ; tortue : départ → 1 → 2 → 3 → arrivée.

### Bornes de scope

- ✅ INCLUS : fréquence et stabilisation (approche expérimentale) ; univers, événements, probabilité sur un ensemble fini ; p(A̅), p(A ∪ B) ; équiprobabilité et dénombrement (arrangements, combinaisons du chapitre de
  dénombrement) ; arbre de choix ; épreuves successives indépendantes (avec remise) et dépendantes (sans remise) ; produit des probabilités ; « au moins un » par l'événement contraire.
- ⛔ NON traité : notation et définition de la probabilité conditionnelle p(A | B), formule des probabilités totales, Bayes ; critère p(A ∩ B) = p(A) × p(B) comme définition de l'indépendance ; variable aléatoire, espérance,
  variance ; loi binomiale nommée (les calculs « exactement k » se font à l'arbre ou au dénombrement) ; lois continues ; loi des grands nombres énoncée.

### Lecture

- Pages 221 à 238 toutes vues en image ; agrandissements p.232 et 237 ; encadrés recoupés avec la couche texte. Compléments calculés, pour l'essentiel par programme.
- **Erreurs imprimées** :
  1. p.234, ex. 3 : p(a₂) = (p(a₁) + p(a₂))/2, sans doute (p(a₁) + p(a₃))/2 (valeurs dans l'exercice).
  2. p.235, ex. 9 : univers E contenant des longueurs nulles alors que O et A sont exclus (66 couples au lieu de 36).
  3. p.232, figure du chemin C : le tracé après a est BABAAA, la légende porte « BAAABA » (pour C et pour C′).
  4. p.229, encadré : pₙ défini « si Aₙ₋₁ se réalise » ; il faut A₁, …, Aₙ₋₁ tous réalisés.
  5. p.237 : « Sélectionner A1 […] la copier jusqu'à la cellule C200 » pour C1 ; « Féquence » sur la copie d'écran ; la ligne 200 lancers totalise 1,01 (arrondis).
  6. p.225 : « équiprobablité », « équiprobabilté » ; « chiffre » pour nombre. p.227 : deux questions c. p.238 : « Alae » pour Aleae.
- **Énoncés ambigus** (à préciser avant reprise) : p.225 act. 1 (« couleur ») ; p.226 act. 5 d ; p.226 act. 7 (rencontre à l'instant du départ) ; p.230 act. 4, question 4 ; p.235 ex. 7, question 3.
- Aucun passage illisible.

## 2.13 Chapitre 13 : Produit scalaire dans le plan (manuel 222344P00, tome 2, chapitre 1, p.5-24)

**Page de garde (p.5)** : « Produit scalaire dans le plan », Chapitre 1. Citation : « J'aimais et j'aime
encore les mathématiques pour elles-mêmes comme n'admettant pas l'hypocrisie et le vague, mes deux bêtes
d'aversion. » (Stendhal).

Plan du cours : 1. Produit scalaire (1.1 Définition ; 1.2 Propriétés du produit scalaire ; 1.3 Vecteurs
orthogonaux ; 1.4 Produit scalaire et projection orthogonale ; 1.5 Vecteurs colinéaires ; 1.6 Expression
analytique du produit scalaire dans une base orthonormée) ; 2. Lignes de niveau ; 3. Produit scalaire et
configurations. Puis Mobiliser ses compétences, QCM - Vrai - Faux, Exercices et problèmes (22), Avec
l'ordinateur, Math-culture. Le chapitre n'a **pas** de rubrique « exercices résolus ».

### Pour commencer (p.6)

- **Activité 1** (p.6) : ABCD est un carré de côté a, BECD est un parallélogramme, H est le projeté
  orthogonal de E sur la droite (DC) (figure F1).
  1. Calculer en fonction de a les réels ‖DB⃗‖ ; ‖DE⃗ + BC⃗‖.
  2. Calculer cos BDC^ et cos EDH^.
  3. Calculer ‖DB⃗‖ ‖DC⃗‖ cos BDC^ et ‖DE⃗‖ ‖DC⃗‖ cos EDC^.
- **Activité 2** (p.6) : ABCD est un rectangle, EFD est un triangle équilatéral et E, D et C sont alignés
  (figure F2). Déterminer le signe de cos CDF^, cos BDF^ et cos AEF^.
- **Activité 3** (p.6) : ABCD est un carré, I et J sont les milieux respectifs des segments [CD] et [BC]
  (figure F3). Montrer que les droites (AI) et (DJ) sont perpendiculaires.

### Cours : activités

**1. Produit scalaire**

**1.1 Définition** (p.7)

- **Activité 1** (p.7) : u⃗ et v⃗ deux vecteurs non nuls ; O, A, B des points tels que u⃗ = OA⃗ et
  v⃗ = OB⃗ ; O', A', B' des points tels que u⃗ = O'A'⃗ et v⃗ = O'B'⃗. Montrer que AOB^ = A'O'B'^.
  (Justifie que la définition ne dépend pas du point O.) Suivent la définition et la conséquence.
- **Activité 2** (p.7) : ABC un triangle équilatéral de côté 4 et de centre G ; I le milieu du côté [AC]
  (figure F4). Calculer IB⃗.AC⃗ ; IB⃗.CI⃗ ; IG⃗.AI⃗ ; AB⃗.AC⃗ ; BI⃗.BI⃗ ; AB⃗.AG⃗ ; GB⃗.GC⃗ ; CA⃗.AI⃗.

**1.2 Propriétés du produit scalaire** (p.8-9)

- **Activité 1** (p.8) : u⃗ = OA⃗ et v⃗ = OB⃗. Montrer la propriété u⃗.v⃗ = v⃗.u⃗.
- **Activité 2** (p.8) : u⃗ = OA⃗ et v⃗ = OB⃗. « On se propose de montrer que pour tout réel α,
  (αu⃗).v⃗ = α(u⃗.v⃗). » Soit α un réel et C le point tel que αu⃗ = OC⃗.
  1. On suppose u⃗ et v⃗ non nuls et α strictement positif. Justifier que cos AOB^ = cos COB^. Conclure.
  2. On suppose u⃗ et v⃗ non nuls et α strictement négatif. Montrer que
     OC⃗.OB⃗ = −αOA.OB cos(π − AOB^). Conclure.
  3. En déduire que pour tous vecteurs u⃗ et v⃗ et tout réel α, on a (αu⃗).v⃗ = α(u⃗.v⃗) (parenthèse
     ouvrante oubliée à l'impression [sic]).
  4. Montrer que pour tous vecteurs u⃗ et v⃗ et tous réels α et β, u⃗.(αv⃗) = α(u⃗.v⃗) et
     (αu⃗).(βv⃗) = αβ(u⃗.v⃗).
- **Activité 3** (p.8) : parallélogramme OACB, AOB^ = θ (figure F5).
  1. H est le projeté orthogonal de B sur (OA). a. Exprimer OH et BH à l'aide de OB et θ. b. Exprimer AH à
     l'aide de OB, OA et θ.
  2. Montrer que AB² = OA² + OB² − 2OA.OB cos θ.
  3. Montrer que OC² = OA² + AC² + 2OA.AC cos θ.
  4. Montrer que OC² + AB² = 2(OA² + AC²).
  « On a donc obtenu les propriétés ci-dessous. » (normes de u⃗ − v⃗ et u⃗ + v⃗, p.9)
- **Activité 4** (p.9) : u⃗, v⃗, w⃗ trois vecteurs de même norme ; u⃗ = OA⃗, v⃗ = OB⃗, w⃗ = OC⃗ ;
  AOB^ = π/3, BOC^ = π/4, AOC^ = π/12. Calculer puis comparer u⃗.(v⃗ + w⃗) et u⃗.v⃗ + u⃗.w⃗.
  « Le résultat qu'on vient de trouver est une propriété du produit scalaire valable pour tous vecteurs
  u⃗, v⃗ et w⃗. » (Le cas général n'est pas démontré dans le cours ; il fait l'objet de l'exercice 1 p.19.)
- **Activité 5** (p.9) : u⃗.v⃗ = −2, u⃗.w⃗ = 1 et v⃗.w⃗ = 0,5.
  1. Calculer (2u⃗ + v⃗).w⃗ et −v⃗.(u⃗ − w⃗).
  2. Calculer u⃗.(v⃗ − w⃗) + v⃗.(w⃗ − u⃗) + w⃗.(u⃗ − v⃗).
- **Activité 6** (p.9) : u⃗ = OA⃗, v⃗ = OB⃗, OA = 2, OB = 3 et AOB^ = π/6. Calculer ‖u⃗ + v⃗‖²,
  ‖u⃗ − v⃗‖² et (2u⃗ + v⃗).(u⃗ − 3v⃗).
- **Activité 7** (p.9) : M un point du plan. Montrer que la somme des carrés des distances de M à deux
  sommets opposés d'un rectangle est égale à la somme des carrés des distances de M aux deux autres sommets
  (figure F6).

**1.3 Vecteurs orthogonaux** (p.10)

- **Activité 1** (p.10) : ABCD et BCHE sont des carrés (figure F7, même disposition que F1). Calculer
  AD⃗.AB⃗ ; AD⃗.HC⃗ ; EH⃗.DC⃗ ; DB⃗.AC⃗.
- **Activité 2** (p.10) : A et B deux points distincts.
  1. Déterminer et représenter l'ensemble des points M du plan tel que AB⃗.AM⃗ = 0.
  2. Déterminer et représenter l'ensemble des points M du plan tel que MA⃗.MB⃗ = 0.

**1.4 Produit scalaire et projection orthogonale** (p.10-11)

- **Activité 1** (p.10) : u⃗ = OA⃗ et v⃗ = OB⃗ non nuls ; H le projeté orthogonal de B sur (OA). Montrer que
  OA⃗.OB⃗ = OA⃗.OH⃗. Deux figures (F8) : H entre O et A (angle aigu) ; O entre H et A (angle obtus).
- **Activité 2** (p.11) : u⃗ = OA⃗ et v⃗ = BC⃗ non nuls ; H et K les projetés orthogonaux respectifs de B et C
  sur la droite (OA). Montrer que u⃗.v⃗ = OA⃗.HK⃗.
- **Activité 3** (p.11) : ABCD un carré de côté 3, I le milieu de [DC], G le point d'intersection de [BD] et
  [AI] (figure F9).
  1. a. Calculer AI, GB, GD, GA et GI. b. En déduire AB⃗.AI⃗, DG⃗.DC⃗ et GA⃗.GD⃗.
  2. a. Calculer cos IAB^ et cos DGI^. b. En déduire une valeur approchée à 10⁻² près en radians de IAB^ et
     DGI^.

**1.5 Vecteurs colinéaires** (p.11-12)

- **Activité 1** (p.11) : u⃗ = OA⃗ et v⃗ = OB⃗ non nuls. 1. Montrer que |u⃗.v⃗| ≤ ‖u⃗‖ × ‖v⃗‖. 2. Donner une
  condition nécessaire et suffisante portant sur cos AOB^ pour que O, A et B soient alignés.
- **Activité 2** (p.11) : AB = 5. M un point du plan n'appartenant pas à (AB) et H son projeté orthogonal sur
  (AB). Construire M dans chacun des cas : a. AB⃗.AH⃗ = 10 ; b. AB⃗.AH⃗ = −5.
- **Activité 3** (p.12) : A et B deux points distincts.
  1. Déterminer l'ensemble des points M du plan tel que AB⃗.AM⃗ = AB × AM.
  2. Déterminer l'ensemble des points M du plan tel que MA⃗.MB⃗ = −AB × AM [sic : voir Lecture].

**1.6 Expression analytique du produit scalaire dans une base orthonormée** (p.12)

- **Activité 1** (p.12) : base orthonormée (i⃗, j⃗), u⃗ = xi⃗ + yj⃗ et v⃗ = x'i⃗ + y'j⃗. 1. Exprimer à l'aide de
  x et y chacun des réels u⃗.i⃗, u⃗.j⃗ et ‖u⃗‖. 2. Exprimer u⃗.v⃗ à l'aide de x, y, x' et y'.
- **Activité 2** (p.12) : ABCD un carré de côté a > 1 et E le point à l'intérieur du carré tel que EAB est un
  triangle équilatéral. I et J sont les points des segments respectifs [AB] et [AD] tels que AI = AJ = 1.
  1. Déterminer les coordonnées des points A, B, C, D et E dans le repère (A, AI⃗, AJ⃗).
  2. Calculer en fonction de a les réels CE⃗.BE⃗, EA⃗.EB⃗, DE⃗.EB⃗.
- **Activité 3** (p.12) : AB = 1, ABC triangle rectangle en A tel que AC = 2AB. A' et K sont les milieux
  respectifs de [BC] et [AC] ; H, I et J sont les projetés orthogonaux respectifs de A sur (BC), de H sur (AB)
  et de H sur (AC) (figure F10).
  1. Déterminer les coordonnées des points A, B, C, K et A' dans le repère (A, AK⃗, AB⃗).
  2. Déterminer une équation de la droite (AH).
  3. Déterminer les coordonnées du point H puis des points I et J.
  4. Calculer AA'⃗.IJ⃗ et en déduire les positions relatives des droites (AA') et (IJ).

**2. Lignes de niveau** (p.13-14) : cinq activités, aucun encadré.

- **Activité 1** (p.13) : A et B deux points du plan, f l'application du plan dans ℝ définie par
  f(M) = AM⃗.AB⃗.
  1. Déterminer l'ensemble des points M du plan vérifiant f(M) = 0.
  2. On suppose que AB = 2. a. Placer le point H de la droite (AB) tel que AH⃗.AB⃗ = −1.5. b. Montrer que
     l'ensemble des points M du plan tels que f(M) = −1.5 est la droite perpendiculaire à (AB) passant par le
     point H.
- **Activité 2** (p.13) : g l'application du plan dans ℝ définie par g(M) = MA⃗.MB⃗.
  1. Déterminer l'ensemble des points M du plan tels que g(M) = 0.
  2. I le milieu de [AB]. a. Montrer que g(M) = IM² − IA². b. Déterminer l'ensemble des points M du plan tels
     que MA⃗.MB⃗ = 12.
- **Activité 3** (p.13) : I le milieu de [AB], k un réel et (F) l'ensemble des points M du plan tels que
  MA² − MB² = k.
  1. Déterminer (F) lorsque k = 0. 2. Montrer que pour tout point M du plan, MA² − MB² = 2IM⃗.AB⃗.
  3. Déterminer (F) lorsque k = −2 et AB = 2.
- **Activité 4** (p.13) : I le milieu de [AB], h l'application du plan dans ℝ définie par h(M) = MA² + MB².
  1. Montrer que pour tout point M du plan, h(M) = 2IM² + AB²/2.
  2. Déterminer et construire l'ensemble des points M du plan tels que h(M) = AB².
- **Activité 5** (p.14) : repère orthonormé, A(−1, 2) et B(2, 3). « On se propose de déterminer l'ensemble des
  points M du plan tel que MA² − 3MB² = −2. »
  1. Montrer que MA² − 3MB² = (MA⃗ − √3MB⃗).(MA⃗ + √3MB⃗).
  2. G est le barycentre des points pondérés (A, 1) et (B, −√3), G' le barycentre des points pondérés (A, 1) et
     (B, √3). a. Montrer que (MA⃗ − √3MB⃗).(MA⃗ + √3MB⃗) = −2MG⃗.MG'⃗. b. En déduire l'ensemble des points M du
     plan tel que MA² − 3MB² = −2.

**3. Produit scalaire et configurations** (p.14-15)

- **Activité 1 (Les hauteurs d'un triangle)** (p.14) : A, B, C et H quatre points du plan.
  1. Montrer que HA⃗.BC⃗ + HB⃗.CA⃗ + HC⃗.AB⃗ = 0. 2. Montrer que les trois hauteurs d'un triangle sont
  concourantes.
- **Activité 2 (Théorème de la médiane)** (p.14) : triangle ABC, A' le milieu du segment [BC].
  1. a. Montrer que AB⃗ = AA'⃗ − (1/2)BC⃗ et AC⃗ = AA'⃗ + (1/2)BC⃗. b. En déduire que
     AB⃗.AC⃗ = AA'² − (1/4)BC².
  2. Triangle ABC tel que AC = 2, BC = 4, AA' = 1.5 et K est le pied de la hauteur issue de B. a. Calculer AK,
     BK et AB. b. Donner une valeur approchée en radians à 10⁻¹ près de ABC^.
- **Activité 3** (p.14) : triangle ABC, H le pied de la hauteur issue de A, A' le milieu de [BC] (figure F11).
  1. Vérifier que AB² − AC² = (BA⃗ + AC⃗).(BA⃗ − AC⃗). 2. En déduire que AB² − AC² = 2BC⃗.A'H⃗.
- **Activité 4** (p.15) : ABCD est un carré et APQR est un rectangle tel que P est sur le côté [AB], R est sur le
  côté [AD] et AP = DR (figure F12). Montrer que (PR) et (CQ) sont perpendiculaires.
- **Activité 5** (p.15) : ABCD un carré de côté 6, I et J définis par AI⃗ = (1/3)AB⃗ et AJ⃗ = (2/3)AD⃗. K est le
  point d'intersection des droites (ID) et (JC).
  1. a. Faire une figure. b. Montrer que les droites (ID) et (JC) sont perpendiculaires.
  2. a. En utilisant un produit scalaire, montrer que DK × DI = (1/3)DA². b. Calculer DK.
  3. L est le projeté orthogonal de A sur la droite (DI). a. Calculer IL, puis LK. b. En déduire une construction
     d'un carré de côté (6/5)√10.
- **Activité 6 (Projection orthogonale)** (p.15) : O et A deux points tels que OA = 1. f l'application du plan
  dans lui-même qui à tout point M du plan associe le point M' tel que OM'⃗ = (OM⃗.OA⃗) OA⃗.
  1. Déterminer f(O) et f(A). 2. Montrer que pour tout point M du plan, le point M' appartient à (OA). 3. Que
  peut-on dire de l'image d'un point de (OA) ? 4. Montrer que pour tout point M, les vecteurs MM'⃗ et OA⃗ sont
  orthogonaux. 5. En déduire la nature de f.

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.7) : « Soit O un point du plan et u⃗ et v⃗ deux vecteurs. On désigne par A et B les points
> tels que u⃗ = OA⃗ et v⃗ = OB⃗. On appelle produit scalaire de u⃗ et v⃗ et on note u⃗.v⃗, le réel ainsi défini
> • u⃗.v⃗ = OA.OB.cos AOB^, si u⃗ et v⃗ sont non nuls. • u⃗.v⃗ = 0, si u⃗ ou v⃗ est nul. »

> **Conséquence** (p.7) : « Pour tout vecteur u⃗, u⃗.u⃗ = ‖u⃗‖². »

> **Propriété** (p.8) : « Pour tous vecteurs u⃗ et v⃗, u⃗.v⃗ = v⃗.u⃗. » (démontrée par l'activité 1 p.8)

> **Propriétés** (p.8) : « Pour tous vecteurs u⃗ et v⃗ et pour tous réels α et β, (αu⃗).v⃗ = α(u⃗.v⃗),
> u⃗.(αv⃗) = α(u⃗.v⃗), (αu⃗).(βv⃗) = αβ(u⃗.v⃗). » (démontrées par l'activité 2 p.8)

> **Propriétés** (p.9) : « Pour tous vecteurs u⃗ et v⃗, on a ‖u⃗ − v⃗‖² = ‖u⃗‖² + ‖v⃗‖² − 2u⃗.v⃗.
> ‖u⃗ + v⃗‖² = ‖u⃗‖² + ‖v⃗‖² + 2u⃗.v⃗. ‖u⃗ + v⃗‖² + ‖u⃗ − v⃗‖² = 2(‖u⃗‖² + ‖v⃗‖²). » (activité 3 p.8 ; la
> dernière est appelée « règle du parallélogramme » dans l'exercice 1 p.19)

> **Propriété** (p.9) : « Pour tous vecteurs u⃗, v⃗ et w⃗, u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗. » (vérifiée sur un cas
> dans l'activité 4 p.9, donnée ensuite pour valable en général ; démonstration guidée : exercice 1 p.19)

> **Définition** (p.10) : « Deux vecteurs sont dits orthogonaux si leur produit scalaire est nul et on note
> u⃗ ⊥ v⃗. »

> **Conséquence** (p.10) : « Deux droites sont perpendiculaires, si et seulement si, le produit scalaire de leurs
> vecteurs directeurs est nul. »

> **Propriété** (p.10) : « Soit u⃗ et v⃗ deux vecteurs non nuls et O, A et B des points tels [sic] u⃗ = OA⃗ et
> v⃗ = OB⃗. Si H est le projeté orthogonal de B sur la droite (AO), alors u⃗.v⃗ = OA⃗.OH⃗. » (activité 1 p.10)

> **Propriété** (p.11) : « Pour tous vecteurs u⃗ et v⃗, |u⃗.v⃗| ≤ ‖u⃗‖ × ‖v⃗‖ (Inégalité de Cauchy-Schwarz).
> |u⃗.v⃗| = ‖u⃗‖ × ‖v⃗‖, si et seulement si, les vecteurs u⃗ et v⃗ sont colinéaires. » (activité 1 p.11)

> **Théorème** (p.12) : « Soit (i⃗, j⃗) une base orthonormée de l'ensemble des vecteurs du plan. Pour tous vecteurs
> u⃗ et v⃗ de composantes respectives (x, y) et (x', y'), u⃗.v⃗ = xx' + yy'. » (activité 1 p.12)

Résultats établis en activité, **non encadrés** par le manuel, réutilisés dans les exercices :

- u⃗.v⃗ = OA⃗.HK⃗ avec u⃗ = OA⃗, v⃗ = BC⃗, H et K projetés de B et C sur (OA) (activité 2 p.11).
- AB² = OA² + OB² − 2OA.OB cos θ (activité 3 p.8 ; le manuel ne la nomme ni « Al-Kashi » ni « loi du cosinus »).
- MA⃗.MB⃗ = IM² − IA² ; MA² − MB² = 2IM⃗.AB⃗ ; MA² + MB² = 2IM² + AB²/2, I milieu de [AB] (p.13).
- AB⃗.AC⃗ = AA'² − (1/4)BC² (titre de l'activité 2 p.14 : « Théorème de la médiane »).
- AB² − AC² = 2BC⃗.A'H⃗ (p.14).
- « Le réel MO² − R² est appelé puissance du point M par rapport au cercle 𝒞. » (légende p.17)

### Exercices résolus

Aucun exercice résolu dans ce chapitre.

### Mobiliser ses compétences (p.16-17)

- **Situation 1 : Droite et cercle d'Euler** (p.16). Triangle ABC, 𝒞 son cercle circonscrit, de centre O et de
  rayon r, G son centre de gravité.
  - **I. Droite d'Euler.** H le point tel que OH⃗ = OA⃗ + OB⃗ + OC⃗. « On se propose de montrer que O, H et G sont
    situés sur une même droite appelée droite d'Euler. » 1. a. Calculer AH⃗.BC⃗ et BH⃗.AC⃗. b. En déduire que H
    est l'orthocentre du triangle ABC. 2. Montrer que OH⃗ = 3OG⃗ et en déduire que O, H et G sont alignés.
  - **II. Cercle d'Euler.** A', B', C' les milieux respectifs des côtés [BC], [AC] et [BA] ; P, Q, R les pieds des
    hauteurs issues respectivement de A, B et C ; U, V, W les milieux respectifs de [AH], [BH] et [CH]. « On se
    propose de montrer que les points A', B', C', P, Q, R, U, V et W sont situés sur un même cercle appelé cercle
    d'Euler. » I est le milieu de [OH] (figure F13). 1. a. Calculer IU⃗.IA'⃗. b. Montrer que U et A' appartiennent
    au cercle 𝒞' de centre I et de rayon r/2 et que U et A' sont diamétralement opposés sur 𝒞'. c. Calculer
    PU⃗.PA'⃗ et en déduire que P appartient au cercle 𝒞'. 2. Procéder de même que dans 1. pour montrer que V, B'
    et Q appartiennent à 𝒞' et que W, C' et R appartiennent à 𝒞'.
- **Situation 2 : Astroïde** (p.16-17). Repère orthonormé (O, i⃗, j⃗), 𝒞 le cercle de centre O et de rayon 1. M un
  point de 𝒞, P et Q les projetés orthogonaux de M respectivement sur (O, i⃗) et (O, j⃗). 1. Montrer que PQ = 1 et
  que PQ⃗.PM⃗ = OQ². 2. M' est le projeté orthogonal de M sur (QP). « Lorsque M décrit le cercle 𝒞, le point M'
  décrit une courbe appelée astroïde. » (x, y) étant les coordonnées de M, montrer que M' a pour coordonnées
  (x³, y³).
- **Situation 3 : Puissance d'un point par rapport à un cercle** (p.17).
  - **A.** 𝒞 un cercle de centre O, de rayon R et M un point n'appartenant pas à 𝒞. 1. Une droite Δ passant par M
    rencontre 𝒞 en A et B. « On se propose de montrer que MA⃗.MB⃗ = MO² − R². » E est le point diamétralement
    opposé à A dans 𝒞. a. Faire un dessin dans les deux cas : M extérieur à 𝒞 ; M intérieur à 𝒞. b. Montrer que
    MA⃗.MB⃗ = MA⃗.ME⃗ = MO² − R². 2. Une droite Δ' passant par M rencontre 𝒞 en C et D. Montrer que dans les deux
    cas de figure (F14), MA⃗.MB⃗ = MC⃗.MD⃗. Légende : « Le réel MO² − R² est appelé puissance du point M par
    rapport au cercle 𝒞. »
  - **B. Application.** Un cercle 𝒞 et les points A, B, C et D de 𝒞 tels que les droites (AB) et (CD) soient
    perpendiculaires. M est le point d'intersection de (AB) et (CD). Montrer que la médiane [MI] issue de M dans le
    triangle MAC est perpendiculaire à la droite (BD).
- **Situation 4 : Points cocycliques** (p.17). Deux droites (AB) et (CD) se coupant en M tel que MA⃗.MB⃗ = MC⃗.MD⃗.
  𝒞 est le cercle passant par A, B et C ; la droite (CD) recoupe 𝒞 en D'. 1. Montrer que D et D' sont confondues
  [sic]. 2. « Enoncer une condition nécessaire et suffisante pour que quatre points A, B, C et D soient cocycliques,
  c'est-à-dire ils appartiennent à un même cercle. »

### QCM (p.18) : « Cocher la réponse exacte. »

1. Triangle équilatéral ABC de côté a. Le réel AB⃗.AC⃗ est égal à : ☐ a²/2 ☐ 0 ☐ a.
   *(Complément du lecteur : a²/2.)*
2. Repère orthonormé (O, OI⃗, OJ⃗), H appartenant à la droite (OI) et K à la droite (OJ). Le réel OH⃗.OK⃗ est égal à :
   ☐ HK² ☐ OH × OK ☐ 0. *(Complément du lecteur : 0.)*
3. Figure F15 : (O, i⃗, j⃗) est un repère orthonormé, A est un point de la droite Δ (Δ perpendiculaire à l'axe
   (O, i⃗)). Tout point M de la droite Δ vérifie : ☐ AM⃗.j⃗ = AM ☐ AM⃗.i⃗ = 0 ☐ AM⃗.(i⃗ + j⃗) = −AM.
   *(Complément du lecteur : AM⃗.i⃗ = 0.)*
4. Figure F16 : A, B et C sont trois points tels que AB = 2, AC = 3, H et K sont les projetés orthogonaux respectifs
   de A et B sur Δ. Le réel HK⃗.AC⃗ est égal à : ☐ 6 ☐ 5 ☐ −6.
   *(Complément du lecteur : question défectueuse. Sur la figure, A est entre C et B, donc AB⃗.AC⃗ = −6 ; mais
   HK⃗.AC⃗ = −6cos²φ, φ étant l'angle de (BC) et Δ, différent de −6 puisque les droites ne sont pas parallèles
   (φ ≈ 19° sur la figure). Réponse visée probable : −6, avec AB⃗.AC⃗. Ne pas reprendre tel quel.)*

### Vrai ou faux (p.18) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Si les vecteurs u⃗ et v⃗ sont orthogonaux alors u⃗ = 0⃗. *(Complément du lecteur : faux ; i⃗ et j⃗.)*
2. Dans une base orthonormée (i⃗, j⃗), on considère un vecteur u⃗ de composantes (1, −2). Alors il existe un unique
   vecteur v⃗ vérifiant u⃗.v⃗ = 0. *(Complément du lecteur : faux ; tous les vecteurs k(2, 1), k réel.)*
3. Pour que u⃗.v⃗ = xx' + yy' il faut que u⃗ et v⃗ soient de composantes (x, y) et (x', y') dans une base orthonormée.
   *(Complément du lecteur : faux au sens strict ; la condition est suffisante, pas nécessaire : si u⃗ = 0⃗, l'égalité
   est vraie dans toute base.)*
4. Si les vecteurs u⃗ et w⃗ sont orthogonaux et les vecteurs w⃗ et v⃗ sont orthogonaux alors les vecteurs u⃗ et v⃗ sont
   orthogonaux. *(Complément du lecteur : faux ; si w⃗ ≠ 0⃗, u⃗ et v⃗ sont colinéaires, ex. u⃗ = v⃗ = i⃗, w⃗ = j⃗.)*
5. Pour que deux vecteurs u⃗ et v⃗ soient colinéaires il suffit que u⃗.v⃗ = −‖u⃗‖ × ‖v⃗‖.
   *(Complément du lecteur : vrai ; cas d'égalité de Cauchy-Schwarz.)*

### Exercices et problèmes (p.19-22)

- **Ex 1** (p.19) : u⃗, v⃗, w⃗ trois vecteurs. But : montrer que u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗. 1. a. Montrer en
  utilisant la règle du parallélogramme que ‖u⃗ + v⃗‖² − ‖u⃗ − v⃗‖² = 4(u⃗.v⃗). b. En déduire que
  8(u⃗.v⃗ + u⃗.w⃗) = 2(‖v⃗ + u⃗‖² + ‖w⃗ + u⃗‖²) − 2(‖v⃗ − u⃗‖² + ‖w⃗ − u⃗‖²). 2. Utiliser la règle du
  parallélogramme pour montrer que 8(u⃗.v⃗ + u⃗.w⃗) = (‖v⃗ + w⃗ + 2u⃗‖² + ‖v⃗ − w⃗‖²) − (‖v⃗ + w⃗ − 2u⃗‖² +
  ‖v⃗ − w⃗‖²). 3. En déduire que u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗.
- **Ex 2** (p.19) : triangle ABC rectangle en A, H le pied de la hauteur issue de A. 1. Vérifier que
  AB⃗.AC⃗ = AH² − HB.HC. 2. En déduire que AH² = HB.HC.
- **Ex 3** (p.19) : montrer que dans tout triangle, la somme des carrés des côtés est égale aux 4/3 de la somme des
  carrés des médianes.
- **Ex 4 : La règle du sinus** (p.19) : triangle ABC, H le pied de la hauteur issue de A ; AH = h, AB = c, AC = b et
  BC = a (figure F17). 1. a. Montrer que AB⃗.AH⃗ = AC⃗.AH⃗. b. En déduire que c sin B^ = b sin C^. 2. Montrer que
  c/sin C^ = b/sin B^ = a/sin A^.
- **Ex 5** (p.19) : triangle ABC. 1. Montrer que BA⃗.BC⃗ + CA⃗.CB⃗ = BC². 2. En déduire que
  BC = AB cos B^ + AC cos C^.
- **Ex 6** (p.19) : ABCDE est un pentagone régulier de centre O (figure F18). 1. Calculer en fonction de OA :
  OA⃗.OB⃗, OA⃗.OE⃗, OA⃗.OC⃗. 2. Calculer en fonction de AB : AB⃗.AE⃗, AB⃗.ED⃗, AB⃗.AD⃗, AB⃗.AC⃗.
- **Ex 7** (p.19) : quadrilatère ABCD (figure F19). 1. a. Montrer que AB² − BC² = AC⃗.(AB⃗ − BC⃗). b. Montrer que
  DC² − AD² = AC⃗.(DC⃗ − AD⃗). 2. En déduire que AB² + CD² − BC² − AD² = 2AC⃗.DB⃗.
- **Ex 8** (p.19) : triangle ABC rectangle et isocèle en A ; M et N tels que AM⃗ = −3AB⃗ et AN⃗ = −3AC⃗ ; I le milieu du
  segment [BN]. 1. Vérifier que AB⃗ + AN⃗ = 2AI⃗. 2. a. Montrer que AI⃗.CM⃗ = −(3/2)(AB² − AC²). b. En déduire que la
  droite (AI) porte une hauteur du triangle AMC.
- **Ex 9** (p.20) : 𝒞 un cercle de centre O et de rayon r, [AB] un diamètre de 𝒞. 1. Placer un point M sur 𝒞 sachant
  que OB⃗.OM⃗ = r²/2. 2. Placer un point N sur 𝒞 sachant que OB⃗.ON⃗ = −r²√3/2.
- **Ex 10** (p.20) : ABC est un triangle, A', B' et C' sont les projetés orthogonaux respectifs de A, B et C sur la
  droite Δ (figure F20). K est le point d'intersection de la perpendiculaire à (AC) passant par B' et de la
  perpendiculaire à (AB) passant par C'. 1. a. Montrer que A'K⃗.BA⃗ = A'C'⃗.B'A'⃗. b. Montrer que
  A'K⃗.AC⃗ = A'B'⃗.A'C'⃗. 2. En déduire que les droites (A'K) et (BC) sont perpendiculaires.
- **Ex 11** (p.20) : repère orthonormé, A(−2, 2), B(4, 0) et C(−1, 2). 1. a. Calculer AB⃗.AC⃗, AB et AC. b. En déduire
  une valeur approchée en radians à l'unité près [sic] de BAC^. 2. Déterminer une valeur approchée en radians à l'unité
  près de chacun des angles ABC^ et ACB^.
- **Ex 12** (p.20) : A, B, C et D quatre points d'un cercle de centre O et de rayon R tels que les droites (AB) et (CD)
  sont perpendiculaires et sécantes en M ; I le milieu de [AD] (figure F21). 1. Montrer que
  MA² + MB² + MC² + MD² = 4R². 2. Montrer que AD² + BC² = AC² + BD² = 4R². 3. Montrer que les droites (MI) et (BC)
  sont perpendiculaires. Indication : on pourrait considérer un repère orthonormé (O, i⃗, j⃗) ; poser A(a, b) et
  C(c, d) puis déterminer les coordonnées des points B, D et M.
- **Ex 13** (p.20) : ABC est un triangle et A' est le pied de la hauteur issue de A (figure F22). D est le point
  d'intersection de la perpendiculaire à (AC) passant par A' et de la perpendiculaire à (BC) passant par C. E est le
  point d'intersection de la perpendiculaire à (AB) passant par A' et de la perpendiculaire à (BC) passant par B. H est
  le point d'intersection de la droite (ED) et de la droite (AA'). Montrer que H est l'orthocentre du triangle ABC.
  Indication : on pourrait considérer un repère orthonormé (A', i⃗, j⃗) ; poser A(0, a), B(b, 0) et C(c, 0).
- **Ex 14** (p.20) : k un réel, AB = 6, Γ_k l'ensemble des points M du plan tel que AM⃗.AB⃗ = k. 1. Représenter
  graphiquement Γ₀, Γ₆, Γ₁₂, Γ₋₆ et Γ₄₂. 2. Que représente l'ensemble des points M du plan tel que
  6 < AM⃗.AB⃗ ≤ 18 ?
- **Ex 15** (p.21) : A et B deux points distincts, I le milieu du segment [AB], Γ l'ensemble des points M du plan tel que
  MA⃗.MB⃗ = 2. 1. Montrer que MA⃗.MB⃗ = MI² − AB²/4. 2. En déduire que Γ est un cercle dont on déterminera le centre et
  le rayon.
- **Ex 16** (p.21) : repère orthonormé, I(1, 0) et I'(−1, 0). E est l'ensemble des points M du plan tel que MI/MI' = 2.
  G est le barycentre des points pondérés (I, 1) et (I', −4). 1. Montrer que MI² − 4MI'² = −3MG² + GI² − 4GI'².
  2. Montrer que E est l'ensemble des points M du plan tel que MG² = (1/3)(GI² − 4GI'²). 3. En déduire que E est un
  cercle dont on déterminera le centre et le rayon.
- **Ex 17** (p.21) : A, B et C trois points distincts. But : déterminer l'ensemble E des points M du plan tel que
  ‖MA⃗ + MB⃗‖ = ‖MC⃗‖. I est le milieu du segment [AB]. 1. Montrer que E est l'ensemble des points M du plan tel que
  MC² = 4MI². 2. G est le barycentre des points pondérés (I, 4) et (C, −1). Montrer que E est un cercle dont on
  déterminera le centre et le rayon.
- **Ex 18** (p.21) : ABC un triangle et I le milieu du côté [BC]. On construit les carrés ACDE et ABGF de centres
  respectifs O et O' (figure F23). 1. a. Montrer que AF⃗.AE⃗ = −AF.AE.cos BAC^. b. Calculer FC⃗.BE⃗. En déduire la
  position relative des droites (FC) et (BE). 2. Montrer que FC = BE. 3. a. Quelle est la nature du triangle IOO' ?
  b. J le milieu de [EF]. Montrer que OIO'J est un carré.
- **Ex 19** (p.21) : ABC est un triangle tel que BAC^ est aigu, AD = AB et (AD) ⊥ (AB), AE = AC et (AE) ⊥ (AC) (figure
  F24). 1. Comparer AB⃗.AC⃗ et AD⃗.AE⃗. 2. En déduire que (BE) ⊥ (CD) et que BE = CD. 3. M le milieu de [DE]. Montrer
  que AD⃗ + AE⃗ = 2AM⃗. 4. Calculer AM⃗.BC⃗ et en déduire la position relative des droites (AM) et (BC).
- **Ex 20** (p.22) : l'angle EOF^ est droit, OE = OF = r, A un point de [OE] et B un point de [OF] tels que OA = OB = r'
  (figure F25). 1. Montrer que la médiane issue de O du triangle AOF est la hauteur relative au côté [BE] du triangle
  BOE. 2. I le milieu de [AF] et H le projeté orthogonal de O sur (BE). Exprimer à l'aide de r et r' le produit scalaire
  OI⃗.OH⃗. 3. J le milieu de [BE]. Exprimer cos IOJ^ en fonction de r et r'.
- **Ex 21** (p.22) : O et A deux points tels que OA = 1. g l'application du plan dans lui-même qui à tout point M du plan
  associe le point M' tel que OM'⃗ = 2(OM⃗.OA⃗)OA⃗ − OM⃗. 1. Déterminer g(O) et g(A). 2. Que peut-on dire de l'image d'un
  point de (OA) ? 3. Montrer que pour tout point M du plan, le milieu H du segment [MM'] appartient à (OA). 4. Montrer
  que pour tout point M, les vecteurs MM'⃗ et OA⃗ sont orthogonaux. 5. En déduire la nature de g.
- **Ex 22 : Formule de Brahmagupta et Héron** (p.22) : E, C, F et D sont quatre points d'un même cercle tels que ED = b,
  EC = a, FC = d et CD = r (la figure F26 porte aussi DF = c, oublié dans le texte). 1. a. Montrer que
  r² = a² + b² − 2ab cos E^ = c² + d² − 2cd cos F^. b. En déduire que 2(ab − cd)cos E^ = a² + b² − c² − d² **[sic, faux :
  il faut 2(ab + cd)cos E^]**. 2. Montrer que l'aire 𝒜 du quadrilatère ECFD est donnée par 2(ab + cd)sin E^ = 4𝒜.
  3. p = (1/2)(a + b + c + d), le demi-périmètre du quadrilatère ECFD. Établir la formule de Brahmagupta,
  𝒜 = √((p − a)(p − b)(p − c)(p − d)). 4. Retrouver la formule de Héron ; l'aire 𝒜' d'un triangle de côtés a, b, c et
  de demi-périmètre p est 𝒜' = √(p(p − a)(p − b)(p − c)).

### Avec l'ordinateur (p.23)

- **Séquence 1** : A, B et C trois points distincts, H le projeté orthogonal de C sur (AB), plan muni d'un repère
  orthonormé. À l'aide d'un logiciel de géométrie, vérifier en faisant varier A, B et C que la valeur de AB⃗.AC⃗ est la
  même avec l'une des formules : AB⃗.AC⃗ = A̅B̅ × A̅H̅ (mesures algébriques) ; AB⃗.AC⃗ = AB × AC × cos BAC^ ;
  AB⃗.AC⃗ = (x_B − x_A)(x_C − x_A) + (y_B − y_A)(y_C − y_A). Capture : BAC^ = 115.5°, les trois encadrés affichent
  −9.5 ; H est sur la demi-droite opposée à [AB).
- **Séquence 2** : ABCD est un carré et I est le milieu du côté [AB]. Utiliser CABRI pour émettre une conjecture sur
  l'angle IDB^ lorsque le côté du carré varie : construire le carré, I, les segments [DI] et [DB], mesurer IDB^, faire
  varier le côté, « Que peut-on conjecturer ? », puis « Démontrer cette conjecture en calculant de deux manières le
  produit scalaire DI⃗.DB⃗. » Figure : B en bas à gauche, A en bas à droite, D en haut à droite, C en haut à gauche.

### Math-culture (p.24)

- **Les lignes de niveau** : pour représenter le relief, on relie les points de même altitude ; la courbe obtenue est une
  ligne de niveau. À chaque point M d'une carte on peut associer sa pression H(M) ; les points de pression 1016
  constituent la ligne de niveau H1016 de la fonction H. « Les isobares, les isothermes, les parallèles et les méridiens
  sont des lignes de niveau. » (carte météo de l'Europe)
- **Le produit scalaire** : au XIXᵉ siècle, l'Allemand Grassman [sic, Grassmann] (1809-1877), étudiant les marées,
  développe le calcul vectoriel et définit le produit scalaire, qu'il appelle « produit linéaire » : « Il s'agit du
  produit algébrique d'un vecteur et de la projection du second vecteur sur le premier ». Hamilton, en 1853, le nomme
  produit scalaire, « car scalaire vient du mot latin scala qui signifie mesure et le produit scalaire de deux vecteurs
  est en effet un nombre ». Utile en physique (travail d'une force) et en géométrie (angles, distances).

### Notations et vocabulaire du manuel

- Vecteurs avec flèche : u⃗, v⃗, w⃗, AB⃗ ; produit scalaire noté avec un point : u⃗.v⃗ ; norme : ‖u⃗‖ (« même norme »).
- Angle géométrique (non orienté) avec chapeau : AOB^ ; angle d'un triangle : B^. Mesures en radians.
- u⃗ ⊥ v⃗ (vecteurs orthogonaux) ; droites perpendiculaires, (AD) ⊥ (AB).
- Longueurs : AB, OA.OB ou AB × AM ; droite (AB), segment [AB] ; mesure algébrique surlignée (p.23 seulement).
- Base orthonormée (i⃗, j⃗), « composantes » (x, y) d'un vecteur, « coordonnées » d'un point ; repère orthonormé
  (O, i⃗, j⃗), aussi (A, AI⃗, AJ⃗).
- Cercle : 𝒞, 𝒞' ; barycentre des points pondérés (A, 1) et (B, −√3) ; « projeté orthogonal », « pied de la hauteur »,
  « centre de gravité », « orthocentre », « cocycliques », « puissance d'un point par rapport à un cercle », « ligne de
  niveau », « application du plan dans ℝ ».
- Ensembles de points : Γ_k, (F), E. Décimaux imprimés tantôt avec virgule (0,5), tantôt avec point (−1.5).

### Figures

- **F1 (p.6)** : carré ABCD, A en haut à gauche, B en haut à droite, C sous B, D sous A. E sur la droite (AB) au-delà de B
  avec BE = DC ; H sur (DC) au-delà de C, à la verticale de E (angle droit en H). Segments [DB] et [CE] tracés.
- **F2 (p.6)** : rectangle ABCD, A en haut à gauche, B en haut à droite, C sous B, D sous A ; triangle équilatéral EFD à
  gauche, E sur (DC) de l'autre côté de D, F au-dessus.
- **F3 (p.6)** : carré ABCD (A haut gauche, B haut droite, C bas droite, D bas gauche), I milieu de [CD], J milieu de
  [BC], segments [AI] et [DJ].
- **F4 (p.7)** : triangle équilatéral ABC, I milieu de [AC], G intersection de (BI) et de la médiane issue de A.
- **F5 (p.8)** : parallélogramme OACB, O en bas à gauche, A en bas à droite, B au-dessus de O (décalé à droite), C
  au-dessus de A ; θ marqué en O, angle en A marqué.
- **F6 (p.9)** : rectangle, B en haut à gauche, A en haut à droite, D sous A, C sous B ; M au-dessus, relié aux quatre
  sommets ; diagonales [BD] et [AC] en pointillés.
- **F7 (p.10)** : comme F1, avec deux carrés ABCD et BCHE côte à côte.
- **F8 (p.10)** : triangle OAB avec hauteur [BH], deux cas (H dans [OA] ; H sur le prolongement du côté de O).
- **F9 (p.11)** : carré ABCD (A haut gauche, B haut droite, C bas droite, D bas gauche), I milieu de [DC], [AI] et [BD] se
  coupent en G.
- **F10 (p.12)** : A en bas à gauche, B au-dessus, C à droite sur l'horizontale (AC = 2AB), K milieu de [AC], A' milieu de
  [BC], H sur [BC], I sur [AB], J sur [AC] ; (IJ) et (AA') en pointillés.
- **F11 (p.14)** : triangle ABC, H pied de la hauteur issue de A sur [BC], A' milieu de [BC] entre B et H.
- **F12 (p.15)** : carré ABCD, A en bas à gauche, B en bas à droite, C en haut à droite, D en haut à gauche ; P sur [AB],
  R sur [AD], Q intérieur (APQR rectangle) ; droites (PR) et (CQ) perpendiculaires.
- **F13 (p.16)** : triangle ABC inscrit dans 𝒞 (centre O) ; H, I, G, O alignés dans cet ordre ; petit cercle de centre I
  passant par U, V, W, A', B', C' (P, Q, R non placés).
- **F14 (p.17)** : à gauche, M extérieur : une sécante coupe le cercle en A puis B, l'autre en C puis D. À droite, M
  intérieur : cordes [AB] et [CD] sécantes en M.
- **F15 (p.18)** : axe horizontal dirigé par i⃗, axe vertical dirigé par j⃗, Δ verticale à droite, A sur Δ au-dessus de
  l'axe.
- **F16 (p.18)** : C, A, B alignés dans cet ordre ; Δ oblique, non parallèle à (BC) ; H et K pieds des perpendiculaires
  issues de A et B sur Δ.
- **F17 (p.19)** : triangle ABC, H sur [BC], [AH] hauteur de longueur h ; CB = a, CA = b, AB = c.
- **F18 (p.19)** : pentagone régulier inscrit dans un cercle, A en haut, puis dans le sens direct B, C, D, E.
- **F19 (p.19)** : quadrilatère convexe ABCD, B haut gauche, A haut droite, D à droite plus bas, C bas gauche.
- **F20 (p.20)** : triangle ABC au-dessus de la droite Δ ; B', A', C' dans cet ordre sur Δ ; K intérieur au triangle.
- **F21 (p.20)** : cercle de centre O, corde horizontale [AB] et corde verticale [CD] (D en haut) sécantes en M ; I milieu
  de [AD] ; (IM) prolongée coupe [BC] à angle droit.
- **F22 (p.20)** : (BC) horizontale, A' entre B et C, A au-dessus de A' ; E sur la verticale de B, D sur la verticale de C ;
  (ED) coupe (AA') en H.
- **F23 (p.21)** : triangle ABC ; carrés ACDE (à gauche, en haut) et ABGF (en bas) construits à l'extérieur du triangle ;
  O centre de ACDE, O' centre de ABGF, I milieu de [BC], J milieu de [EF] ; OIO'J tracé ; [EB] et [FC] se coupent à
  angle droit.
- **F24 (p.21)** : [AB] horizontal, C au-dessus, D à la verticale sous A, E en haut à gauche ; M milieu de [DE] ; triangles
  rectangles isocèles ABD et ACE construits à l'extérieur du triangle ABC.
- **F25 (p.22)** : O en bas à gauche, E au-dessus de O, F à droite ; A sur [OE], B sur [OF] ; [AF], [BE], I milieu de
  [AF], J milieu de [BE], H intersection de (OI) et (BE) à angle droit.
- **F26 (p.22)** : quadrilatère ECFD inscrit : E à gauche, D en haut, F à droite, C en bas ; EC = a, ED = b, DF = c,
  CF = d, diagonale CD = r.

### Bornes de scope

✅ INCLUS : définition par les normes et le cosinus de l'angle géométrique ; symétrie, bilinéarité ; ‖u⃗ ± v⃗‖² ;
orthogonalité ; projection orthogonale ; Cauchy-Schwarz et cas d'égalité ; expression analytique en base orthonormée ;
lignes de niveau de AM⃗.AB⃗, MA⃗.MB⃗, MA² − MB², MA² + MB², MA² − kMB² (barycentres) ; hauteurs concourantes, théorème de
la médiane ; droite et cercle d'Euler ; puissance d'un point ; règle du sinus (ex. 4) ; formules de Brahmagupta et Héron
(ex. 22) ; projection et symétrie orthogonales définies par une formule vectorielle.

⛔ NON traité dans ce chapitre : angles orientés (chapitre suivant ; ici tous les angles sont géométriques) ; déterminant
de deux vecteurs ; formule u⃗.v⃗ = xx' + yy' hors base orthonormée ; équations cartésiennes de droites par vecteur
normal et équations de cercles en tant que résultats du cours ; produit scalaire dans l'espace ; produit vectoriel ;
expression complexe du produit scalaire. Le nom « Al-Kashi » n'apparaît pas.

### Lecture

- Pages vues en image : p.5 à 24, toutes. Agrandissements : p.18 (QCM 4), p.22 (ex. 22).
- Erreurs imprimées :
  - p.22, ex. 22, 1.b : « 2(ab − cd)cos E^ » ; valeur juste : **2(ab + cd)cos E^** = a² + b² − c² − d² (angles E et F
    supplémentaires). La question 2 porte bien ab + cd. Dans l'énoncé, « DF = c » manque (lisible sur la figure).
  - p.18, QCM 4 : aucune des trois réponses n'est exacte pour HK⃗.AC⃗ (voir plus haut).
  - p.12, 1.5 activité 3, 2 : « MA⃗.MB⃗ = −AB × AM » ; tel quel, l'ensemble se réduit au point A ; énoncé visé probable :
    MA⃗.MB⃗ = −MA × MB (segment [AB]).
  - p.20, ex. 11 : « à l'unité près » en radians donne 0, 0 et 3 (BAC^ ≈ 0,32 ; ABC^ ≈ 0,06 ; ACB^ ≈ 2,76) ; précision
    sans doute mal imprimée.
  - Coquilles : p.8 activité 2, 3 (parenthèse) ; p.10 « des points tels u⃗ = OA⃗ » ; p.15 activité 6 « le vecteurs » ;
    p.17 « D et D' sont confondues » ; p.24 « Grassman ».
- Aucun `[?]` restant.

## 2.14 Chapitre 14 : Angles orientés (manuel 222344P00, tome 2, chapitre 2, p.25-48)

**Page de garde (p.25)** : « Angles orientés », Chapitre 2. Citation : « En mathématique, il n'y a pas de vérité
inaccessible. » (Hilbert).

Conventions d'écriture de cette fiche : A͡B = arc orienté d'origine A et d'extrémité B (le manuel met un arc fléché
au-dessus de AB) ; (u⃗, v⃗) = l'angle orienté ; (u⃗, v⃗)^ = une mesure de cet angle (chapeau sur toute la parenthèse).

Plan du cours : 1. Arcs orientés (1.1 Orientation d'un cercle ; 1.2 Mesures algébriques d'un arc orienté ; 1.3 Propriétés
des arcs orientés) ; 2. Angles orientés (2.1 Définition d'un angle orienté ; 2.2 Vecteurs colinéaires - Vecteurs
orthogonaux ; 2.3 Mesure principale d'un angle orienté ; 2.4 Propriétés des angles orientés) ; 3. Cercle et angles (3.1
Angles inscrits et angles au centre ; 3.2 Ensemble des points M tels que (MA⃗, MB⃗)^ ≡ θ [2π], θ ≠ kπ, k ∈ ℤ) ; 4. Base
orthonormée directe (avec le déterminant de deux vecteurs). Pas de rubrique « exercices résolus ».

### Pour commencer (p.26)

- **Activité 1** (p.26) : EFGHK est un pentagone régulier inscrit dans un cercle 𝒞 de centre O et de rayon 1, A est un
  point et Δ est une droite (figure F1).
  1. a. Calculer la longueur de l'arc EG qui contient le point F. En déduire la longueur de l'arc EG qui ne contient pas F.
     b. Donner une mesure de chacun des angles géométriques HOG^, EOG^ et EOH^.
  2. S_Δ est la symétrie d'axe Δ et t la translation de vecteur OA⃗. E', F', G', H' et K' sont les images respectives de
     E, F, G, H et K par S_Δ ; M, N, P, Q et R leurs images respectives par t.
     a. Calculer la longueur de l'arc E'G' qui contient F', puis celle de l'arc MP qui contient N. Comparer à la longueur
     de l'arc EG qui contient F. b. O' est l'image de O par S_Δ. Donner une mesure de chacun des angles géométriques
     E'O'G'^, MAP^ et QAP^.
- **Activité 2** (p.26) : triangle équilatéral ABC de côté 4, I le centre du cercle 𝒞 inscrit dans le triangle, H, L et K
  les points de contact (figure F2). 1. Calculer le rayon de 𝒞. 2. a. Donner une mesure de l'arc HL qui contient K. b.
  Donner une mesure de l'arc KL qui ne contient pas H. c. Donner une mesure de l'arc KH qui contient L.

### Cours : activités

**1. Arcs orientés**

**1.1 Orientation d'un cercle** (p.27) : texte de cours puis définition de l'arc orienté (voir résultats).

**1.2 Mesures algébriques d'un arc orienté** (p.27-29)

- **Activité 1** (p.27-28) : A, B et E trois points distincts d'un cercle 𝒞 de rayon 1 ; L la longueur de l'arc géométrique
  d'extrémités A et B qui contient E. Un point mobile M se déplace sur 𝒞 toujours dans le même sens, part de A et s'arrête
  en B. Convention : la mesure algébrique x du trajet est la longueur du trajet parcouru si M se déplace dans le sens
  contraire des aiguilles d'une montre, l'opposé de cette longueur dans le sens des aiguilles d'une montre.
  1. M se déplace dans le sens contraire des aiguilles d'une montre. Déterminer x quand M s'arrête en B : dès son premier
     passage par B ; à son deuxième passage ; à son nième passage (n ≥ 1).
  2. Mêmes questions dans le sens des aiguilles d'une montre.
  (F3 : B en haut à gauche, E en haut, A à droite ; l'arc de A à B passant par E est parcouru dans le sens direct.)
  Conclusion imprimée : « pour partir de A et s'arrêter en B, le mobile M peut faire n tours complets sur le cercle avant de
  s'arrêter en B. Il est donc légitime de donner la définition ci-dessous. »
- **Activité 2** (p.29) : 𝒞 cercle trigonométrique de centre O, OAB triangle équilatéral, A' et B' symétriques respectifs de A
  et B par rapport à O (figure F4).
  1. Pour chacun des arcs orientés A͡B, A͡A', A͡B', déterminer la mesure qui appartient à [0, 2π[.
  2. K le point de 𝒞 tel que mes A͡K ≡ 37π/4 [2π]. Écrire la division euclidienne de 37 par 4. Donner la mesure de A͡K qui
     appartient à [0, 2π[ et placer le point K.
  3. Placer le point N de 𝒞 tel que mes B͡N ≡ 19π/3 [2π].

**1.3 Propriétés des arcs orientés** (p.29-30)

- **Activité 1** (p.29) : 𝒞 un cercle trigonométrique, (A, B) un couple de points de 𝒞 tels que mes A͡B ≡ π/2 [2π].
  1. Faire une figure. 2. Placer sur 𝒞 le point D tel que mes B͡D ≡ π/3 [2π] et le point D' tel que mes A͡D' ≡ π/6 [2π].
  3. L₁, L₂, L₃, L₄ et L₅ sont les mesures respectives qui appartiennent à [0, 2π[ des arcs A͡B, B͡D, A͡D, B͡D' et A͡D'.
     a. Comparer L₁ + L₂ et L₃. b. Comparer L₁ + L₄ et L₅.
- **Activité 2** (p.29) : 𝒞 cercle trigonométrique de centre O ; B et D diamétralement opposés, AOB rectangle en O, ODE
  équilatéral (figure F5). Donner la mesure qui appartient à [0, 2π[ de A͡B, B͡A, B͡E, E͡B, A͡E, A͡D.
- **Activité 3** (p.30) : EFGHK pentagone régulier inscrit dans le cercle trigonométrique 𝒞 de centre O, A un point, Δ une
  droite (figure F1).
  1. Pour chacun des arcs orientés E͡F, F͡K, F͡E, E͡K, déterminer la mesure qui appartient à [0, 2π[.
  2. S_Δ la symétrie d'axe Δ, 𝒞' l'image de 𝒞, E', F', G', H', K' les images des points. a. Donner la mesure de E͡'F' qui
     appartient à [0, 2π[ et la comparer à celle de E͡F. b. Reprendre la question pour F͡'K', F͡'E' et E͡'K'.
  3. t la translation de vecteur OA⃗, MNPQR l'image du pentagone EFGHK. a. Donner la mesure de M͡N qui appartient à [0, 2π[ et
     la comparer à celle de E͡F. b. Reprendre la question pour N͡R, N͡M et P͡R. « Que remarque-t-on ? »

**2. Angles orientés**

**2.1 Définition d'un angle orienté** (p.30-32)

- **Activité 1** (p.31) : plan orienté dans le sens direct, O et I deux points distincts, u⃗ et v⃗ non nuls ;
  u⃗ = OE⃗ = IG⃗ et v⃗ = OF⃗ = IH⃗. Le cercle trigonométrique 𝒞 de centre O coupe [OE) et [OF) en A et B ; le cercle
  trigonométrique 𝒞' de centre I coupe [IG) et [IH) en C et D. Montrer que les arcs orientés A͡B et C͡D ont le même ensemble de
  mesures.
- **Activité 2** (p.32) : triangle équilatéral OLK de côté 1, D le symétrique de K par rapport à O, F le symétrique de O par
  rapport à L (figure F6). Déterminer la mesure qui appartient à [0, 2π[ de (OL⃗, OK⃗), (2OK⃗, OD⃗), (OK⃗, OF⃗), (OD⃗, OL⃗),
  (LO⃗, LF⃗), (OD⃗, KL⃗), (LF⃗, KO⃗).
- **Activité 3** (p.32) : A et B deux points distincts. But : déterminer l'ensemble des points M du plan tels que
  (AB⃗, AM⃗)^ ≡ π/3 [2π]. 𝒞 le cercle trigonométrique de centre A, B' le point d'intersection de 𝒞 et de [AB).
  1. a. Construire le point D tel que AD = 1 et (AB'⃗, AD⃗)^ ≡ π/3 [2π]. b. M un point de la demi-droite [AD) privée de A.
     Déterminer (AB⃗, AM⃗)^.
  2. M un point du plan tel que (AB⃗, AM⃗)^ ≡ π/3 [2π] ; M' le point d'intersection de 𝒞 et de [AM). Montrer que M' et D sont
     confondus. 3. En déduire que M appartient à [AD).
  4. N un point du plan tel que (AB⃗, AM⃗)^ ≡ (AB⃗, AN⃗)^ [2π]. Que peut-on dire des vecteurs AM⃗ et AN⃗ ?

**2.2 Vecteurs colinéaires - Vecteurs orthogonaux** (p.32-33)

- **Activité 1** (p.32-33) : u⃗ et v⃗ non nuls. 1. Montrer que (u⃗, v⃗)^ ≡ 0 [2π], si et seulement si, u⃗ et v⃗ sont colinéaires
  et de même sens. 2. Montrer que (u⃗, v⃗)^ ≡ π [2π], si et seulement si, u⃗ et v⃗ sont colinéaires et de sens opposés.
- **Activité 2** (p.33) : A et B deux points distincts. Déterminer et construire l'ensemble des points M du plan tels que
  1. (MA⃗, MB⃗)^ ≡ 0 [2π] ; 2. (MA⃗, MB⃗)^ ≡ π [2π].
- **Activité 3** (p.33) : 𝒞 le cercle trigonométrique de centre O, A distinct de O, C et D les points de 𝒞 tels que
  (OA⃗, OC⃗)^ ≡ π/2 [2π] et (OA⃗, OD⃗)^ ≡ 3π/2 [2π]. M distinct de O. Montrer que OA⃗ et OM⃗ sont orthogonaux, si et seulement
  si, (OA⃗, OM⃗)^ ≡ π/2 [2π] ou (OA⃗, OM⃗)^ ≡ 3π/2 [2π].
- **Activité 4** (p.33) : A, B, C et D quatre points distincts. 1. Montrer que (AB) et (CD) sont parallèles, si et seulement
  si, (AB⃗, CD⃗)^ = kπ, k ∈ ℤ. 2. Montrer que (AB) et (CD) sont perpendiculaires, si et seulement si,
  (AB⃗, CD⃗)^ = π/2 + kπ, k ∈ ℤ.

**2.3 Mesure principale d'un angle orienté** (p.34)

- **Activité 1** (p.34) : 1. (u⃗, v⃗)^ ≡ 128π/3 [2π]. Écrire la division euclidienne de 128 par 3. En déduire que 2π/3 est une
  mesure de (u⃗, v⃗) qui appartient à ]−π, π]. 2. Procédé analogue pour a. (u⃗, v⃗)^ ≡ 245π/4 [2π] ;
  b. (u⃗, v⃗)^ ≡ −137π/3 [2π].
- **Activité 2** (p.34) : montrer que (u⃗, v⃗) admet une unique mesure dans ]−π, π]. 1. Montrer que si y et z sont deux mesures
  de (u⃗, v⃗) qui appartiennent à ]−π, π] alors y = z. 2. x est la mesure de (u⃗, v⃗) qui appartient [sic] [0, 2π[. Montrer que
  si x appartient ]π, 2π] [sic : ]π, 2π[], alors x − 2π est une mesure de (u⃗, v⃗) qui appartient à ]−π, π]. 3. Conclure.
- **Activité 3** (p.34) : sur le cercle trigonométrique de centre I, placer F, G et H tels que (IF⃗, IG⃗)^ ≡ π/3 [2π] et
  (IF⃗, IH⃗)^ ≡ 5π/3 [2π]. 1. Donner les mesures principales de (IF⃗, IG⃗) et (IF⃗, IH⃗). 2. Donner les mesures des angles
  géométriques FIG^ et FIH^. Que remarque-t-on ?

**2.4 Propriétés des angles orientés** (p.35-37). « La propriété ci-dessous découle de la relation de Chasles sur les mesures
des arcs orientés. »

- **Activité 1** (p.35) : triangle équilatéral AED, (EA) perpendiculaire à (EB) et (EB⃗, EC⃗)^ ≡ −2π/3 [2π] (figure F7). Donner
  la mesure principale de (EA⃗, EC⃗) ; (ED⃗, EB⃗) ; (ED⃗, EC⃗).
- **Activité 2 (Angles à côtés perpendiculaires)** (p.35) : E, I, J et K tels que (KI) et (KJ) sont respectivement
  perpendiculaires à (EI) et (EJ) (figure F8). Montrer que (EI⃗, EJ⃗)^ = (KI⃗, KJ⃗)^ + kπ, k ∈ ℤ.
- **Activité 3** (p.35) : utiliser la relation de Chasles pour montrer la propriété (u⃗, v⃗)^ ≡ (u'⃗, v'⃗)^ ⟺
  (u⃗, u'⃗)^ ≡ (v⃗, v'⃗)^ (voir résultats).
- **Activité 4** (p.35) : (AB⃗, AC⃗)^ ≡ π/3 [2π] ; D distinct de A tel que (AD) et (AB) sont perpendiculaires ; E tel que
  (AD⃗, AE⃗)^ ≡ π/3 [2π]. Montrer que (AE) et (AC) sont perpendiculaires.
- **Activité 5** (p.36) : en utilisant la relation de Chasles, établir les propriétés (−u⃗, au⃗, bv⃗ ; voir résultats).
- **Activité 6** (p.36) : (u⃗, v⃗)^ ≡ −π/6 [2π] et (v⃗, w⃗)^ ≡ 5π/12 [2π]. Déterminer les mesures principales de (v⃗, u⃗) ;
  (u⃗, −w⃗) ; (−2u⃗, v⃗) ; (3w⃗, −(1/3)u⃗).
- **Activité 7** (p.36) : [BC] un segment et A un point de la médiatrice de [BC]. Montrer que (BC⃗, BA⃗)^ ≡ (CA⃗, CB⃗)^ [2π].
- **Activité 8** (p.36) : triangle ABC. 1. Utiliser la relation de Chasles pour calculer la somme
  (AB⃗, AC⃗)^ + (CA⃗, CB⃗)^ + (BC⃗, BA⃗)^. 2. ABC isocèle en A : montrer que (AB⃗, AC⃗)^ ≡ π − 2(BC⃗, BA⃗)^ [2π].
- **Activité 9** (p.36) : quadrilatère PQRS (figure F9). 1. Calculer la somme
  (PQ⃗, PS⃗)^ + (SP⃗, SR⃗)^ + (RS⃗, RQ⃗)^ + (QR⃗, QP⃗)^. 2. PQRS parallélogramme : montrer que (PQ⃗, PS⃗)^ ≡ (RS⃗, RQ⃗)^ [2π] et que
  (SP⃗, SR⃗)^ ≡ (QR⃗, QP⃗)^ [2π].
- **Activité 10** (p.37) : ABD équilatéral et BCD isocèle rectangle en C (figure F10). Donner la mesure principale de
  (BD⃗, BC⃗) ; (CB⃗, BD⃗) ; (AD⃗, CD⃗) ; (AC⃗, BC⃗) ; (AB⃗, CD⃗) ; (AD⃗, BC⃗).

**3. Cercle et angles**

**3.1 Angles inscrits et angles au centre** (p.37-38)

- **Activité 1** (p.37) : A, B et C trois points d'un cercle 𝒞 de centre O (figure F12). But : 2(CA⃗, CB⃗)^ ≡ (OA⃗, OB⃗)^ [2π].
  1. En remarquant que OAC est isocèle en O, montrer que (OC⃗, OA⃗)^ = π − 2(CA⃗, CO⃗)^ + 2kπ, k ∈ ℤ. 2. En déduire que
  2(CA⃗, CO⃗)^ ≡ (OA⃗, CO⃗)^ [2π]. 3. Montrer de même que 2(CB⃗, CO⃗)^ ≡ (OB⃗, CO⃗)^ [2π]. 4. Conclure.
- **Activité 2** (p.37-38) : la droite (AT) est tangente au cercle 𝒞 en A (figure F13). But :
  (OA⃗, OB⃗)^ ≡ 2(AT⃗, AB⃗)^ [2π]. 1. I le milieu de [AB]. En remarquant que (OA) et (OI) sont respectivement perpendiculaires à
  (AT) et (AB), comparer 2(AT⃗, AB⃗)^ et 2(OA⃗, OI⃗)^. 2. Conclure.
- **Activité 3** (p.38) : cercle 𝒞 de centre O, A, N, B et M quatre points distincts de 𝒞 tels que (NA⃗, NB⃗)^ ≡ π/6 [2π], N et M
  diamétralement opposés (figure F14). Déterminer la mesure principale de (MA⃗, MB⃗).

**3.2 Ensemble des points M tels que (MA⃗, MB⃗)^ ≡ θ [2π], θ ≠ kπ, k ∈ ℤ** (p.38-39)

- **Activité 1** (p.38-39) : A et B distincts, θ ≠ kπ, k ∈ ℤ. 1. T un point tel que (AT⃗, AB⃗)^ ≡ θ [2π]. a. Montrer qu'il existe
  un unique cercle 𝒞 passant par A et B et tangent à (AT) en A. b. M un point de l'arc orienté B͡A distinct de A et B.
  Déterminer (MA⃗, MB⃗)^. 2. N un point tel que (NA⃗, NB⃗)^ ≡ θ [2π], 𝒞' le cercle circonscrit au triangle NAB et O' son centre.
  a. Déterminer (O'A⃗, O'B⃗)^, puis (AO'⃗, AB⃗)^. b. En déduire que (AT) est tangente à 𝒞' en A. c. Où se trouve alors N ?
  3. Déterminer l'ensemble des points M tels que (MA⃗, MB⃗)^ ≡ θ [2π], θ ≠ kπ.
- **Activité 2** (p.39) : construire l'ensemble des points M tels que (MA⃗, MB⃗)^ ≡ θ [2π] pour a. θ = π/2 ; b. θ = −π/2 ;
  c. θ = 3π/4.
- **Activité 3** (p.39) : ABC inscrit dans le cercle 𝒞, H son orthocentre (figure F17). 1. Montrer que
  (AB⃗, AC⃗)^ ≡ π − (HB⃗, HC⃗)^ [2π]. 2. H' le symétrique de H par rapport à (BC). Comparer (AB⃗, AC⃗)^ et (H'B⃗, H'C⃗)^. 3. En
  déduire que H' est un point de 𝒞.

**4. Base orthonormée directe** (p.39-41)

- **Activité 1** (p.39-40) : (i⃗, j⃗) base orthonormée telle que (i⃗, j⃗)^ ≡ π/2 [2π]. 1. Montrer que (i⃗, −j⃗), (−i⃗, −j⃗), (j⃗, i⃗)
  sont des bases orthonormées. 2. Calculer la mesure principale de (i⃗, −j⃗), (−i⃗, −j⃗), (j⃗, i⃗).
- **Activité 2** (p.40) : « Soit u⃗ [sic : i⃗] un vecteur tel que ‖i⃗‖ = 1. » 1. Montrer qu'il existe un unique vecteur j⃗ tel que
  ‖j⃗‖ = 1 et (i⃗, j⃗)^ ≡ π/2 [2π]. 2. Montrer qu'il existe un unique vecteur j'⃗ tel que ‖j'⃗‖ = 1 et (i⃗, j'⃗)^ ≡ −π/2 [2π].
- **Activité 3** (p.40) : A et B distincts. Déterminer et construire l'ensemble des points M tels que
  1. (AB⃗, MB⃗)^ ≡ π/2 [2π] ; 2. (AM⃗, AB⃗)^ ≡ −π/2 [2π].
- **Activité 4** (p.40) : u⃗ et v⃗ non nuls. Montrer que dét(u⃗, v⃗) = 0, si et seulement si, u⃗ et v⃗ sont colinéaires.
- **Activité 5** (p.41) : (u⃗, v⃗) base orthonormée directe : montrer que dét(u⃗, v⃗) = 1. (u⃗, v⃗) base orthonormée indirecte :
  montrer que dét(u⃗, v⃗) = −1.
- **Activité 6** (p.41) : 1. ABCD parallélogramme, (AB⃗, AD⃗)^ ≡ π/3 [2π], AB = 5 et AD = 2. Calculer dét(AB⃗, AD⃗). 2. EFGH
  parallélogramme, (EF⃗, EH⃗)^ ≡ −π/6 [2π], EF = 2√3 et EH = 1.5. Calculer dét(EF⃗, EH⃗).
- **Activité 7** (p.41) : triangle ABC tel que (AB⃗, AC⃗)^ ≡ π/6 [2π]. 1. Exprimer dét(AB⃗, AC⃗) et dét(AC⃗, AB⃗) à l'aide de AB et
  AC. 2. Que remarque-t-on ?

### Cours : résultats à retenir (VERBATIM)

> **Texte de cours** (p.27) : « On admet qu'il n'y a que deux orientations possibles sur un cercle donné. Orienter un cercle,
> c'est choisir l'une des deux orientations. Nous conviendrons qu'un cercle est orienté dans le sens direct s'il est orienté
> dans le sens contraire des aiguilles d'une montre et qu'il est orienté dans le sens indirect s'il est orienté dans le sens
> des aiguilles d'une montre. **Un cercle trigonométrique est un cercle de rayon 1, orienté dans le sens direct.** »

> **Définition** (p.27) : « Soit (A, B) un couple de points distincts d'un cercle orienté 𝒞. Alors, il y a deux arcs de cercle
> d'origine A et d'extrémité B. Un et un seul de ces arcs est orienté conformément à l'orientation du cercle. On l'appelle arc
> orienté d'origine A et d'extrémité B et on le note A͡B. On convient que le couple (A, A) détermine un arc orienté dont
> l'origine et l'extrémité sont confondues. On le note A͡A. »

> **Vocabulaire** (p.27) : « Tout arc orienté A͡B détermine un unique arc géométrique appelé arc géométrique associé à A͡B. »

> **Définition** (p.28) : « Soit 𝒞 un cercle orienté de rayon 1, (A, B) un couple de points distincts de 𝒞 et L la longueur de
> l'arc géométrique associé à A͡B. On appelle mesure algébrique de l'arc orienté A͡B et on note mes A͡B tout réel de la forme
> L + 2kπ, k ∈ ℤ. On convient que mes A͡A = 2kπ, k ∈ ℤ. »

> **Conséquences** (p.28, « découlent aisément de la définition précédente ») : « Soit 𝒞 un cercle orienté de rayon 1 et A et B
> deux points de 𝒞. ▪ Si x et y sont deux mesures de A͡B, alors x − y = 2kπ, k ∈ ℤ. ▪ L'arc orienté A͡B possède une unique mesure
> dans [0, 2π[, qui est la longueur de l'arc géométrique associé. ▪ Pour tout point M de 𝒞 et tout réel x, il existe un unique
> point N de 𝒞 tel que mes M͡N = x. »

> **Notation** (p.28) : « L'égalité x − y = 2kπ, k ∈ ℤ, est notée x ≡ y [2π]. On lit "x est congru à y modulo 2π". »

> **Propriétés (admises)** (p.29) : « Pour tous points A, B et C d'un cercle orienté 𝒞 de rayon 1, on a
> mes A͡B + mes B͡C ≡ mes A͡C [2π] (Relation de Chasles). mes A͡B ≡ −mes B͡A [2π]. »

> **Théorème (admis)** (p.30) : « Toute symétrie axiale transforme les mesures des arcs orientés en leurs opposés. Toute
> translation conserve les mesures des arcs orientés. »

> **Texte de cours** (p.30) : « On dit que le plan est orienté si tous les cercles du plan sont orientés dans le même sens. On
> convient que le plan est orienté dans le sens direct si tous les cercles du plan sont orientés dans le sens direct. On convient
> que le plan est orienté dans le sens indirect si tous les cercles du plan sont orientés dans le sens indirect. »

> **Définition** (p.31) : « Soit O un point du plan orienté dans le sens direct et 𝒞 le cercle trigonométrique de centre O. Soit
> (u⃗, v⃗) un couple de vecteurs non nuls. On désigne par E et F les points tels que u⃗ = OE⃗ et v⃗ = OF⃗ et par A et B les points
> d'intersection respectifs du cercle 𝒞 et des demi-droites [OE) et [OF). On appelle mesure de l'angle orienté (u⃗, v⃗) toute
> mesure de l'arc orienté A͡B. » (légende de la figure : u⃗ = OE⃗ = aOA⃗ et v⃗ = OF⃗ = bOB⃗)

> **Propriétés** (p.31, « découlent de la définition précédente ») : « Le plan est orienté dans le sens direct. Soit deux
> vecteurs non nuls u⃗ et v⃗. • Pour tous réels strictement positifs a et b, les angles orientés (u⃗, v⃗) et (au⃗, bv⃗) ont les mêmes
> mesures. • Si α est une mesure de (u⃗, v⃗) alors toute mesure de (u⃗, v⃗) est de la forme α + 2kπ, k ∈ ℤ. • Toute mesure de
> (u⃗, u⃗) est de la forme 2kπ, k ∈ ℤ. • Toute mesure de (u⃗, −u⃗) est de la forme π + 2kπ, k ∈ ℤ. »

> **Notation** (p.31) : « Une mesure de l'angle orienté (u⃗, v⃗) est notée (u⃗, v⃗)^. On note (u⃗, v⃗)^ ≡ α [2π] et on lit (u⃗, v⃗)^
> est congru à α modulo 2π. »

> **Propriétés (admises)** (p.32) : « • Soit u⃗ un vecteur non nul et α un réel. Il existe un unique vecteur unitaire v⃗ tel que
> (u⃗, v⃗)^ ≡ α [2π]. • Soit u⃗, v⃗ et v'⃗ trois vecteurs non nuls. Alors (u⃗, v⃗)^ ≡ (u⃗, v'⃗)^ [2π], si et seulement si, v⃗ et v'⃗
> sont colinéaires et de même sens. »

> **Propriétés** (p.33) : « Le plan est orienté dans le sens direct. Soit u⃗ et v⃗ deux vecteurs non nuls. (u⃗, v⃗)^ ≡ 0 [2π], si et
> seulement si, u⃗ et v⃗ sont colinéaires et de même sens. (u⃗, v⃗)^ ≡ π [2π], si et seulement si, u⃗ et v⃗ sont colinéaires et de
> sens opposés. » (activité 1 p.32)

> **Propriété** (p.33) : « Le plan est orienté dans le sens direct. Soit u⃗ et v⃗ deux vecteurs non nuls. u⃗ et v⃗ sont orthogonaux,
> si et seulement si, (u⃗, v⃗)^ ≡ π/2 [2π] ou (u⃗, v⃗)^ ≡ 3π/2 [2π]. » (activité 3 p.33)

> **Définition** (p.34) : « Le plan est orienté dans le sens direct. Soit u⃗ et v⃗ deux vecteurs non nuls. Alors l'angle orienté
> (u⃗, v⃗) admet une unique mesure dans l'intervalle ]−π, π], appelée mesure principale de (u⃗, v⃗). »

> **Propriétés** (p.34) : « Dans le plan orienté dans le sens direct, on considère trois points non alignés I, F et G tels que
> FIG^ = a. Si L est la mesure de A͡B qui appartient à [0, 2π[ et α est la mesure principale de (IF⃗, IG⃗), alors α = a si
> 0 ≤ L ≤ π ; α = −a si π < L < 2π. » (deux figures : A et B sont les points où le cercle trigonométrique de centre I coupe
> [IF) et [IG) ; légendes « la mesure principale de (IF⃗, IG⃗) est égale à a », « … est égale à −a »)

> **Propriété** (p.35) : « Le plan est orienté dans le sens direct. Pour tous vecteurs non nuls u⃗, v⃗ et w⃗,
> (u⃗, w⃗)^ ≡ (u⃗, v⃗)^ + (v⃗, w⃗)^ [2π] (Relation de Chasles). »

> **Propriété** (p.35) : « Le plan est orienté dans le sens direct. Pour tous vecteurs non nuls u⃗, v⃗, u'⃗ et v'⃗,
> (u⃗, v⃗)^ ≡ (u'⃗, v'⃗)^ [2π], si et seulement si, (u⃗, u'⃗)^ ≡ (v⃗, v'⃗)^ [2π]. » (activité 3 p.35)

> **Propriétés** (p.36) : « Le plan est orienté dans le sens direct. • Pour tous vecteurs non nuls u⃗ et v⃗,
> (u⃗, v⃗)^ ≡ −(v⃗, u⃗)^ [2π] ; (−u⃗, v⃗)^ ≡ π + (u⃗, v⃗)^ [2π]. (u⃗, −v⃗)^ ≡ π + (u⃗, v⃗)^ [2π] ; (−u⃗, −v⃗)^ ≡ (u⃗, v⃗)^ [2π]. • Pour
> tous vecteurs non nuls u⃗ et v⃗ et tous réels non nuls a et b, (au⃗, bv⃗)^ ≡ (u⃗, v⃗)^ [2π] si ab > 0 ;
> (au⃗, bv⃗)^ ≡ π + (u⃗, v⃗)^ [2π] si ab < 0. » (activité 5 p.36)

> **Définition** (p.37) : « On dit qu'un angle est inscrit dans un cercle lorsque son sommet appartient à ce cercle et ses côtés
> recoupent ce cercle ; l'un des côtés pouvant être tangent au cercle. » (figures F11 : « AOB^ est l'angle au centre associé à
> l'angle inscrit AMB^ » ; « AOB^ est l'angle au centre associé à l'angle inscrit TAB^ »)

> **Théorème** (p.38) : « Soit 𝒞 un cercle de centre O dans le plan orienté dans le sens direct. • Pour tous points distincts A, B
> et M du cercle 𝒞, (OA⃗, OB⃗)^ ≡ 2(MA⃗, MB⃗)^ [2π]. • Si la droite (AT) est tangente au cercle 𝒞 en A, alors
> (OA⃗, OB⃗)^ ≡ 2(AT⃗, AB⃗)^ [2π]. » (démontré par les activités 1 et 2 p.37-38)

> **Propriétés (admises)** (p.38) : « Dans le plan orienté dans le sens direct, soit A, B, M et N quatre points distincts d'un
> cercle. • Si M et N appartiennent à l'arc orienté A͡B, alors (MA⃗, MB⃗)^ ≡ (NA⃗, NB⃗)^ [2π]. • Si M appartient à l'arc orienté A͡B
> et N appartient à l'arc orienté B͡A, alors (MA⃗, MB⃗)^ ≡ (NA⃗, NB⃗)^ + π [2π]. »

> **Théorème** (p.39) : « Soit A et B deux points distincts du plan orienté dans le sens direct, θ ≠ kπ, k ∈ ℤ et T un point du plan
> tel que (AT⃗, AB⃗)^ ≡ θ [2π]. Il existe un unique cercle 𝒞 passant par A et B et tangent à (AT) en A. L'ensemble des points M tels
> que (MA⃗, MB⃗)^ ≡ θ [2π] est l'un des deux arcs orientés B͡A ou A͡B privé des points A et B. » (activité 1 p.38-39)

> **Définition** (p.40) : « Le plan est orienté dans le sens direct. On dit qu'une base (i⃗, j⃗) du plan est orthonormée directe si
> ‖i⃗‖ = ‖j⃗‖ = 1 et (i⃗, j⃗)^ ≡ π/2 [2π]. On dit qu'une base (i⃗, j⃗) du plan est orthonormée indirecte si ‖i⃗‖ = ‖j⃗‖ = 1 et
> (i⃗, j⃗)^ ≡ −π/2 [2π]. »

> **Définition** (p.40) : « Le plan est orienté dans le sens direct. Soit u⃗ et v⃗ deux vecteurs non nuls, et soit u'⃗ le vecteur
> vérifiant ‖u⃗‖ = ‖u'⃗‖ et (u⃗, u'⃗)^ ≡ π/2 [2π]. On appelle déterminant de (u⃗, v⃗) et on note dét(u⃗, v⃗) le réel v⃗.u'⃗. On convient
> que si l'un des vecteurs est nul, leur déterminant est nul. »

Résultats établis en activité, non encadrés : parallélisme (AB⃗, CD⃗)^ = kπ et perpendicularité (AB⃗, CD⃗)^ = π/2 + kπ (p.33) ;
angles à côtés perpendiculaires égaux à kπ près (p.35) ; somme des angles orientés d'un triangle ≡ π [2π], triangle isocèle
(p.36) ; dét nul ⟺ vecteurs colinéaires, dét = ±1 pour une base orthonormée (p.40-41) ; le symétrique de l'orthocentre par
rapport à un côté est sur le cercle circonscrit (p.39).

### Exercices résolus

Aucun exercice résolu dans ce chapitre.

### Mobiliser ses compétences (p.42)

- **Situation 1 : La droite de Simpson** (p.42). Plan orienté dans le sens direct.
  1. 𝒞 est le cercle circonscrit au triangle ABC, M un point de 𝒞, I, J et K les projetés orthogonaux de M sur les côtés du
     triangle (I sur (AB), J sur (BC), K sur (AC), figure F20). But : montrer que I, J et K sont alignés. a. Montrer que I, K, M
     et A appartiennent à un même cercle. b. En déduire que 2(IM⃗, IK⃗)^ ≡ 2(AM⃗, AK⃗)^ [2π]. c. Montrer
     2(IJ⃗, IM⃗)^ ≡ 2(BJ⃗, BM⃗)^ [2π]. d. En déduire que I, J et K sont alignés.
  2. N est un point dont les projetés orthogonaux I, J et K sur les côtés du triangle ABC sont alignés (seconde figure, où le
     point N est noté M [sic]). a. Montrer que (NA⃗, NB⃗)^ ≡ (CA⃗, CB⃗)^ [2π] [sic : voir Lecture]. b. En déduire que N est un
     point de 𝒞, cercle circonscrit au triangle ABC.
  3. Conclure.
- **Situation 2** (p.42). 𝒞 un cercle de centre O et de rayon r, A et B diamétralement opposés sur 𝒞.
  1. Pour tout point M de 𝒞, distinct de A et de B, on construit Q tel que MABQ soit un parallélogramme. Déterminer l'ensemble
     décrit par le milieu I du segment [MQ], puis l'ensemble décrit par le centre de gravité G du triangle BQM lorsque M décrit
     𝒞 privé des points A et B.
  2. N le symétrique de A par rapport à M et P le point d'intersection des droites (ON) et (BM). Déterminer l'ensemble décrit
     par le point N lorsque M décrit 𝒞 privé des points A et B.
  3. On considère les cercles circonscrits aux triangles OBP et MNP. a. « Pourquoi ces cercles ne sont pas tangents en P ? »
     b. K est l'autre point commun à ces deux cercles. Montrer que K est un point de 𝒞.

### QCM (p.43) : « Cocher la réponse exacte. Le plan est orienté dans le sens direct. »

1. (u⃗, v⃗)^ ≡ 3024π/4 [2π]. Alors la mesure principale de (u⃗, v⃗) est : ☐ π ☐ 0 ☐ π/4.
   *(Complément du lecteur : 0, car 3024/4 = 756, pair.)*
2. (u⃗, v⃗)^ ≡ π/21 [2π]. Alors (u⃗, v⃗) admet une mesure dans : ☐ [π, 2π] ☐ [9π, 10π] ☐ [4π, 5π].
   *(Complément du lecteur : [4π, 5π], avec π/21 + 4π.)*
3. (u⃗, v⃗)^ ≡ −2π/3 [2π] et (v⃗, w⃗)^ ≡ −3π/4 [2π]. La mesure principale de (u⃗, w⃗) appartient à : ☐ [−π/2, 0] ☐ [−π, 0]
   ☐ [0, π]. *(Complément du lecteur : [0, π] ; mesure principale 7π/12.)*
4. ABC est un triangle isocèle de sommet A tel que la mesure principale de (CB⃗, CA⃗) est égale à −π/5. Alors la mesure
   principale de (BC⃗, BA⃗) est : ☐ π/5 ☐ −π/5 ☐ 4π/5. *(Complément du lecteur : π/5.)*
5. A, B et M trois points distincts tels que 2(MA⃗, MB⃗)^ ≡ π [2π]. Alors : ☐ A, B et M sont alignés ☐ (AB) ⊥ (MB)
   ☐ M appartient au cercle de diamètre [AB]. *(Complément du lecteur : M appartient au cercle de diamètre [AB].)*

### Vrai ou faux (p.43)

« Répondre par vrai ou faux en justifiant la réponse. Le plan est orienté dans le sens direct. Soit u⃗, v⃗ et w⃗ trois vecteurs non
nuls. »

1. Si (u⃗, w⃗)^ ≡ (u⃗, v⃗)^ + π [2π], alors les vecteurs v⃗ et w⃗ sont colinéaires de même sens.
   *(Complément du lecteur : faux ; (v⃗, w⃗)^ ≡ π, sens opposés.)*
2. Si (u⃗, w⃗)^ ≡ (u⃗, v⃗)^ + π/2 [2π] et u⃗ et w⃗ sont orthogonaux, alors les vecteurs v⃗ et w⃗ sont orthogonaux.
   *(Complément du lecteur : vrai ; (v⃗, w⃗)^ ≡ π/2, la seconde hypothèse est inutile.)*
3. Si les mesures principales respectives de (u⃗, v⃗) et de (v⃗, w⃗) appartiennent à ]−π, 0], alors la mesure principale de (u⃗, w⃗)
   appartient à ]−π, 0]. *(Complément du lecteur : faux ; −3π/4 et −3π/4 donnent −3π/2 ≡ π/2.)*
4. Si la mesure principale de (u⃗, v⃗) appartient à ]0, π] (imprimé « ]0, π,] » [sic]), alors une mesure de (u⃗, v⃗) appartient à
   ](2k − 1)π, 2kπ], k ∈ ℤ. *(Complément du lecteur : faux ; les mesures sont dans ]2kπ, (2k + 1)π].)*
5. A, B et C trois points distincts et A', B' et C' leurs images respectives par une homothétie. Alors
   (A'B'⃗, A'C'⃗)^ ≡ (AB⃗, AC⃗)^ [2π]. *(Complément du lecteur : vrai ; A'B'⃗ = kAB⃗, A'C'⃗ = kAC⃗ et k × k > 0.)*

### Exercices et problèmes (p.44-46)

« Le plan est orienté dans le sens direct » ouvre chaque exercice ; non répété ici.

- **Ex 1** (p.44) : 𝒞 un cercle trigonométrique, M et N deux points de 𝒞, α une mesure de M͡N. Trouver la mesure de M͡N qui
  appartient à [0, 2π[ : a. α = 185π/7 ; b. α = −228π/3 ; c. α = 2006π/13.
- **Ex 2** (p.44) : (u⃗, v⃗)^ ≡ 3π/4 [2π] et (u⃗, w⃗)^ ≡ −2π/5 [2π]. Déterminer les mesures principales de (v⃗, u⃗) ; (v⃗, w⃗) ;
  (2u⃗, −3v⃗) ; (3v⃗, −(1/3)w⃗).
- **Ex 3** (p.44) : ABC rectangle en A tel que (BA⃗, BC⃗)^ ≡ π/6 [2π] et H le pied de la hauteur issue de A (figure F22).
  Déterminer les mesures principales de (AB⃗, BC⃗), (AH⃗, BA⃗) et (AH⃗, CB⃗).
- **Ex 4** (p.44) : ACD équilatéral, EAD et ABC deux triangles rectangles isocèles (figure F23). Déterminer les mesures
  principales de (AD⃗, AB⃗), (AE⃗, AB⃗), (AE⃗, CD⃗) et (AC⃗, DE⃗).
- **Ex 5** (p.44) : ABD rectangle isocèle, BCD isocèle en D tel que (AB) et (CD) sont parallèles (figure F24). 1. Déterminer les
  mesures principales de (DC⃗, BA⃗), (DA⃗, BD⃗), (CB⃗, CD⃗) et (BC⃗, DA⃗). (Une seule question, numérotée 1.)
- **Ex 6** (p.44) : ABCDEFGH octogone régulier inscrit dans un cercle trigonométrique de centre O (figure F25). 1. Mesures
  principales de (OE⃗, OD⃗), (OA⃗, OG⃗), (OB⃗, OE⃗) et (OE⃗, OB⃗). 2. Mesures principales de (2OE⃗, 3OD⃗), ((1/3)OB⃗, 4OF⃗) et
  (−OB⃗, (3/4)OF⃗). 3. a. Citer deux bases orthonormées directes. b. Citer deux bases orthonormées indirectes. 4. Calculer
  dét(OF⃗, OG⃗), dét(OF⃗, OH⃗), dét(OF⃗, OA⃗), dét(OH⃗, OE⃗), dét(OH⃗, OE⃗) (le dernier est imprimé deux fois [sic]).
- **Ex 7** (p.44) : A, B et C trois points et une droite Δ. 1. a. Construire A', B' et C' symétriques respectifs de A, B et C par
  rapport à Δ. b. Comparer (AB⃗, AC⃗)^ et (A'B'⃗, A'C'⃗)^. 2. (AB⃗, AC⃗) base orthonormée directe : que peut-on dire de
  (A'B'⃗, A'C'⃗) ?
- **Ex 8** (p.44) : A, B et C trois points distincts, O et O' deux points, t la translation de vecteur OO'⃗. 1. a. Construire A',
  B' et C' images respectives de A, B et C par t. b. Comparer (AB⃗, AC⃗)^ et (A'B'⃗, A'C'⃗)^. 2. (AB⃗, AC⃗) base orthonormée directe :
  que peut-on dire de (A'B'⃗, A'C'⃗) ?
- **Ex 9** (p.45) : ABCD est un carré de centre I et de côté a (sens de parcours non précisé). 1. Mesures principales de
  (AB⃗, AD⃗), (DI⃗, DA⃗), (AB⃗, AC⃗) et (AB⃗, CD⃗). 2. Calculer en fonction de a : dét(AB⃗, AD⃗), dét(DC⃗, BC⃗), dét(ID⃗, IA⃗),
  dét(IB⃗, BC⃗), dét(AB⃗, IC⃗).
- **Ex 10** (p.45) : ABCD parallélogramme tel que la mesure principale de (AB⃗, AD⃗) est égale à α. Déterminer les mesures
  principales de (CD⃗, BA⃗) (flèches oubliées à l'impression [sic]), (BA⃗, BC⃗) et (DA⃗, DC⃗).
- **Ex 11** (p.45) : cercle 𝒞 de centre O, A un point de 𝒞. 1. Placer M de 𝒞 tel que (OA⃗, OM⃗)^ ≡ π/3 [2π]. Pour tout entier
  naturel n, M_n est le point de 𝒞 tel que (OA⃗, OM_n⃗)^ ≡ nπ/6 [2π]. 2. Placer M₀, M₁, M₂ et M₁₀. 3. Pour quelles valeurs de n,
  OM⃗ et OM_n⃗ sont-ils colinéaires ? 4. Pour quelles valeurs de n sont-ils orthogonaux ?
- **Ex 12** (p.45) : triangle ABC rectangle en B tel que (AC⃗, AB⃗)^ ≡ 2π/5 [2π]. Les droites (AC) et (NC) sont perpendiculaires,
  AB = AM et CB = CN (figure F26 : M sur (AC), A entre M et C ; N du même côté de (AC) que B). 1. a. Déterminer (BA⃗, BM⃗)^ et
  (BC⃗, BN⃗)^. b. En déduire que M, B et N sont alignés. 2. Reprendre la question 1 lorsque (AC⃗, AB⃗)^ ≡ α [2π] (α ∈ ℝ*).
- **Ex 13** (p.45) : 1. Montrer que deux hauteurs d'un triangle sont perpendiculaires si et seulement si le triangle est rectangle.
  Trois droites 𝒟, 𝒟' et 𝒟'' concourantes en H. 2. 𝒟 et 𝒟' sont perpendiculaires, A un point de 𝒟 distinct de H. Construire un
  triangle de sommet A dont les hauteurs sont les droites 𝒟, 𝒟' et 𝒟''. 3. 𝒟, 𝒟' et 𝒟'' sont deux à deux non
  perpendiculaires, A un point de 𝒟 distinct de H. Construire un triangle de sommet A dont les hauteurs sont 𝒟, 𝒟' et 𝒟''.
- **Ex 14** (p.45) : A et B distincts. Construire l'ensemble des points M tels que a. (MA⃗, MB⃗)^ ≡ −π/3 [2π] ;
  b. (MA⃗, MB⃗)^ ≡ 27π/4 [2π].
- **Ex 15** (p.45) : EFG un triangle et 𝒞 son cercle circonscrit. Déterminer et construire l'ensemble des points M tels que
  1. (ME⃗, EF⃗)^ ≡ (EG⃗, EF⃗)^ [2π] ; 2. (ME⃗, MF⃗)^ ≡ (EG⃗, EF⃗)^ [2π].
- **Ex 16** (p.46) : 𝒞 un cercle de diamètre [AB] (centre O) et M un point de 𝒞 distinct de A et B. 𝒟 la tangente à 𝒞 en M, 𝒟' la
  droite parallèle à (AM) passant par O ; 𝒟 et 𝒟' se coupent en N (figure F27). 1. Montrer que (MN⃗, MB⃗)^ ≡ (ON⃗, OB⃗)^ [2π].
  2. En déduire que N appartient au cercle passant par O, M et B. 3. Montrer que (BN) est la tangente à 𝒞 en B.
- **Ex 17** (p.46) : ABC inscrit dans le cercle 𝒞, H son orthocentre ; A', B' et C' les symétriques de H respectivement par rapport
  à (BC), (AC) et (AB) (figure F28). 1. Montrer que A', B' et C' sont des points de 𝒞. 2. a. Montrer que
  (BB'⃗, BC⃗)^ ≡ (AC⃗, AA'⃗)^ [2π]. b. En déduire la bissectrice de l'angle B'C'A'^. 3. Déterminer les bissectrices des angles
  B'A'C'^ et A'B'C'^. 4. A'', B'' et C'' les pieds des hauteurs issues respectivement de A, B et C. Déterminer le centre du cercle
  inscrit au triangle A''B''C''.
- **Ex 18** (p.46) : ABC isocèle de sommet principal A, 𝒞 son cercle circonscrit de centre O. M un point de 𝒞 distinct de A et B ; la
  perpendiculaire à (AM) passant par C coupe (BM) en I (figure F29). 1. a. Montrer que 2(OA⃗, AM⃗)^ ≡ 2(BC⃗, IC⃗)^ [2π]. b. En
  déduire que 2(IM⃗, IC⃗)^ ≡ 2(AO⃗, AC⃗)^ [2π]. 2. Montrer que 2(IB⃗, IC⃗)^ ≡ (AB⃗, AC⃗)^ [2π]. 3. a. N un point du cercle de centre A
  et de rayon AB distinct de B et de C. Montrer que 2(IB⃗, IC⃗)^ ≡ 2(NB⃗, NC⃗)^ [2π]. b. En déduire que AI = AB.
- **Ex 19** (p.46) : 𝒞 un cercle de centre O, A et B deux points de 𝒞 non diamétralement opposés, α la mesure principale de
  (OA⃗, OB⃗). M un point de 𝒞 distinct de A et de B. 1. a. M est un point de A͡B. Montrer que (MA⃗, MB⃗)^ ≡ π − a/2 [2π] **[sic, faux :
  il faut π + α/2, voir Lecture]**. b. M est un point de B͡A. Montrer que (MA⃗, MB⃗)^ ≡ α/2 [2π]. 2. I le centre du cercle inscrit
  dans le triangle AMB. Exprimer (IA⃗, IB⃗)^ en fonction de α. 3. Déterminer l'ensemble décrit par I lorsque M décrit 𝒞 privé des
  points A et B. 4. a. Construire cet ensemble lorsque α = π/4. b. Construire cet ensemble lorsque α = −π/3.

### Avec l'ordinateur (p.47) : Droite de Simpson

Triangle ABC inscrit dans un cercle 𝒞, M un point du plan, A', B' et C' les projetés orthogonaux de M respectivement sur (BC), (AC) et
(AB). Étudier les positions de A', B' et C' lorsque M varie.

- **Partie A.** 1. Construire un triangle ABC et son cercle circonscrit. 2. Placer un point M et construire A', B' et C'. 3. Faire
  varier M, observer ; positions particulières : M confondu avec l'un des points A, B ou C ; un des points A', B', C' confondu avec un
  des points A, B, C. 4. Quelle conjecture peut-on formuler sur la position de M pour que A', B' et C' soient alignés ?
- **Partie B.** 1. On suppose que C' ≠ B. a) Justifier que M, B, A' et C' sont situés sur un même cercle que l'on déterminera. b) En
  déduire que (A'C'⃗, A'M⃗)^ = (BA⃗, BM⃗)^ + kπ, k ∈ ℤ. 2. Justifier de même [que] M, C, B' et A' sont cocycliques. En déduire que
  (A'M⃗, A'B'⃗)^ = (CM⃗, CA⃗)^ + kπ, k ∈ ℤ. En déduire une preuve de la conjecture faite dans la partie A.

### Math-culture (p.48)

- « Les pèlerins tournent autour de la Kaâba dans le sens trigonométrique. » (photo)
- Un joueur de football s'apprête à chouter le ballon en se déplaçant le long de la ligne de touche. « Pour
  maximaliser l'angle de tir AMB^, il faut maximaliser l'angle AOB^ et par suite minimiser la distance OA avec la contrainte que le
  cercle de centre O et de rayon OA rencontre la ligne. » (figure : but [AB], cercle de centre O passant par A et B et tangent en M à
  la ligne)

### Notations et vocabulaire du manuel

- Arc orienté : AB surmonté d'un arc fléché ; mes A͡B ; « arc géométrique associé » ; arc géométrique : AB surmonté d'un arc simple.
- Angle orienté (u⃗, v⃗) ; une de ses mesures : (u⃗, v⃗) surmonté d'un grand chapeau. Congruence : ≡ … [2π], « congru à … modulo 2π ».
  Le manuel écrit aussi « = … + kπ, k ∈ ℤ » (jamais « [π] »).
- « sens direct » (contraire des aiguilles d'une montre) / « sens indirect » ; « cercle trigonométrique » = rayon 1, orienté dans le
  sens direct ; « plan orienté dans le sens direct ».
- « mesure principale » : l'unique mesure dans ]−π, π]. Angle géométrique : AOB^.
- « base orthonormée directe / indirecte » ; « déterminant de (u⃗, v⃗) » noté **dét(u⃗, v⃗)** (avec accent).
- « angle inscrit », « angle au centre associé », « cercle circonscrit », « cercle inscrit », « droite de Simpson », « cocycliques ».

### Figures

- **F1 (p.26 et 30)** : cercle de centre O ; pentagone EFGHK parcouru dans le sens direct : E à droite (un peu sous O), F en haut à
  droite, G en haut à gauche, H à gauche, K en bas. A à droite du cercle, à hauteur de O ; Δ horizontale sous le cercle.
- **F2 (p.26)** : triangle équilatéral, A en haut, B en bas à gauche, C en bas à droite ; H sur [AB], K sur [AC], L sur [BC].
- **F3 (p.27-28)** : cercle ; A à droite, E en haut, B en haut à gauche.
- **F4 (p.29)** : A en haut à droite, B à droite un peu sous O ; A' en bas à gauche, B' à gauche un peu au-dessus de O. On va de B à A
  dans le sens direct (donc mes A͡B ≡ 5π/3).
- **F5 (p.29)** : A en haut à gauche, B en bas à gauche, D en haut à droite, E à droite un peu sous O ; angle droit AOB.
- **F6 (p.32)** : triangle OLK, O en haut, L en bas à gauche, K en bas à droite ; D au-delà de O sur (KO), F au-delà de L sur (OL).
- **F7 (p.35)** : E sommet haut du triangle équilatéral AED, A en bas à gauche, D en bas à droite ; B en haut à gauche ((EB) ⊥ (EA)),
  C en haut à droite.
- **F8 (p.35)** : quadrilatère EIKJ, E en haut, I à droite, K en bas, J à gauche ; angles droits en I et J.
- **F9 (p.36)** : quadrilatère, P en haut, Q à gauche, R en bas à gauche, S à droite. Pour l'activité 8 : A en haut à gauche, B à
  droite, C en bas à gauche.
- **F10 (p.37)** : D en bas à gauche, A en bas à droite, B en haut ; C à gauche, de l'autre côté de (BD), angle droit en C.
- **F11 (p.37)** : trois cercles : angle inscrit AMB^ aigu ; angle inscrit AMB^ obtus (M sur le petit arc) ; angle TAB^ avec (AT)
  tangente en A.
- **F12 (p.37)** : A en haut, B en bas à gauche, C à droite, sur un cercle de centre O.
- **F13 (p.37)** : tangente (AT) en A (bas gauche), B en bas à droite, I milieu de [AB], (OI) ⊥ (AB).
- **F14 (p.38)** : A en haut, M en haut à gauche, B à gauche, N en bas à droite, [MN] diamètre.
- **F15 (p.38)** : 1ᵉʳ cas, dans le sens direct : A (gauche), M (bas), N (droite), B (haut). 2ᵉ cas : A en haut à gauche, M à gauche,
  B en bas à gauche, N en bas à droite.
- **F16 (p.39)** : cercle, A en haut à gauche, B en bas, T à gauche, (AT) tangente en A, angle θ entre [AT) et [AB).
- **F17 (p.39)** : A en haut, B en bas à gauche, C à droite ; H intérieur au triangle, H' sur le cercle, symétrique par rapport à (BC).
- **F18 (p.41)** : parallélogramme ABCD (A bas gauche, B bas droite, C haut droite, D haut gauche) ; EFGH (E haut gauche, F haut
  droite, G bas droite, H bas gauche).
- **F19 (p.41)** : triangle ABC, [AB] horizontal, C au-dessus.
- **F20 (p.42)** : 1. A en haut à gauche, B en bas à gauche, C en bas à droite, M sur l'arc AC ; I sur le prolongement de [BA], K sur
  [AC], J sur [BC]. 2. même triangle, point (noté M au lieu de N) sur l'arc BC du bas ; droite (IJK) tracée.
- **F22 (p.44, ex. 3)** : A en bas à gauche (angle droit), B au-dessus de A, C à droite, H sur [BC].
- **F23 (p.44, ex. 4)** : A en haut, C en bas à gauche, D en bas à droite ; B à gauche (angle droit en B), E à droite (angle droit en E).
- **F24 (p.44, ex. 5)** : A en bas à gauche (angle droit), B en bas à droite, D au-dessus de A (lettre non imprimée), C en haut à
  droite ; [DB] tracé, DC = DB.
- **F25 (p.44, ex. 6)** : octogone parcouru dans le sens direct : A en haut à gauche, B à gauche, C, D en bas, E, F à droite, G, H en haut.
- **F26 (p.45, ex. 12)** : M, A, C alignés dans cet ordre sur une horizontale ; B au-dessus de A ; N à la verticale de C.
- **F27 (p.46, ex. 16)** : [AB] diamètre presque horizontal, M en haut, N à l'extérieur en haut à droite.
- **F28 (p.46, ex. 17)** : A en haut à gauche, B en bas à gauche, C à droite ; A', B', C' sur le cercle, A'', B'', C'' sur les côtés.
- **F29 (p.46, ex. 18)** : A en haut à gauche, B en bas à gauche, C à droite, M en bas à droite, I sur [BM].
- **Figure p.47 (Avec l'ordinateur)** : A en haut, B en bas à gauche, C en bas à droite, M sur l'arc AC à droite ; C' sur [AB],
  B' sur [AC], A' sur (BC) au-delà de C ; droite (A'B'C') tracée. (Pas de figure numérotée F21.)

### Bornes de scope

✅ INCLUS : orientation d'un cercle et du plan ; arcs orientés et leurs mesures ; congruence modulo 2π ; angles orientés de vecteurs ;
mesure principale ; Chasles et conséquences ; colinéarité et orthogonalité par les angles ; effet d'une symétrie axiale et d'une
translation ; angle inscrit / angle au centre / tangente en angles orientés ; ligne de niveau (MA⃗, MB⃗)^ ≡ θ [2π] ; cocyclicité ; base
orthonormée directe ou indirecte ; déterminant défini par un produit scalaire, sa nullité et sa valeur ±1.

⛔ NON traité dans ce chapitre : cosinus et sinus d'un angle orienté, formule dét(u⃗, v⃗) = ‖u⃗‖‖v⃗‖ sin(u⃗, v⃗)^ et expression xy' − x'y du
déterminant (rien n'est énoncé ici ; voir le chapitre suivant) ; congruence écrite « [π] » ; mesures en degrés ou en grades ;
rotations (chapitre 16) ; similitudes ; angles orientés de droites ; ensemble 2(MA⃗, MB⃗)^ ≡ θ énoncé comme théorème.

### Lecture

- Pages vues en image : p.25 à 48, toutes. Agrandissements : p.40 (activité 3), p.44 (ex. 6), p.46 (ex. 19).
- Erreurs imprimées :
  - p.46, ex. 19, 1.a : « ≡ π − a/2 [2π] » ; valeur juste : **π + α/2** (le « a » est aussi une coquille pour α). Vérification :
    A et B aux angles 0 et π/2, M à π/4 sur A͡B : (MA⃗, MB⃗)^ ≡ 5π/4. De plus 1.a et 1.b supposent α > 0 ; pour α < 0 (cas 4.b), les
    résultats s'échangent : α/2 sur A͡B et π + α/2 sur B͡A.
  - p.42, situation 1, 2.a : la congruence (NA⃗, NB⃗)^ ≡ (CA⃗, CB⃗)^ n'est vraie en général qu'à π près (écrire
    2(NA⃗, NB⃗)^ ≡ 2(CA⃗, CB⃗)^ [2π]) ; modulo 2π, elle est vraie dans la disposition de la figure. Sur cette figure, N est noté M.
  - p.40, activité 2 : « Soit u⃗ un vecteur tel que ‖i⃗‖ = 1 » : lire i⃗.
  - p.34, activité 2 : « ]π, 2π] » alors que x ∈ [0, 2π[ : lire ]π, 2π[.
  - p.44, ex. 6 : dét(OH⃗, OE⃗) répété. p.44, ex. 5 : lettre D absente de la figure. p.45, ex. 10 : (CD, BA) sans flèches.
  - p.45, ex. 12 : le texte ne dit pas que M est sur (AC), A entre M et C ; seule la figure le montre.
  - Coquilles : p.29 « En désigne », « repectives » ; p.36 « un A un point » ; p.43 « prin cipale », « ]0, π,] » ; p.44 « trois vecteur ».
- p.45, ex. 9 : le sens du carré n'est pas donné ; les réponses changent de signe selon le sens (préciser « direct » dans toute reprise).
- Aucun `[?]` restant.

## 2.15 Chapitre 15 : Trigonométrie (manuel 222344P00, tome 2, chapitre 3, p.49-69)

**Page de garde (p.49)** : « Trigonométrie », Chapitre 3. Citation : « Il n'y a pas de voie royale pour accéder au temple de la
géométrie. » (Euclide).

Convention de cette fiche : (u⃗, v⃗)^ = une mesure de l'angle orienté (u⃗, v⃗) (grand chapeau dans le manuel).

Plan du cours : 1. Cosinus et sinus d'un réel ; 2. Tangente d'un réel ; 3. Coordonnées polaires ; 4. Cosinus et sinus d'un angle
orienté ; 5. Formules de transformation ; 6. Lignes trigonométriques ; 7. Equations sin(x + a) = α. Inéquations sin(x + a) ≤ α. Pas de
rubrique « exercices résolus ».

### Pour commencer (p.50)

- **Activité 1** (p.50) : repère orthonormé direct (O, i⃗, j⃗), décagone régulier ABCDEFGHIJ inscrit dans le cercle trigonométrique
  (figure F1).
  1. Donner la mesure principale de (OA⃗, OB⃗) ; (OA⃗, OC⃗) ; (OD⃗, OG⃗) ; (OI⃗, OC⃗) ; (OA⃗, OJ⃗).
  2. Donner une valeur approchée à 0.001 près, par défaut, des coordonnées de chacun des sommets du décagone.
  3. Donner une valeur approchée à 0.001 près, par défaut, de l'aire de la partie colorée (polygone O, I, J, A, B, C).
- **Activité 2** (p.50) : 1. Construire un octogone régulier ABCDEFGH tel que A ∈ (O, i⃗). 2. Donner une valeur approchée à 0.001 près,
  par défaut, des coordonnées de chacun des sommets. 3. (imprimé « 2. » [sic]) Idem pour l'aire de l'octogone. (Le rayon n'est pas
  donné.)
- **Activité 3** (p.50) : recopier puis compléter le tableau (lignes cos α et sin α, vides) pour α, « mesure en radian », égal à : 0 ;
  π/6 ; π/4 ; π/3 ; π/2 ; 3π/4 ; 2π/3 ; 5π/6 ; π (dans cet ordre : 3π/4 est imprimé avant 2π/3).

### Cours : activités

**1. Cosinus et sinus d'un réel** (p.51-53)

- **Activité 1** (p.51) : 𝒞 le cercle trigonométrique de centre O. 1. Construire le point M de 𝒞 pour (i⃗, OM⃗)^ congru modulo 2π à :
  π/3 ; π/6 ; 8π/3 ; 3π/4 ; 12π/4 ; −23π/6 ; 26π/4 ; −13π/2 ; −19π/4. 2. Déterminer dans chaque cas les coordonnées cartésiennes de M.
- **Activité 2** (p.51) : en utilisant la figure F2 (M d'angle θ, H et P projetés de M sur les axes), établir les propriétés
  cos²θ + sin²θ = 1, encadrements, parité.
- **Activité 3** (p.52) : hexagone régulier de côté 1, inscrit dans le cercle trigonométrique de centre O (figure F3). Calculer le
  cosinus et le sinus de −π/3 ; −4π/3 ; −π/6 ; 5π/3 ; −2π/3 ; 7π/6.
- **Activité 4** (p.52) : à la calculatrice (mode radians), valeur approchée à 10⁻¹ près du cosinus et du sinus de 2.3 ; −1.5 ; 12.4 ;
  0.2 ; −0.4.
- **Activité 5** (p.52) : 1. Représenter l'ensemble des points M de 𝒞 tel que (i⃗, OM⃗)^ ≡ θ [2π] et : a. sin θ ≤ 0 ; b. cos θ ≥ 0 ;
  c. sin θ ≤ 0 et cos θ ≥ 0. 2. Résoudre dans ]−π, π], puis dans [0, 2π[ : sin θ ≤ 0 ; cos θ ≥ 0 ; le système {sin θ ≤ 0, cos θ ≥ 0}.
- **Activité 6** (p.52) : 1. Représenter l'ensemble des points M de 𝒞 tel que (i⃗, OM⃗)^ ≡ θ [2π] et : a. 0 < sin θ < 1/2 ;
  b. 1/2 < cos θ < √3/2. 2. Résoudre dans ]−π, π], puis dans [0, 2π[ : 0 < sin θ < 1/2 ; 1/2 ≤ cos θ ≤ √3/2.
- **Activité 7** (p.53) : M un point de 𝒞 tel que (i⃗, OM⃗)^ ≡ θ [2π], θ ∈ ]0, π/2[, T(1, 0). La tangente à 𝒞 en M coupe l'axe des
  abscisses en A et la tangente à 𝒞 en T coupe (AM) en D (figure F4 ; H est le projeté de M sur l'axe des abscisses).
  1. a. Calculer OA et OH en fonction de θ. b. En déduire AH et AT en fonction de θ. 2. a. Montrer que TD = sin θ/(1 + cos θ). b. En
  déduire l'aire du quadrilatère OTDM. 3. « Pour quelle valeur de θ, cette aire est-elle maximale ? » [sic : voir Lecture]
- **Activité 8 (Angles associés)** (p.53) : M d'angle θ sur 𝒞 ; P, Q, N et R sont les symétriques respectifs de M par rapport à O, à
  l'axe des ordonnées, à la droite d'équation y = x et à la droite d'équation y = −x (figure F5). Montrer les formules des angles
  associés (voir résultats).
- **Activité 9** (p.53) : simplifier A = cos(π/2 − x) + cos(2π − x) + sin(x − π) + cos(π − x) ;
  B = cos(5π/2 − x) + sin(3π − x) + sin(π + x).

**2. Tangente d'un réel** (p.54-55)

- **Activité 1** (p.54) : M le point du cercle trigonométrique tel que (i⃗, OM⃗)^ ≡ θ [2π]. 1. Déterminer les réels θ de ]−π, π] tels
  que cos θ = 0. 2. En déduire tous les réels θ tels que cos θ = 0.
- **Activité 2** (p.54) : repère orthonormé direct (O, OI⃗, OJ⃗), θ ≠ π/2 + kπ, k ∈ ℤ. M un point de 𝒞 n'appartenant pas à l'axe des
  ordonnées tel que (OI⃗, OM⃗)^ ≡ θ [2π] et T le point d'intersection de la droite (OM) avec la tangente à 𝒞 en I. 1. Calculer
  dét(OM⃗, OT⃗). 2. En déduire l'ordonnée de T à l'aide de θ.
- **Activité 3** (p.54) : montrer que tan(θ + π) = tan θ et tan(−θ) = −tan θ.
- **Activité 4** (p.54) : octogone régulier inscrit dans le cercle trigonométrique (figure F6). Calculer la tangente de −π/4 ; 7π/4 ;
  −5π/4 ; −3π/4 ; −13π/4.
- **Activité 5** (p.55) : à la calculatrice en mode radians, résoudre dans ]−π/2, π/2[ : tan θ = 5 ; tan θ = −1.8 ; tan θ = 8 ;
  tan θ = −10.
- **Activité 6** (p.55) : pour chaque condition, a. représenter l'ensemble des points M de 𝒞 tel que (i⃗, OM⃗)^ ≡ θ [2π] et la
  condition ; b. la résoudre dans ℝ. 1. tan θ = 0 ; 2. tan θ = 1 ; 3. tan θ = −1 ; 4. tan θ ≥ 0.

**3. Coordonnées polaires** (p.55-57)

- **Activité 1** (p.55) : Δ : y = x. E le point de Δ d'abscisse positive tel que OE = 2, F le point de Δ d'abscisse négative tel que
  OF = 2. 1. Montrer que OE⃗ = 2cos(π/4) i⃗ + 2sin(π/4) j⃗. 2. Montrer que OF⃗ = 2cos(3π/4) i⃗ + 2sin(−3π/4) j⃗ (écriture imprimée ;
  cos(3π/4) = cos(−3π/4)). 3. K(2, 1), (i⃗, OK⃗)^ ≡ θ [2π]. a. Calculer OK et montrer que OK⃗ = √5(cos θ i⃗ + sin θ j⃗). b. Donner les
  valeurs de cos θ et sin θ.
- **Activité 2** (p.55) : M distinct de O, m le point de la demi-droite [OM) tel que Om = 1 et θ une mesure de (i⃗, Om⃗). 1. Montrer que
  OM⃗ = OM Om⃗. 2. En déduire que OM⃗ = OM(cos θ i⃗ + sin θ j⃗). 3. r > 0 et θ ∈ ]−π, π]. Montrer qu'il existe un unique point M du plan
  tel que OM⃗ = r(cos θ i⃗ + sin θ j⃗).
- **Activité 3** (p.56) : 1. ABCDEF est un hexagone régulier (figure F7). Donner les coordonnées polaires de A, B, C, D, E et F. 2. EFGH est
  un carré et K est le milieu de [FG] (figure F8). Donner les coordonnées polaires de F, G et K.
- **Activité 4** (p.56) : H défini par (i⃗, OH⃗)^ ≡ θ [2π] et OH = 2. Donner une équation cartésienne de la droite perpendiculaire à (OH) en
  H.
- **Activité 5** (p.56) : représenter l'ensemble des points M de coordonnées polaires (r, π/4), r > 0 ; puis (2, θ), θ ∈ ]−π, π].
- **Activité 6** (p.56) : M(x, y) distinct de O, (i⃗, OM⃗)^ ≡ θ [2π], (r, θ) les coordonnées polaires de M. Montrer r = √(x² + y²),
  cos θ = x/√(x² + y²) et sin θ = y/√(x² + y²) (figure F9).
- **Activité 7** (p.57) : A n'appartenant pas à l'axe des ordonnées, OA = 1, (i⃗, OA⃗)^ ≡ θ [2π]. 1. Montrer qu'un point M de coordonnées
  cartésiennes (x, y) appartient à la droite (OA) si et seulement si y = x tan θ. 2. C(2, 0). Donner, en fonction de θ, une équation de la
  droite parallèle à (OA) passant par C.

**4. Cosinus et sinus d'un angle orienté** (p.57-59)

- **Activité 1** (p.57) : u⃗ non nul de composantes (a, b) dans la base (i⃗, j⃗), u⃗ = OM⃗. 1. u'⃗ le vecteur vérifiant ‖u⃗‖ = ‖u'⃗‖ et
  (u⃗, u'⃗)^ ≡ π/2 [2π], de composantes (x, y), u'⃗ = ON⃗. a. Montrer que (i⃗, u'⃗)^ ≡ π/2 + (i⃗, u⃗)^ [2π]. b. Montrer
  x/√(x² + y²) = −b/√(a² + b²) et que y/√(x² + y²) = a/√(a² + b²). c. En déduire que x = −b et y = a. 2. v⃗ de composantes (a', b').
  Montrer que dét(u⃗, v⃗) = ab' − a'b' **[sic, faux : ab' − a'b]**.
- **Activité 2** (p.58) : u⃗ et v⃗ non nuls. 1. Montrer que cos(u⃗, v⃗)^ = cos(v⃗, u⃗)^ et sin(u⃗, v⃗)^ = −sin(v⃗, u⃗)^. 2. Montrer que
  cos(u⃗, v⃗)^ = u⃗.v⃗/(‖u⃗‖‖v⃗‖). 3. w⃗ non nul tel que ‖w⃗‖ = ‖u⃗‖ et (u⃗, w⃗)^ ≡ π/2 [2π]. a. Montrer que (v⃗, w⃗)^ ≡ π/2 − (u⃗, v⃗)^ [2π]. b.
  En déduire que sin(u⃗, v⃗)^ = dét(u⃗, v⃗)/(‖u⃗‖‖v⃗‖). 4. (x, y) et (x', y') les composantes de u⃗ et v⃗ : donner cos(u⃗, v⃗)^ et sin(u⃗, v⃗)^
  en fonction de x, y, x' et y'.
- **Activité 3** (p.58) : A(1, −2) ; B(4, 1) ; C(−6, 5). 1. Donner une valeur approchée à 10⁻¹ radians près de la mesure principale de
  (AB⃗, AC⃗) ; (CB⃗, AC⃗) ; (BC⃗, AC⃗) ; (AB⃗, BC⃗). 2. Montrer que l'aire du triangle ABC est égale à (1/2)|dét(AB⃗, AC⃗)|. 3. D tel que ABCD
  soit un parallélogramme. Montrer que l'aire du parallélogramme ABCD est égale à |dét(AB⃗, AD⃗)|.
- **Activité 4** (p.58-59) : « On se propose de montrer qu'il n'existe pas de triangle équilatéral dont les coordonnées des sommets sont
  toutes entières. » ABC équilatéral de côté a. 1. a. Montrer que l'aire du triangle ABC est égale à (1/2)|dét(AB⃗, AC⃗)|. b. Montrer qu'elle
  est égale à a²√3/4. 2. On suppose que les coordonnées de A, B et C sont entières. a. Montrer que |dét(AB⃗, AC⃗)| est entier. b. Conclure.

**5. Formules de transformation** (p.59-60)

- **Activité 1** (p.59) : OA = OB = 1, a et b des mesures respectives de (i⃗, OA⃗) et (i⃗, OB⃗). 1. Donner les composantes de OA⃗ et OB⃗. 2.
  Montrer que b − a est une mesure de (OA⃗, OB⃗). 3. En déduire cos(a − b) et sin(a − b). 4. En remplaçant b par −b, montrer cos(a + b) et
  sin(a + b). 5. En prenant b = a, montrer cos(2a) et sin(2a).
- **Activité 2** (p.59) : 1. En remarquant que π/12 = π/3 − π/4, calculer cos(π/12) et sin(π/12). 2. En déduire cos(5π/12) et sin(5π/12),
  ainsi que cos(7π/12) et sin(7π/12). 3. Calculer cos(π/8) et sin(π/8) ; cos(3π/8) et sin(3π/8) ; cos(5π/8) et sin(5π/8).
- **Activité 3** (p.59) : 1. a² + b² = 1, A(a, b), φ une mesure de (i⃗, OA⃗). Montrer que pour tout réel x, a cos x + b sin x = cos(x − φ).
  2. En déduire que pour tout couple de réels (c, d) ≠ (0, 0) et tout réel x, c cos x + d sin x = √(c² + d²) cos(x − φ), avec
  cos φ = c/√(c² + d²) et sin φ = d/√(c² + d²).
- **Activité 4** (p.60) : ABC rectangle en A tel que BC = 1 et ABC^ = θ, θ ∈ ]0, π/2[ (figure F10). 1. a. Calculer en fonction de θ le
  périmètre du triangle ABC. b. En déduire la valeur de θ pour laquelle le périmètre est maximal. 2. a. Calculer en fonction de θ l'aire. b.
  En déduire la valeur de θ pour laquelle l'aire est maximale.

**6. Lignes trigonométriques** (p.60-61)

- **Activité 1** (p.60) : a et b deux réels de ]−π, π]. Chercher une condition nécessaire et suffisante pour que sin a = sin b. 1. a. Cas
  sin a = 1. b. Cas sin a = −1. 2. sin a ∈ ]−1, 1[ ; M et N les points de 𝒞 tels que (i⃗, OM⃗)^ ≡ a [2π] et (i⃗, ON⃗)^ ≡ b [2π]. Montrer que
  sin a = sin b, si et seulement si, M et N sont soit confondus soit symétriques par rapport à l'axe des ordonnées.
- **Activité 2** (p.60) : c et d deux réels. En utilisant l'égalité cos x = sin(π/2 − x), montrer que cos c = cos d, si et seulement si,
  c = d + 2kπ, k ∈ ℤ **[sic, incomplet : « ou c = −d + 2kπ »]**.
- **Activité 3** (p.61) : a et b deux réels de ]−π/2, π/2[ ; M et N les points de 𝒞 associés à a et b. Montrer que tan a = tan b, si et
  seulement si, M et N sont confondus.

**7. Équations sin(x + a) = α. Inéquations sin(x + a) ≤ α** (p.61-62)

- **Activité 1** (p.61) : (E₀) : sin x = 1/2 ; (E₁) : sin(x − π/3) = 1/2. 1. Déterminer les solutions dans ℝ de (E₀). 2. a. Montrer que a est
  solution de (E₀) si et seulement si a + π/3 est solution de (E₁). b. En déduire les solutions dans ℝ de (E₁).
- **Activité 2** (p.61-62) : (E₀) : cos x = −1/2 ; (E₁) : cos(x + π/4) = −1/2. 1. Solutions dans ℝ de (E₀). 2. a. Montrer que a est solution de
  (E₀) si et seulement si a − π/4 est solution de (E₁). b. En déduire les solutions dans ℝ de (E₁).
- **Activité 3** (p.62) : (E₀) : sin x ≤ √3/2 ; (E₁) : sin(x + π/4) ≤ √3/2. 1. Résoudre dans ℝ l'inéquation (E₁) [sic : lire (E₀)]. 2. a.
  Montrer que a est solution de (E₀) si et seulement si a − π/4 est solution de (E₁). b. En déduire les solutions dans ℝ de (E₁).

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.51) : « Le plan est muni d'un repère orthonormé direct (O, i⃗, j⃗). Soit θ un réel et M le point du cercle
> trigonométrique de centre O tel que (i⃗, OM⃗)^ ≡ θ [2π]. On appelle cosinus de θ, et on note cosθ, l'abscisse de M. On appelle sinus de θ,
> et on note sinθ, l'ordonnée de M. Pour tout entier k et tout réel θ, cos(θ + 2kπ) = cosθ et sin(θ + 2kπ) = sinθ. »

> **Propriétés** (p.51) : « Pour tout réel θ, on a • cos²θ + sin²θ = 1. • −1 ≤ cosθ ≤ 1 et −1 ≤ sinθ ≤ 1. • cos(−θ) = cosθ et
> sin(−θ) = −sinθ. » (activité 2 p.51)

> **Encadré, angles associés** (p.53) : « Pour tout réel θ, on a • cos(π + θ) = −cosθ ; sin(π + θ) = −sinθ. • cos(π − θ) = −cosθ ;
> sin(π − θ) = sinθ. • cos(π/2 − θ) = sinθ ; sin(π/2 − θ) = cosθ. • cos(π/2 + θ) = −sinθ ; sin(π/2 + θ) = cosθ. » (activité 8 p.53)

> **Définition** (p.54) : « On appelle tangente de θ, le réel noté tanθ et défini par tanθ = sinθ/cosθ, pour tout réel θ tel que
> θ ≠ π/2 + kπ, k ∈ ℤ. »

> **Encadré** (p.54) : « Pour tout réel θ tel que θ ≠ π/2 + kπ, k ∈ ℤ, on a • tan(θ + π) = tanθ. • tan(−θ) = −tanθ. » (activité 3 p.54)

> **Théorème** (p.56) : « Le plan est muni d'un repère orthonormé direct (O, i⃗, j⃗). Pour tout point M du plan distinct de O, il existe un
> unique couple (r, θ) tel que r > 0, θ appartient à ]−π, π] et OM⃗ = r(cosθ i⃗ + sinθ j⃗). Le couple (r, θ) appelé coordonnées polaires de M,
> est tel que r = OM et θ est la mesure principale de l'angle orienté (i⃗, OM⃗). Réciproquement, pour tout couple (r, θ) tel que r > 0 et θ
> appartient à ]−π, π], il existe un unique point M du plan tel que OM⃗ = r(cosθ i⃗ + sinθ j⃗). M est le point d'intersection du cercle de
> centre O et de rayon r et de la demi-droite [OA) telle que (i⃗, OA⃗)^ ≡ θ [2π]. » (activité 2 p.55)

> **Propriété** (p.57) : « Le plan est muni d'un repère orthonormé direct (O, i⃗, j⃗). Soit M un point du plan distinct de O, de coordonnées
> cartésiennes (x, y) et de coordonnées polaires (r, θ). Alors r = √(x² + y²), cosθ = x/√(x² + y²) et sinθ = y/√(x² + y²). » (activité 6
> p.56)

> **Définition** (p.57) : « Le plan est muni d'un repère orthonormé direct (O, i⃗, j⃗). Soit u⃗ et v⃗ deux vecteurs non nuls. On désigne par
> cos(u⃗, v⃗)^ et sin(u⃗, v⃗)^ respectivement le cosinus et le sinus d'une mesure quelconque de l'angle orienté (u⃗, v⃗). »

> **Propriétés** (p.58) : « Soit u⃗ et v⃗ deux vecteurs non nuls, de composantes (x, y) et (x', y') dans une base orthonormée directe (i⃗, j⃗).
> Alors cos(u⃗, v⃗)^ = (xx' + yy')/(√(x² + y²) √(x'² + y'²)) et sin(u⃗, v⃗)^ = (xy' − yx')/(√(x² + y²) √(x'² + y'²)). » (activité 2 p.58)

> **Encadrés** (p.59) : « cos(a − b) = cosa cosb + sina sinb ; sin(a − b) = sina cosb − sinb cosa »
> « cos(a + b) = cosa cosb − sina sinb ; sin(a + b) = sina cosb + sinb cosa »
> « cos(2a) = cos²a − sin²a ; sin(2a) = 2sina cosa » (activité 1 p.59)

> **Propriété** (p.60) : « Soit a et b deux réels. sina = sinb, si et seulement si, a = b + 2kπ ou a = π − b + 2kπ, k ∈ ℤ. » (activité 1)

> **Propriété** (p.60) : « Soit a et b deux réels. cosa = cosb, si et seulement si, a = b + 2kπ, ou a = −b + 2kπ k ∈ ℤ. » (activité 2)

> **Propriété** (p.61) : « Soit a et b deux réels de ℝ \ {π/2 + kπ, k entier}. tana = tanb, si et seulement si, a = b + kπ, k ∈ ℤ. »
> (activité 3)

> **Propriété** (p.61) : « Soit α un réel de [−1, 1]. x₀ est solution de l'équation sin x = α, si et seulement si, x₀ − a est solution de
> l'équation sin(x + a) = α. »

> **Propriété** (p.62) : « Soit α un réel de [−1, 1]. x₀ est solution de l'équation sin x = α **[sic, faux : cos x = α]**, si et seulement si,
> x₀ − a est solution de l'équation cos(x + a) = α. »

Résultats établis en activité, non encadrés : dét(u⃗, v⃗) = ab' − a'b (p.57, corrigé) ; cos(u⃗, v⃗)^ = u⃗.v⃗/(‖u⃗‖‖v⃗‖) et
sin(u⃗, v⃗)^ = dét(u⃗, v⃗)/(‖u⃗‖‖v⃗‖) (p.58) ; aire du triangle (1/2)|dét(AB⃗, AC⃗)| et du parallélogramme |dét(AB⃗, AD⃗)| (p.58) ;
droite (OA) : y = x tan θ (p.57) ; c cos x + d sin x = √(c² + d²) cos(x − φ) (p.59).

### Exercices résolus

Aucun exercice résolu dans ce chapitre.

### Mobiliser ses compétences (p.63)

- **Situation 1** (p.63) : triangle ABC isocèle en A tel que BC = a et ABC^ = 2π/5. La bissectrice de l'angle ABC^ coupe [AC] en D (figure F11).
  1. Montrer que les triangles ABD et BCD sont isocèles. En déduire que AD = BC = a. 2. a. Montrer que AB = 2a cos(π/5) et
  CD = 2a cos(2π/5). b. En déduire que cos(π/5) − cos(2π/5) = 1/2. 3. Montrer que BC = BD.cos(π/5) + CD.cos(2π/5). En déduire que
  cos(π/5) cos(2π/5) = 1/4. 4. Calculer cos(π/5) et cos(2π/5). 5. Calculer les longueurs des côtés du pentagone régulier et du décagone régulier
  inscrits dans un cercle de rayon 2.
- **Situation 2** (p.63) : α un réel. 1. 𝒞 le cercle trigonométrique de centre O, A et B les points de 𝒞 tels que (i⃗, OA⃗)^ ≡ α [2π],
  (i⃗, OB⃗)^ ≡ α + π/2 [2π]. Déterminer les coordonnées polaires du point A. 2. Montrer qu'une équation de Δ est (cosα)x + (sinα)y = 1 (Δ n'est pas
  définie dans le texte ; sur la figure F12, c'est la tangente à 𝒞 en A). 3. α ∈ ]0, π/2[. a. Calculer les coordonnées des points
  d'intersection E et F de Δ respectivement avec l'axe des abscisses et l'axe des ordonnées. b. Montrer que l'aire du triangle OEF est égale à
  1, si et seulement si, α = π/4.

### QCM (p.64) : « Cocher la réponse exacte. »

1. Soit a un réel. cos(−3π/2 − a) = ☐ sin a ☐ cos(π/2 + a) ☐ 0. *(Complément du lecteur : sin a.)*
2. Figure F13 : cercle trigonométrique de centre O dans un repère orthonormé direct ; la droite d'angle θ issue de O coupe la tangente en (1, 0)
   au point d'ordonnée √3. Alors θ est congru modulo 2π à : ☐ π/6 ☐ π/3 ☐ π. *(Complément du lecteur : π/3.)*
3. Repère orthonormé direct, A, B et C tels que (AB⃗, AC⃗) ≡ 3π/4 [2π] et AB = AC = 1. ☐ √2/2 ☐ 3√2 ☐ 6.
   *(Complément du lecteur : la question manque à l'impression [sic]. Avec « dét(AB⃗, AC⃗) est égal à », probable, la réponse est √2/2.)*
4. Figure F14 : M(1, 1) dans un repère orthonormé direct. Les coordonnées polaires de M sont : ☐ (−√2, −π/4) ☐ (√2, π/4) ☐ (−√2, π/4).
   *(Complément du lecteur : (√2, π/4).)*
5. Soit x un réel. √3 cos x − sin x = ☐ 2cos(x + π/6) ☐ 2sin(x + π/6) ☐ 2cos x + 2cos(π/6).
   *(Complément du lecteur : 2cos(x + π/6).)*

### Vrai ou faux (p.64) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Pour que x soit une solution de l'équation cos(x − π/6) = 1 il suffit que x − π/6 soit une solution de l'équation cos x = 1.
   *(Complément du lecteur : vrai.)*
2. Si cos x = 1/2 alors sin x = √3/2. *(Complément du lecteur : faux ; x = −π/3.)*
3. Pour que les coordonnées cartésiennes de M soient (1, 1) il faut que les coordonnées polaires de M soient (√2, π/4).
   *(Complément du lecteur : vrai ; unicité avec r > 0 et θ ∈ ]−π, π].)*
4. Si x ≠ −π/3 alors tan x ≠ −√3. *(Complément du lecteur : faux ; x = 2π/3.)*
5. Repère orthonormé direct (O, OI⃗, OJ⃗), A n'appartenant pas à la droite (OJ). Si IOA^ = θ (en radians), alors la droite (OA) a pour équation
   y = (tanθ)x. *(Complément du lecteur : faux ; IOA^ est un angle géométrique : si A est au-dessous de (OI), l'équation est y = −(tanθ)x.)*

### Exercices et problèmes (p.65-67)

Sauf mention contraire, « le plan est muni d'un repère orthonormé direct (O, i⃗, j⃗) ».

- **Ex 1** (p.65) : 1. Représenter sur le cercle trigonométrique l'ensemble des points M tels que (i⃗, OM⃗)^ ≡ θ [2π] et
  −√2/2 ≤ sin θ ≤ √3/2, θ ∈ ]−π, π]. 2. Résoudre dans ]−π, π], puis dans ]0, 2π], −√2/2 ≤ sin θ ≤ √3/2.
- **Ex 2** (p.65) : mêmes questions (]−π, π], puis ]0, 2π]) avec −1/2 ≤ cos θ ≤ √2/2.
- **Ex 3** (p.65) : mêmes questions (]−π, π], puis ]0, 2π]) avec tan θ < √3.
- **Ex 4** (p.65) : 1. Représenter l'ensemble des points M de coordonnées polaires (r, θ) : a. θ = 3π/4, r ∈ [2, 5] ; b. θ = −π/6, r ∈ [√2, 4] ;
  c. θ ∈ ]−π/2, π/3], r = 4 ; d. θ ∈ ]π/4, 5π/6], r = √3.
- **Ex 5** (p.65) : (1.) Déterminer et représenter l'ensemble des points M de coordonnées polaires (r, −π/3), r > 0. 2. Idem pour (4, θ),
  θ ∈ ]−π, π].
- **Ex 6** (p.65) : déterminer les coordonnées polaires de M défini par ses coordonnées cartésiennes : a. M(1, −√3) ; b. M(4, −4) ; c. M(3, 0) ;
  d. M(0, √2) ; e. M(√3, 1).
- **Ex 7** (p.65) : carré OABC de centre S tel que A(1, √3) et C(−√3, 1). 1. Faire une figure. 2. Déterminer les coordonnées polaires de A, C, B
  et S.
- **Ex 8** (p.65) : A, B, C, D, E, F et G de coordonnées polaires respectives (2, π/6), (2√2, π/4), (2√3, π/3), (4, π/2), (2√3, 2π/3),
  (2√2, 3π/4) et (2, 5π/6). 1. Placer ces points. 2. Déterminer leurs coordonnées cartésiennes. 3. Montrer que ces points se trouvent sur un même
  cercle dont on déterminera le centre et le rayon.
- **Ex 9** (p.66) : A de coordonnées polaires (2, π/6) ; OB⃗ = −2OA⃗ et OC⃗ = 3OA⃗. 1. Placer A, B et C. 2. Déterminer les coordonnées polaires de B
  et C.
- **Ex 10** (p.66) : M de coordonnées polaires (4, −π/5). Déterminer les coordonnées polaires de : a. E le symétrique de M par rapport à l'axe
  (O, i⃗) ; b. F le symétrique de M par rapport à l'axe (O, j⃗) ; c. G le symétrique de M par rapport au point O.
- **Ex 11** (p.66) : S et T de coordonnées polaires respectives (3, 0) et (3, 4π/7) ; E tel que OSET est un losange. 1. Déterminer les coordonnées
  polaires de E. 2. Calculer l'aire du losange OSET.
- **Ex 12** (p.66) : 1. Placer A et B de coordonnées polaires respectives (2, π/4) et (5, −3π/2) [sic : −3π/2 ∉ ]−π, π]]. 2. Déterminer une mesure
  de (OA⃗, OB⃗). 3. Déterminer les coordonnées cartésiennes de A et B. 4. Calculer la distance AB.
- **Ex 13** (p.66) : A, B et C de coordonnées polaires respectives (2, −π/6), (5, 3π/4) et (1, π/2). 1. a. Déterminer les coordonnées cartésiennes
  de A, B et C. b. En déduire une valeur approchée à 10⁻² près de la mesure principale de (AB⃗, AC⃗). 2. Calculer l'aire du triangle ABC.
- **Ex 14** (p.66) : ABCD losange tel que la mesure principale de (AB⃗, AD⃗) est négative ; BAD^ est obtus et sin BAD^ = 3/5. 1. Calculer
  sin(AB⃗, AD⃗)^ et cos(AB⃗, AD⃗)^. 2. En déduire sin(BA⃗, BC⃗)^ et cos(BA⃗, BC⃗)^.
- **Ex 15** (p.66) : base orthonormée directe, (u⃗, v⃗)^ ≡ π/6 [2π] et (u⃗, w⃗)^ ≡ π/12 [2π]. Calculer le cosinus et le sinus de (u⃗, −v⃗) ; (u⃗, 3u⃗) ;
  (v⃗, w⃗) ; (−2w⃗, −5v⃗).
- **Ex 16** (p.66) : triangle ABC tel que AB = 5, AC = 4 et BAC^ = 2π/3. Calculer |dét(AB⃗, AC⃗)|.
- **Ex 17** (p.66) : ABCD quadrilatère dont les diagonales (AC) et (BD) se coupent en O ; θ la mesure en radians d'un des angles formés par les deux
  diagonales (figure F15). 1. Montrer que l'aire S du quadrilatère ABCD est donnée par S = (1/2)AC.BD.sinθ. 2. Déterminer les mesures à 10⁻¹
  radians près, des angles formés par les diagonales d'un rectangle de longueur 8 et de largeur 6.
- **Ex 18** (p.67) : 1. Montrer que √3 cos x − sin x = 2cos(x + π/6). 2. Résoudre dans ℝ l'équation √3 cos x − sin x = √2.
- **Ex 19** (p.67) : 1. Vérifier que pour tout réel x, (cos x − sin x)² = 1 − sin 2x. 2. x ∈ [0, π/2] vérifiant cos x − sin x = √2/2. a. Calculer
  sin 2x. b. En déduire x.
- **Ex 20** (p.67) : x ∈ ]−π, π]. 1. Déterminer x sachant que sin x = sin(2π/7) et cos x < 0. 2. Déterminer x sachant que cos x = cos(4π/9) et
  sin x > 0.
- **Ex 21** (p.67) : résoudre dans [0, 2π[ : a. cos x = −1/2 ; b. cos x = −cos(2x + π/3) ; c. cos x = cos 3x ; d. 2cos²x + 3cos x − 2 = 0.
- **Ex 22** (p.67) : résoudre dans ]−π, π] : a. sin x = −√2/2 ; b. sin 2x = −1 ; c. sin 2x = −sin(x + π/3) ; d. sin 3x = cos(2x − π/6).
- **Ex 23** (p.67) : résoudre dans ]−π/2, π/2[ puis dans ℝ : a. tan x = −√3 ; b. tan(x + π/2) = 1 ; c. tan x = −tan(x + π) − 2.
- **Ex 24** (p.67) : résoudre dans [0, 2π[ puis dans ℝ : a. cos x < 1/2 ; b. cos(x − π/3) > √2/2.
- **Ex 25** (p.67) : résoudre dans ]−π, π] puis dans ℝ : a. sin x > −√2/2 ; b. sin(x − π/6) < 0 ; c. −1/2 < sin x < √3/2.
- **Ex 26** (p.67) : A(x) = cos²x + cos²(x + 2π/3) + cos²(x − 2π/3) et B(x) = sin²x + sin²(x + 2π/3) + sin²(x − 2π/3). 1. Calculer A(x) + B(x) et
  A(x) − B(x). 2. En déduire A(x) et B(x).
- **Ex 27** (p.67) : ABCDA'B'C'D' est un cube d'arête 1, M un point de la diagonale [BD'], AMC^ = α (figure F16). 1. Montrer que le triangle AMC
  est isocèle en M et en déduire que sin(α/2) = √2/(2AM). 2. Montrer que α est maximale lorsque M est le projeté orthogonal de A sur (BD'). 3. En
  déduire que la valeur maximale de α vérifie sin(α/2) = √3/2. Trouver cette valeur.

### Avec l'ordinateur (p.68)

Équation sin x + cos x = k, k réel donné : illustrer et prouver une résolution géométrique à l'aide du logiciel cabri.

- **Partie A.** 1. Tracer le cercle trigonométrique 𝒞, placer un point variable K sur l'axe des ordonnées (k son ordonnée). 2. Tracer la droite D_k
  parallèle à (AB) et passant par K, où A(1, 0) et B(0, 1) ; D_k coupe éventuellement 𝒞 en deux points M₁ et M₂. 3. Mesurer AOM₁^ ou AOM₂^. 4.
  Déterminer les coordonnées de K, M₁ et M₂ puis calculer sin(AOM₁^) + cos(AOM₁^) et comparer à l'ordonnée de K, en faisant varier K. 5. Justifier
  qu'un réel x₀ est solution de sin x + cos x = k, si et seulement si, le point M₀ du cercle trigonométrique associé à x₀ est un point de la droite
  D_k.
- **Partie B.** Vérifier que l'équation est équivalente à √2 sin(x + π/4) = k. 1. Placer le point N sur 𝒞 tel que (OM₁⃗, ON⃗)^ ≡ π/4 [2π] (« N est
  l'image de M₁ par la rotation de centre O et d'angle π/4 »). 2. Déterminer les coordonnées (x_N, y_N) de N, puis calculer √2 y_N et comparer le
  résultat à l'ordonnée de K, en faisant varier K. Capture : AOM₁^ = 119,0° ; sin(119,0°) + cos(119,0°) = 0,39 ; sin(119,0° + pi/4)*racine(2) = 0,39.

### Math-culture (p.69)

- La trigonométrie devait établir des tables passant de la mesure des angles à celle des arcs et des cordes. « Al Khawarizmi (IXᵉᵐᵉ - Xᵉᵐᵉ siècle) [sic]
  fut le premier mathématicien arabe à fournir les tables des sinus, améliorées plus tard par Nasreddine Al Tusi. Juste après, Habash Al-Hassib,
  inventa la tangente. »
- Distances Soleil - planètes : quand les « trois planètes » [sic : Soleil, Terre, Vénus] forment un triangle rectangle en V, Copernic a mesuré
  l'angle STV^ et l'a trouvé égal à 48°. Ainsi SV = ST sin 48° ; la distance de Vénus au Soleil est environ 0,74 fois celle de la Terre au Soleil.

### Notations et vocabulaire du manuel

- cosθ, sinθ, tanθ ; cos²θ ; cos(u⃗, v⃗)^ avec chapeau sur le couple ; dét(u⃗, v⃗).
- « repère orthonormé direct (O, i⃗, j⃗) » ; « coordonnées cartésiennes (x, y) », « coordonnées polaires (r, θ) » avec **r > 0 et θ ∈ ]−π, π]** (pas de
  coordonnées polaires pour O) ; « composantes » d'un vecteur.
- « angles associés », « formules de transformation » (= formules d'addition et de duplication), « lignes trigonométriques », « mode radians ».
- Solutions écrites a = b + 2kπ, k ∈ ℤ (pas d'ensemble-solution type imposé). Intervalles de résolution : ]−π, π], [0, 2π[, ]0, 2π].

### Figures

- **F1 (p.50)** : cercle trigonométrique ; décagone ABCDEFGHIJ dans le sens direct, A(1, 0), F(−1, 0) ; partie colorée OIJABC (quatre triangles de
  sommet O : OIJ, OJA, OAB, OBC).
- **F2 (p.51)** : cercle trigonométrique, M dans le premier quadrant, angle θ, H projeté sur (O, i⃗), P projeté sur (O, j⃗).
- **F3 (p.52)** : cercle trigonométrique, hexagone régulier de sommets (±1, 0) et (±1/2, ±√3/2) ; rayons d'angles π/3 et π/6 tracés.
- **F4 (p.53)** : M dans le premier quadrant ; H, T(1, 0), A sur l'axe des abscisses dans cet ordre ; D sur la verticale de T et sur (AM).
- **F5 (p.53)** : M dans le premier quadrant au-dessus de y = x ; Q symétrique à gauche, N sous y = x, P opposé, R symétrique par rapport à y = −x ;
  droites y = x et y = −x tracées.
- **F6 (p.54)** : octogone régulier de sommets aux angles kπ/4 ; droites y = x et y = −x.
- **F7 (p.56)** : hexagone de rayon 1 parcouru dans le sens indirect : C(1, 0), B angle π/3, A angle 2π/3, F(−1, 0), E angle −2π/3, D angle −π/3.
- **F8 (p.56)** : carré EFGH inscrit dans le cercle trigonométrique, côtés parallèles aux axes : F angle π/4, E angle 3π/4, H angle −3π/4, G angle −π/4 ;
  droite (HF) tracée. (Un reste de la figure F7 est imprimé par-dessous : à ignorer.)
- **F9 (p.56)** : M dans le premier quadrant, P et Q projetés sur les axes, OM = r.
- **F10 (p.60)** : triangle rectangle, A en bas à gauche, C au-dessus, B en bas à droite (lettre non imprimée), BC = 1, θ en B.
- **F11 (p.63)** : pentagone régulier inscrit dans un cercle de centre B ; A sommet du haut, C sur un rayon voisin, D sur [AC], angle en B marqué 2π/5.
- **F12 (p.63)** : 𝒞, A dans le premier quadrant, B à angle droit de A, Δ tangente en A coupant l'axe des ordonnées en F et l'axe des abscisses au-delà du
  cercle (la lettre E est imprimée trop à gauche).
- **F13 (p.64)** : cercle trigonométrique, tangente verticale en (1, 0) graduée 0, 1, √3 ; droite passant par O et le point d'ordonnée √3.
- **F14 (p.64)** : i⃗, j⃗ et M sommet du carré construit sur i⃗ et j⃗.
- **F15 (p.66)** : quadrilatère A (haut droite), B (haut gauche), C (bas gauche), D (droite) ; diagonales sécantes en O, θ = AOD^.
- **F16 (p.67)** : cube, face ABCD en bas, A'B'C'D' en haut ; M sur [BD'], I milieu de [AC], triangle AMC.

### Bornes de scope

✅ INCLUS : cosinus, sinus, tangente d'un réel par le cercle trigonométrique ; angles associés ; coordonnées polaires et passage aux coordonnées
cartésiennes ; cosinus et sinus d'un angle orienté, lien avec produit scalaire et déterminant ; expression analytique du déterminant ; aires par le
déterminant ; formules d'addition et de duplication ; c cos x + d sin x sous la forme r cos(x − φ) ; équations sin, cos, tan ; inéquations simples sur le
cercle.

⛔ NON traité dans ce chapitre : cotangente ; formules tan(a ± b) et tan 2a (non énoncées) ; formes 2cos²a − 1 et 1 − 2sin²a (non encadrées, à déduire de
cos²a + sin²a = 1) ; formules de linéarisation et transformations de produits en sommes ou de sommes en produits (non énoncées) ; étude des fonctions
trigonométriques ; arcsin, arccos, arctan (la calculatrice sert seule) ; écriture complexe.

### Lecture

- Pages vues en image : p.49 à 69, toutes. Agrandissements : p.56 (figures), p.57 (bas), p.64 (QCM 3), p.65 (ex. 4).
- Erreurs imprimées :
  - p.57, activité 1, 2 : « dét(u⃗, v⃗) = ab' − a'b' » ; valeur juste : **ab' − a'b** (cohérent avec xy' − yx' p.58).
  - p.62, propriété encadrée : « sin x = α » ; il faut **cos x = α** (équation associée : cos(x + a) = α).
  - p.60, activité 2 : condition incomplète pour cos c = cos d ; ajouter « ou c = −d + 2kπ » (l'encadré qui suit est juste).
  - p.62, activité 3, 1 : « résoudre (E₁) » ; lire (E₀).
  - p.53, activité 7, 3 : l'aire de OTDM vaut sin θ/(1 + cos θ) = tan(θ/2), strictement croissante sur ]0, π/2[ : **elle n'a pas de maximum** sur cet
    intervalle ouvert. Question à ne pas reprendre.
  - p.64, QCM 3 : question absente.
  - p.66, ex. 12 : (5, −3π/2) contredit la convention θ ∈ ]−π, π] ; coordonnées polaires conformes : (5, π/2).
  - p.63, situation 2 : Δ non définie dans le texte.
  - Coquilles : p.50 (numéro 2 répété ; ordre 3π/4, 2π/3) ; p.54 « Dan le plan » ; p.56 « coordonnées polaire » ; p.65 ex. 5 (« 1. » absent) ; p.67 « Montrer
    qu α ».
  - p.69 : Al Khawarizmi est du IXᵉ siècle (v. 780 - v. 850) ; Habash Al-Hassib (IXᵉ siècle) précède Nasreddine Al Tusi (XIIIᵉ siècle) : ne pas reprendre la
    chronologie du manuel sans vérification.
- Aucun `[?]` restant.

## 2.16 Chapitre 16 : Rotations (manuel 222344P00, tome 2, chapitre 4, p.70-90)

**Page de garde (p.70)** : « Rotations », Chapitre 4. Citation : « Le beau dans la géométrie est qu'il y a des étages de preuves et
quelque chose de net et de sain dans toutes. » (Alain).

Convention de cette fiche : (u⃗, v⃗)^ = une mesure de l'angle orienté (u⃗, v⃗) ; A͡B = arc orienté.

Plan du cours : 1. Définitions (1.1 Définition d'une rotation ; 1.2 Réciproque d'une rotation) ; 2. Propriétés d'une rotation ; 3.
Rotations et configurations ; 4. Figures globalement invariantes ; 5. Composée de deux rotations de même centre ; 6. Recherche
d'ensembles de points. Pas de rubrique « exercices résolus ». « Le plan est orienté dans le sens direct » ouvre presque chaque énoncé ; non
répété ici.

### Pour commencer (p.71)

- **Activité 1** (p.71) : A et B distincts, M un point n'appartenant pas à la droite (AB). Identifier dans chaque cas une application du plan
  dans lui-même qui transforme M en M'. 1. MABM' est un parallélogramme. 2. AMBM' est un parallélogramme. 3. AMM' est un triangle rectangle
  isocèle tel que (AM⃗, AM'⃗)^ ≡ π/2 [2π]. 4. BMM' est un triangle équilatéral tel que (MB⃗, MM'⃗)^ ≡ π/3 [2π]. 5. M' est le barycentre des points
  pondérés (A, 2) et (M, 3).
- **Activité 2** (p.71) : ABC est un triangle équilatéral et D est le symétrique de A par rapport à la droite (BC) (figure F1). 1. Quelle est
  l'image de B par la rotation directe de centre C et d'angle π/3 ? 2. Quelle est l'image de A par la rotation indirecte de centre B et d'angle
  2π/3 ? 3. Peut-on trouver une rotation de centre A qui transforme B en D ? Justifier.

### Cours : activités

**1. Définitions**

**1.1 Définition d'une rotation** (p.72-73)

- **Activité 1** (p.72) : O un point, θ un réel. Montrer que pour tout point M distinct de O, il existe un point unique M' tel que OM' = OM et
  (OM⃗, OM'⃗)^ ≡ θ [2π].
- **Activité 2** (p.72) : A et A' distincts, θ différent de 2kπ, k ∈ ℤ. 1. a. θ ≡ π [2π]. Montrer qu'il existe un unique point O tel que OA = OA'
  et (OA⃗, OA'⃗)^ ≡ π [2π]. b. Reprendre la question pour θ différent de kπ, k ∈ ℤ. 2. En déduire qu'il existe une rotation unique d'angle θ qui
  transforme A en A'. 3. Donner un procédé de construction du centre de cette rotation, lorsque θ est différent de kπ, k ∈ ℤ.
- **Activité 3** (p.73) : ABCD un carré de centre I tel que (AB⃗, AD⃗)^ ≡ π/2 [2π]. Quel est le centre de la rotation d'angle −π/2 qui transforme A
  en D ?
- **Activité 4** (p.73) : ABCD un losange de centre I tel que (AB⃗, AD⃗)^ ≡ π/4 [2π]. 1. R la rotation d'angle π/4 qui transforme D en B. Quel est
  son centre ? 2. R₁ la rotation d'angle π/2 qui transforme A en D, I' son centre. a. Vérifier que I', I, A et D sont sur un même cercle. b.
  Construire le point I'. 3. R₂ la rotation d'angle π/8 qui transforme C en B. Construire son centre J.

**1.2 Réciproque d'une rotation** (p.73)

- **Activité 1** (p.73) : ABCD carré tel que (AB⃗, AD⃗)^ ≡ π/2 [2π], O le symétrique de B par rapport à A. 1. Tracer A', B', C' et D' les images
  respectives de A, B, C et D par la rotation R de centre O et d'angle π/3. 2. Déterminer les images respectives de A', B', C' et D' par la rotation
  R' de centre O et d'angle −π/3. Que remarque-t-on ?
- **Activité 2** (p.73) : montrer que pour tous points M et M' du plan, R_(O ; θ)(M) = M', si et seulement si, R_(O ; −θ)(M') = M.

**2. Propriétés d'une rotation** (p.74-78)

- **Activité 1** (p.74) : citer celles qui sont des isométries du plan : a. une symétrie orthogonale ; b. une symétrie centrale ; c. une
  translation ; d. une homothétie de rapport différent de 1 et de −1.
- **Activité 2** (p.74) : R la rotation de centre O et d'angle θ (figures F2). 1. A et B d'images A' et B' ; montrer que OA⃗.OB⃗ = OA'⃗.OB'⃗. a. Cas où
  A ou B est confondu avec O. b. Montrer que si A et B sont distincts de O, alors (OA'⃗, OB'⃗)^ ≡ (OA⃗, OB⃗)^ [2π]. c. En déduire l'égalité. 2. A, B et C
  d'images A', B' et C'. a. Exprimer AB⃗.AC⃗ à l'aide de OA⃗, OB⃗ et OC⃗. b. Montrer alors que A'B'⃗.A'C'⃗ = AB⃗.AC⃗. c. En déduire que A'B' = AB.
- **Activité 3** (p.74) : montrer que toute rotation conserve les milieux.
- **Activité 4** (p.75) : A, B, C et D d'images A', B', C' et D' (figure F3). En utilisant la conservation des milieux, montrer que AB⃗ = CD⃗, si et
  seulement si, A'B'⃗ = C'D'⃗.
- **Activité 5** (p.75) : A distinct de B, C distinct de D. 1. Montrer que (AB⃗, A'B'⃗)^ ≡ θ [2π]. (On pourra considérer le point E tel que OE⃗ = AB⃗
  et son image E' par R ; figure F4.) 2. Montrer que (A'B'⃗, C'D'⃗)^ ≡ (AB⃗, CD⃗)^ [2π].
- **Activité 6** (p.76) : déterminer θ lorsque AB = 2, AB⃗.A'B'⃗ = 2 et dét(AB⃗, A'B'⃗) = −2√3.
- **Activité 7** (p.76) : repère orthonormé direct ; f associe à M(x, y) le point M'(x', y') tel que x' = (1/2)(x + y√3 + 1) et
  y' = (1/2)(−x√3 + y + √3). 1. Montrer que f est une isométrie. 2. Démontrer que f admet un unique point invariant, noté A. 3. Montrer que AM = AM'.
  4. M distinct de A. a. Calculer AM⃗.AM'⃗ et dét(AM⃗, AM'⃗). b. En déduire la mesure principale de (AM⃗, AM'⃗). 5. Quelle est alors la nature de f ?
- **Activité 8** (p.76) : triangle ABC, R la rotation d'angle (AB⃗, AC⃗) qui transforme A en B, B' et C' les images de B et C. 1. a. Montrer que BB'⃗ et
  AC⃗ sont colinéaires et de même sens. b. Construire B'. 2. Construire C'. 3. Construire le centre de R.
- **Activité 9** (p.76) : A, B, C, D d'images A', B', C', D' ; x un réel non nul, E et E' tels que xCD⃗ = OE⃗ et xC'D'⃗ = OE'⃗. 1. Montrer que E' est
  l'image de E par R. 2. En déduire que AB⃗ = xCD⃗, si et seulement si, A'B'⃗ = xC'D'⃗.
- **Activité 10** (p.77) : ABCD un carré de centre O tel que (AB⃗, AD⃗)^ ≡ π/2 [2π], E et F définis par BE⃗ = 2CB⃗, CF⃗ = 2DC⃗. 1. R la rotation de centre
  O et d'angle π/2. Déterminer les images de B et C par R. En déduire que F est l'image de E par R. 2. a. Construire G et H définis par DG⃗ = 2AD⃗ et
  AH⃗ = 2BA⃗. b. Quelle est la nature du quadrilatère EFGH ?
- **Activité 11** (p.77) : montrer que les images par une rotation de deux droites parallèles sont parallèles (1), de deux droites perpendiculaires
  sont perpendiculaires (2).
- **Activité 12** (p.77-78) : A et I distincts, 𝒞 le cercle de centre I passant par A, 𝒟 la tangente à 𝒞 en A. 1. Montrer que l'image de 𝒞 par R est un
  cercle. 2. A', 𝒞' et 𝒟' les images de A, 𝒞 et 𝒟. Montrer que 𝒟' est la tangente à 𝒞' en A'.
- **Activité 13** (p.78) : R de centre O et d'angle θ, 𝒟 une droite qui ne passe pas par O, H le projeté orthogonal de O sur 𝒟, H' et 𝒟' les images de H
  et 𝒟 (figure F5). 1. Tracer le cercle 𝒞 de centre O passant par H. 2. Construire H'. 3. Montrer que 𝒟' est la tangente à 𝒞 en H'. Tracer 𝒟'.
  (Procédé de construction de l'image d'une droite.)

**3. Rotations et configurations** (p.78-79)

- **Activité 1** (p.78) : carré ABCD tel que (AB⃗, AD⃗)^ ≡ π/2 [2π], P un point du segment [BC] distinct de B. (AP) et (CD) se coupent en T. La
  perpendiculaire à (AP) passant par A coupe (BC) en N et (CD) en S (figure F6). R la rotation de centre A et d'angle π/2. 1. Déterminer l'image de la
  droite (BC) par R. 2. En déduire les images de P et de N. 3. Quelle est la nature de chacun des triangles NAT et PAS ?
- **Activité 2** (p.78) : triangle ABC tel que la mesure principale de (AB⃗, AC⃗) soit positive. D, E, F, G et I tels que BCDE et ABFG sont des carrés et
  IEBF est un parallélogramme de centre O (pas de figure). 1. En utilisant une rotation convenable, montrer que les segments [EA] et [CF] sont
  perpendiculaires et isométriques. 2. R la rotation de centre B et d'angle −π/2, C' l'image de C par R [sic : signe, voir Lecture]. a. Montrer que E, B
  et C' sont alignés. b. Montrer que (OB) et (FC') sont parallèles. c. En déduire que (OB) porte une hauteur du triangle ABC.
- **Activité 3** (p.79) : A, B, C et D tels que A et B sont distincts et AB = CD. 1. AB⃗ = CD⃗. a. Déterminer la translation qui transforme A en C et B en
  D. b. Existe-t-il une rotation qui transforme A en C et B en D ? 2. AB⃗ ≠ CD⃗ et (AB⃗, CD⃗)^ ≡ θ [2π]. a. R la rotation d'angle θ qui transforme A en
  C. Montrer que D est l'image de B par R. b. Existe-t-il une autre rotation qui transforme A en C et B en D ?
- **Activité 4** (p.79) : repère orthonormé direct, A(2, 1), B(3, 3), C(1, 0) et D(−1, 1). 1. Démontrer qu'il existe une unique rotation R qui
  transforme A en C et B en D. 2. Déterminer son angle. 3. Donner les coordonnées de son centre.
- **Activité 5** (p.79) : ABC non isocèle tel que (AB⃗, AC⃗)^ ≡ π/3 [2π]. P et Q appartenant respectivement aux demi-droites [BA) et [CA) tels que
  BP = CQ avec P distinct de B. 1. a. Montrer qu'il existe une rotation unique qui transforme B en C et P en Q. Quel est son angle ? b. Construire le
  centre O de R et prouver qu'il est indépendant de P et Q. c. Quelle est la nature du triangle OPQ ? 2. Construire les points P et Q vérifiant
  BP = CQ = PQ.

**4. Figures globalement invariantes** (p.80-81)

- **Activité 1** (p.80) : A et B distincts. 1. Déterminer l'ensemble E des rotations R qui laissent le segment [AB] globalement invariant, c'est-à-dire
  telles que R([AB]) = [AB]. a. Montrer que R est soit d'angle 0 soit d'angle π. b. Déterminer E. 2. Déterminer toutes les translations qui laissent
  [AB] globalement invariant. 3. Même question pour les symétries axiales.
- **Activité 2** (p.80) : carré ABCD de centre O tel que (AB⃗, AD⃗)^ ≡ π/2 [2π]. 1. R une rotation qui laisse globalement invariant le carré, 𝒞 le cercle
  circonscrit à ABCD. a. Déterminer R(𝒞). En déduire que O est le centre de R. b. Montrer que l'image d'une diagonale de ABCD est une diagonale de
  ABCD. c. Déterminer toutes les rotations qui laissent globalement invariant le carré. 2. Même question pour les translations. 3. Pour les symétries
  orthogonales.
- **Activité 3** (p.80) : ABC triangle équilatéral direct de centre O, R la rotation de centre O qui transforme A en B. 1. Quelle est l'image du
  triangle ABC par R ? 2. a. L'ensemble {O, A, B, C} est-il globalement invariant par R ? b. Le quadrilatère OABC est-il globalement invariant par R ?
- **Activité 4** (p.80-81) : triangle ABD tel que (BA⃗, BD⃗)^ ≡ π/6 [2π] ; S_(AB) et S_(BD) les symétries orthogonales d'axes (AB) et (BD). 1. M différent
  de B. a. Construire l'image M₁ de M par S_(AB) et l'image M₂ de M₁ par S_(BD). b. Comparer BM et BM₂ et déterminer (BM⃗, BM₂⃗)^. 2. En déduire la nature
  de l'application du plan qui transforme M en M₂.

**5. Composée de deux rotations de même centre** (p.81-82)

- **Activité 1** (p.81) : ABCD un carré tel que (AB⃗, AD⃗)^ ≡ π/2 [2π], O le symétrique de B par rapport à A. 1. a. Construire A'B'C'D' l'image de ABCD par la
  rotation R de centre O et d'angle π/2. b. Construire A''B''C''D'' l'image de A'B'C'D' par la rotation R' de centre O et d'angle π/3. c. Quelle est la
  rotation du plan qui transforme ABCD en A''B''C''D'' ? Justifier.
- **Activité 2** (p.81) : démontrer le théorème de composition (voir résultats).
- **Activité 3** (p.81-82) : 1. R de centre O et d'angle π/3, A distinct de O ; A₁ = R(A), A₂ = R(A₁) et pour n > 1, A_{n+1} = R(A_n). a. Placer O, A, A₁,
  A₂ et A₃. b. Montrer que AA₂A₄ est un triangle équilatéral. c. Quelle est la nature du polygone AA₁A₂A₃A₄A₅ ? d. n entier naturel non nul : montrer que
  A_{6n} = A. e. Déterminer A₁₉ et A₂₀₀₆. 2. n ≥ 3, R de centre O et d'angle 2π/n, A distinct de O, mêmes notations. a. Déterminer (OA_i⃗, OA_{i+1}⃗)^ et
  en déduire (OA⃗, OA_{n−1}⃗)^. b. Montrer que A_n = A et A_{n+1} = A₁. c. Préciser les points A_{n+4}, A_{3n+2} et A_{2n+1}. d. Préciser la nature du
  polygone AA₁A₂…A_{n−1} lorsque n = 4 ; n = 5 ; n = 7.

**6. Recherche d'ensembles de points** (p.82-83)

- **Activité 1** (p.82) : 𝒞 un cercle de centre O, A et B deux points de 𝒞 tels [que] (OB⃗, OA⃗)^ ≡ 2π/3 [2π]. M un point variable de 𝒞 distinct de B et N
  le point de 𝒞 tel que (OM⃗, ON⃗)^ ≡ 2π/3 [2π]. P le symétrique de M par rapport à la droite (AN). 1. Déterminer (AM⃗, AP⃗)^. 2. Déterminer et construire
  l'ensemble décrit par P lorsque M décrit 𝒞 privé du point B.
- **Activité 2** (p.82) : 𝒞 un cercle de diamètre [AB], M un point variable de l'arc orienté B͡A privé de A et de B, N le point de [BM) tel que AM = BN
  (figure F7). 1. Déterminer (AM⃗, BN⃗)^. 2. Déterminer alors une rotation qui transforme A en B et M en N. 3. Déterminer et construire l'ensemble décrit
  par N lorsque M décrit l'arc orienté B͡A privé de A et de B.
- **Activité 3** (p.83) : ABC équilatéral tel que (AB⃗, AC⃗)^ ≡ π/3 [2π], 𝒞 son cercle circonscrit. 𝒞' et 𝒞'' les cercles de centres respectifs B et C,
  isométriques et tangents extérieurement. 1. Faire une figure. 2. M un point de 𝒞' et M' le point de 𝒞'' tel que (BM⃗, CM'⃗)^ ≡ π/3 [2π]. Montrer que la
  médiatrice de [MM'] passe par un point fixe que l'on précisera. 3. H le projeté orthogonal de M sur (AM'). a. Déterminer l'ensemble décrit par H
  lorsque M décrit 𝒞'. b. Construire cet ensemble. 4. D le point de 𝒞 diamétralement opposé à A et M'' l'image de M' par la rotation de centre D et
  d'angle 2π/3. Montrer que [MM''] est un diamètre de 𝒞'.

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.72) : « Le plan est orienté dans le sens direct. Soit O un point du plan et θ un réel. On appelle rotation de centre O et d'angle θ,
> l'application du plan dans lui même qui fixe le point O et qui à tout point M du plan distinct de O, associe le point M' tel que {OM = OM' ;
> (OM⃗, OM'⃗)^ ≡ θ [2π]}. La rotation de centre O et d'angle θ est généralement notée R_(O ; θ). Le point O et le réel θ sont dits les éléments
> caractéristiques de R_(O ; θ). »

> **Cas particuliers** (p.72, non encadré) : « Soit O un point du plan orienté dans le sens direct. • La rotation de centre O et d'angle nul est l'identité
> du plan. • La rotation de centre O et d'angle π est la symétrie centrale de centre O. »

> **Vocabulaire** (p.72, non encadré) : « Le plan est orienté dans le sens direct. Soit α un réel de l'intervalle ]−π, π], O un point du plan et R la
> rotation de centre O et d'angle α. • Si α ≥ 0, on dit que R est une rotation directe. • Si α < 0, on dit que R est une rotation indirecte. »

> **Encadré** (p.73) : « Une rotation est parfaitement déterminée par la donnée de son angle et celle d'un point et son image. » (activité 2 p.72 ; suppose
> le point distinct de son image et l'angle ≠ 2kπ)

> **Définition** (p.73) : « Le plan est orienté dans le sens direct. Soit O un point du plan, θ un réel et R la rotation de centre O et d'angle θ. La
> rotation R_(O ; −θ) et [sic] appelée rotation réciproque de R_(O ; θ). De plus, R_(O ; θ)(M) = M', si et seulement si, R_(O ; −θ)(M') = M. »

> **Définition** (p.74) : « Soit f une application du plan dans lui-même. On dit que f est une isométrie du plan si pour tous points M et N d'images
> respectives M' et N', on a MN = M'N'. »

> **Théorème** (p.74) : « Toute rotation conserve le produit scalaire et les distances. Ainsi, toute rotation est une isométrie. » (activité 2 p.74)

> **Propriété** (p.75) : « Le plan est orienté dans le sens direct. Soit O un point du plan, θ un réel et R la rotation de centre O et d'angle θ. Pour tous
> points A, B, C et D d'images respectives A', B', C' et D' par la rotation R, AB⃗ = CD⃗, si et seulement si, A'B'⃗ = C'D'⃗. » (activité 4)

> **Théorème** (p.75) : « Le plan est orienté dans le sens direct. Soit O un point, θ un réel et R la rotation de centre O et d'angle θ. • Pour tous points
> distincts A et B d'images respectives A' et B' par R, (AB⃗, A'B'⃗)^ ≡ θ [2π]. • Pour tous points A, B, C et D tels que A est distinct de B et C est
> distinct de D, d'images respectives A', B', C' et D' par R, (A'B'⃗, C'D'⃗)^ ≡ (AB⃗, CD⃗)^ [2π]. » (activité 5)

> **Propriété** (p.77) : « Le plan est orienté dans le sens direct. Soit O un point du plan, θ un réel et R la rotation de centre O et d'angle θ. Pour tous
> points A, B, C et D d'images respectives A', B', C' et D' par la rotation R, et pour tout réel x, AB⃗ = xCD⃗, si et seulement si, A'B'⃗ = xC'D'⃗. »
> (activité 9 p.76)

> **Théorème** (p.77, « La propriété ci-dessus permet d'énoncer le théorème suivant ») : « Toute rotation conserve l'alignement. L'image d'une droite par
> une rotation est une droite. L'image d'un segment par une rotation est un segment qui lui est isométrique. Toute rotation conserve le barycentre de deux
> points. »

> **Propriété** (p.77) : « Toute rotation conserve le parallélisme et l'orthogonalité de deux droites. » (activité 11)

> **Propriété** (p.78) : « • L'image d'un cercle par une rotation est un cercle qui lui est isométrique, et de centre l'image du centre. • Toute rotation
> conserve le contact. » (activité 12)

> **Théorème** (p.79) : « Le plan est orienté dans le sens direct. Soit A, B, C et D quatre points tels que les points A et B sont distincts, AB = CD et
> AB⃗ ≠ CD⃗. Il existe une rotation et une seule qui transforme A en C et B en D, d'angle (AB⃗, CD⃗) et de centre appartenant aux médiatrices des segments
> [AC] et [BD]. » (activité 3 p.79)

> **Définition** (p.81) : « Soit f et g deux applications du plan. L'application qui à tout point M du plan associe le point g(f(M)) est appelée la composée
> de f par g. On la note g∘f. »

> **Théorème** (p.81) : « Le plan est orienté dans le sens direct. Soit O un point du plan, θ et θ' deux réels. Si R et R' sont deux rotations de même centre
> O et d'angles respectifs θ et θ', alors R'∘R est la rotation de même centre O et d'angle θ + θ'. La composée de deux rotations de même centre est une
> rotation de même centre et d'angle la somme des deux angles. Si θ + θ' ≡ 0 [2π] alors R'∘R est l'identité du plan. » (démonstration demandée en activité 2)

### Exercices résolus

Aucun exercice résolu dans ce chapitre.

### Mobiliser ses compétences (p.84)

- **Situation 1** (p.84) : AIJ isocèle en A tel que (AI⃗, AJ⃗)^ ≡ 2π/3 [2π], 𝒞 et 𝒞' deux cercles de centres respectifs I et J passant par A, B leur deuxième
  point d'intersection, R la rotation de centre A et d'angle 2π/3. 1. Montrer que R transforme 𝒞 et [sic : en] 𝒞'. 2. a. M un point de 𝒞 et N son image par R.
  Montrer que M, N et B sont alignés. b. M un point de 𝒞 distinct de B et N un point de 𝒞' tels que M, B et N sont alignés. Montrer que R(M) = N. 3. R(B) = B'.
  Montrer que la droite (BB') est tangente au cercle 𝒞.
- **Situation 2** (p.84) : ABCD et AEFG deux carrés tels que (AB⃗, AD⃗)^ ≡ π/2 [2π] et (AE⃗, AG⃗)^ ≡ π/2 [2π]. M, N, P et Q les milieux respectifs de [BD], [DE],
  [EG] et [GB]. 1. Montrer que MNPQ est un parallélogramme. 2. R la rotation de centre A et d'angle π/2. Déterminer l'image du segment [BE]. 3. En déduire que
  MNPQ est un carré. 4. l et m les longueurs respectives des côtés des carrés ABCD et AEFG ; (AB⃗, AE⃗)^ ≡ α [2π], α ∈ [0, 2π[. Exprimer en fonction de l, m et α
  la longueur des côtés du carré MNPQ. Déterminer α pour que l'aire du carré MNPQ soit maximale.

### QCM (p.85) : « Cocher la réponse exacte. Le plan est orienté dans le sens direct. »

1. Si ABC est un triangle équilatéral de centre I tel que (AB⃗, AC⃗)^ ≡ π/3 [2π], alors ABC est globalement invariant par la rotation : ☐ de centre A et d'angle
   π/3 ☐ de centre I et d'angle 2π/3 ☐ de centre I et d'angle −π/3. *(Complément du lecteur : de centre I et d'angle 2π/3.)*
2. La composée des deux rotations de centre O et d'angles respectifs π/4 et 3π/4 est : ☐ l'identité du plan ☐ la symétrie centrale de centre O ☐ une
   translation. *(Complément du lecteur : la symétrie centrale de centre O.)*
3. A et B distincts. Si r est la rotation qui transforme A en B et B en A, alors r est d'angle : ☐ π ☐ 2π ☐ 0. *(Complément du lecteur : π.)*
4. r une rotation d'angle −π/2, A et B distincts, C et D les images respectives de A et B par r. Alors : ☐ (AC) ⊥ (BD) ☐ (AB) ⊥ (CD) ☐ (AD) ⊥ (BC).
   *(Complément du lecteur : (AB) ⊥ (CD).)*
5. r une rotation d'angle π, A et B distincts, C et D les images respectives de A et B par r. Alors : ☐ (AB) // (CD) ☐ (AC) // (BD) ☐ (AD) et (BC) sont
   confondues. *(Complément du lecteur : (AB) // (CD).)*

### Vrai ou faux (p.85)

« Répondre par vrai ou faux en justifiant la réponse. Le plan est orienté dans le sens direct. »

1. Si r est une rotation qui transforme une droite 𝒟 en une droite 𝒟' qui lui est perpendiculaire alors r est d'angle −π/2 ou π/2.
   *(Complément du lecteur : vrai, à 2kπ près.)*
2. Si r est une rotation qui transforme la droite (AB) en la droite (CD) alors r(A) = C et r(B) = D. *(Complément du lecteur : faux ; l'image d'une droite ne
   fixe pas l'image de chaque point.)*
3. Si f est une application du plan dans lui-même qui conserve les mesures des angles orientés alors f est une isométrie.
   *(Complément du lecteur : faux ; homothétie de rapport 2.)*
4. Si f est une application du plan dans lui-même qui ne conserve pas les mesures des angles orientés alors f n'est pas une isométrie.
   *(Complément du lecteur : faux ; une symétrie axiale est une isométrie et change les mesures en leurs opposés.)*
5. Si f est une application du plan dans lui-même qui ne conserve pas les mesures des angles géométriques alors f n'est pas une isométrie.
   *(Complément du lecteur : vrai ; contraposée : une isométrie conserve distances et angles géométriques.)*

### Exercices et problèmes (p.86-88)

- **Ex 1** (p.86) : ABCDE pentagone régulier inscrit dans un cercle 𝒞 de centre O (figure F8). R la rotation de centre O qui transforme A en B. F un point de
  [BC], G un point de [EC] et H le point d'intersection des tangentes à 𝒞 en D et A. Construire l'image par R de F, G et H.
- **Ex 2** (p.86) : ABC est un triangle, A' et B' sont les images respectives de A et B par une rotation (figure F9). Construire C' l'image de C.
- **Ex 3** (p.86) : A, M et N non alignés, α (imprimé « a ») un réel différent de kπ, k ∈ ℤ. B et C les images respectives de A et N par la rotation de centre M et
  d'angle α, D l'image de N par la rotation de centre A et d'angle α. Montrer que BC⃗ = AD⃗.
- **Ex 4** (p.86) : ABCD un carré tel que (AB⃗, AD⃗)^ ≡ π/2 [2π], J le milieu de [CD] et I défini par BC⃗ = 2IB⃗. L et K les symétriques de A respectivement par
  rapport à I et J. But : (BL) et (DK) perpendiculaires et BL = DK. R la rotation de centre A et d'angle π/2. 1. Vérifier que (BI⃗, DJ⃗)^ ≡ π/2 [2π]. 2. Déterminer
  R(B), puis R(I). 3. En déduire R(L). 4. Conclure.
- **Ex 5** (p.86) : ABCD est un carré et EBD, AFB et CBG sont des triangles équilatéraux (figure F10). 1. Montrer que E, A et C sont alignés. 2. a. R la rotation
  de centre B qui transforme C en G. Quel est son angle ? b. Montrer que D, F et G sont alignés.
- **Ex 6** (p.86) : ABC équilatéral de centre I tel que (AB⃗, AC⃗)^ ≡ π/3 [2π]. M un point du côté [AB], distinct de A et B ; N et P appartenant respectivement à [BC]
  et [AC] tels que AM = BN = PC. Montrer que le triangle MNP est équilatéral de centre I.
- **Ex 7** (p.86) : ABC équilatéral tel que (AB⃗, AC⃗)^ ≡ π/3 [2π], I le symétrique de B par rapport à (AC). 1. R la rotation d'angle π/3 qui transforme A en C. a.
  Montrer que I est le centre de R. b. D = R(B). Montrer que C est le milieu du segment [AD]. 2. À tout point M de [AB], distinct de A et de B, on associe le point
  M' de [CD] tel que AM = CM'. Montrer que le triangle IMM' est équilatéral.
- **Ex 8** (p.86) : OABC un carré tel que (OA⃗, OC⃗)^ ≡ π/2 [2π], M un point de la droite (OA), λ le réel tel que MA⃗ = λOA⃗ et N défini par NC⃗ = −λOC⃗. 1. Faire une
  figure avec OA = 6 cm et λ = −1/3. 2. Montrer qu'il existe une rotation indépendante de λ, qui transforme A en C et M en N. 3. Caractériser cette rotation.
- **Ex 9** (p.86-87) : ABC équilatéral tel que (AB⃗, AC⃗)^ ≡ π/3 [2π], D le symétrique de B par rapport à C. 1. Montrer qu'il existe une unique rotation R qui
  transforme A en C et B en D. 2. Déterminer l'angle de cette rotation et construire son centre.
- **Ex 10** (p.87) : ABC tel que (AB⃗, AC⃗)^ ≡ π/6 [2π]. P un point variable de la demi-droite [BA) et Q un point de la demi-droite [CA) tel que BP = CQ. Montrer que
  la médiatrice de [PQ] passe par un point fixe.
- **Ex 11** (p.87) : A'BC équilatéral tel que (A'B⃗, A'C⃗)^ ≡ π/3 [2π] et A un point quelconque. B' l'image de C par la rotation de centre A et d'angle π/3 et C'
  l'image de A par la rotation de centre B et d'angle π/3. 1. Faire une figure. 2. Déterminer (B'A'⃗, AB⃗)^ et (AC'⃗, AB⃗)^. 3. Montrer que B'A' = AC'. 4. Déduire
  qu'il existe une translation qui transforme A en C' et B' en A'.
- **Ex 12** (p.87) : ABC tel que (AB⃗, AC⃗)^ ≡ π/5 [2π] et P un point de [BC]. I et J les symétriques de P respectivement par rapport à (AB) et (AC). 1. Montrer que
  J est l'image de I par une rotation que l'on déterminera. 2. Déterminer le point P pour lequel l'aire de AIJ est minimale.
- **Ex 13** (p.87) : 𝒞 un cercle de centre O et 𝒟 une droite extérieure à 𝒞. A un point de 𝒟 et M un point variable de 𝒞. On considère le point M [sic : N] tel que
  AMN soit un triangle équilatéral et que (AM⃗, AN⃗)^ ≡ π/3 [2π]. 1. Montrer que lorsque M décrit 𝒞, le point N décrit un cercle 𝒞'. I est le centre de 𝒞'. 2.
  Déterminer l'ensemble décrit par le point I, lorsque A décrit la droite 𝒟.
- **Ex 14** (p.87) : ABC un triangle, A', B' et C' les milieux respectifs de [BC], [CA], [AB] (figure F11). P l'image de A par la rotation de centre C' et d'angle π/2
  et Q l'image de A par la rotation de centre B' et d'angle −π/2. 1. a. Montrer qu'il existe une unique rotation R qui transforme C' en B' et A' en Q. Déterminer son
  angle et construire son centre O. b. Déterminer (C'P⃗, B'A'⃗)^ et en déduire l'image de P par la rotation R. 2. a. Montrer que O est le milieu du segment [PQ]. b.
  Montrer que le triangle A'PQ est un triangle rectangle isocèle.
- **Ex 15** (p.87) : quelles sont les rotations et les symétries axiales qui laissent globalement invariants a. un cercle 𝒞 de centre O ? b. une droite 𝒟 et un
  point A de 𝒟 ?
- **Ex 16** (p.88) : carré ABCD de centre O tel que (AB⃗, AD⃗)^ ≡ π/2 [2π], M un point de la droite (BD). P et Q les projetés orthogonaux de M sur (AB) et (AD) ; P' et
  Q' ses projetés orthogonaux respectivement sur (DC) et (BC). 1. M ≠ B. a. h l'homothétie de centre B telle que h(D) = M. Quelles sont les images par h des points A
  et C ? Déterminer (PM⃗, MQ'⃗)^. b. Montrer qu'il existe une unique rotation r telle que r(P) = M et r(M) = Q'. Donner les éléments caractéristiques de r. 2. a. Quelle
  est l'image de Q par r ? b. En déduire que pour tout point M de la droite (BD), la droite (MC) est perpendiculaire à la droite (PQ). 𝒟_M est la médiatrice de [PQ].
  3. a. Montrer qu'il existe une unique rotation r₁ telle que r₁(B) = A et r₁(A) = D. Donner les éléments caractéristiques de r₁. b. Quelle est l'image de P par r₁ ? c.
  En déduire que lorsque le point M varie sur la droite (BD), la droite 𝒟_M passe par un point fixe.
- **Ex 17** (p.88) : expression analytique d'une rotation. I. A un point, θ un réel, (A, i⃗, j⃗) un repère orthonormé direct, R la rotation de centre A et d'angle θ. M
  distinct de A, (ρ, α) les coordonnées polaires de M et M' son image par R. 1. Montrer que les coordonnées polaires de M' sont (ρ, α + θ). 2. (X, Y) et (X', Y') les
  coordonnées respectives de M et M' dans (A, i⃗, j⃗). a. Exprimer X et Y en fonction de ρ et α. b. Exprimer X' et Y' en fonction de ρ, α et θ. c. En déduire X' et Y' en
  fonction de X et Y. II. (O, i⃗, j⃗) un repère orthonormé direct, A(a, b), M(x, y) et M'(x', y'). 1. Exprimer x et y en fonction de X et Y. 2. Exprimer x' et y' en
  fonction de X' et Y'. 3. Exprimer x' et y' en fonction de x et y.

### Avec l'ordinateur (p.89) : billard circulaire

Chocs successifs M₀, M₁, M₂… d'une boule sur le bord d'un billard circulaire de centre O. « On admet le fait qu'on passe de n'importe quel impact au suivant par une
même rotation R de centre O. » θ est une mesure de l'angle de R. Avec CABRI : 1. Construire un cercle 𝒞 de centre O. 2. Créer M₀ et M₁ distincts sur 𝒞. 3. Marquer
l'angle M₀OM₁^ et déterminer sa mesure. 4. Avec l'outil « Rotation », créer M₂, M₃, M₄… images respectives par R de M₁, M₂, M₃… 5. Construire les segments reliant un
point à son image. 6. Déplacer M₀ sur 𝒞 et conjecturer des valeurs de θ pour lesquelles la trajectoire se referme en M₀ après avoir tourné une fois autour de O, puis au
bout de deux tours. 7. Montrer cette conjecture. 8. La réciproque est-elle vraie ?

### Math-culture (p.90) : les pavages

- « Le cristallographe et mathématicien russe Fedorov a montré en 1891, qu'il n'existe que 17 types de pavage du plan. Ces types sont classés suivant l'agencement des
  rotations et des symétries qu'on peut y trouver. Les arabes étaient de vrais précurseurs dans le domaine des pavages développant de merveilleux chefs d'œuvre pour
  décorer palais et mosquées. »
- Pavages réguliers : un seul polygone régulier est utilisé ; chaque sommet est entouré de 2n/(n − 2) polygones, possible seulement pour n ∈ {3, 4, 6}.
- Les centres de rotation et les axes de symétrie d'un pavage doivent être situés sur les bords des pavés.

### Notations et vocabulaire du manuel

- Rotation : **R_(O ; θ)** (O et θ en indice, séparés par un point-virgule) ; aussi R, R', r, r₁. « éléments caractéristiques » = centre et angle.
- « rotation directe » (angle α ∈ ]−π, π], α ≥ 0) / « rotation indirecte » (α < 0). Dans ce sens, on dit « rotation indirecte de centre B et d'angle 2π/3 » (p.71).
- « rotation réciproque » (pas de notation R⁻¹) ; « composée de f par g », g∘f ; « identité du plan » (pas de symbole).
- « isométrie », « conserve », « globalement invariant », « point invariant », « isométriques » (segments, cercles), « contact ».
- Symétries : S_(AB) ; « symétrie orthogonale » = « symétrie axiale ».

### Figures

- **F1 (p.71)** : ABC équilatéral : A en haut à droite, B à gauche, C en bas à droite (parcours A, B, C direct) ; D symétrique de A par rapport à (BC), en bas à gauche.
- **F2 (p.74)** : arcs concentriques de centre O ; A et A' sur le petit, B et B' sur le grand ; seconde figure avec trois arcs et les triangles ABC et A'B'C'.
- **F3 (p.75)** : AB⃗ et CD⃗ égaux, images A'B'⃗ et C'D'⃗ égales.
- **F4 (p.75)** : parallélogrammes OABE et OA'B'E' (OE⃗ = AB⃗, OE'⃗ = A'B'⃗), angle (OE⃗, OE'⃗) marqué θ.
- **F5 (p.78)** : cercle de centre O ; H et H' sur le cercle ; droites tangentes en H et H'.
- **F6 (p.78)** : carré ABCD (A à gauche, B en bas à droite, C en haut à droite, D en haut à gauche) ; P sur [BC] ; T sur (CD) au-delà de C ; N sur (BC) au-delà de B ; S sur
  (CD) au-delà de D ; angle droit en A.
- **F7 (p.82)** : cercle de diamètre [AB] horizontal (A à gauche), M sur l'arc supérieur, N sur [BM) au-delà de M.
- **F8 (p.86, ex. 1)** : pentagone dans le sens direct : A à droite, B en haut à droite, C en haut à gauche, D à gauche, E en bas.
- **F9 (p.86, ex. 2)** : triangle ABC, A en bas à gauche, B au-dessus, C en bas à droite ; A' au-dessus de C, B' à gauche de A' à peu près à la même hauteur.
- **F10 (p.86, ex. 5)** : carré ABCD (A bas gauche, B bas droite, C haut droite, D haut gauche) ; F à l'intérieur du carré ; G à l'extérieur à droite ; E du côté de A par
  rapport à (BD), en bas à gauche.
- **F11 (p.87, ex. 14)** : A en haut, B en bas à gauche, C en bas à droite ; milieux A', B', C'.
- **Billard (p.89)** : cercle, M₀ à droite, M₁ en haut, M₂ à gauche, M₃ en bas (noté « P3 » [sic]), M₄, M₅, M₆ ; angle M₀OM₁ marqué.

### Bornes de scope

✅ INCLUS : définition par longueur et angle orienté ; cas de l'identité et de la symétrie centrale ; réciproque ; conservation (produit scalaire, distances, milieux,
barycentre de deux points, angles orientés, alignement, parallélisme, orthogonalité, contact) ; image d'une droite, d'un segment, d'un cercle ; (AB⃗, A'B'⃗)^ ≡ θ ;
existence et unicité de la rotation qui transforme A en C et B en D ; construction du centre ; figures globalement invariantes ; composée de deux rotations **de même
centre** ; composée de deux symétries d'axes sécants sur un exemple (p.80-81) ; lieux de points ; expression analytique en exercice (ex. 17).

⛔ NON traité dans ce chapitre : composée de rotations de centres différents ; composée d'une rotation et d'une translation ; classification des isométries (déplacements,
antidéplacements) ; similitudes ; écriture complexe z' − ω = e^{iθ}(z − ω) ; notation R⁻¹.

### Lecture

- Pages vues en image : p.70 à 90, toutes, lisibles sans agrandissement.
- Erreurs imprimées :
  - p.78, § 3, activité 2, 2 : l'angle −π/2 ne convient pas si les carrés BCDE et ABFG sont construits à l'extérieur du triangle direct ABC (cas habituel) : alors
    (BC⃗, BE⃗)^ ≡ −π/2, donc C' = E et (FC') = (FE) n'est pas parallèle à (OB). Valeur juste dans ce cas : **angle π/2** (C' est alors le symétrique de E par rapport à B). Avec
    −π/2, l'énoncé n'est juste que pour des carrés construits de l'autre côté ((BC⃗, BE⃗)^ ≡ π/2). Aucune figure ne tranche : préciser l'orientation dans toute reprise.
  - p.84, situation 1 : « R transforme 𝒞 et 𝒞' » : lire « 𝒞 en 𝒞' ». p.87, ex. 13 : « le point M tel que AMN » : lire N. p.86, ex. 3 : « a » pour α.
  - Coquilles : p.72 « Monter qu'il existe » ; p.73 « et appelée » ; p.80 « d'angle de 0 » ; p.82 « tels (OB⃗… » ; p.89 « P3 ».
- p.73, encadré : l'énoncé tait les hypothèses (point distinct de son image, angle différent de 2kπ) ; elles sont dans l'activité 2 p.72.
- Aucun `[?]` restant.

## 2.17 Chapitre 17 : Nombres complexes (manuel 222344P00, tome 2, chapitre 5, p.91-108)

**Page de garde (p.91)** : « Nombres complexes », Chapitre 5. Citation : « Les mathématiques, science de l'éternel et de l'immuable,
sont la science de l'irréel. » (Renan).

Conventions de cette fiche : z̄ = conjugué de z (barre au-dessus) ; Re(z), Im(z) = les symboles gothiques ℜe(z), ℑm(z) du manuel ;
(u⃗, OM⃗)^ = une mesure de l'angle orienté.

Plan du cours : 1. Définition et propriétés (1.1 Définition et opérations sur les nombres complexes ; 1.2 Conjugué d'un nombre complexe ; 1.3
Equation z² = α, α ∈ ℝ) ; 2. Interprétation géométrique (2.1 Affixe d'un point - Affixe d'un vecteur ; 2.2 Module d'un nombre complexe ; 2.3
Propriétés du module d'un nombre complexe) ; 3. Argument d'un nombre complexe non nul (3.1 Définition ; 3.2 Ecriture trigonométrique d'un nombre
complexe non nul ; 3.3 Propriétés de l'argument d'un nombre complexe non nul). Pas de rubrique « exercices résolus ».

### Pour commencer (p.92)

- **Activité 1** (p.92) : 𝔽 l'ensemble des nombres de la forme a + b√2, où a et b sont deux entiers relatifs. x = a + b√2 et x' = a' + b'√2 deux
  éléments de 𝔽. 1. Montrer que x = x', si et seulement si, a = a' et b = b'. 2. Peut-on affirmer que x + x' et x.x' appartiennent à 𝔽 ?
- **Activité 2** (p.92) : repère orthonormé direct (O, u⃗, v⃗), 𝒞 le cercle trigonométrique de centre O. 1. Placer A, B et C de 𝒞 tels que
  (u⃗, OA⃗)^ ≡ 5π/6 [2π], (u⃗, OB⃗)^ ≡ −π/3 [2π] et (u⃗, OC⃗)^ ≡ 3π/4 [2π]. 2. Déterminer les coordonnées cartésiennes de A, B et C.
- **Activité 3** (p.92) : A(√3, 1) ; B(0, −1) ; C(2, −2) et D(−2, 2√3). 1. Déterminer les coordonnées polaires de chacun de ces points. 2. Placer
  ces points.

### Cours : activités

**1. Définition et propriétés**

**1.1 Définition et opérations sur les nombres complexes** (p.93-95)

- **Activité 1** (p.93) : (E₁) : x + 2 = 0 ; (E₂) : x² − 2 = 0 ; (E₃) : 2x² − 3x − 2 = 0 ; (E₄) : x² + 1 = 0. Résoudre chacune de ces équations
  dans ℕ, dans ℤ, dans ℚ et dans ℝ. « Soit a un réel strictement négatif. L'équation x² = a n'admet pas de solutions réelles. Par contre, elle admet
  des solutions dans un ensemble contenant ℝ, appelé ensemble des nombres complexes et noté ℂ. »
- **Activité 2** (p.94) : 1. z = 1 + 2i et z' = −3 + i. Déterminer l'écriture cartésienne de z + z' ; z − z' ; z × z' ; z + iz' ; z² − z'² ; −z³ ;
  (−z')². 2. z = a + ib et z' = a' + ib'. a. Vérifier que zz' = aa' + i(ab' + a'b) − bb'. b. En déduire Re(z × z') et Im(z × z').
- **Activité 3** (p.94) : 1. Calculer (1 + i)(1 − i), (1 + i)², (−1 + i)³. 2. a. Calculer i³, i⁴, i⁵, i⁶, i⁷ et i⁸. b. Calculer iⁿ, n ∈ ℕ. 3. Écriture
  cartésienne de −3 × i⁵⁸ et 6 × i²⁰⁰⁶. 4. Écriture cartésienne de (i − √3)³ et (−1 + i)⁴.
- **Activité 4** (p.94) : z = 1 − i et z' = −2 + i. 1. Calculer (1 − i)(1 + i) et en déduire que 1/(1 − i) = 1/2 + i/2. 2. Même procédé : écriture
  cartésienne de 1/z' ; 1/(z × z') ; 1/z² ; 1/z'². 3. z non nul, z = a + ib. a. Vérifier que 1/z = (a − ib)/(a² + b²). b. En déduire Re(1/z) et
  Im(1/z).
- **Activité 5** (p.95) : 1. Calculer (1 + i)(1 − i)⁻¹, (1 + i)⁻², (−1 + i)⁻³ et en déduire leur écriture cartésienne. 2. a. Écriture cartésienne de
  i⁻³, i⁻⁴, i⁻⁵, i⁻⁶, i⁻⁷ et i⁻⁸. b. Calculer i⁻ⁿ, n ∈ ℕ. 3. Écriture cartésienne de −3 × i⁻⁵² et 6 × i⁻³⁰⁰⁰. 4. Écriture cartésienne de (i − √3)⁻³
  et (−1 + i)⁻⁴.

**1.2 Conjugué d'un nombre complexe** (p.95)

- **Activité 1** (p.95) : déterminer les conjugués de 1 + 2i ; −√2 + 3i ; i ; i³. « On établit facilement les propriétés ci-dessous. »
- **Activité 2** (p.95) : déterminer les conjugués de (1 + i)²(−3 + 2i) ; 1/(2 − i) ; 2i/(1 + i) ; (5 − i)/(5 + i).

**1.3 Équation z² = α, α ∈ ℝ** (p.96)

- **Activité 1** (p.96) : 1. a. Factoriser z² + 1. b. En déduire les solutions dans ℂ de l'équation z² = −1. 2. Résoudre dans ℂ les équations z² = 2 et
  z² = −2.

**2. Interprétation géométrique**

**2.1 Affixe d'un point - Affixe d'un vecteur** (p.96-98)

- **Activité 1** (p.96) : 1. Placer le point M de coordonnées (Re(z), Im(z)) pour z = 2, z = −3i, z = 1 − 2i, z = 3 + i et z = −1 + 3i. 2. Déterminer
  E₁ = {M(Re(z), Im(z)) tels que Im(z) = 0} et E₂ = {M(Re(z), Im(z)) tels que Re(z) = 0}.
- **Activité 2** (p.97) : 1. Placer A, B, C, D et E d'affixes z_A = 2, z_B = −3i, z_C = 1 − 2i, z_D = 3 + i et z_E = −1 + 3i. 2. Placer A', B', C', D' et E'
  leurs symétriques respectifs par rapport à (O, u⃗). 3. Déterminer les affixes de A', B', C', D' et E'. Que remarque-t-on ?
- **Activité 3** (p.97) : à tout point M d'affixe z = x + iy on associe M' d'affixe z' = x² + y² − x + 2y + i(−2x + y + 1). 1. Déterminer l'ensemble des points
  M tels que z' = z̄'. 2. Déterminer l'ensemble des points M tels que z' = −z̄'.
- **Activité 4** (p.97) : figure F1 : A(3, 2), B(−3, 3), C(−1, −3), D(4, −1). 1. Déterminer les affixes z_A, z_B, z_C et z_D. 2. M le point tel que
  OM⃗ = AD⃗. Exprimer z_M à l'aide de z_A et z_D. 3. a. Montrer que BC⃗ = 2AD⃗. b. Vérifier que z_C − z_B = 2(z_D − z_A).

**2.2 Module d'un nombre complexe** (p.98-99)

- **Activité 1** (p.98) : M d'affixe z = a + ib. Exprimer la distance OM en fonction de a et b.
- **Activité 2** (p.98) : A, B, C et D d'affixes respectives −2 − i ; 2i ; −2i ; 2 + i. 1. Quelle est la nature du quadrilatère ABCD ? [sic : voir Lecture] 2.
  Déterminer BD, 2AC, AO.
- **Activité 3** (p.98-99) : z_A = 1 ; z_B = 3 + 2i ; z_C = 4 − i√3 et z_Ω = 3. 1. E l'ensemble des points M dont l'affixe z vérifie |z − 3| = 2. a. A, B et C
  sont-ils des points de E ? b. Déterminer E puis le tracer. 2. F l'ensemble des points M dont l'affixe z vérifie |z − 1| = |z − 3 − 2i|. Déterminer F puis le
  tracer.
- **Activité 4** (p.99) : E l'ensemble des points M d'affixes z telles que |z| = 3. 1. Déterminer E puis le tracer. 2. A(−3, −4). Déterminer les coordonnées du
  point M de E tel que la distance AM soit maximale.

**2.3 Propriétés du module d'un nombre complexe** (p.99-100)

- **Activité 1** (p.99) : M et N d'affixes z_M et z_N, S tel que OS⃗ = OM⃗ + ON⃗. 1. Déterminer une condition suffisante portant sur O, M et N pour que
  ‖OS⃗‖ = ‖OM⃗‖ + ‖ON⃗‖. 2. Montrer que pour tous nombres complexes z et z', |z + z'| ≤ |z| + |z'|.
- **Activité 2** (p.99) : z = a + ib et z' = a' + ib'. 1. Calculer le module de λz, λ ∈ ℝ. 2. Calculer le module de zz' et zⁿ, pour tout entier naturel non nul n.
  3. (imprimé « 2. » [sic]) z non nul : calculer le module de 1/z.
- **Activité 3** (p.100) : calculer les modules de 2(1 + i)² ; (−2 + 3i)(2 − i) ; i⁶ ; (−√2 + i)³/(√2 − i)⁴.

**3. Argument d'un nombre complexe non nul**

**3.1 Définition** (p.100)

- **Activité 1** (p.100) : 1. (a.) z_A = −2, z_B = 3i, z_C = 1 + i et z_D = √3 − i. Déterminer les coordonnées polaires de A, B, C et D. b. En déduire une nouvelle
  écriture de z_A, z_B, z_C et z_D. 2. M d'affixe non nulle z_M = a + ib, (r, θ) ses coordonnées polaires (figure F2). Montrer que z_M = r(cos θ + i sin θ).
- **Activité 2** (p.100) : 1. Déterminer l'ensemble des points M d'affixe non nul z tels que arg(z) ≡ 0 [2π] ; arg(z) ≡ π [2π] ; arg(z) ≡ π/2 [2π] ;
  arg(z) ≡ −π/2 [2π]. 2. Représenter E = {M(z) ∈ P / arg(z) ≡ 3π/4 [2π]} ; F = {M(z) ∈ P / arg(z) ≡ −π/3 [2π]}.

**3.2 Écriture trigonométrique d'un nombre complexe non nul** (p.100-101)

- **Activité 3** (p.101, numérotée 3 dans le manuel) : 1. Déterminer une écriture trigonométrique de z₁ = −1 + i ; z₂ = √3 − i ; z₃ = 1 + i√3 ; z₄ = 2 + 2i. 2. En
  déduire les coordonnées polaires de leurs images.

**3.3 Propriétés de l'argument d'un nombre complexe non nul** (p.101-102)

- **Activité 1** (p.101) : z = r(cos θ + i sin θ) et z' = r'(cos θ' + i sin θ') non nuls. 1. a. Déterminer l'écriture cartésienne de z × z'. b. Montrer que
  z × z' = rr'(cos(θ + θ') + i sin(θ + θ')). c. En déduire une écriture trigonométrique de z². 2. Déterminer une écriture trigonométrique de z/z'.
- **Activité 2** (p.102) : z_A = (√6 − i√2)/2 ; z_B = 1 − i et z_C = z_A/z_B. 1. Écriture trigonométrique de z_A et z_B. 2. Écriture trigonométrique de z_C. 3. En
  déduire les valeurs exactes de cos(π/12) et sin(π/12).
- **Activité 3** (p.102) : z_A = (√3 + i)/2. 1. Déterminer le module et un argument de z_A. 2. B l'image de A par la rotation de centre O et d'angle π/3. a.
  Déterminer z_B. b. Déterminer l'affixe du point B' symétrique de B par rapport à l'axe des abscisses. 3. C d'affixe z_C = z_A × z_B. Montrer que C est l'image de A
  par une rotation que l'on déterminera.

### Cours : résultats à retenir (VERBATIM)

> **Théorème et définition** (p.93 ; admis de fait, aucune démonstration) : « Il existe un ensemble appelé ensemble des nombres complexes, noté ℂ, vérifiant les
> propriétés suivantes : 1. L'ensemble ℂ contient l'ensemble des nombres réels ℝ. 2. Il existe dans ℂ un élément noté i tel que i² = −1. 3. L'ensemble ℂ est muni
> d'une addition et d'une multiplication, qui vérifient les mêmes propriétés que l'addition et la multiplication dans ℝ. 4. Tout élément z de ℂ s'écrit de façon
> unique sous la forme a + ib, où a et b sont deux réels. »

> **Vocabulaire et notation** (p.93) : « L'écriture z = a + ib est appelée écriture cartésienne ou algébrique du nombre complexe z. Le réel a est appelé la partie
> réelle de z et est noté ℜe(z). Le réel b est appelé la partie imaginaire de z et est noté ℑm(z). Le nombre complexe z est appelé imaginaire pur si ℜe(z) = 0 et
> ℑm(z) ≠ 0. »

> **Conséquences** (p.93) : « Soit z = a + ib et z' = a' + ib' deux nombres complexes tels que a, b, a', b' appartiennent à ℝ. Alors • z = z', si et seulement si,
> a = a' et b = b'. • z = 0, si et seulement si, a = 0 et b = 0. • b = 0, si et seulement si, z appartient à ℝ. »

> **Propriété** (p.94) : « Soit z = a + ib et z' = a' + ib' deux nombres complexes tels que a, b, a', b' appartiennent à ℝ. • ℜe(z + z') = ℜe(z) + ℜe(z') et
> ℑm(z + z') = ℑm(z) + ℑm(z'). • ℜe(−z) = −ℜe(z) et ℑm(−z) = −ℑm(z). • ℜe(z × z') = aa' − bb' et ℑm(z × z') = ab' + a'b. »

> **Propriété** (p.95) : « Soit z un nombre complexe non nul tel que z = a + ib, a, b appartenant à ℝ* [sic : ℝ]. Alors ℜe(1/z) = a/(a² + b²) et
> ℑm(1/z) = −b/(a² + b²). » (activité 4 p.94)

> **Définition** (p.95) : « Soit z un nombre complexe tel que z = a + ib, a, b appartenant à ℝ. On appelle conjugué de z et on note z̄ le nombre complexe z̄ = a − ib. »

> **Propriétés** (p.95, « On établit facilement les propriétés ci-dessous ») : « • Pour tous nombres complexes z et z' et tout entier naturel non nul n, on a
> conj(z + z') = z̄ + z̄' ; conj(zz') = z̄ × z̄' ; conj(zⁿ) = z̄ⁿ. • Pour tout nombre complexe non nul z et tout entier naturel n, on a conj(1/z) = 1/z̄ ;
> conj(1/zⁿ) = 1/z̄ⁿ. • z = −z̄ **[sic, faux : z = z̄]**, si et seulement si, z est réel. • z = −z̄, si et seulement si, z est imaginaire. » (« conj » remplace ici la
> grande barre du manuel)

> **Théorème** (p.96) : « Pour tout réel α non nul, l'équation z² = α admet exactement deux solutions dans ℂ. Si α > 0, les solutions dans ℂ de l'équation z² = α sont
> √α et −√α. Si α < 0, les solutions dans ℂ de l'équation z² = α sont i√|α| et −i√|α|. »

> **Théorème** (p.96) : « Le plan est muni d'un repère orthonormé direct (O, u⃗, v⃗). A tout nombre complexe z = a + ib tel que a et b appartiennent à ℝ, on associe un
> unique point M(a, b) du plan P. A tout point M(a, b) du plan P, on associe un unique nombre complexe z = a + ib tel que a et b appartiennent à ℝ. »

> **Vocabulaire et notation** (p.96) : « Le plan est muni d'un repère orthonormé direct. 1. Le nombre complexe z = a + ib tel que a et b appartiennent à ℝ est appelé
> l'affixe du point M(a, b) et est noté Aff(M). Le point M de coordonnées (a, b) est appelé l'image du nombre complexe z = a + ib et est noté M(z). 2. Le plan muni d'un
> repère orthonormé direct est appelé plan complexe. »

> **Propriété** (p.97) : « Le plan est muni d'un repère orthonormé direct (O, u⃗, v⃗). Soit z un nombre complexe d'image M. Alors l'image de z̄ est le symétrique de M par
> rapport à l'axe (O, u⃗). »

> **Définition** (p.97) : « Le plan est muni d'un repère orthonormé direct (O, u⃗, v⃗). Soit M et N deux points d'affixes respectives z_M et z_N. Le nombre complexe
> z_N − z_M est appelé l'affixe du vecteur MN⃗ et est noté Aff(MN⃗). »

> **Propriété** (p.98) : « Le plan est muni d'un repère orthonormé direct (O, u⃗, v⃗). Pour tous vecteurs u⃗ et v⃗ et pour tous réels α et β,
> Aff(α.u⃗ + β.v⃗) = α × Aff(u⃗) + β × Aff(v⃗). »

> **Définition** (p.98) : « Le plan est muni d'un repère orthonormé direct (O, u⃗, v⃗). Soit z un nombre complexe d'image M. On appelle module de z, le réel positif noté |z|
> et défini par |z| = OM. »

> **Propriétés** (p.98) : « • Pour tout nombre complexe z, |z| = 0, si et seulement si, z = 0. • Pour tous points M et N du plan complexe d'affixes respectives z_M et z_N,
> |z_N − z_M| = MN. »

> **Propriété** (p.99) : « Pour tous nombres complexes z et z' et tout réel λ, |z + z'| ≤ |z| + |z'| et |λz| = |λ||z|. »

> **Propriétés** (p.99) : « • Pour tous nombres complexes z et z' et tout entier naturel non nul n, on a |zz'| = |z||z'| ; |zⁿ| = |z|ⁿ et zz̄ = |z|². • Pour tout nombre
> complexe non nul z et tout entier naturel n, on a |1/z| = 1/|z| ; |1/zⁿ| = 1/|z|ⁿ. » (activité 2 p.99)

> **Définition** (p.100) : « Le plan est muni d'un repère orthonormé direct (O, u⃗, v⃗). Soit z un nombre complexe non nul et M son image. On appelle argument de z et on note
> arg(z), toute mesure de l'angle orienté (u⃗, OM⃗). »

> **Théorème** (p.101 ; « découle de la définition d'un argument et du module d'un nombre complexe, ainsi que des coordonnées polaires d'un point du plan orienté » p.100) :
> « Soit z un nombre complexe non nul et θ appartient à ℝ. Si arg(z) ≡ θ [2π], alors z = |z|(cosθ + i sinθ). Réciproquement, si z = r(cosθ + i sinθ), r > 0, alors r = |z| et
> arg(z) ≡ θ [2π]. »

> **Vocabulaire** (p.101) : « Le plan est muni d'un repère orthonormé direct (O, i⃗, j⃗). L'écriture z = r(cosθ + i sinθ), r > 0 et θ ∈ ℝ est appelée écriture trigonométrique
> de z. La forme polaire de z est la donnée des coordonnées polaires de son image M, c'est à dire la donnée de |z| et de la mesure principale de (i⃗, OM⃗). »

> **Propriété** (p.101) : « Soit z et z' deux nombres complexes non nuls d'écriture trigonométriques [sic] z = r(cosθ + i sinθ) et z' = r'(cosθ' + i sinθ').
> • z × z' = rr'(cos(θ + θ') + i sin(θ + θ')). • z² = r²(cos(2θ) + i sin(2θ)). • z/z' = (r/r')(cos(θ − θ') + i sin(θ − θ')). » (activité 1 p.101)

### Exercices résolus

Aucun exercice résolu dans ce chapitre.

### Mobiliser ses compétences (p.103) : Entiers de Gauss

« On appelle ensemble des entiers de Gauss, l'ensemble G des nombres complexes dont la partie réelle et la partie imaginaire sont deux entiers relatifs. Pour tout α appartenant à
G, on note n(α) = |α|². »

1. Vérifier que pour tout α appartenant à G, n(α) appartient à ℕ.
2. Résoudre dans G les équations : a. n(α) = 1 ; b. n(α) = 2 ; c. n(α) = 3.
   « Soit α et β deux éléments de G tels que β ≠ 0. On dit que β est un diviseur de α dans G, ou que α est un multiple de β dans G, lorsque α/β appartient à G. »
3. a. Montrer que si β divise α dans G, alors n(β) divise n(α) dans ℕ. b. Étudier la réciproque en considérant α = 5 + 3i et β = 4 + i.
4. Déterminer tous les diviseurs dans G de chacun des nombres complexes 1, 1 + i et 1 − 2i.

(Portrait légendé « Carl Friedrich Gauss ».)

### QCM (p.104) : « Cocher la réponse exacte. »

1. z = −3i + 2 et z' = 1 + i. Alors Im(z/z') = ☐ −3 ☐ −5/2 ☐ 2. *(Complément du lecteur : −5/2 ; z/z' = −1/2 − (5/2)i.)*
2. A le point d'affixe z = √3 − i. Alors OA = ☐ 2 ☐ √3 − 1 ☐ √3 + 1. *(Complément du lecteur : 2.)*
3. M d'affixe z tel que (u⃗, OM⃗)^ ≡ π/3 [2π]. Alors un argument de −3z est ☐ −π ☐ −2π/3 ☐ −π/3. *(Complément du lecteur : −2π/3.)*
4. A le point d'affixe 1 + i et M un point de la demi droite [AO) d'affixe z_M ≠ 0. Alors ☐ arg(z_M) ≡ −π/2 [2π] ☐ arg(z_M) ≡ −3π/4 [2π] ☐ arg(z_M) ≡ π/4 [2π].
   *(Complément du lecteur : question défectueuse. [AO) a pour origine A et passe par O : si M est entre A et O (ou en A), arg(z_M) ≡ π/4 ; si M est au-delà de O,
   arg(z_M) ≡ −3π/4. Avec la demi-droite [OA), la réponse serait π/4. Ne pas reprendre tel quel.)*
5. z_A = 1 + 2i et z_B = −2 − 4i. Alors ☐ (OA⃗, OB⃗)^ ≡ 0 [2π] ☐ (OA⃗, OB⃗)^ ≡ π/2 [2π] ☐ (OA⃗, OB⃗)^ ≡ π [2π].
   *(Complément du lecteur : π ; z_B = −2z_A.)*

### Vrai ou faux (p.104) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Soit a et b deux nombres complexes. Si z = a + ib alors a = Re(z) et b = Im(z). *(Complément du lecteur : faux ; il faut a et b réels, ex. a = i, b = 0.)*
2. Pour tous nombres complexes z et z', |z| = |z'|, si et seulement si, z = z' ou z = −z'. *(Complément du lecteur : faux ; |1| = |i|.)*
3. Si M est un point du cercle trigonométrique d'affixe z alors le point M' d'affixe z² appartient au cercle trigonométrique. *(Complément du lecteur : vrai ;
   |z²| = |z|² = 1.)*
4. Pour tout nombre complexe z non nul, les points d'affixes z et 1/z n'appartiennent pas à un même cercle. *(Complément du lecteur : faux ; si |z| = 1, ils sont tous deux
   sur le cercle trigonométrique.)*
5. Pour tout nombre complexe z non nul, arg(z²) est congru à (arg(z))² modulo 2π. *(Complément du lecteur : faux ; arg(z²) ≡ 2 arg(z), ex. z = i.)*

### Exercices et problèmes (p.105-106)

Le plan est muni d'un repère orthonormé direct (O, u⃗, v⃗) dès qu'il est question de points.

- **Ex 1** (p.105) : écriture cartésienne de (1 − i)(1 − 2i) ; (2 − i)² − (3 − 2i)(3 + 2i) ; (5 − i)/(2i) ; 2/(3i) − 3/(1 − i).
- **Ex 2** (p.105) : z = 1 − 3i et z' = −3 + 2i. Écriture cartésienne de 1. Z₁ = z × z' ; Z₂ = z² × z' ; Z₃ = (z − 2)/(z' + i). 2. Z₄ = z̄ × z' ; Z₅ = z² × z̄' ;
  Z₆ = (z − 2)/(z̄' + i).
- **Ex 3** (p.105) : 1. Résoudre dans ℂ : z² + 3 = 0 ; z² − 3z = 3(1 − z) − 6 ; z³ − 1 = z − 1. 2. a. Vérifier que z² − 2z + 4 = (z − 1)² + 3. b. Résoudre dans ℂ
  l'équation z² − 2z + 4 = 0.
- **Ex 4** (p.105) : z_A = −1 + i, z_B = −√2 i + √2. 1. Placer A et B. 2. Montrer que O, A et B sont alignés.
- **Ex 5** (p.105) : M d'affixe z. 1. M' d'affixe z + 2i. Montrer que M' est l'image de M par une translation que l'on déterminera. 2. M'' d'affixe −3z. Montrer que M'' est
  l'image de M par une homothétie que l'on déterminera.
- **Ex 6** (p.105) : z_A = 1 + i, z_B = 3 + i et z_C = 1 − 2i. 1. a. Calculer |z_A − z_B|, |z_A − z_C| et |z_B − z_C|. b. En déduire la nature du triangle ABC. 2. I le centre
  du cercle circonscrit au triangle ABC. Déterminer l'écriture algébrique de z_I.
- **Ex 7** (p.105) : a un réel non nul et j = (−1 + i√3)/2. A, B et C d'affixes respectives a, aj et aj². Montrer que A, B et C sont les sommets d'un triangle équilatéral
  (figure F3, cas a = 1).
- **Ex 8** (p.105) : ensemble des points M d'affixe z : a. |z − 3| = 2 ; b. |z − i| = 1 ; c. |z − i + 1| = 3 ; d. |z − 2 + i| = |z − 1| ; e. |z − 2i + 1| = |z + i|.
- **Ex 9** (p.105) : ensemble des points M d'affixe z tels que |(1 + i)z| = 3.
- **Ex 10** (p.105) : A d'affixe 1 + i et w⃗ le vecteur d'affixe 1 + 2i ; M d'affixe z. Déterminer une condition nécessaire et suffisante portant sur z pour que : a. M appartient
  à la droite D passant par A et de vecteur directeur w⃗ ; b. M appartient à la droite D' passant par A et de vecteur normal w⃗ ; c. M appartient à l'intersection de l'axe des
  abscisses avec la droite D ; d. M appartient à la tangente en A au cercle 𝒞 de centre O et de rayon √2.
- **Ex 11** (p.106) : A, B, C, D et E cinq points du plan (figure F4). L'affixe de l'un des points est l'inverse de celle de A. Quel est ce point ?
- **Ex 12** (p.106) : écriture trigonométrique de (2i + 2√3)/(4 + 4i) ; (1 + i)²/(1 − i)³ ; (i/(1 − i))²⁰⁰⁶ ; −2(−1 + i√3)¹⁰⁰⁰⁰⁰ ; cos(π/21) − i sin(π/21) ;
  sin(2π/11) + i cos(2π/11) ; 1 − i tan(π/15).
- **Ex 13** (p.106) : 𝒞 le cercle de centre O et de rayon 2, A le point de 𝒞 tel que (u⃗, OA⃗)^ ≡ 3π/4 [2π], z son affixe. 1. Figure et points B, C et D d'affixes respectives
  iz, i²z et i³z. 2. Écriture trigonométrique des affixes de A, B, C et D. 3. Quelle est la nature du quadrilatère ABCD ?
- **Ex 14** (p.106) : z_M = i − √3, z_N = iz_M et z_P = z_M/z_N. 1. Déterminer un argument de chacun de ces nombres. 2. Déterminer et tracer l'ensemble des points H d'affixes z
  telles que a. arg(z) ≡ arg(z_M) [2π] ; b. arg(z) ≡ arg(z_N) [2π] ; c. arg(z) ≡ arg(z_P) [2π].
- **Ex 15** (p.106) : M est un point d'affixe z (figure F5). Construire le point M' d'affixe z' : a. z' = z − 3i ; b. z' = −2z + 1 ; c. z' = iz.
- **Ex 16** (p.106) : z_A = 1 + i√3, z_B = 3 + i√3, z_C = 4, z_D = 3 − i√3 et z_E = 1 − i√3. 1. a. Écriture trigonométrique de z_A, z_B, z_C, z_D et z_E. b. Représenter les
  points. c. Montrer que D et E sont les images respectives de B et A par la symétrie d'axe (O, u⃗). 2. Déterminer l'aire du polygone OABCDE.
- **Ex 17** (p.106) : O, A et B trois points distincts du plan orienté dans le sens direct tels que (OA⃗, OB⃗)^ ≡ π/3 [2π] et OB = OA = 1. Carrés OPQA et OBRS tels que
  (OA⃗, OP⃗)^ ≡ −π/2 [2π], (OB⃗, OS⃗)^ ≡ π/2 [2π]. 1. Faire une figure. 2. On munit le plan du repère orthonormé direct (O, OA⃗, OC⃗) (C n'est pas défini [sic]). (a.) Écritures
  cartésiennes des affixes de O, A, C, B, Q, P et S. b. Écriture trigonométrique de l'affixe du point R. 3. Déterminer la position relative des droites (PB) et (QR).

### Avec l'ordinateur (p.107)

Illustrer le produit et le quotient de deux nombres complexes avec cabri (coordonnées polaires en radian). 1. Placer M₁ et M₂ d'affixes z₁ et z₂. 2. Afficher leurs coordonnées
polaires. 3. Construire le point N de la demi-droite [O, u⃗) tel que ON = OM₁ × OM₂. 4. Calculer la somme θ₁ + θ₂ des arguments de z₁ et z₂. 5. Avec l'outil « Rotation »,
déterminer l'image M₃ de N par la rotation de centre O et d'angle θ₁ + θ₂ : M₃ est d'affixe z₁ × z₂. Utiliser ce procédé pour construire le point d'affixe z₁/z₂.

### Math-culture (p.108)

- Au 16ᵉ siècle, Jérome [sic] Cardan « osait utiliser la racine carrée de −a, alors que a était positif ». Le manuel attribue à Gauss une définition précise des nombres complexes
  (l'épithète est de lui, à la place d'« imaginaire »), l'écriture a + bi, leur représentation géométrique « (dont la paternité revient à Argand et l'étude des fonctions analytiques
  d'une variable complexe.) ».
- Gaston Julia : itérer f(z) = z² + c, c constante complexe ; suite de points M_n d'affixes z_{n+1} = z_n² + c. Pour certaines valeurs initiales le point reste à distance finie ;
  l'ensemble des points de départ est « appelé de Julia » [sic]. Images : ensemble de Julia pour c ≈ 0,577 + 0,478i ; ensemble de Mandelbrot. (L'ensemble de départ est imprimé
  « X » [sic : ℂ].)

### Notations et vocabulaire du manuel

- ℂ ; i ; z = a + ib : « écriture cartésienne ou algébrique » ; ℜe(z), ℑm(z) en lettres gothiques ; z̄.
- « imaginaire pur » : Re(z) = 0 **et Im(z) ≠ 0** (0 n'est pas imaginaire pur ici) ; « imaginaire » seul dans la propriété p.95.
- Plan complexe, repère (O, u⃗, v⃗) ; « affixe » Aff(M), Aff(MN⃗), z_M ; « image » M(z). Affixe est tantôt féminin, tantôt masculin (« affixe non nul z »).
- |z| module ; arg(z) ≡ θ [2π] ; « écriture trigonométrique » r(cosθ + i sinθ), r > 0 ; « forme polaire » = (|z|, mesure principale).
- Ensembles de points : E = {M(z) ∈ P / …}.

### Figures

- **F1 (p.97)** : quadrillage unité, A(3, 2), B(−3, 3), C(−1, −3), D(4, −1).
- **F2 (p.100)** : M dans le deuxième quadrant, projeté en a (négatif) et b, angle θ.
- **F3 (p.105, ex. 7)** : cercle trigonométrique, A(1, 0), B(−1/2, √3/2), C(−1/2, −√3/2), triangle ABC, rayons [OB] et [OC].
- **F4 (p.106, ex. 11)** : cercle trigonométrique ; A à l'extérieur, premier quadrant ; D à l'extérieur, quatrième quadrant, symétrique de A par rapport à l'axe des abscisses ; B à
  l'intérieur, quatrième quadrant ; C à l'intérieur, troisième quadrant ; E à l'intérieur, deuxième quadrant. *(Complément du lecteur : réponse B.)*
- **F5 (p.106, ex. 15)** : M dans le quatrième quadrant, environ 2,3u⃗ − v⃗ (mesuré sur la figure).
- **p.107** : M₁ dans le quatrième quadrant, M₂ et M₃ dans le premier, N sur l'axe des abscisses.

### Bornes de scope

✅ INCLUS : construction axiomatique de ℂ ; calcul algébrique, puissances de i, inverse, quotient ; conjugué ; équation z² = α, α réel (et équations qui s'y ramènent par forme
canonique, ex. 3) ; affixe d'un point, d'un vecteur ; module, distance, inégalité triangulaire, |zz'|, |zⁿ| ; ensembles de points |z − a| = r et |z − a| = |z − b| ; argument ; écriture
trigonométrique ; produit, carré, quotient sous forme trigonométrique ; rotation de centre O illustrée (p.102).

⛔ NON traité dans ce chapitre : notation exponentielle e^{iθ} ; formule de Moivre énoncée pour n quelconque (seul z² est encadré ; l'ex. 12 demande pourtant des puissances 2006 et
100000) ; propriétés encadrées de arg (arg(zz'), arg(z/z'), arg(1/z), arg(z̄), arg(zⁿ)) sous forme de congruences ; interprétation de arg((z_D − z_C)/(z_B − z_A)) comme angle orienté ;
équations du second degré à coefficients complexes, racines carrées d'un complexe non réel, racines n-ièmes ; écriture complexe des transformations comme résultat de cours.

### Lecture

- Pages vues en image : p.91 à 108, toutes. Agrandissements : p.95 (propriétés), p.104 (QCM 4), p.105 (ex. 2), p.106 (ex. 12), p.108.
- Erreurs imprimées :
  - p.95, propriétés du conjugué : « z = −z̄, si et seulement si, z est réel » ; valeur juste : **z = z̄**. La ligne suivante (z = −z̄, imaginaire) est juste si l'on compte 0
    parmi les « imaginaires ».
  - p.95, propriété de 1/z : « a, b appartenant à ℝ* » ; il suffit de a, b réels non tous deux nuls.
  - p.104, QCM 4 : demi-droite [AO), réponse indéterminée (voir plus haut).
  - p.98, activité 2 : avec A(−2 − i), B(2i), C(−2i), D(2 + i), on a AB⃗ = CD⃗ : le parallélogramme est **ABDC**, et ABCD est croisé. L'ordre des lettres est sans doute mal imprimé.
  - p.106, ex. 17 : point C non défini ; lire C tel que (OA⃗, OC⃗)^ ≡ π/2 [2π] et OC = 1 (affixe i). La question 2 a. n'est pas numérotée. Avec ces données, (PB) et (QR) sont sécantes
    (elles font un angle de π/4), ni parallèles ni perpendiculaires.
  - Coquilles : p.99 activité 2 (deux « 2. ») ; p.100 activité 1 (« a. » absent) ; p.101 « d'écriture trigonométriques » ; p.104 « othonormé » ; p.108 « Jérome », « l'ensemble X ».
- p.98, propriété : u⃗ et v⃗ désignent à la fois les vecteurs du repère et deux vecteurs quelconques ; renommer dans une reprise.
- Aucun `[?]` restant.

## 2.18 Chapitre 18 : Dénombrement (manuel 222344P00, tome 2, chapitre 6, p.109-125)

**Page de garde (p.109)** : « Dénombrement », Chapitre 6. Citation : « La mathématique est une science dangereuse : elle dévoile les supercheries et les
erreurs de calcul. » (Galilée).

Conventions de cette fiche : C(n, p) = le symbole C du manuel avec n en indice et p en exposant ; A(n, p) = le symbole A avec n en indice et p en exposant ; A̅ =
complémentaire de A.

Plan du cours : 1. Cardinal d'un ensemble fini ; 2. Produit cartésien d'ensembles finis ; 3. Permutations ; 4. Arrangements ; 5. Combinaisons ; 6. Binôme de Newton.
Pas de rubrique « exercices résolus ». Dans ce chapitre, le QCM (p.120) précède « Mobiliser ses compétences » (p.121).

### Pour commencer (p.110)

- **Activité 1** (p.110) : tableau à 4 cases alignées, numérotées de 1 à 4, de couleurs distinctes : bleue, jaune, rouge, verte. 1. Donner un tableau vérifiant : la case 1 est
  verte et la case 4 est rouge. 2. Donner un tableau vérifiant : la case 2 est à côté de la case rouge et la case 4 est verte. 3. Donner un tableau vérifiant : la case 3 est
  jaune et la case 4 est bleue ; si la case 1 est verte alors la case 2 est rouge.
- **Activité 2** (p.110) : ensemble de 10 boules dont chacune est soit noire soit blanche, soit pleine soit creuse. X est une partie de 3 boules parmi ces 10 telle que : il existe au
  moins une boule blanche et creuse ; si X contient une boule pleine alors celle-ci est noire. Donner un ensemble X vérifiant de plus : 1. X contient 3 boules creuses. 2. X contient une
  boule noire et creuse. 3. X contient 3 boules pleines. 4. X contient au moins deux boules pleines. *(Complément du lecteur : la question 3 est impossible, puisque X
  contient au moins une boule creuse.)*

### Cours : activités

**1. Cardinal d'un ensemble fini** (p.111-112)

- **Activité 1** (p.111) : 1. Déterminer le nombre d'éléments de l'ensemble des entiers naturels pairs et inférieurs à 100. 2. Même question pour les entiers naturels impairs et
  inférieurs à 100.
- **Activité 2** (p.111) : C l'ensemble des diviseurs de 15, D celui des diviseurs de 8 et E celui des diviseurs de 12. 1. Déterminer card(C ∩ D) ; card(E ∩ D) ; card(C ∩ E). 2. Déterminer
  card(C ∪ D) ; card(E ∪ D) ; card(C ∪ E).
- **Activité 3** (p.111) : 1. Déterminer l'ensemble E des diviseurs de 42. 2. Déterminer l'ensemble A des éléments de E qui sont impairs. 3. Déterminer l'ensemble A̅ des éléments de E
  qui n'appartiennent pas à A.
- **Activité 4** (p.111-112) : E l'ensemble des entiers n tels que 1 ≤ n ≤ 100 ; pour tout entier naturel a, M(a) = {n ∈ E tel que n est un multiple de a}. 1. a. Calculer card M(2),
  card M(5) et card M(10). b. En déduire le nombre d'éléments de E qui sont divisibles par 2 et non par 5. c. Calculer le nombre d'éléments de E qui sont divisibles soit par 2, soit par
  5. 3. [sic, pas de 2.] Calculer card M(3), card M(7) et card(M(3) ∪ M(7)). 4. Calculer card(M(6) ∪ M(25)).
- **Activité 5** (p.112) : E = {(1, 1) ; (1, 2) ; (1, 3) ; (2, 3)}, A = {(1, 2)}, B = {(1, 1) ; (1, 3)}, A et B parties de E. Déterminer le cardinal des ensembles A̅, A ∪ B,
  A ∩ B̅ ; A̅ ∪ B̅.

**2. Produit cartésien d'ensembles finis** (p.112-114)

- **Activité 1** (p.112) : E l'ensemble des entiers naturels non nuls, inférieurs ou égaux à 6 et F l'ensemble des entiers négatifs non nuls supérieurs ou égaux à −6. Déterminer le
  cardinal de E × F.
- **Activité 2** (p.112) : un centre culturel propose un abonnement pour deux activités, une le samedi et une le dimanche. En 2003 : samedi théâtre, musique et sport ({T, M, S}) ;
  dimanche cinéma et peinture ({C, P}). Un abonnement est un couple (a, b), a activité du samedi, b activité du dimanche. 1. Compléter le tableau à double entrée (seule la case (T, C)
  est remplie). 2. Combien a-t-on d'abonnements possibles ? 3. En 2005, 5 activités le samedi et 6 le dimanche : combien d'abonnements possibles ?
- **Activité 3** (p.112-113) : on lance une pièce de monnaie, pile (P) ou face (F). 1. Deux lancers, issue (a, b), a et b dans {F, P}. a. Combien d'issues possibles ? b. Déterminer les
  issues où figure une seule fois face ; combien ? c. Une seule fois pile ; combien ? d. Aucune fois pile ; combien ? 2. Trois lancers, issue (a, b, c). a. Compléter l'arbre de choix
  (figure F1). b. Combien d'issues possibles ? c. Dans combien d'issues figure une seule fois face ? d. Trois fois pile ? e. Aucune fois face ?
- **Activité 4** (p.113) : urne de trois boules portant les lettres A, I et L. On tire une boule, on note la lettre, on la remet. 1. Trois fois : combien de triplets possibles ? 2. Dix
  fois : combien de dix-uplets possibles ?
- **Activité 5** (p.113) : un « bit » vaut 0 ou 1, un « octet » est une succession de huit bits (exemple : 00011001). 1. Combien d'octets possibles ? 2. Commençant par 1 ? 3. Commençant
  par 0 ? 4. Commençant par 00 ?
- **Activité 6** (p.113) : une commode contient trois tiroirs. On y range des objets distincts ; chaque tiroir peut ne pas contenir d'objet ou en contenir un ou plusieurs. Nombre de
  rangements possibles pour 1. deux objets ; 2. trois objets ; 3. vingt objets.
- **Activité 7** (p.114) : code d'accès composé d'une lettre suivie de trois chiffres ; clavier : lettres A, B et C, chiffres 1 à 9. 1. Combien de codes peut-on proposer ? 2. Commençant
  par la lettre A ? 3. Commençant par B9 ? 4. Comportant trois chiffres distincts ?

**3. Permutations** (p.114)

- **Activité 1** (p.114) : « On appelle anagramme du mot MAI tout mot (ayant un sens ou non) formé des trois lettres M, A et I. » 1. Combien y a-t-il d'anagrammes du mot MAI ? 2. Du mot
  NATUREL ?
- **Activité 2** (p.114) : huit personnes choisissent un nombre compris entre 1 et 8. Combien y a-t-il de choix distincts possibles ?
- **Activité 3** (p.114) : on dispose d'un mot de n lettres distinctes. Combien y a-t-il d'anagrammes possibles ?
- **Activité 4** (p.114) : 1. Calculer 4! ; 5! ; 6! ; 7! ; 8!. 2. Calculer 5!/3! ; 5!/8! ; 125!/123! ; 104!/99!. 3. n ≥ 3. Simplifier n!/(n − 1)!, (n + 1)!/(n − 1)! et (n − 2)!/n!.

**4. Arrangements** (p.115-116)

- **Activité 1** (p.115) : former des mots à deux lettres distinctes, avec A, B, C, D, E et F. À l'aide d'un arbre de choix, déterminer le nombre de mots possibles.
- **Activité 2** (p.115) : parking de dix places libres numérotées de 1 à 10. De combien de façons peut-on garer 1. une voiture ? 2. deux voitures ? 3. trois ? 4. neuf ? 5. dix ?
- **Activité 3** (p.115) : E de cardinal n, 1 ≤ p ≤ n. 1. Montrer que le nombre d'arrangements de p éléments de E est égal au produit n × (n − 1) × … × (n − p + 1). 2. En déduire que
  ce produit est égal à n!/(n − p)!.
- **Activité 4** (p.115) : association de 50 membres ; bureau de quatre membres (un président, un vice-président, un secrétaire et un trésorier). Combien de bureaux possibles ?
- **Activité 5** (p.115) : sac de six jetons numérotés de 10 à 15. On tire successivement trois jetons, sans les remettre dans le sac. Nombre de tirages possibles ?
- **Activité 6** (p.116) : 1. E a quatre éléments et F trois éléments : dénombrer les applications injectives de E vers F. 2. E a quatre éléments et F dix. 3. E a p éléments et F n
  éléments, n ≥ p.

**5. Combinaisons** (p.116-119)

- **Activité 1** (p.116) : E = {a, b, c, d}. 1. Dénombrer les parties de E à un élément, à trois éléments, à quatre éléments. 2. « On convient que la seule partie de E à zéro élément est la
  partie vide et on note P(E) l'ensemble de toutes les parties de E. » Déterminer card(P(E)). (Les parties à deux éléments ne sont pas demandées à la question 1.)
- **Activité 2** (p.116) : une association culturelle propose six activités diverses. De combien de façons différentes un adhérent peut-il choisir ses activités ?
- **Activité 3** (p.116) : n entier naturel. 1. Vérifier que C(0, 0) = 1 et que C(n, 0) = 1. On suppose n ≥ 1. 2. Vérifier que C(n, 1) = n et C(n, n) = 1. 3. Montrer que C(n, n − 1) = n.
- **Activité 4** (p.117) : 1. On veut écrire un mot de dix lettres avec trois fois la lettre a et sept fois la lettre b (bande de dix cases). « On commence par mettre les a, en choisissant
  trois cases parmi les dix. On place ensuite les b. Le nombre de mots est donc C(10, 3). » Qu'obtient-on en commençant par mettre les b ? 2. E de cardinal n, 0 ≤ p ≤ n. a. Vérifier que
  choisir une partie à p éléments de E revient à choisir une partie à n − p éléments. b. En déduire que C(n, n − p) = C(n, p).
- **Activité 5** (p.117) : loto, six nombres distincts tirés parmi les entiers compris entre 1 et 49 ; « résultat » = l'ensemble des six nombres tirés. 1. « On appelle tirage un arrangement
  de six nombres parmi les quarante neuf nombres. » Combien de tirages ? 2. On a effectué le tirage 21, 10, 7, 43, 2, 29. Combien de permutations de l'ensemble de ces six nombres ? 3.
  Combien de tirages conduisent au même ensemble de nombres tirés ?
- **Activité 6** (p.117) : n ≥ 1 et 0 ≤ p ≤ n. Montrer que C(n, p) = A(n, p)/p!.
- **Activité 7** (p.117) : urne de trois boules blanches et cinq noires ; on tire simultanément quatre boules. 1. Combien de tirages possibles ? Combien contiennent 2. une seule boule
  blanche ? 3. deux blanches ? 4. trois blanches ? 5. quatre blanches ? 6. au moins une blanche ? 7. quatre noires ? 8. deux noires ?
- **Activité 8** (p.118) : 1 ≤ p ≤ n − 1. 1. E de cardinal n et e un élément de E. a. Dénombrer les parties à p éléments de E qui contiennent e. b. Celles qui ne contiennent pas e. c. En
  déduire que C(n, p) = C(n − 1, p − 1) + C(n − 1, p). 2. « La formule […] permet de calculer de proche en proche les nombres C(n, p). En effet si on place dans un tableau à la n-ème ligne et
  pième colonne le nombre C(n, p) […], on obtient un tableau appelé triangle de Pascal. » Compléter le triangle de Pascal pour n = 6 (figure F2).
- **Activité 9** (p.118) : polygone A₁A₂…A_n à n côtés, n ≥ 3 (figure F3). 1. Dénombrer les segments d'extrémités deux sommets du polygone. 2. « Une diagonale du polygone est un segment
  d'extrémités deux sommets non consécutifs de celui-ci. » Dénombrer les diagonales d'un polygone à n côtés.
- **Activité 10** (p.118) : jeu de 32 cartes, « on appelle main tout ensemble de cinq cartes ». 1. Combien de mains possibles ? Combien de mains 2. contenant le valet de pique ? 3.
  contenant exactement une carte de couleur rouge ? 4. contenant au plus une reine ? 5. ne contenant aucun roi ? 6. contenant au moins un roi ?
- **Activité 11** (p.119) : n ≥ 3, E = {0, 1, …, n}. 1. a. p tel que 0 ≤ p ≤ n. Combien de couples (x, p) d'éléments de E avec x < p ? b. Combien de couples (x, y) d'éléments de E tels que
  x < y ? c. En déduire que 1 + 2 + … + n = C(n + 1, 2). 2. a. Combien de triplets (x, p, z) d'éléments de E avec x < p < z ? b. Combien de triplets (x, y, z) avec x < y < z ? c. En
  déduire que (n − 1) + 2(n − 2) + … + p(n − p) + … + (n − 1) = C(n + 1, 3).

**6. Binôme de Newton** (p.119)

- **Activité 1** (p.119) : a et b deux réels. 1. a. Développer (a + b)³. b. Vérifier que (a + b)³ = C(3, 0)a³b⁰ + C(3, 1)a²b¹ + C(3, 2)a¹b² + C(3, 3)a⁰b³. 2. À l'aide du triangle de Pascal
  développer a. (a + b)⁴ ; b. (a + b)⁵ ; c. (a + b)⁶. 3. Développer (a + 1)⁶, (a − 1)⁵.
- **Activité 2** (p.119) : 1. n entier naturel non nul. a. Développer (2 + 1)ⁿ. b. En déduire la valeur de C(n, 0) + 2C(n, 1) + 2²C(n, 2) + … + 2ⁿC(n, n). 2. n pair, n ≥ 2. a. Développer
  (1 + 1)ⁿ et (1 − 1)ⁿ. b. En déduire que C(n, 0) + C(n, 2) + C(n, 4) + … + C(n, n) et C(n, 1) + C(n, 3) + C(n, 5) + … + C(n, n − 1) sont égaux et donner leur valeur commune.
- **Activité 3** (p.119) : E de cardinal n. 1. Montrer que le nombre de toutes les parties de E est égal à C(n, 0) + C(n, 1) + C(n, 2) + … + C(n, n). 2. En déduire que ce nombre est
  égal à 2ⁿ.
- **Activité 4** (p.119) : 1. f : x ↦ (1 + x)ⁿ, n ≥ 2. a. Calculer de deux façons différentes le nombre dérivé f'(x). b. En déduire le calcul de S₁ = C(n, 1) + 2C(n, 2) + 3C(n, 3) + … +
  nC(n, n). 2. Calculer de même S₂ = 2C(n, 2) + 6C(n, 3) + … + n(n − 1)C(n, n). 3. En déduire le calcul de S₃ = 2²C(n, 2) + 3²C(n, 3) + … + n²C(n, n).
  *(Complément du lecteur : S₁ = n·2ⁿ⁻¹ ; S₂ = n(n − 1)·2ⁿ⁻² ; S₃ commence à p = 2, donc S₃ = S₁ + S₂ − n = n(n + 1)·2ⁿ⁻² − n.)*

### Cours : résultats à retenir (VERBATIM)

> **Vocabulaire et notation** (p.111) : « Un ensemble qui a un nombre fini d'éléments est dit fini. Dans ce cas, on appelle cardinal de E le nombre de ses éléments. Lorsqu'un ensemble E a
> n éléments, on dit que son cardinal est n. On note alors card E = n. Un ensemble qui a zéro éléments, est appelé l'ensemble vide et est noté Ø. »

> **Encadré bleu : intersection** (p.111) : « Soit A et B deux ensembles finis. Leur intersection A ∩ B, qui se lit "A inter B", est l'ensemble des éléments qui appartiennent à la fois à A et
> à B. Les ensembles A et B sont dits disjoints lorsqu'ils n'ont aucun élément en commun. A et B sont disjoints équivaut à A ∩ B = Ø. »

> **Encadré bleu : réunion** (p.111) : « Soit A et B deux ensembles finis. Leur réunion A ∪ B, qui se lit "A union B", est l'ensemble dont les éléments appartiennent à A ou à B. Si A et B sont
> disjoints, alors card(A ∪ B) = cardA + cardB. Si A et B ne sont pas disjoints, alors card(A ∪ B) = cardA + cardB – card(A ∩ B). »

> **Encadré bleu : complémentaire** (p.111) : « Soit E un ensemble fini, de cardinal n et A une partie de E. Le complémentaire A̅ de A dans E est l'ensemble des éléments de E qui
> n'appartiennent pas à A. On a alors A ∪ A̅ = E ; A ∩ A̅ = Ø ; card A̅ = n - card A. »

> **Encadré bleu : produit cartésien** (p.112) : « Le produit cartésien E x F, se lit "E croix F", est l'ensemble des couples (x, y) tels que x appartient à E et y appartient à F. On a
> card(E x F) = cardE x cardF. »

> **Encadré bleu : p-uplets** (p.113) : « Soit E un ensemble non vide et fini. Le produit cartésien E × E × ... × E (p fois) est l'ensemble des p-uplets (x₁, x₂, ..., x_p) tels que x_i
> appartient à E. On le note Eᵖ et on a card(Eᵖ) = (cardE)ᵖ. »

> **Définition** (p.114) : « Soit E un ensemble fini non vide de cardinal n. On appelle permutation des n éléments de E tout n-uplet d'éléments distincts de E. »

> **Encadré** (p.114) : « Le nombre de permutations des n éléments de E est égal à n x (n–1) x …x 1. » (activité 3)

> **Notation** (p.114) : « Soit n un entier naturel non nul. On appelle factorielle de n et on note n!, l'entier 1x 2x …x n. Par suite, le nombre de permutation [sic] des n éléments de E est
> égal à n!. On convient que 0!=1. »

> **Définition** (p.115) : « Soit E un ensemble fini non vide de cardinal n et p un entier naturel tel que 1 ≤ p ≤ n. On appelle arrangement de p éléments de E tout p-uplet d'éléments
> distincts de E. »

> **Théorème** (p.115 ; démontré par l'activité 3) : « Soit E un ensemble fini non vide de cardinal n et p un entier naturel tel que 1 ≤ p ≤ n. Le nombre d'arrangements de p éléments de E est
> l'entier noté A(n, p), (on lit «A, n, p»), tel que A(n, p) = n × (n − 1) × ... × (n − p+1) = n!/(n − p)!. On convient que A(n, 0) = 1. »

> **Encadré bleu : application injective** (p.116) : « Soit f une application d'un ensemble E vers un ensemble F. On dit que f est injective lorsque pour tous x, x' de E tels que x ≠ x', on a
> f(x) ≠ f(x'). »

> **Définition** (p.116) : « Soit E un ensemble fini non vide de cardinal n et p un entier naturel tel que 0 ≤ p ≤ n. On appelle combinaison de p éléments de E, toute partie à p éléments
> distincts de E. »

> **Encadré** (p.116) : « Le nombre de parties à p éléments d'un ensemble à n éléments est l'entier naturel noté C(n, p), (on lit « C, n, p »), ou (n p) [n au-dessus de p entre
> parenthèses]. »

> **Théorème** (p.117 ; démontré par l'activité 6) : « Soit n et p deux entiers naturels tels que 0 ≤ p ≤ n. Alors C(n, p) = n!/((n − p)!p!). »

> **Encadré bleu : Binôme de Newton** (p.119 ; énoncé sans démonstration) : « Soit a et b deux réels. Pour tout entier naturel non nul n, on a,
> (a + b)ⁿ = C(n, 0)aⁿb⁰ + C(n, 1)aⁿ⁻¹b¹ + C(n, 2)aⁿ⁻²b² + ... + C(n, n)a⁰bⁿ. »

Résultats établis en activité, **sans encadré** : C(n, 0) = C(n, n) = 1, C(n, 1) = C(n, n − 1) = n (p.116) ; C(n, n − p) = C(n, p) (p.117) ; C(n, p) = C(n − 1, p − 1) + C(n − 1, p) (p.118) ;
card P(E) = 2ⁿ (p.119).

### Exercices résolus

Aucun exercice résolu dans ce chapitre.

### Mobiliser ses compétences (p.121)

- **Situation 1** : 1. Dénombrer les anagrammes du mot ESSENTIEL. 2. Dénombrer les anagrammes du mot MATHEMATIQUES. *(Complément du lecteur : 9!/(3!·2!) = 30 240 ;
  13!/(2!)⁴ = 389 188 800.)*
- **Situation 2** : on se déplace sur un réseau (figure F4) en ne se dirigeant que vers la droite ou bien vers le haut (de A on ne peut aller que vers B ou C). 1. Dénombrer les mots à 15
  lettres qui contiennent 10 fois la lettre d et 5 fois la lettre h. 2. En déduire le nombre de chemins qui joignent A à Z. 3. a. Nombre de chemins qui joignent A à E. b. De E à Z. c. En
  déduire le nombre de chemins qui joignent A à Z en passant par E. 4. Nombre de chemins qui joignent A à Z en passant par E puis par M. *(Complément du lecteur : C(15, 5) = 3003 ; 2 ;
  C(13, 4) = 715 ; 1430 ; 2 × 5 × 56 = 560.)*

### QCM (p.120) : « Cocher la réponse exacte. »

1. En utilisant les lettres Q, C et M, on écrit tous les mots à trois lettres distinctes. On en obtient ☐ 6 ☐ 9 ☐ 27. *(Complément du lecteur : 6.)*
2. Une urne contient quatre boules numérotées 1, 2, 3, 4. On tire successivement avec remise trois boules de l'urne. Le nombre de tirages possibles est ☐ 6 ☐ 12 ☐ 64.
   *(Complément du lecteur : 64.)*
3. Une assemblée élit un bureau de trois membres parmi quatre candidats. Le nombre de bureaux possibles est ☐ 24 ☐ 4 ☐ 64. *(Complément du lecteur : ambigu. 4 si les membres n'ont pas de
   fonction ; 24 si le bureau a trois fonctions distinctes, comme à l'activité 4 p.115. L'énoncé ne cite aucune fonction : 4 est la lecture littérale. Préciser l'énoncé dans une reprise.)*
4. Le nombre de droites passant par deux sommets distincts d'un pentagone est égal à ☐ C(5, 2) ☐ A(5, 2) ☐ 2⁵. *(Complément du lecteur : C(5, 2) = 10.)*
5. Les triangles formés par trois sommets distincts d'un pentagone sont au nombre de ☐ 3⁵ ☐ A(5, 3) ☐ C(5, 3). *(Complément du lecteur : C(5, 3) = 10.)*

### Vrai ou faux (p.120)

1. Les anagrammes du mot ANANAS sont au nombre de 6!. *(Complément du lecteur : faux ; lettres répétées.)*
2. Les anagrammes du mot ANANAS sont au nombre de 6!/(2! × 3!). *(Complément du lecteur : vrai ; 60.)*
3. Lorsqu'on lance successivement quatre dés, plus que la moitié des issues possibles contiennent au moins 1 [sic : au moins un 1]. *(Complément du lecteur : vrai ;
   6⁴ − 5⁴ = 671 sur 1296, moitié 648.)*
4. Parmi les mots de 8 lettres écrits à l'aide des lettres O et S, il y a 2⁸ − (1 + C(8, 1) + C(8, 2)) mots qui contiennent au moins 3 fois la lettre S. *(Complément du lecteur : vrai ; 219.)*
5. Dans un jeu de 32 cartes, le nombre de mains de 5 cartes contenant 2 as et 3 cœurs est C(4, 2) × C(8, 3). *(Complément du lecteur : faux ; l'as de cœur est à la fois un as et un cœur.
   Pour exactement 2 as et exactement 3 cœurs : C(3, 2)·C(7, 3) + 3·C(7, 2)·21 = 105 + 1323 = 1428, et non 336.)*

### Exercices et problèmes (p.122-123)

- **Ex 1** (p.122) : un appareil électroménager fabriqué en très grande série peut être défectueux à cause de deux défauts seulement, A et B. Sur cent appareils, en moyenne : dix présentent le
  défaut A (et peut-être aussi B), huit le défaut B (et peut-être aussi A), quatre simultanément les deux. Combien d'appareils en moyenne, sur cent, ne présentent aucun défaut ?
- **Ex 2** (p.122) : 1. Calculer pour tout 0 ≤ p ≤ 8, 10!/p!. 2. n ≥ 2. a. Montrer que (n − 1)n est pair. b. En déduire que pour tout entier 0 ≤ p ≤ n − 2, n!/p! est un entier pair.
- **Ex 3** (p.122) : montrer que a. 2 × 4 × … × (200) = 2¹⁰⁰ 100! ; b. (2 × 4 × … × (2000))/(3 × 5 × … × (2001)) = (2¹⁰⁰⁰ 1000!)²/(2001)!.
- **Ex 4** (p.122) : 1. Calculer n! pour n appartenant à {2, 3, 4, 5}. À partir de quelle valeur de l'entier n a-t-on n! multiple 2. de 10 ? 3. de 20 ? 4. de 100 ? 5. de 1000 ? 6. Trouver les
  trois derniers chiffres en écriture décimale de 1! + 2! + 3! + 4! + … + 2006!.
- **Ex 5** (p.122) : combien peut-on former de nombres 1. de quatre chiffres ? 2. de quatre chiffres distincts ? 3. pairs de quatre chiffres ? 4. pairs de quatre chiffres distincts ? 5. de
  quatre chiffres distincts contenant au moins l'un des chiffres 0, 1, 2 ?
- **Ex 6** (p.122) : parmi toutes les mains de 8 cartes extraites d'un jeu de 32 cartes, dénombrer celles contenant a. un seul as ; b. exactement deux as ; c. au moins un as ; d. au moins un as
  et au moins un valet.
- **Ex 7** (p.122) : pour construire une grille de mots croisés de 10 lignes et 12 colonnes, on noircit 23 cases. Combien de grilles distinctes peut-on obtenir ?
- **Ex 8** (p.122) : on dispose de 4 lettres A, 5 lettres B et 9 lettres C. Combien de mots à 18 lettres peut-on écrire avec ces lettres ?
- **Ex 9** (p.122) : on lance simultanément deux dés de couleurs différentes, faces 1 à 6. 1. Nombre d'issues possibles. Dans combien de cas obtient-on 2. deux chiffres pairs ? 3. un chiffre
  pair et un chiffre impair ? 4. une somme égale à 4 ? 5. une somme égale à 9 ? 6. une somme supérieure strictement à 3 ?
- **Ex 10** (p.123) : une grenouille monte un escalier de 13 marches, en sautant d'une marche à la suivante ou en sautant par-dessus une marche (de la marche n à la marche n + 2). De combien de
  façons distinctes peut-elle arriver au sommet de l'escalier ?
- **Ex 11** (p.123) : une ligne de chemin de fer comporte 25 stations. Chaque station délivre des billets, de première ou bien de deuxième classe, pour chacune des autres stations. On
  distingue le billet A vers B du billet B vers A. La ligne est prolongée de trois stations. Combien doit-on imprimer de nouveaux types de billets ?
- **Ex 12** (p.123) : de combien de façons 1. trois ; 2. quatre ; 3. huit personnes peuvent-elles s'asseoir autour d'une table ronde ?
- **Ex 13** (p.123) : à partir du mot BLANCHE, on forme des anagrammes. 1. Combien y en a-t-il ? 2. Combien se terminent par E ? 3. Dans combien de mots E suit-il H ? 4. Combien ne commencent pas
  par B ? 5. Dans combien de mots les voyelles sont-elles séparées exactement par deux lettres ?
- **Ex 14** (p.123) : de combien de façons peuvent s'asseoir trois filles et trois garçons dans une rangée de six places, sachant que filles et garçons doivent alterner ?
- **Ex 15** (p.123) : de combien de façons peut-on séparer douze personnes en trois groupes, a. de deux, quatre et six chacun ; b. de quatre chacun ?
- **Ex 16** (p.123) : un hôtel propose huit activités diverses. De combien de façons un client peut-il choisir ses activités ?
- **Ex 17** (p.123) : un caractère de l'écriture Braille est formé de points obtenus en piquant une feuille à travers au moins l'un des six trous de la grille (figure F5). Combien de caractères
  Braille 1. formés avec 5 trous ? 2. avec 4 trous ? 3. avec 3 trous ? 4. en tout ?
- **Ex 18** (p.123) : on lance simultanément trois dés, faces 1 à 6. Nombre d'issues possibles lorsque a. les dés sont discernables ; b. les dés sont indiscernables.
- **Ex 19** (p.123) : 1. Calculer A = C(100, 0) + C(100, 2) + C(100, 4) + … + C(100, 100) et B = C(100, 1) + C(100, 3) + C(100, 5) + … + C(100, 99). 2. 1 ≤ p ≤ n + 1. a. Vérifier que
  C(n + 1, p) = ((n + 1)/p) C(n, p − 1). b. En déduire S = (1/1)C(100, 0) + (1/2)C(100, 1) + … + (1/101)C(100, 100).
- **Ex 20** (p.123) : de combien de façons peut-on choisir trois entiers compris entre 1 et 9 qui soient trois termes consécutifs d'une suite arithmétique ?

### Avec l'ordinateur (p.124)

- **Séquence 1** : nombre de diagonales d'un polygone convexe (quadrilatère : deux ; triangle : zéro). 1. Avec un logiciel de géométrie dynamique, construire un pentagone ABCDE inscrit dans un
  cercle 𝒞. 2. Nombre de diagonales du pentagone. 3. En plaçant un nouveau point F sur l'arc AE, nombre de diagonales de l'hexagone ABCDEF. 4. Conjecturer le nombre de segments obtenus pour un
  polygone P_n de n sommets puis déterminer le nombre de ses diagonales. 5. Démontrer cette conjecture.
- **Séquence 2** : triangle de Pascal au tableur. 1 dans A6:A16 ; 1 à 10 dans B7:B16 ; 1 à 10 dans B7:K7 ; formule =SI($B3>=C$2;COMBIN($B3;C$2);"") « dans la cellule C3 », recopiée dans
  C3:K11, puis masquer C2:K2. Adresses incohérentes avec le tableau (voir Lecture).

### Math-culture (p.125)

- Le triangle dit de Pascal est décrit par Zhu Shijie en 1303 dans *le Miroir de Jade des Quatre Inconnues*, comme une méthode ancienne (« de plus 200 années avant son temps » [sic]) pour
  déterminer les coefficients du binôme ; méthode connue en Chine cinq siècles avant Pascal, et des mathématiciens arabes, par exemple Al Karaji et Omar Khayam.
- Pascal construit son triangle arithmétique en 1654 ; son apport est une étude systématique, pour laquelle « il utilise pour la première fois le raisonnement par récurrence ». Triangle connu en
  Chine, en Inde ou dans les pays arabes dès le XIᵉ ou le XIIᵉ siècle.
- En remplaçant dans le triangle les nombres pairs par 0 et les impairs par 1 (ou par des carreaux de deux couleurs), on obtient le triangle de Sierpinski (image).

### Notations et vocabulaire du manuel

- card E ; Ø ; A ∩ B « A inter B » ; A ∪ B « A union B » ; A̅ complémentaire ; E × F « E croix F » ; couple, triplet, dix-uplet, p-uplet, n-uplet ; Eᵖ ; P(E).
- n!, « factorielle de n » ; arrangement, A avec n en bas et p en haut, « A, n, p » ; combinaison, C avec n en bas et p en haut, « C, n, p », ou le symbole à parenthèses, qui n'est plus employé
  ensuite. Le chapitre dit « permutation des n éléments de E », « arrangement de p éléments de E » (sans répétition).
- Mots de contexte : anagramme (« ayant un sens ou non »), arbre de choix, tirage successif avec / sans remise, tirage simultané, main (5 cartes ; 8 cartes à l'ex. 6), issue.

### Figures

- **F1 (p.113)** : arbre à trois niveaux (1er, 2ème, 3ème lancer), deux départs P et F, 8 branches ; seule l'issue (P, P, P) est écrite.
- **F2 (p.118)** : schéma de la relation de Pascal (lignes n − 1 et n, colonnes p − 1 et p) ; triangle à compléter, lignes n = 0 à 6, colonnes p = 0 à 6 ; lignes 0 à 3 remplies (1 ; 1 1 ; 1 2 1 ; 1 3 3 1),
  ligne 4 commencée (1, 4) ; cadre en L autour de 1, 3 et 4.
- **F3 (p.118)** : polygone convexe à 8 sommets, six notés A₁, A₂, A₃, A₄, A₅ et A_n, deux sans nom entre A₅ et A_n ; diagonales [A₁A₃] et [A₁A₅] tracées.
- **F4 (p.121)** : quadrillage de 10 colonnes sur 5 lignes ; A en bas à gauche (0, 0), Z en haut à droite (10, 5), B(1, 0), C(0, 1), E(1, 1), M(5, 2).
- **F5 (p.123)** : grille Braille, 2 colonnes et 3 lignes de points.
- **p.124** : pentagone ABCDE inscrit dans un cercle, 5 diagonales tracées ; copie d'écran du tableur.

### Bornes de scope

✅ INCLUS : cardinal, réunion, intersection, complémentaire ; produit cartésien, p-uplets ; permutations et factorielle ; arrangements ; applications injectives (dénombrement) ; combinaisons, symétrie,
relation de Pascal, triangle ; anagrammes avec répétition (V/F, situation 1, ex. 8) ; binôme de Newton pour a et b réels ; sommes de coefficients binomiaux ; card P(E) = 2ⁿ.

⛔ NON traité dans ce chapitre : probabilités ; formule du crible pour trois ensembles ou plus ; combinaisons avec répétition comme résultat de cours (l'ex. 18 b les demande sur un cas) ; formule
générale des permutations avec répétition (à retrouver par le raisonnement) ; vocabulaire « bijection / surjection » ; binôme écrit avec le symbole Σ ; binôme avec des nombres complexes ; démonstration
du binôme.

### Lecture

- Pages vues en image : p.109 à 125, toutes. Agrandissements : p.119 (activité 4), p.121 (réseau), p.124 (tableur).
- Erreurs imprimées et défauts :
  - p.124, séquence 2 : les adresses ne correspondent pas au tableau montré. Valeurs cohérentes avec l'image : cellule **C8**, formule **=SI($B8>=C$7;COMBIN($B8;C$7);"")**, recopie dans **C8:K16**,
    masquer **C7:K7**. Sur l'image, il manque le 1 final de la ligne n = 10 (cellule K16).
  - p.110, activité 2, question 3 : aucun ensemble X ne convient (peut-être voulu).
  - p.111-112, activité 4 : numéros 1, 3, 4 (pas de 2) ; « soit par 2, soit par 5 » ambigu (60 au sens inclusif, 50 au sens exclusif).
  - p.118, activité 8 : « à la n-ème ligne et pième colonne » suppose que lignes et colonnes sont numérotées à partir de 0.
  - p.119, activité 4 : S₃ commence à p = 2 ; le terme C(n, 1) est absent, à ne pas oublier dans le calcul.
  - p.120, QCM 3 ambigu ; vrai-faux 3 « au moins 1 » pour « au moins un 1 ».
  - Coquilles : p.111 « zéro éléments » ; p.114 « le nombre de permutation » ; p.125 « de plus 200 années ».
- Énoncés à préciser dans une reprise : p.111 activité 1 (« inférieurs à 100 », strictement ou non) ; p.114 activité 2 (8! si les nombres choisis sont distincts, 8⁸ sinon) ; ex. 12 (dispositions comptées
  à une rotation près ou non).
- Aucun `[?]` restant.

## 2.19 Chapitre 19 : Divisibilité dans ℕ (manuel 222344P00, tome 2, chapitre 7, p.126-142)

**Page de garde (p.126)** : tome 2, chapitre 7. L'ensemble du titre est **ℕ** (vérifié sur l'image, p.126 et p.127), pas ℤ. Citation : « La mathématique est la reine des Sciences, mais la théorie des nombres est la reine des sciences mathématiques. » (Gauss).

Plan du manuel : 1. Le principe de récurrence ; 2. Divisibilité (2.1 Diviseurs d'un entier naturel ; 2.2 Combinaisons linéaires ; 2.3 Division euclidienne) ; 3. PGCD de deux entiers naturels non nuls (3.1 Algorithme d'Euclide ; 3.2 Entiers premiers entre eux) ; 4. Lemme de Gauss ; 5. PPCM de deux entiers naturels non nuls. Puis QCM – Vrai – Faux, Mobiliser ses compétences (2 situations), Exercices et problèmes (13), Avec l'ordinateur, Math-culture.

### Pour commencer (p.127)

- **Activité 1** (p.127) : n = 46a2 où a désigne le chiffre des dizaines dans l'écriture décimale de n. Pour quelles valeurs de a l'entier n est-il divisible : 1. par 2 ? 2. par 4 ? 3. par 8 ?
  - Vérification du lecteur : par 2, tout a ; par 4, a ∈ {1, 3, 5, 7, 9} ; par 8, a ∈ {3, 7}.
- **Activité 2** (p.127) : trouver tous les couples d'entiers naturels (x, y) tels que 291 = 13x + y.
  - Vérification du lecteur : 291 = 13 × 22 + 5, donc 23 couples (x, 291 − 13x), 0 ≤ x ≤ 22.
- **Activité 3** (p.127) : grille de 5 nombres lus de gauche à droite : 2 ; … ; … ; … ; 13. Chaque nombre, à partir du deuxième, est soit égal au double de celui qui est à sa gauche, soit égal à celui qui est à sa gauche plus un. Retrouver les nombres manquants.
  - Vérification du lecteur : solution unique 2, 3, 6, 12, 13.

### Cours : activités

**1. Le principe de récurrence** (p.128-129)

- **Activité 1** (p.128) : A ensemble d'entiers naturels vérifiant : 1 ∈ A ; si n appartient à A alors n − 1 appartient à A ; si n appartient à A alors 2n appartient à A. Montrer que 10 appartient à A, 100 appartient à A.
- **Activité 2** (p.128) : A ensemble d'entiers naturels vérifiant : 0 ∈ A ; si n appartient à A alors n + 1 appartient à A.
  1. Montrer que 10, 100, 1000 appartiennent à A.
  2. On se propose de déterminer A. a. Supposons qu'il existe des entiers naturels n qui n'appartiennent pas à A et soit q le plus petit de ces entiers. Que peut-on dire de q − 1 ? b. Conclure.
- **Activité 3** (p.128) : montrer que pour tout entier naturel n ≥ 1, 4ⁿ + 2 est divisible par 3. P_n : « 4ⁿ + 2 est divisible par 3 ».
  1. Vérifier que P₁ est vraie.
  2. a. Vérifier que 4ⁿ⁺¹ + 2 = 4(4ⁿ + 2) − 6. b. En déduire que si P_n est vraie alors P_{n+1} est vraie.
  3. Supposons qu'il existe des entiers naturels n pour lesquels P_n n'est pas vraie. Soit q le plus petit de ces entiers. a. Que peut-on dire de P_{q−1} ? b. Conclure.
- **Activité 4** (p.129) : 1. En utilisant le principe de récurrence, montrer que pour tout entier naturel n ≥ 1 : a. 1² + 2² + … + n² = (1/6)n(n+1)(2n+1) ; b. 1³ + 2³ + … + n³ = ((1/2)n(n+1))². 2. Montrer que pour tout entier naturel n ≥ 0, 6 divise 5n³ + n.

**2. Divisibilité. 2.1 Diviseurs d'un entier naturel** (p.129-130)

- **Activité 1** (p.129) : n = 10ab8c où a, b et c désignent respectivement le chiffre des milliers, le chiffre des centaines et le chiffre des unités. Pour quelles valeurs : 1. de c, n est-il divisible par 2 ? 2. de c, par 2 et par 5 ? 3. de a, b et c, par 2, par 5 et par 3 ? 4. de a, b et c, par 2, par 5 et par 9 ?
  - Vérification du lecteur : 1. c pair ; 2. c = 0 ; 3. c = 0 et a + b multiple de 3 ; 4. c = 0 et a + b ∈ {0, 9, 18}.
- **Activité 2** (p.129) : 1. Énoncer les règles de divisibilité par 4 ; 8 ; 11. 2. Parmi 12544 ; 254873120 ; 114512364578095256, lesquels sont divisibles a. par 4 ? b. par 8 ? c. par 11 ?
  - Vérification du lecteur : les trois sont divisibles par 4 et par 8 ; aucun par 11 (restes 4, 7 et 3).
- **Activité 3** (p.129) : a et b entiers naturels non nuls. 1. Montrer que si a divise b et b divise a, alors a = b. 2. c entier naturel. Montrer que si a divise b et b divise c, alors a divise c.
- **Activité 4** (p.130) : 1. Déterminer l'ensemble des diviseurs de 36. 2. En déduire tous les couples (m, n) d'entiers naturels tels que mn = 36. 3. Tous les couples (a, b) d'entiers naturels tels que (a − 3)(b + 5) = 36. 4. Tous les couples (m, n) tels que mn = 180.
  - Vérification du lecteur : 1. {1, 2, 3, 4, 6, 9, 12, 18, 36} (9 couples) ; 3. (4, 31), (5, 13), (6, 7), (7, 4), (9, 1) ; 4. 18 couples (180 a 18 diviseurs : 1, 2, 3, 4, 5, 6, 9, 10, 12, 15, 18, 20, 30, 36, 45, 60, 90, 180).
- **Activité 5** (p.130) : n entier naturel, pair et non nul. Montrer que n + 1 divise 1 + 2 + … + n.

**2.2 Combinaisons linéaires** (p.130-131)

- **Activité 1** (p.130) : répondre par vrai ou faux, sans faire de calcul : 1100000 + 13 est divisible par 11 ; 99999993 + 260 est divisible par 3 ; 1254789040 − 240 est divisible par 8.
  - Vérification du lecteur : faux ; faux ; vrai.
- **Activité 2** (p.130) : a, b, c entiers naturels, c non nul. Montrer que si c divise a et b alors c divise a + b et a − b et αa + βb pour tous entiers naturels α et β.
- **Activité 3** (p.130) : déterminer l'ensemble des entiers naturels n tels que : 1. n divise n + 8 ; 2. n divise 2n² + 55 ; 3. 2n divise 2n² + 16 ; 4. n − 1 divise n + 17 (en remarquant que n + 17 = (n − 1) + 18).
  - Vérification du lecteur : 1. {1, 2, 4, 8} ; 2. {1, 5, 11, 55} ; 3. {1, 2, 4, 8} ; 4. {2, 3, 4, 7, 10, 19} (n ≥ 2).
- **Activité 4** (p.131) : 1. Vérifier que pour tout entier naturel n > 6, (n + 7)/(n − 6) = 1 + 13/(n − 6). 2. En déduire l'ensemble des entiers naturels n > 6 tels que (n + 7)/(n − 6) est un entier naturel. (Lecteur : {7, 19}.)
- **Activité 5** (p.131) : 1. Vérifier que pour tout entier naturel non nul n, 10^{3(n+1)} − (−1)^{n+1} = 1000 × 10^{3n} − (−1)ⁿ × 10³ + (−1)ⁿ × 1001. 2. Montrer par récurrence que pour tout entier naturel non nul n, 1001 divise 10^{3n} − (−1)ⁿ. 3. En déduire que les entiers 1 000 000 000 000 001 et 999 999 999 999 999 999 sont divisibles par 1001. (Lecteur : n = 5 et n = 6.)

**2.3 Division euclidienne** (p.131)

- **Activité 1** (p.131) : 1. Montrer que si un entier naturel n est pair alors n² est pair. 2. Si n est impair alors n² est impair. 3. Pour tout entier naturel n, n(n² + 3) est pair.
- **Activité 2** (p.131) : 1. Quels sont les restes possibles de la division euclidienne de n par 5 ? 2. Déduire, pour chaque cas, le reste de la division euclidienne de n⁴ − 1 par 5. 3. Montrer que pour tout entier naturel n, n⁵ − n est divisible par 5.
  - Vérification du lecteur : si n a pour reste 1, 2, 3 ou 4, le reste de n⁴ − 1 est 0 ; si n est multiple de 5 (n ≠ 0), le reste est 4.
- **Activité 3** (p.131) : n entier naturel. 1. Montrer que le reste de la division euclidienne de 10ⁿ par 9 est égal à 1. 2. En déduire le reste de la division euclidienne de 10ⁿ par 3. (Lecteur : 1.)
- **Activité 4** (p.131) : 1. Reste de la division euclidienne par 10 de 2 ; 2² ; 2³ ; 2⁴ ; 2⁵ ; 2⁶ ; 2⁷. 2. Quel est le reste de la division euclidienne de 2⁴ⁿ par 10, n ≥ 0 ? 3. Quel est le reste de la division euclidienne de 2²⁰⁰⁶ par 10 ?
  - Vérification du lecteur : 1. 2, 4, 8, 6, 2, 4, 8 ; 2. 6 pour n ≥ 1 (mais 1 pour n = 0 : la condition imprimée « n ≥ 0 » est à corriger en n ≥ 1) ; 3. 4.
- **Activité 5** (p.131) : dans la division de 82368941 par 253687, la calculatrice donne 324.6872761. 1. Quel est le quotient entier de cette division ? 2. Écrire la division euclidienne de 82368941 par 253687. 3. Écrire la division euclidienne de 9783421 par 17365.
  - Vérification du lecteur : 82368941 = 253687 × 324 + 174353 ; 9783421 = 17365 × 563 + 6926.

**3. PGCD de deux entiers naturels non nuls. 3.1 Algorithme d'Euclide** (p.132-133)

- **Activité 1** (p.132) : calculer a ∧ b : a = 255, b = 605 ; a = 1240, b = 312. (Lecteur : 5 ; 8.)
- **Activité 2** (p.132) : montrer la propriété encadrée (si b divise a alors a ∧ b = b).
- **Activité 3** (p.132) : calculer 140 ∧ 2800 ; 140000 ∧ 4200000 ; (2n) ∧ (6n), n entier naturel non nul. (Lecteur : 140 ; 140000 ; 2n.)
- **Activité 4** (p.132) : a et b entiers naturels non nuls tels que a = bq + r, 0 ≤ r < q [sic, lire 0 ≤ r < b]. 1. Quel est le plus grand commun diviseur de a et b lorsque r est nul ? 2. On suppose r non nul. Soit d un entier. Montrer que d est un diviseur commun à a et b si, et seulement si, d est un diviseur commun à b et r. 3. En déduire que a ∧ b = b ∧ r.
- **Activité 5** (p.132) : 1. But : trouver 1128 ∧ 508. Étape 1 : faire la division euclidienne de 1128 par 508 et déterminer le reste r₁ ; déduire de l'activité précédente que 1128 ∧ 508 = 508 ∧ r₁. Étape 2 : faire la division euclidienne de 508 par r₁ et déterminer le reste r₂ ; vérifier que r₂ < r₁ et que 508 ∧ r₁ = r₁ ∧ r₂. Continuer le procédé jusqu'à obtenir un reste nul. Résumer les résultats dans le tableau. Montrer que 1128 ∧ 508 = 4. 2. k entier naturel non nul ; utiliser le tableau précédent pour déterminer 1128k ∧ 508k. (Lecteur : 4k.)

  | dividende | diviseur | reste (à compléter par l'élève ; valeurs du lecteur) |
  | --- | --- | --- |
  | 1128 | 508 | r₁ = 112 |
  | 508 | 112 | r₂ = 60 |
  | 112 | 60 | r₃ = 52 |
  | 60 | 52 | r₄ = 8 |
  | 52 | 8 | r₅ = 4 |
  | 8 | 4 | r₆ = 0 |

- **Activité 6** (p.133) : 1. a. Déterminer 6988091 ∧ 992152. b. En déduire (6988091 × 13) ∧ (992152 × 13). 2. Déterminer tous les diviseurs de (6988091 × 15) ∧ (992152 × 15).
  - Vérification du lecteur : 6988091 = 992152 × 7 + 43027 ; 992152 = 43027 × 23 + 2531 ; 43027 = 2531 × 17 ; PGCD = 2531 (premier) ; b. 32903 ; 2. diviseurs de 37965 : 1, 3, 5, 15, 2531, 7593, 12655, 37965.
- **Activité 7** (p.133) : déterminer l'ensemble des diviseurs communs : 1. à 145000 et 70000 ; 2. à 8316 et 630.
  - Vérification du lecteur : 1. PGCD 5000 : 1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100, 125, 200, 250, 500, 625, 1000, 1250, 2500, 5000 ; 2. PGCD 126 : 1, 2, 3, 6, 7, 9, 14, 18, 21, 42, 63, 126.

**3.2 Entiers premiers entre eux** (p.133-135)

- **Activité 1** (p.133) : déterminer a ∧ b : 1. a = 170 et b = 33 ; 2. b [sic, lire a] = 1100 et b = 147. (Lecteur : 1 ; 1.)
- **Activité 2** (p.134) : 1. Compléter le tableau à double entrée (m de 1 à 10 en colonnes, n de 1 à 10 en lignes) en écrivant dans chaque case n ∧ m (lignes amorcées : n = 1 : 1, 1, 1 ; n = 2 : 1, 2, 1). 2. En déduire tous les couples d'entiers non nuls et inférieurs à 10, premiers entre eux.
- **Activité 3** (p.134) : a et b entiers naturels non nuls. Montrer que si d est le plus grand commun diviseur de a et b, alors il existe un couple d'entiers naturels (a', b') tel que a = da' et b = db' et a' ∧ b' = 1.
- **Activité 4** (p.134) : mettre sous forme irréductible 25600/880 ; 11011/999999. (Lecteur : 320/11 ; 11/999.)
- **Activité 5** (p.134) : 1. a et b entiers naturels non nuls tels que a = b + 1. Montrer que a ∧ b = 1. 2. Montrer que pour tout entier naturel n, 2n et 2n + 1 sont premiers entre eux. 3. Déterminer 2n² ∧ n(2n + 1), n entier naturel non nul. (Lecteur : n.)
- **Activité 6** (p.134) : a et b entiers naturels tels que (S) : a + b = 120 et a ∧ b = 15. 1. Montrer que S est équivalent à (S') : a = 15a', b = 15b', a' + b' = 8, a' ∧ b' = 1. 2. Déterminer tous les couples (a', b') d'entiers naturels solutions de S'. 3. En déduire tous les couples (a, b) solutions de S.
  - Vérification du lecteur : (a', b') : (1, 7), (3, 5), (5, 3), (7, 1) ; (a, b) : (15, 105), (45, 75), (75, 45), (105, 15).
- **Activité 7** (p.135) : déterminer tous les couples (a, b) d'entiers naturels solutions de a + b = 208, a ∧ b = 13.
  - Vérification du lecteur : (13, 195), (39, 169), (65, 143), (91, 117) et les quatre couples symétriques.

**4. Lemme de Gauss** (p.135)

- **Activité 1** (p.135) : 1. Montrer que 144 et 385 sont premiers entre eux. 2. Déterminer 144000 ∧ 385000. (Lecteur : 1000.)
- **Activité 2** (p.135) : a et b entiers naturels non nuls, premiers entre eux, et c un entier naturel non nul. 1. Justifier que c est le plus grand commun diviseur de ac et bc. 2. Montrer que si a divise bc alors a divise c. (« On a donc obtenu le lemme ci-dessous. »)
- **Activité 3** (p.135) : a et b entiers naturels non nuls. 1. Montrer que si 4 divise ab et si a est impair alors 4 divise b. 2. Montrer que si 16 divise ab et si a est impair alors 16 divise b.
- **Activité 4** (p.135) : déterminer tous les entiers naturels a et b tels que : 1. 3(a − 2) = 2(b − 3) ; 2. 5a = 3(b + 10) ; 3. 22(a − 1) = 26(b − 3).
  - Vérification du lecteur (k ∈ ℕ) : 1. (2k, 3k) ; 2. (6 + 3k, 5k) ; 3. (13k + 1, 11k + 3).
- **Activité 5** (p.135) : 1. Montrer qu'un entier naturel est divisible par 6 si et seulement si il est divisible par 2 et par 3. 2. Énoncer la règle de divisibilité par 15.
- **Activité 6** (p.135) : a entier naturel. 1. Montrer que a(a + 1)(a + 2) est divisible par 6. 2. Montrer que a(7a + 1)(2a + 1) est divisible par 6.

**5. PPCM de deux entiers naturels non nuls** (p.136)

- **Activité 1** (p.136) : calculer a ∨ b : a = 25, b = 12 ; a = 99, b = 180. (Lecteur : 300 ; 1980.)
- **Activité 2** (p.136) : calculer 35280 ∨ 11550 ; 256 ∨ 768 ; 111 ∨ 4440 ; (10n + 10) ∨ (30n² − 30), n entier naturel supérieur ou égal à 2.
  - Vérification du lecteur : 1940400 ; 768 ; 4440 ; 30n² − 30 (car 30n² − 30 = 3(n − 1)(10n + 10)).
- **Activité 3** (p.136) : un phare émet deux signaux différents entre minuit et six heures du matin, un signal rouge toutes les 25 secondes et un signal jaune toutes les 2 minutes. Ces deux feux sont émis simultanément à minuit. À quelles heures y aura-t-il simultanément un feu rouge et un feu jaune ?
  - Vérification du lecteur : 25 ∨ 120 = 600 s : toutes les 10 minutes à partir de minuit.
- **Activité 4** (p.136) : déterminer le plus petit entier naturel non nul n tel que le reste de la division euclidienne de n par 58 vaut 2 et le reste de la division euclidienne de n par 125 vaut 2.
  - Vérification du lecteur : pris à la lettre, n = 2 convient (2 = 58 × 0 + 2 = 125 × 0 + 2). Le plus petit entier strictement supérieur à 2 est 58 × 125 + 2 = 7252. Préciser « n > 2 » si l'énoncé est repris.
- **Activité 5** (p.136) : a et b entiers naturels non nuls, d = a ∧ b et m = a ∨ b. 1. a' et b' tels que a = da' et b = db'. Montrer que (a ∧ b) × (a ∨ b) = d²a'b'. Conclure. 2. En déduire que si a ∧ b = 1 alors a ∨ b = ab. 3. Déterminer a ∧ b et en déduire a ∨ b : a = 1386 et b = 546 ; a = 12000 et b = 60000.
  - Vérification du lecteur : 42 et 18018 ; 12000 et 60000.
- **Activité 6** (p.136) : résoudre dans ℕ : S₁ : ab = 168, a ∨ b = 24 ; S₂ : a + b = 15, a ∨ b = 18 ; S₃ : a + b = 56, a ∨ b = 105, a ≤ b.
  - Vérification du lecteur : S₁ aucune solution (le PGCD vaudrait 7, qui ne divise pas 24) ; S₂ (6, 9) et (9, 6) ; S₃ (21, 35).

### Cours : résultats à retenir (VERBATIM)

> **Principe de récurrence** (p.128 ; préparé par les activités 2 et 3, raisonnement par le plus petit entier) : « Soit n₀ un entier naturel et P_n une propriété dépendant d'un entier naturel n supérieur ou égal à n₀. Si les deux conditions suivantes sont vérifiées :
> • P_{n₀} est vraie,
> • si P_n est vraie alors P_{n+1} est vraie,
> alors P_n est vraie pour tout n supérieur ou égal à n₀. »

> **Définition** (p.129) : « Soit a et d deux entiers naturels, tels que d soit non nul. On dit que a est divisible par d s'il existe un entier naturel k tel que a = dk. »

> **Vocabulaire** (p.129, hors encadré) : « Si un entier naturel a est divisible par un entier naturel non nul d, on dit que d est un diviseur de a et que a est un multiple de d. »

> **Propriétés** (p.130 ; démontrées par l'élève dans l'activité 3) : « Pour tous entiers naturels a, b et c tels que a et b soient non nuls,
> • 1 divise a et a divise a.
> • Si a divise b et b divise a, alors a = b.
> • Si a divise b et b divise c alors a divise c. »

> **Encadré bleu** (p.130) : « Soit a, b et d trois entiers naturels, tels que d soit non nul. Si d divise a alors d divise ab. »

> **Propriétés** (p.130 ; combinaisons linéaires, première partie démontrée par l'élève dans l'activité 2) : « Soit a, b deux entiers naturels et c un entier naturel non nul.
> Si c divise a et b alors c divise a + b et a – b (lorsque a ≥ b) et αa + βb, pour tous entiers naturels α et β.
> Si c divise a et ne divise pas b alors c ne divise pas a + b. »

> **Encadré bleu, division euclidienne** (p.131) : « Soit a et b deux entiers naturels tels que b ≠ 0. Effectuer la division euclidienne de a par b, c'est trouver l'unique couple d'entiers (q, r) tel que a = bq + r avec 0 ≤ r < b. »

> **Encadré bleu, PGCD** (p.132) : « Soit a et b deux entiers naturels non nuls. Le plus grand commun diviseur de a et b est l'entier d, noté a ∧ b et tel que
> • d divise a et b,
> • tout diviseur k de a et b est inférieur ou égal à d. »

> **Encadré** (p.132 ; à démontrer, activité 2) : « Soit a et b deux entiers naturels non nuls. Si b divise a alors a ∧ b = b. »

> **Algorithme d'Euclide** (p.133, texte hors encadré) : « L'algorithme utilisé dans l'activité 5 est appelé algorithme d'Euclide. Il peut être décrit de la manière suivante
> Soit a = bq₁ + r₁ la division euclidienne de a par b.
> Si r₁ = 0 le procédé s'arrête. Sinon, on écrit b = r₁q₂ + r₂ la division euclidienne de b par r₁.
> Si r₂ = 0 le procédé s'arrête. Sinon, on écrit r₁ = r₂q₂ + r₃ [sic, lire r₂q₃ + r₃] la division euclidienne de r₁ par r₂.
> On continue le procédé, jusqu'à obtenir à l'étape n r_{n–2} = r_{n–1}q_n + r_n la division euclidienne de r_{n–2} par r_{n–1}.
> La suite des restes est une suite d'entiers naturels strictement décroissante. Par suite, il existe donc un entier m tel que r_m soit égal à 0. »

> **Encadré** (p.133) : « Le plus grand commun diviseur de deux entiers naturels est le dernier reste non nul de la suite des divisions euclidiennes dans l'algorithme d'Euclide. »

> **Propriétés** (p.133 ; « Les propriétés ci-dessous découlent de l'algorithme d'Euclide. ») : « Soit a et b deux entiers naturels non nuls
> Si d est un diviseur commun à a et b, alors d divise a ∧ b.
> Pour tout entier naturel non nul k, ka ∧ kb = k(a ∧ b). »

> **Encadré bleu, entiers premiers entre eux** (p.133) : « Deux entiers naturels non nuls a et b sont dits premiers entre eux, si leur plus grand commun diviseur est égal à 1. »

> **Théorème** (p.134 ; « découle du résultat de l'activité ci-dessus », activité 3) : « Soit a et b deux entiers naturels non nuls et d = a ∧ b leur plus grand commun diviseur. Alors les entiers a' et b' tels que a = da' et b = db' sont premiers entre eux. »

> **Lemme de Gauss** (p.135 ; démontré par l'élève dans l'activité 2) : « Soit a et b deux entiers naturels non nuls. Si a et b sont premiers entre eux et si a divise bc, alors a divise c. »
> (L'encadré n'introduit pas c ; l'activité 2 précise « c un entier naturel non nul ».)

> **Encadré bleu, PPCM** (p.136) : « Soit a et b deux entiers naturels non nuls. Le plus petit commun multiple à a et b est l'entier naturel non nul k tel que
> • k est un multiple de a et b,
> • tout multiple non nul de a et b est supérieur ou égal à k.
> On note alors k = a ∨ b. »

> **Encadré bleu** (p.136) : « Si b divise a alors a ∨ b = a. Pour tout entier naturel non nul k, ka ∨ kb = k(a ∨ b). »

> **Propriété** (p.136 ; démontrée par l'élève dans l'activité 5) : « Soit a et b deux entiers naturels non nuls. Alors (a ∧ b) × (a ∨ b) = ab. »

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.138)

- **Situation 1** :
  1. n entier naturel, c = 6n + 5 et d = 7n + 6. Calculer 7c − 6d et en déduire que c et d sont premiers entre eux.
  2. Montrer que pour tout entier naturel n, 9n + 5 et 7n + 4 sont premiers entre eux.
  3. Montrer que pour tout entier naturel n, 9n + 5 et 3n + 2 sont premiers entre eux.
  - Vérification du lecteur : 7c − 6d = −1 (donc 6d − 7c = 1 dans ℕ) ; 9(7n + 4) − 7(9n + 5) = 1 ; 3(3n + 2) − (9n + 5) = 1.
- **Situation 2 : Systèmes de numération**.
  - Texte : n = 35241 = 3.10⁴ + 5.10³ + 2.10² + 4.10¹ + 1.10⁰. On dit que 35241 (surmonté d'une barre) est l'écriture décimale du nombre n ou que n s'écrit 35241 (barre) en base 10. Soit a un entier naturel distinct de 0 et 1. Dans le système de numération à base a, les chiffres sont 0, 1, 2, …, a − 2, a − 1. Exemples : en base 2 : 0, 1 ; en base 6 : 0, 1, 2, 3, 4, 5 ; en base 13 : 0, 1, …, 9, a, b, γ [sic, lire α, β, γ] (où α, β et γ désignent respectivement 10, 11 et 12 unités). Si x, y, z et w sont des chiffres en base a, l'écriture xyzw (barre) désigne le nombre xa³ + ya² + za¹ + wa⁰.
  1. Un entier n s'écrit en base a 10235 (barre). Trouver l'écriture décimale de n pour a = 6, a = 8, a = 12.
  2. Un entier s'écrit xy (barre) en base 5 et xy (barre) [sic] en base 7. Trouver l'écriture décimale de ce nombre.
  3. Écrire en base 8 le nombre 163. a. Effectuer les divisions euclidiennes successives : de 163 par 8 (quotient q₁), de q₁ par 8 (q₂), de q₂ par 8 (q₃). On arrête les divisions lorsque le quotient est strictement inférieur à 8. b. En déduire que 163 = 2 × 8² + 4 × 8¹ + 3 × 8⁰. Donner l'écriture en base 8 de 163. c. Écrire en base 8 les nombres 251 et 1564.
  4. Écrire en base 2 les nombres 25, 53, 79 et 121.
  - Vérification du lecteur : 1. 1391 ; 4253 ; 21065. 2. L'énoncé imprimé donne 5x + y = 7x + y, donc x = 0 : sans intérêt. L'énoncé voulu est sans doute **xy en base 5 et yx en base 7** : 5x + y = 7y + x, 2x = 3y, x = 3, y = 2, nombre 17. 3. 243 ; 373 ; 3034 (base 8). 4. 11001 ; 110101 ; 1001111 ; 1111001 (base 2).

### QCM (p.137) : « Cocher la réponse exacte. »

1. L'écriture 282 = 14 × 19 + 16 est la division euclidienne de 282 par : ☐ 16 ; ☐ 14 ; ☐ 19.
2. Si n est un entier naturel non nul alors n ∧ 1 est égal à : ☐ 1 ; ☐ n + 1 ; ☐ n.
3. Soit deux entiers naturel [sic] non nuls a et b tels que a divise b. Alors a ∨ b est égal à : ☐ a ; ☐ b ; ☐ ab.
4. Soit n un entier naturel alors le nombre n + 2 est premier avec : ☐ n + 3 ; ☐ 2n + n² ; ☐ 2n + 4.
5. Si a est un entier naturel non divisible par 3, alors le reste de la division euclidienne de a² par 3 est égal à : ☐ 0 ; ☐ 1 ; ☐ 2.

**Réponses (complément du lecteur)** : 1 → 19 (il faut reste < diviseur : 16 < 19 mais 16 > 14) ; 2 → 1 ; 3 → b ; 4 → n + 3 (entiers consécutifs ; 2n + n² = n(n + 2) et 2n + 4 = 2(n + 2) sont multiples de n + 2) ; 5 → 1.

### Vrai ou faux (p.137) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Deux entiers impairs consécutifs et différents de 1 sont premiers entre eux.
2. Si le PPCM de deux entiers naturels est un multiple de 15 alors au moins l'un des deux entiers est multiple de 15.
3. Le PPCM de deux entiers naturels distincts est toujours strictement supérieur à leur PGCD.
4. Le PPCM de deux entiers naturels pairs est égal à leur produit.
5. Pour tout entier naturel n, le reste de la division euclidienne de 4ⁿ par 3 est égal à 1.

**Réponses (complément du lecteur)** : 1 V (un diviseur commun divise 2 et est impair) ; 2 F (3 et 5) ; 3 V (entiers non nuls : PPCM ≥ le plus grand > le plus petit ≥ PGCD) ; 4 F (2 et 4 : PPCM 4, produit 8) ; 5 V.

### Exercices et problèmes (p.139-140) : 13 exercices

- **Ex. 1** (p.139) : 1. Déterminer à l'aide d'un arbre de choix l'ensemble des diviseurs de 270. 2. Tous les diviseurs de 540. 3. Tous les couples (a, b) d'entiers naturels tels que ab = 270 ; en déduire tous les couples tels que ab = 540. 4. Tous les couples tels que (a − 3)(b + 5) = 270. 5. Tous les couples tels que (a − 5)(b − 9) = 540.
  - Vérification du lecteur : 270 a 16 diviseurs (1, 2, 3, 5, 6, 9, 10, 15, 18, 27, 30, 45, 54, 90, 135, 270) ; 540 en a 24 (les précédents et 4, 12, 20, 36, 60, 108, 180, 540). 4. (4, 265), (5, 130), (6, 85), (8, 49), (9, 40), (12, 25), (13, 22), (18, 13), (21, 10), (30, 5), (33, 4), (48, 1), (57, 0). 5. 24 couples (d + 5, 540/d + 9), d diviseur de 540.
- **Ex. 2** (p.139) : 1. Tous les couples (m, n) d'entiers naturels tels que mn = 225. 2. En déduire tous les couples (a, b) tels que ab = 450. 3. Tous les couples (x, y) tels que (x − 5)(y − 9) = 450.
  - Vérification du lecteur : diviseurs de 225 : 1, 3, 5, 9, 15, 25, 45, 75, 225 (9 couples) ; 450 : 18 couples ; 3. 18 couples (d + 5, 450/d + 9).
- **Ex. 3** (p.139) : 1. Le reste de la division euclidienne de n par 6 est 5. Quel est le reste de la division euclidienne par 6 de 3n ? de n² ? de 2n² + 6 ? 2. Le reste de la division euclidienne de n par 5 est 4. Quel est le reste de la division euclidienne de n² − n par 5 ? (Lecteur : 3 ; 1 ; 2 ; 2.)
- **Ex. 4** (p.139) : n entier naturel. 1. Quels sont les restes possibles de la division euclidienne de n par 5 ? 2. Montrer que pour tout entier naturel n, n(n + 1)(n + 2)(n + 3)(n + 4) est divisible par 5.
- **Ex. 5** (p.139) : n entier naturel. 1. a. Montrer que 3n(n + 1) est divisible par 6. b. Montrer par récurrence que n³ − n est divisible par 6. 2. a. Montrer que 5n(n³ + 1) est divisible par 10. b. Développer (n + 1)⁵. c. Montrer par récurrence sur n que n⁵ − n est divisible par 10.
- **Ex. 6** (p.139) : 1. Factoriser n² + 3n + 2, n entier naturel. 2. Déterminer l'ensemble des diviseurs communs à n² + 3n + 2 et n + 1. (Lecteur : (n + 1)(n + 2) ; ce sont les diviseurs de n + 1.)
- **Ex. 7** (p.139) : n entier naturel non nul vérifiant : le reste de la division euclidienne de 27693 par n est 5508 ; le reste de la division euclidienne de 100000 par n est 13. Déterminer n.
  - ⚠️ Énoncé faux (calcul du lecteur) : n devrait diviser 27693 − 5508 = 22185 et 100000 − 13 = 99987, dont le PGCD est 3, et vérifier n > 5508. **Aucune solution.** Ne pas reprendre ces nombres.
- **Ex. 8** (p.139) : n entier naturel non nul. 1. Montrer, par récurrence sur n, que (2n)! = 1 × 2 × … × (2n − 1) × (2n) est divisible par 2ⁿ. 2. Montrer que pour tout entier non nul n, (n + 1) × (n + 2) × … × (2n) est divisible par 2ⁿ.
- **Ex. 9** (p.139) : n entier naturel. 1. Montrer par récurrence sur n que 2³ⁿ − 1 est divisible par 7. 2. En déduire que 2³ⁿ⁺¹ − 2 et 2³ⁿ⁺² − 4 sont divisibles par 7. 3. Déterminer le reste par la division par 7 de 2³⁰⁰⁰ ; 2⁴⁰¹⁵ ; 2¹⁰²⁵⁰. (Lecteur : 1 ; 2 ; 4.)
- **Ex. 10** (p.139) : P(x) = x³ − 2x − 21. 1. Montrer que si n est un entier tel que P(n) = 0, alors n divise 21. 2. Déterminer l'ensemble des diviseurs de 21 et en déduire une racine de P. 3. Résoudre P(x) = 0. (Lecteur : diviseurs 1, 3, 7, 21 ; P(3) = 0 ; P(x) = (x − 3)(x² + 3x + 7), Δ = −19, une seule racine réelle : 3.)
- **Ex. 11** (p.140) : 1. Vérifier que 37 divise 148, 481 et 814. 2. Vérifier que 37 divise 259, 592 et 925. 3. a, b et c trois entiers. a. En remarquant que 37 divise 999, montrer que si 37 divise 100a + 10b + c alors 37 divise 100b + 10c + a. b. x, y et z trois entiers d'écritures décimales respectives abc, bca et cab (surmontées d'une barre). Montrer que si 37 divise x alors 37 divise y et z.
  - Vérification du lecteur : 148 = 37 × 4, 481 = 37 × 13, 814 = 37 × 22 ; 259 = 37 × 7, 592 = 37 × 16, 925 = 37 × 25 ; 100b + 10c + a = 10(100a + 10b + c) − 999a.
- **Ex. 12** (p.140) : 1. Trois entiers non nuls a, b et c tels que a et c sont premiers entre eux. a. Montrer que tout diviseur de a distinct de 1 est premier avec c. b. Montrer que a ∧ b divise a ∧ (bc). c. Montrer que a ∧ (bc) divise a ∧ b. d. En déduire que a ∧ b = a ∧ (bc). 2. n entier naturel non nul ; montrer que 2n + 1 et n(n + 1)/2 sont premiers entre eux. a. En utilisant 1.d, montrer que (2n + 1) ∧ (n(n + 1)/2) = (2n + 1) ∧ (n(n + 1)). b. Montrer que si un nombre premier divise n(n + 1) alors il divise soit n soit n + 1. c. En déduire que (2n + 1) ∧ (n(n + 1)) = 1. d. Conclure.
  - Note du lecteur : la question 2.b emploie « nombre premier », notion du chapitre suivant du manuel.
- **Ex. 13** (p.140) : 1. a. Quels sont les restes possibles de la division euclidienne d'un entier naturel n par 7 ? b. Montrer que parmi les entiers a₁ = 1, a₂ = 11, a₃ = 111, a₄ = 1111, a₅ = 11111, a₆ = 111111, a₇ = 1111111, a₈ = 11111111, il y a au moins deux qui ont le même reste dans la division euclidienne par 7. On note a_k et a_{k'} deux de ces entiers. c. Montrer que a_k − a_{k'} est divisible par 7 et en déduire qu'il existe un entier naturel non nul divisible par 7 dont l'écriture décimale ne contient que des 0 ou des 1. 3 [sic, lire 2]. Montrer que pour tout entier naturel non nul n, il existe un entier naturel non nul divisible par n dont l'écriture décimale ne contient que des 0 ou des 1.
  - Vérification du lecteur : restes par 7 de a₁ à a₈ : 1, 4, 6, 5, 2, 0, 1, 4 ; a₆ = 111111 est lui-même multiple de 7.

### Avec l'ordinateur (p.141) : Système de numération

À l'aide d'un tableur, déterminer l'écriture dans une base b d'un nombre donné N. N est écrit dans la cellule A2 et la base b dans B2. Dans la cellule A3 on inscrit la formule `=ENT(A2/B$2)`. (Le manuel n'imprime pas les autres formules : la colonne D donne les restes, D1 pour A2, D2 pour A3, etc.)

Feuille imprimée pour N = 2435 et b = 6 :

| ligne | A (« Entrer N dans la case A2 ») | B (« base b: ») | C | D |
| --- | --- | --- | --- | --- |
| 1 | (titre) | (titre) | chiffre des unités | 5 |
| 2 | 2435 | 6 | xb | 3 |
| 3 | 405 |  | xb² | 1 |
| 4 | 67 |  | xb^3 | 5 |
| 5 | 11 |  | xb^4 | 1 |
| 6 | 1 |  | xb^5 | 0 |
| 7 | 0 |  | xb^6 | 0 |
| 8 à 17 | 0 |  |  | 0 |

Ligne 21 : « 2435 s'écrit en base 6 : 1 5 1 3 5 ». (Lecteur : 1 × 6⁴ + 5 × 6³ + 1 × 6² + 3 × 6 + 5 = 2435, juste.)

### Math-culture (p.142) : Principe de récurrence et induction

Citation d'Henri Poincaré (imprimé « Poincarré » [sic]), *La science et l'hypothèse* (imprimé « la science et son hypothèse » [sic]). Idées : le principe par récurrence est toujours utile, il fait franchir d'un bond autant d'étapes que l'on veut et dispense de vérifications fastidieuses ; il devient indispensable dès que l'on vise le théorème général. Analogie avec l'induction des sciences physiques, mais une différence essentielle : l'induction physique est toujours incertaine, car elle repose sur la croyance à un ordre général de l'Univers ; la démonstration par récurrence s'impose nécessairement, « parce qu'elle n'est que l'affirmation d'une propriété de l'esprit lui-même ». (Une ligne isolée « Histoire des systèmes de numération » termine la page, sans texte.)

### Notations et vocabulaire du manuel

- PGCD noté **a ∧ b**, PPCM noté **a ∨ b** (pas de PGCD(a, b)). « plus grand commun diviseur », « plus petit commun multiple ».
- « a est divisible par d », « d divise a », « d est un diviseur de a », « a est un multiple de d ». Le symbole « | » n'est pas employé.
- Propriété **P_n** (indice), principe de récurrence, « montrer par récurrence que ».
- Division euclidienne : a = bq + r, 0 ≤ r < b ; quotient q, reste r. Restes successifs r₁, r₂, … ; algorithme d'Euclide ; dernier reste non nul.
- « premiers entre eux », « forme irréductible », « Lemme de Gauss ».
- Écriture décimale d'un entier : chiffres surmontés d'une barre (p.138, 140) ; sans barre p.127 et p.129 (46a2, 10ab8c). Base a, chiffres de la base.
- Ensemble ℕ (lettre ajourée).

### Figures

Aucune figure géométrique. Tableaux à redessiner : grille de l'activité 3 (p.127), tableau d'Euclide (p.132), tableau à double entrée des PGCD (p.134), feuille de tableur (p.141), tous décrits plus haut. Tableau complet n ∧ m (complément du lecteur) :

| n \ m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **1** | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **2** | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 |
| **3** | 1 | 1 | 3 | 1 | 1 | 3 | 1 | 1 | 3 | 1 |
| **4** | 1 | 2 | 1 | 4 | 1 | 2 | 1 | 4 | 1 | 2 |
| **5** | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 1 | 1 | 5 |
| **6** | 1 | 2 | 3 | 2 | 1 | 6 | 1 | 2 | 3 | 2 |
| **7** | 1 | 1 | 1 | 1 | 1 | 1 | 7 | 1 | 1 | 1 |
| **8** | 1 | 2 | 1 | 4 | 1 | 2 | 1 | 8 | 1 | 2 |
| **9** | 1 | 1 | 3 | 1 | 1 | 3 | 1 | 1 | 9 | 1 |
| **10** | 1 | 2 | 1 | 2 | 5 | 2 | 1 | 2 | 1 | 10 |

### Bornes de scope (chapitre 19)

- ✅ INCLUS : principe de récurrence (à partir de n₀) ; divisibilité dans ℕ, diviseurs, multiples ; critères par 2, 3, 4, 5, 6, 8, 9, 11, 15 ; combinaisons linéaires αa + βb (α, β ∈ ℕ) ; division euclidienne dans ℕ et étude des restes ; PGCD, algorithme d'Euclide, diviseurs communs ; entiers premiers entre eux, fractions irréductibles ; lemme de Gauss, équations du type αa = βb ; PPCM, relation (a ∧ b)(a ∨ b) = ab ; systèmes somme/produit et PGCD/PPCM ; numération en base a.
- ⛔ NON traité dans ce chapitre : la divisibilité dans ℤ et la division euclidienne dans ℤ ; les **congruences** (ni le mot, ni la notation ≡) ; l'identité et le théorème de **Bézout** (jamais nommés : la Situation 1 utilise seulement une combinaison égale à ±1) ; la résolution générale de ax + by = c ; le petit théorème de Fermat ; les nombres premiers et la décomposition en facteurs premiers (chapitre 20), malgré l'ex. 12, 2.b ; la récurrence forte.

### Lecture

- Pages vues en image : 126 à 142 (toutes). Pages 138 et 141 agrandies. Réponses du lecteur contrôlées par calcul machine.
- Erreurs imprimées : p.131 act. 4, « n ≥ 0 » pour 2⁴ⁿ (n ≥ 1, car 2⁰ a pour reste 1) ; p.132 act. 4, « 0 ≤ r < q » pour 0 ≤ r < b ; p.133, « r₁ = r₂q₂ + r₃ » pour r₂q₃ + r₃ ; p.133 act. 1, « b = 1100 » pour a = 1100 ; p.137 QCM 3, « entiers naturel » ; p.138, « a, b, γ » pour α, β, γ ; p.138 question 2, « xy » en base 7 pour yx ; p.139 ex. 7, aucune solution ; p.140 ex. 13, question 3 pour 2 ; p.142, « Poincarré » et « la science et son hypothèse ».
- Énoncés à préciser : p.136 act. 4 (n = 2 convient à la lettre ; réponse attendue 7252) ; p.130 act. 2, « a − b » sans la condition a ≥ b, donnée ensuite dans l'encadré ; p.135, l'encadré du lemme de Gauss n'introduit pas c.
- Aucun `[?]` restant.

## 2.20 Chapitre 20 : Les nombres premiers (manuel 222344P00, tome 2, chapitre 8, p.143-155)

**Page de garde (p.143)** : tome 2, chapitre 8. Citation : « Ne t'inquiète pas si tu as des difficultés en maths, je peux t'assurer que les miennes sont bien plus importantes ! » (Einstein).

Plan du manuel : 1. Nombres premiers ; 2. Le théorème fondamental de l'arithmétique. Puis QCM – Vrai – Faux, Mobiliser ses compétences (1 situation : cryptage), Exercices et problèmes (17), Avec l'ordinateur, Math-culture.

### Pour commencer (p.144)

- **Activité 1** (p.144) : 1. Le nombre 10346² − 10345² est-il premier ? 2. Le nombre 12345678987654321⁴ − 123456789⁴ est-il premier ?
  - Vérification du lecteur : 1. non : 10346 + 10345 = 20691 = 3² × 11² × 19. 2. non (différence de deux carrés, divisible par la différence des deux nombres).
- **Activité 2** (p.144) : 1. Déterminer le reste de la division euclidienne par 3 de 2, 2², 2³, 2⁴ et 2⁵. 2. Reste de la division euclidienne de 2²ⁿ par 3, n ≥ 1 ? 3. Reste de la division euclidienne de 2²⁰⁰⁶ + 1 par 3 ?
  - Vérification du lecteur : 1. 2, 1, 2, 1, 2 ; 2. 1 ; 3. 2.
- **Activité 3** (p.144) : combien y a-t-il de 0 à la fin de 100! ? (Lecteur : 24, car 20 multiples de 5 et 4 multiples de 25.)

### Cours : activités

**1. Nombres premiers** (p.145-147)

- **Activité 1** (p.145) : dire si chacun des entiers est premier ou composé : 4325463213 ; 56789101244 ; 235525752.
  - Vérification du lecteur : tous composés (le premier est divisible par 3, les deux autres par 2).
- **Activité 2** (p.145) : n entier naturel. 1. Factoriser 5n² − 9n. 2. Pour quelle(s) valeur(s) de n, l'entier 5n² − 9n est-il premier ? (Lecteur : n(5n − 9) ; n = 2 seulement, valeur 2.)
- **Activité 3** (p.145) : 1. p entier naturel non nul ; montrer que l'un des entiers p, p + 2, p + 4 est divisible par 3. 2. En déduire qu'il existe un unique triplet d'entiers naturels (p, p + 2, p + 4) tel que p, p + 2, p + 4 soient premiers. (Lecteur : (3, 5, 7).)
- **Activité 4** (p.145) : n entier naturel composé supérieur à 1 et p le plus petit diviseur de n, distinct de 1. Montrer que p est premier.
- **Activité 5** (p.145) : n > 1 entier naturel composé, p le plus petit diviseur de n distinct de 1. Montrer que p² ≤ n. (« L'activité précédente nous donne un critère pour savoir si un entier naturel est composé. »)
- **Activité 6** (p.146) : montrer que 1907 et 1997 sont premiers. (Lecteur : tester les premiers jusqu'à 43 ; 43² = 1849, 47² = 2209.)
- **Activité 7** (p.146) : tableau des entiers n tels que 2 ≤ n ≤ 50 (9 colonnes : 2 à 10, 11 à 19, 20 à 28, 29 à 37, puis 39 à 47, 48 à 50 ; **38 manque** dans le tableau imprimé [sic]).
  1. a. Encercler 2, puis barrer tous les multiples de 2 distincts de 2. b. Quel est le plus petit entier naturel strictement supérieur à 2, non barré ? Pourquoi est-il premier ? c. Encercler cet entier et barrer tous ses multiples [distincts de lui].
  2. On se propose de déterminer tous les nombres premiers inférieurs à 46. Expliquer pourquoi il suffit de barrer les multiples de 2, 3, 5. « Le procédé utilisé dans la question précédente est connu sous le nom de crible d'Eratosthène. »
  3. Utiliser le crible d'Ératosthène pour donner la liste des nombres premiers inférieurs à 200.
  - Vérification du lecteur (46 nombres) : 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199.
- **Activité 8** (p.146) : 1. Calculer 6!. 2. Montrer que chacun des entiers 6! + 2 ; 6! + 3 ; 6! + 4 ; 6! + 5 ; 6! + 6 est composé. 3. L'entier 6! + 1 est-il composé ? 4. L'entier 6! + 7 est-il composé ?
  - Vérification du lecteur : 720 ; 721 = 7 × 103 est composé ; 727 est premier.
- **Activité 9** (p.146) : 1. Montrer que si p est premier et impair, alors il est de la forme 4m + 1 ou 4m + 3, m ∈ ℕ. 2. Peut-on affirmer que tout entier naturel de la forme 4m + 1 ou 4m + 3 est premier ? (Lecteur : non ; 9 = 4 × 2 + 1, 15 = 4 × 3 + 3.)
- **Activité 10** (p.146) : q nombre premier, a = 2q + 1 et b = 2 + q.
  1. q ∈ {3, 5, 7, 11, 13, 17, 19, 23}. a. Pour chaque valeur de q, déterminer les diviseurs premiers de a. b. De même pour b.
  2. p et q deux nombres premiers distincts. a. Montrer que l'entier naturel b = p + q admet un diviseur premier distinct de p et de q. b. Utiliser un raisonnement par l'absurde pour montrer que l'entier naturel a = pq + 1 admet un diviseur premier distinct de p et de q.
  - Vérification du lecteur :

  | q | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | a = 2q + 1 | 7 | 11 | 15 | 23 | 27 | 35 | 39 | 47 |
  | diviseurs premiers de a | 7 | 11 | 3, 5 | 23 | 3 | 5, 7 | 3, 13 | 47 |
  | b = q + 2 | 5 | 7 | 9 | 13 | 15 | 19 | 21 | 25 |
  | diviseurs premiers de b | 5 | 7 | 3 | 13 | 3, 5 | 19 | 3, 7 | 5 |

- **Activité 11** (p.147) : but : montrer qu'il existe une infinité de nombres premiers. On suppose que la liste est finie : p₁, p₂, …, p_k. n = p₁ × p₂ × … × p_k + 1. 1. Montrer que n n'est divisible par aucun des nombres premiers p₁, p₂, …, p_k. 2. Conclure.
- **Activité 12** (p.147) : 1. Vérifier que le 3ᵉ nombre premier est inférieur à 2 × 3 + 1. 2. Vérifier que le 4ᵉ nombre premier est inférieur à 2 × 3 × 5 + 1. 3. n entier naturel non nul, p_n le nᵉ nombre premier. Montrer que p_n ≤ p₁ × p₂ × … × p_{n−1} + 1. (La formule n'a de sens que pour n ≥ 2.)

**2. Le théorème fondamental de l'arithmétique** (p.147-149)

- **Activité 1** (p.147) : décomposer en produit de facteurs premiers 5625 ; 4160 ; 14641. (Lecteur : 3² × 5⁴ ; 2⁶ × 5 × 13 ; 11⁴.)
- **Activité 2** (p.147) : montrer que tout entier naturel n ≥ 2 se décompose en un produit fini de nombres premiers. 1. Vérifier la propriété pour n = 2. 2. n ≥ 2 ; on suppose que pour tout entier k tel que 2 ≤ k ≤ n, k se décompose en un produit fini de nombres premiers. Montrer alors que n + 1 est soit premier, soit égal à pm où p est un nombre premier et m < n + 1. 3. Conclure.
- **Activité 3** (p.148) : 1. Décomposer en facteurs premiers a = 120 et b = 75. 2. En déduire une décomposition en facteurs premiers de ab, a², b⁸, a² ∨ b⁸ et a² ∧ b⁸.
  - Vérification du lecteur : a = 2³ × 3 × 5 ; b = 3 × 5² ; ab = 2³ × 3² × 5³ ; a² = 2⁶ × 3² × 5² ; b⁸ = 3⁸ × 5¹⁶ ; a² ∨ b⁸ = 2⁶ × 3⁸ × 5¹⁶ ; a² ∧ b⁸ = 3² × 5².
- **Activité 4** (p.148) : 1. a. Décomposer en facteurs premiers 9801 ; 57600 ; 105625. b. En déduire que chacun de ces entiers est un carré parfait. 2. a. Montrer que 151875 n'est pas un carré parfait. b. Quel est le plus petit entier naturel par lequel il faut multiplier 151875 pour obtenir un carré parfait ?
  - Vérification du lecteur : 9801 = 3⁴ × 11² = 99² ; 57600 = 2⁸ × 3² × 5² = 240² ; 105625 = 5⁴ × 13² = 325² ; 151875 = 3⁵ × 5⁴ ; il faut multiplier par 3 (455625 = 675²).
- **Activité 5** (p.148) : 1. a. Montrer que 2311 est un nombre premier. b. Donner tous les diviseurs de 2311²⁰⁰⁶. c. Calculer la somme de tous ces diviseurs. 2. a. Montrer que 5113 est un nombre premier. b. Donner tous les diviseurs de 5113²⁰⁰⁵. c. Calculer la somme de tous ces diviseurs. 3. a. Dénombrer tous les diviseurs de 2311²⁰⁰⁶ × 5113²⁰⁰⁵. b. Calculer la somme de tous ces diviseurs.
  - Vérification du lecteur : 2311 et 5113 sont bien premiers ; diviseurs 2311ᵏ, 0 ≤ k ≤ 2006, de somme (2311²⁰⁰⁷ − 1)/2310 ; diviseurs 5113ᵏ, 0 ≤ k ≤ 2005, de somme (5113²⁰⁰⁶ − 1)/5112 ; nombre : 2007 × 2006 = 4026042 ; somme : produit des deux sommes.
- **Activité 6** (p.148) : a et b entiers naturels, p nombre premier qui divise le produit ab. Montrer que si p ne divise pas a alors p divise b.
- **Activité 7** (p.148) : déterminer tous les entiers naturels a et b tels que : 1. 3a = 2b ; 2. 5a = 33b ; 3. 11(a − 2) = 10(b − 3).
  - Vérification du lecteur (k ∈ ℕ) : 1. (2k, 3k) ; 2. (33k, 5k) ; 3. (10k + 2, 11k + 3).
- **Activité 8** (p.149) : 1. Vérifier que 5 divise C₅ᵏ, pour tout k = 1, 2, 3, 4. 2. Vérifier que 7 divise C₇ᵏ, pour tout k = 1, 2, …, 6. 3. p nombre premier. a. Vérifier que k·C_p^k = p·C_{p−1}^{k−1}, pour tout k = 2, 3, …, p − 1. b. En déduire que p divise C_p^k, pour tout k = 1, 2, …, p − 1.
- **Activité 9** (p.149) : 1. Montrer que si p est un nombre premier alors pour tous entiers naturels a et b, (a + b)ᵖ − (aᵖ + bᵖ) est divisible par p. 2. En déduire par récurrence sur a que pour tout entier naturel a et tout nombre premier p, p divise aᵖ − a. 3. Montrer que pour tout nombre premier p et tout entier naturel a non divisible par p, p divise aᵖ⁻¹ − 1.
- **Activité 10** (p.149) : p nombre premier, a et b entiers naturels. 1. Montrer que si p divise b² alors p divise b. 2. Montrer que si p est un diviseur commun de a et de b² alors p divise a ∧ b. 3. En déduire que si a et b sont premiers entre eux alors a et b² sont premiers entre eux.
- **Activité 11** (p.149) : f(x) = 8x³ − 16x − 3.
  1. a. Montrer que si n est un entier naturel tel que f(n) = 0, alors n divise 3. b. En déduire que f n'admet pas de racine entière.
  2. On cherche si f admet une racine rationnelle positive. a et b entiers naturels premiers entre eux, vérifiant f(a/b) = 0. a. Montrer que 8a³ − 16ab² − 3b³ = 0. b. En déduire que a divise 3 et que b divise 8. c. Conclure.
  - Vérification du lecteur : f(1) = −11, f(3) = 165 ; parmi a ∈ {1, 3}, b ∈ {1, 2, 4, 8}, seul a/b = 3/2 convient (27 − 24 − 3 = 0). f(x) = (2x − 3)(4x² + 6x + 1). La question 1 n'exclut que les racines entières naturelles ; les autres racines (−3 ± √5)/4 sont irrationnelles.

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.145) : « Un entier naturel p ≥ 2 est dit premier, si ses seuls diviseurs sont 1 et lui-même. »

> **Encadré bleu** (p.145) : « Un entier naturel, distinct de 1, non premier est appelé entier composé. »

> **Théorème** (p.145 ; second point démontré par l'élève dans l'activité 4) : « • Tout entier naturel différent de 1 admet au moins un diviseur premier.
> • Si n est un entier naturel distinct de 1, alors le plus petit diviseur de n distinct de 1 est premier. »

> **Théorème** (p.145 ; préparé par l'activité 5) : « Un entier naturel n > 1 est composé, si et seulement si, il admet un diviseur premier inférieur ou égal à √n. »
> [Lecteur : il faut lire « un diviseur premier p ≤ √n », ce qui exclut n lui-même puisque √n < n.]

> **Texte hors encadré** (p.145) : « Le théorème précédent nous affirme que pour examiner si un nombre est premier, il suffit de voir qu'il n'est divisible par aucun entier premier inférieur ou égal à sa racine carrée. »

> **Théorème d'Euclide** (p.147 ; démontré par l'élève dans l'activité 11, par l'absurde) : « Il existe une infinité de nombres premiers. »

> **Théorème** (p.147 ; démontré par l'élève dans l'activité 2) : « Tout entier naturel n supérieur ou égal à 2, se décompose en un produit fini de nombres premiers. »

> **Théorème (admis)** (p.148 ; « En admettant l'unicité de cette décomposition à l'ordre des facteurs près, on peut énoncer le théorème suivant qui donne la décomposition canonique d'un entier naturel non nul. ») : « Pour tout entier naturel n ≥ 2, il existe des nombres premiers distincts deux à deux p₁, …, p_k et des entiers naturels non nuls a₁, …, a_k tels que p₁ < p₂ < … < p_k et n se décompose de façon unique sous la forme n = p₁^{a₁} × p₂^{a₂} × … × p_k^{a_k}. »

> **Encadré bleu, carré parfait** (p.148) : « Un entier naturel est un carré parfait lorsque sa racine carrée est un entier naturel. »

> **Théorème** (p.148 ; démontré par l'élève dans l'activité 6) : « Soit a et b deux entiers naturels et p un nombre premier qui divise le produit ab. Si p ne divise pas a alors p divise b. »

> **Petit théorème de Fermat** (p.149 ; démontré par l'élève dans l'activité 9) : « Soit p un nombre premier et a un entier naturel. Alors p divise aᵖ – a. »
> (La forme « p divise aᵖ⁻¹ − 1 si p ne divise pas a » est démontrée dans l'activité 9, question 3, mais n'est pas dans l'encadré.)

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.151)

- **Situation : Cryptage**. a et b entiers naturels donnés. Le cryptage affine consiste à chiffrer chaque lettre de l'alphabet par un nombre x de 0 jusqu'à 25, puis à associer au rang x le reste y de la division euclidienne de ax + b par 26. Crypter un mot : remplacer chaque lettre de rang x par la lettre de rang y associé à x. Décrypter : remplacer chaque lettre de rang y par la lettre de rang x tel que x est associé à y.
  1. a = 3 et b = 5. a. Compléter le tableau :

  | En clair | A | B | C | … | Z |
  | --- | --- | --- | --- | --- | --- |
  | Rang x | 0 | 1 | 2 |  | 25 |
  | Rang y | 5 | 8 | 11 |  | 2 |
  | En crypté | F | I | L |  | C |

  b. Crypter les mots VIE, MATHEMATIQUES. c. Décrypter les mots PRE, KNSDHDR. d. Montrer que si deux entiers x et x' vérifient 0 ≤ x ≤ 25, 0 ≤ x' ≤ 25, et si 3x + 5 et 3x' + 5 ont le même reste dans la division euclidienne par 26, alors x = x'. e. En déduire que deux lettres distinctes sont cryptées par deux lettres distinctes.
  3 [sic, lire 2]. a = 2 et b = 5. Donner un exemple de lettres distinctes qui ont le même cryptage.
  4 [sic, lire 3]. Montrer que deux lettres distinctes sont cryptées par deux lettres distinctes si et seulement si a et 26 sont premiers entre eux. a. On suppose a et 26 premiers entre eux. Montrer que si 0 ≤ x ≤ 25, 0 ≤ x' ≤ 25 et si ax + b et ax' + b ont le même reste dans la division euclidienne par 26, alors x = x'. b. On suppose que a et 26 ne sont pas premiers entre eux ; d = a ∧ 26 et k l'entier tel que 26 = dk. Montrer que b et ak + b ont le même reste dans la division euclidienne par 26. En déduire que si λ désigne la lettre de rang k alors A et λ sont cryptées par la même lettre. c. Conclure.
  - Vérification du lecteur : alphabet A…Z crypté en F I L O R U X A D G J M P S V Y B E H K N Q T W Z C ; VIE → QDR ; MATHEMATIQUES → PFKARPFKDBNRH ; PRE → MER ; KNSDHDR → TUNISIE ; avec a = 2, b = 5 : A et N (rangs 0 et 13) sont cryptés par F.

### QCM (p.150) : « Cocher la réponse exacte. »

1. Un seul parmi ces nombres est un nombre premier, lequel ? ☐ 1700 ; ☐ 1091 ; ☐ 1953.
2. La décomposition en facteurs premiers du nombre 24 × 36 × 42 est : ☐ 2 × 3 × 7 ; ☐ 2⁶ × 3⁴ × 7 × 11 ; ☐ 2⁶ × 3⁴ × 7.
3. Un seul parmi ces nombres est divisible par 60, lequel ? ☐ 2 × 3² × 5 × 11 ; ☐ 2² × 3⁴ × 13 ; ☐ 2⁵ × 3² × 5⁴.
4. Le nombre 2⁵ × 3⁷ × 5² × 11² est divisible par le cube de : ☐ 8 ; ☐ 55 ; ☐ 9.
5. 11 divise : ☐ 2121 ; ☐ 2¹⁰ − 1 ; ☐ 2100.

**Réponses (complément du lecteur)** : 1 → 1091 (1953 = 3² × 7 × 31) ; 2 → 2⁶ × 3⁴ × 7 ; 3 → 2⁵ × 3² × 5⁴ (60 = 2² × 3 × 5) ; 4 → 9 (9³ = 3⁶ ; 8³ = 2⁹ ; 55³ = 5³ × 11³) ; 5 → 2¹⁰ − 1 (1023 = 11 × 93 ; c'est aussi le petit théorème de Fermat).

### Vrai ou faux (p.150) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Deux nombres premiers distincts sont premiers entre eux.
2. Si la somme de deux entiers non nuls est un nombre premier, alors ces deux nombres sont premiers entre eux.
3. Il existe deux nombres consécutifs premiers strictement supérieurs à 2.
4. Il existe deux nombres impairs consécutifs dont la somme est un nombre premier.
5. La somme de trois entiers non nuls consécutifs est un nombre premier.

**Réponses (complément du lecteur)** : 1 V ; 2 V (un diviseur commun d divise la somme p ; d = p est impossible car chaque terme est < p) ; 3 F (l'un des deux est pair et > 2) ; 4 F (somme paire ≥ 4) ; 5 F (somme 3 × le nombre du milieu, ≥ 6).

### Exercices et problèmes (p.152-154) : 17 exercices

- **Ex. 1** (p.152) : combien y a-t-il de nombres premiers compris entre 100 et 200 dont le chiffre des unités est : 1. 1 ? 2. 3 ? 3. 7 ?
  - Vérification du lecteur : 5 (101, 131, 151, 181, 191) ; 5 (103, 113, 163, 173, 193) ; 6 (107, 127, 137, 157, 167, 197).
- **Ex. 2** (p.152) : pour quelles valeurs de n le nombre est-il premier ? 1. n² ; 2. n² + 2n + 1 ; 3. n² + 3n + 2 ; 4. n² + 4n + 3. (Lecteur, n ∈ ℕ : aucune ; aucune ; n = 0 ; n = 0.)
- **Ex. 3** (p.152) : 1. Quels sont les entiers naturels dont le carré divise 468 ? 2. Résoudre dans ℕ l'équation n²(2n + 1) = 468. (Lecteur : 468 = 2² × 3² × 13 ; 1, 2, 3, 6 ; n = 6.)
- **Ex. 4** (p.152) : 1. Montrer que pour tout entier n ≥ 2, les entiers n! + 2, n! + 3, …, n! + n sont composés. 2. Trouver huit entiers naturels consécutifs qui ne sont pas premiers. (Lecteur : par exemple 9! + 2 à 9! + 9 ; ou 114 à 121.)
- **Ex. 5** (p.152) : 1. Montrer qu'au moins un des entiers naturels n + 1, n + 3, n + 7, n + 9, n + 13 et n + 15 est divisible par 5. 2. Pour quelles valeurs de n ces six entiers sont-ils tous premiers ? (Lecteur : n = 4 seulement : 5, 7, 11, 13, 17, 19.)
- **Ex. 6** (p.152) : un entier naturel est dit parfait s'il est la somme de tous ses diviseurs, excepté lui-même. Exemples : 6 = 1 + 2 + 3 ; 28 = 1 + 2 + 4 + 7 + 14. 1. Montrer que 496 et 8128 sont parfaits. 2. Montrer que 7242 n'est pas parfait. 3. k entier naturel non nul. a. 2ᵏ est-il parfait ? b. 3 × 2ᵏ est-il parfait ?
  - Vérification du lecteur : 496 = 2⁴ × 31, 8128 = 2⁶ × 127 ; 7242 = 2 × 3 × 17 × 71, somme de ses diviseurs autres que lui-même 8310 ; 3. a. non (somme 2ᵏ − 1) ; b. seulement pour k = 1 (6).
- **Ex. 7** (p.152) : φ(n) est le nombre des entiers naturels inférieurs ou égaux à n et premiers avec n. Exemple : 1 et 5 pour 6, φ(6) = 2. 1. Déterminer φ(8), φ(11) et φ(24). 2. p nombre premier, déterminer φ(p), φ(p²). (Lecteur : 4 ; 10 ; 8 ; p − 1 ; p² − p.)
- **Ex. 8** (p.152) : 1. Expliquer pourquoi tout entier naturel peut s'écrire de la forme 8k, 8k + 1, …, 8k + 6 ou 8k + 7, k ∈ ℕ. 2. Montrer qu'un entier premier impair est nécessairement de la forme 8k + 1, 8k + 3, 8k + 5 ou 8k + 7, k ∈ ℕ. 3. Donner des exemples d'entiers naturels de ces formes qui ne sont pas premiers. (Lecteur : 9, 27, 21, 15.)
- **Ex. 9** (p.152) : 1. Montrer que pour tous entiers naturels n et x non nuls, x − 1 divise xⁿ − 1 [prendre x ≥ 2 : un diviseur est non nul]. 2. En déduire que si a et b sont deux entiers non nuls, alors 2ᵃᵇ − 1 est divisible par 2ᵃ − 1 et par 2ᵇ − 1. 3. n entier naturel non nul. Montrer que si 2ⁿ − 1 est premier alors n est premier. 4. Calculer 2¹¹ − 1. Ce nombre est-il premier ? (Lecteur : 2047 = 23 × 89, non.)
- **Ex. 10** (p.152) : 1. f(n) = n² + n + 41. a. Vérifier que f(3), f(5) et f(39) sont des nombres premiers. b. Vérifier que f(40) et f(41) sont des nombres composés. 2. f(n) = an² + bn + c, a, b et c entiers naturels non nuls. a. On pose f(n) = k. Montrer que k divise f(n + k). b. En déduire qu'il existe au moins un entier naturel m tel que f(m) soit un entier composé.
  - Vérification du lecteur : f(3) = 53, f(5) = 71, f(39) = 1601 ; f(40) = 1681 = 41², f(41) = 1763 = 41 × 43.
- **Ex. 11** (p.153) : deux nombres premiers p et q sont jumeaux si q = p + 2 (3 et 5 ; 5 et 7 ; 41 et 43). p et q jumeaux. 1. Montrer que p et q sont impairs. 2. pq + 1 est un carré parfait. 3. pq + 1 est divisible par 4. 4. On suppose p ≥ 5. a. Par l'absurde, montrer que le reste de la division euclidienne par 3 de p est 2. b. En déduire que pq + 1 est divisible par 3. c. Énoncer la règle de divisibilité par 12. d. En déduire que pq + 1 est divisible par 12. 5. a. Montrer que si p ≥ 5, pq − 2 est divisible par 3. b. Déterminer p pour que pq − 2 soit premier.
  - Vérification du lecteur : pq + 1 = (p + 1)² ; 5. b. p = 3 (pq − 2 = 13).
- **Ex. 12** (p.153) : (u_n) définie par u_n = 2ⁿ + 3ⁿ. 1. a. Montrer que pour tout entier naturel n, 2ⁿ et 3ⁿ sont premiers entre eux. b. Montrer que pour tous entiers naturels non nuls x et y, (x + y) ∧ (2x + 3y) = x ∧ y. c. En déduire que u_n et u_{n+2} [sic, lire u_{n+1}] sont premiers entre eux. 2. a. Montrer que u_n ∧ u_{n+2} divise (5 × 2ⁿ) ∧ (5 × 3ⁿ). b. En déduire que u_n ∧ u_{n+2} = 1 ou 5. 3. a. Montrer par récurrence que u_{2k+1} est divisible par 5. b. En déduire que u_{2k+1} ∧ u_{2k+3} = 5. 4. a. Montrer par récurrence que u_{2k} n'est pas divisible par 5. b. En déduire que u_{2k} ∧ u_{2k+2} = 1.
  - Vérification du lecteur : u₀ à u₅ : 2, 5, 13, 35, 97, 275 ; u₁ ∧ u₃ = 5, donc la question 1.c est fausse telle qu'imprimée ; avec u_{n+1} = 2 × 2ⁿ + 3 × 3ⁿ, elle est juste.
- **Ex. 13** (p.153) : polynôme [p(x) =] x² + x + 11. 1. Vérifier que p(x + 1) = p(x) + 2(x + 1) et compléter le tableau pour x de 0 à 9 (valeurs données : p(0) = 11, p(1) = 13). Vérifier que tous les p(x) obtenus sont premiers. On dit qu'un entier naturel a est chanceux s'il est supérieur ou égal à 2 et si x² + x + a est premier pour tout x = 0, 1, …, a − 2. 2. a entier naturel et p_a(x) = x² + x + a. a. Montrer que a divise p_a(a) et divise p_a(a − 1). b. Montrer que si a est chanceux alors a est premier. c. Déterminer tous les nombres chanceux inférieurs ou égaux à 10.
  - Vérification du lecteur : 11, 13, 17, 23, 31, 41, 53, 67, 83, 101 ; c. 2, 3, 5 (7 échoue : 1 + 1 + 7 = 9).
- **Ex. 14** (p.153) : p ≥ 7 premier ; montrer que n = p⁴ − 1 est divisible par 240. 1. a. Restes possibles de la division euclidienne de p par 3 ? b. En déduire que n est divisible par 3. 2. a. En remarquant que p est impair, montrer qu'il existe un entier non nul k tel que p² − 1 = 4k(k + 1). b. En déduire que n est divisible par 16. 3. a. Restes possibles de la division euclidienne de p par 5. b. En déduire que n est divisible par 5. 4. a. Soit trois entiers naturels non nuls a, b et c tels que « a divise b, c divise b » [sic, lire a divise c, b divise c] et a et b sont premiers entre eux. Montrer que ab divise c. b. En déduire que 240 divise n. 5. Peut-on trouver quinze nombres premiers p₁, p₂, …, p₁₅ supérieurs ou égaux à 7 tels que l'entier A = p₁⁴ + p₂⁴ + … + p₁₅⁴ soit un nombre premier ?
  - Vérification du lecteur : 5. non : A = 240m + 15, donc 15 divise A et A > 15.
- **Ex. 15** (p.153) : a₁ = 2, a₂ = a₁ + 1, a₃ = a₁a₂ + 1, …, a_{n+1} = a₁a₂…a_n + 1. [1.] Compléter le tableau (n de 1 à 6 ; donnés : 2, 3, 7). 2. Montrer que si d divise a_i [d ≠ 1], il ne divise aucun des a_j, j > i. 3. Trouver le plus petit diviseur de a₅ = 1807, distinct de 1. 4. Montrer qu'il existe des nombres premiers p₁, p₂, p₃, …, p_n deux à deux distincts tels que p_n divise a_n pour tout n. 5. En déduire qu'il existe une infinité de nombres premiers.
  - Vérification du lecteur : a₄ = 43, a₅ = 1807 = 13 × 139, a₆ = 3263443.
- **Ex. 16** (p.154) : nombres de Fermat F_n = 2^(2ⁿ) + 1, n ∈ ℕ. 1. Compléter le tableau (n de 0 à 4 ; donnés : 3, 5, 17). 2. Montrer que pour tout n, F_{n+1} = F_n² − 2F_n + 2. 3. En déduire que pour tout n, F_{n+1} = F₀F₁…F_n + 2. 4. En déduire que si n et m sont distincts alors F_n et F_m sont premiers entre eux. 5. En déduire qu'il existe une infinité de nombres premiers. Note imprimée : « Fermat pensait que tous les F_n étaient premiers, mais Euler a trouvé la décomposition de F₅ = 4 294 967 297 = 641 × 6 700 417. »
  - Vérification du lecteur : F₃ = 257, F₄ = 65537 ; la décomposition de F₅ est juste.
- **Ex. 17** (p.154) : a₁ = 1, a₂ = 11, a₃ = 111, a₄ = 1111, a_n = 11…1 (n fois le chiffre 1). 1. a. Montrer que pour tout entier n ≥ 1, a_{n+1} = a_n + 10ⁿ. b. Montrer que si un nombre premier p est un diviseur commun de a_{n+1} et a_n alors p est soit 2, soit 5. c. En déduire que pour tout n ≥ 1, a_{n+1} et a_n sont premiers entre eux. 2. a. Écrire pour tout n ≥ 1, a_{n+2} en fonction de a_n. b. Montrer que pour tout k ≥ 1, 11 divise a_{2k}. c. Montrer que pour tout k ≥ 0, 11 ne divise pas a_{2k+1}. d. En déduire que pour tout n ≥ 1, a_{n+2} ∧ a_n = 1 si n est impair ; a_{n+2} ∧ a_n = 11 si n est pair.
  - Vérification du lecteur : a_{n+2} = 100a_n + 11 ; résultat d. contrôlé pour n = 1 à 7.

### Avec l'ordinateur (p.154) : fractions irréductibles et points à coordonnées entières

1. a, b, a' et b' quatre entiers naturels non nuls. Montrer que si a/b est une fraction irréductible et que a/b = a'/b' alors a = a' et b = b' [sic : faux tel quel, 1/2 = 2/4 ; il faut que les **deux** fractions soient irréductibles].
2. a. Ouvrir la figure BzouIni.fig (Cabri Géomètre II Plus ; on pourra déplacer les axes pour n'avoir que les points d'abscisses et d'ordonnées positives). b. Placer un point A en l'un des points de la grille (coordonnées (b, a)). c. Construire le segment [OA]. d. Trouver un moyen pour faire apparaître directement l'abscisse b et l'ordonnée a de A.
3. a. Pour une position donnée de la droite (OA) telle que a et b soient premiers entre eux, existe-t-il des points de coordonnées entières situés sur [OA] ? b. Choisir de nouveaux couples (b, a) d'entiers premiers entre eux et reprendre la question 3.a. c. Choisir deux entiers non premiers entre eux et reprendre la question 3.a. d. Quelle conjecture peut-on faire ? Prouver cette conjecture.
- Vérification du lecteur : si a ∧ b = 1, seuls O et A ont des coordonnées entières sur [OA] ; en général [OA] contient (a ∧ b) + 1 points à coordonnées entières.

### Math-culture (p.155) : Marin Mersenne

- Marin Mersenne, ecclésiastique français, étudie la question « Si p est un nombre premier, 2ᵖ − 1 est-il un nombre premier ? ». La réponse est non, mais il affirme à raison que c'est vrai pour p = 2, 3, 5, 7, 13, 17, 19, 31. Il ne démontre pas sa découverte et fait quelques erreurs sur des nombres plus grands.
- À partir du XVIIIᵉ siècle, course aux records. Leonhard Euler (1707-1783), suisse, prouve que 2³¹ − 1 est premier.
- « Aujourd'hui » (date du manuel) le plus grand nombre premier connu est le 43ᵉ nombre de Mersenne, 2³⁰⁴⁰²⁴⁵⁷ − 1, 9152052 chiffres, découvert le 15 décembre 2005 par le projet GIMPS. **Record périmé depuis : ne pas le présenter comme actuel.**
- Algorithme pour les nombres premiers inférieurs à 100 : écrire sur une ligne les multiples de 6 (6 à 96) ; au-dessus de 6k, écrire 6k − 1 ; au-dessous, 6k + 1. Tableau imprimé : 5, 11, 17, …, 95 / 6, 12, …, 96 / 7, 13, …, 97 (16 colonnes). On élimine de la première et de la troisième ligne les multiples de 5 et de 7. Quels sont les nombres qui restent dans les deux lignes extrêmes ? Expliquer cet algorithme, puis reprendre cette grille en partant des multiples de 6 jusqu'à 300.
  - Vérification du lecteur : en gardant 5 et 7 eux-mêmes, il reste tous les premiers de 5 à 97 (23 nombres) ; 2 et 3 sont à ajouter. Jusqu'à 300, éliminer aussi les multiples de 11, 13 et 17.

### Notations et vocabulaire du manuel

- « nombre premier », « entier composé » (0 non écarté explicitement), « facteurs premiers », « décomposition canonique », « carré parfait », « crible d'Eratosthène », « raisonnement par l'absurde ».
- n = p₁^{a₁} × … × p_k^{a_k}, p₁ < … < p_k. p_n : nᵉ nombre premier.
- PGCD a ∧ b, PPCM a ∨ b. Combinaisons notées **C_p^k** (C avec k en haut et p en bas). Factorielle n!.
- φ(n) (indicatrice, sans la nommer) ; nombres parfaits, jumeaux, chanceux, de Fermat, de Mersenne.
- « divise », « est divisible par » ; pas de symbole « | » ni de congruence.

### Figures

- **Tableau du crible (p.146)** : 9 colonnes, lignes : 2-10 ; 11-19 ; 20-28 ; 29-37 ; 39-47 ; 48-50. À redessiner en ajoutant 38.
- **Tableau de cryptage (p.151)** : recopié plus haut.
- **Écran Cabri (p.154)** : quart de plan, grille de points entiers, unité 1 sur chaque axe ; segment [OA] avec A(13, 7) ; affichage « le coefficient directeur de [OA] est 0,54 », « b = 13,00 cm », « a = 7,00 cm ».
- **Grille 6k − 1 / 6k / 6k + 1 (p.155)** : 3 lignes, 16 colonnes, décrite plus haut. Portrait de Mersenne.

### Bornes de scope (chapitre 20)

- ✅ INCLUS : nombre premier, entier composé ; plus petit diviseur ; test de primalité jusqu'à √n ; crible d'Ératosthène ; infinité des nombres premiers ; existence (démontrée) et unicité (admise) de la décomposition ; PGCD et PPCM par la décomposition ; carrés parfaits ; liste, nombre et somme des diviseurs d'une puissance d'un premier (et d'un produit de deux) ; p divise ab ; p divise C_p^k ; petit théorème de Fermat aᵖ − a ; racines rationnelles d'un polynôme à coefficients entiers ; cryptage affine.
- ⛔ NON traité dans ce chapitre : congruences et notation ≡ ; théorème de Bézout ; inverse modulo 26 ; formule générale du nombre de diviseurs (a₁ + 1)…(a_k + 1) énoncée comme théorème ; règle générale « min / max des exposants » énoncée pour PGCD et PPCM (elle n'apparaît que par l'activité 3) ; formule générale de φ(n) ; théorème de Wilson ; RSA.

### Lecture

- Pages vues en image : 143 à 155 (toutes). Réponses du lecteur contrôlées par calcul machine.
- Erreurs imprimées : p.146, 38 manque dans le tableau du crible ; p.151, questions numérotées 1, 3, 4 ; p.153 ex. 12, 1.c, « u_n et u_{n+2} » pour u_n et u_{n+1} ; p.153 ex. 14, 4.a, « a divise b, c divise b » pour a divise c, b divise c, et « entiers naturel » ; p.153 ex. 15, question 1 non numérotée, « Compléter tableau » ; p.154 Avec l'ordinateur 1, il manque l'hypothèse que a'/b' est irréductible.
- Énoncés à préciser : p.147 act. 12, 3 (n ≥ 2) ; p.152 ex. 9, 1 (x ≥ 2) ; p.153 ex. 13, le polynôme n'est pas nommé p(x) dans l'énoncé ; p.153 ex. 15, 2 (d ≠ 1) ; p.155, record de 2005 périmé.
- Aucun `[?]` restant.

## 2.21 Chapitre 21 : Vecteurs de l'espace (manuel 222344P00, tome 2, chapitre 9, p.156-175)

**Page de garde (p.156)** : tome 2, chapitre 9. Citation : « L'imagination est plus importante que la connaissance. » (Einstein).

Plan du manuel : 1. Vecteurs de l'espace ; 2. Opérations sur les vecteurs de l'espace (2.1 Addition des vecteurs ; 2.2 Multiplication d'un vecteur par un réel) ; 3. Vecteurs colinéaires – Repère cartésien d'une droite ; 4. Combinaison linéaire – Repère cartésien d'un plan ; 5. Bases – Repères cartésiens ; 6. Déterminant de trois vecteurs. Puis QCM – Vrai – Faux, Mobiliser ses compétences (2 situations), Exercices et problèmes (19), Avec l'ordinateur, Math-culture.

### Pour commencer (p.157)

- **Activité 1** (p.157) : ABCD tétraèdre (figure F1). I milieu de [BC], J milieu de [BD], K milieu de [AD], L milieu de [AC], G centre de gravité du triangle ABD. 1. Montrer que IJKL est un parallélogramme. Soit O son centre. 2. a. Montrer que A, C, J et G sont coplanaires. b. T symétrique de J par rapport à G. Montrer que la droite (LT) est parallèle aux droites (CG) et (OG). c. En déduire que C, O et G sont alignés.
- **Activité 2** (p.157) : ABCD tétraèdre (figure F2). I milieu de [AB], J milieu de [AC], K symétrique de D par rapport à A. Les droites (KI) et (KJ) coupent le plan (BCD) respectivement en M et N. 1. Reproduire la figure et construire M et N. 2. Montrer que (MN) et (BC) sont parallèles.
- **Activité 3** (p.157) : ABC triangle, P un point distinct de A, B et C (figure F3). A', B' et C' symétriques de P par rapport aux milieux respectifs de [BC], [CA] et [AB]. 1. On suppose que P appartient au plan (ABC). Montrer que (AA'), (BB') et (CC') sont concourantes. 2. En est-il de même lorsque P n'appartient pas au plan (ABC) ? (Lecteur : oui ; A' = B + C − P, donc [AA'], [BB'], [CC'] ont le même milieu.)

### Cours : activités

**1. Vecteurs de l'espace** (p.158-159). « On désigne par ℰ l'ensemble des points de l'espace. »

- **Activité 1** (p.158) : A, B, C, D, E et F six points de ℰ tels que [AC] et [BD] aient le même milieu et [AF] et [BE] aient le même milieu (figure F4). Montrer que [CE] et [DF] ont aussi le même milieu.
  1. On suppose A, B, C et E coplanaires. a. Montrer que les six points sont coplanaires. b. Montrer que [CE] et [DF] ont même milieu.
  2. On suppose A, B, C et E non coplanaires. a. Quelle est la position relative des droites (CD) et (EF) ? des plans (CBF) et (ADE) ? des droites (CF) et (DE) ? b. En déduire que [CE] et [DF] ont le même milieu.
- **Activité 2** (p.159) : ABCDEFGH cube (figure F5) ; I, J, K, L, M, N, O et P milieux respectifs [« respectives » sic] des arêtes [AB], [BF], [EF], [AE], [CD], [CG], [GH] et [DH]. 1. Nommer des vecteurs égaux à AB⃗ et des vecteurs égaux à BC⃗. 2. Quelle est la nature du solide IJKLMNOP ? Justifier.
  - Vérification du lecteur : AB⃗ = DC⃗ = EF⃗ = HG⃗ (= LJ⃗ = PN⃗) ; BC⃗ = AD⃗ = FG⃗ = EH⃗ = IM⃗ = JN⃗ = KO⃗ = LP⃗. IJKLMNOP est un parallélépipède rectangle : base carrée IJKL (côté a√2/2), hauteur a.
- **Activité 3** (p.159) : ABCDIJKL, CDEFKLMN et EFGHMNOP sont des parallélépipèdes (figure F6). Déterminer le point R : a. FR⃗ = NL⃗ ; b. PR⃗ = OG⃗ ; c. JR⃗ = PH⃗ ; d. HR⃗ = IJ⃗.
  - Vérification du lecteur : a. R = D ; b. R = H ; c. R = B ; d. R = G.

**2. Opérations sur les vecteurs de l'espace. 2.1 Addition des vecteurs** (p.159-160)

« Comme l'ensemble des vecteurs du plan, l'ensemble des vecteurs de l'espace est muni de deux opérations[,] l'addition et la multiplication par un réel. »

- **Activité 1** (p.160) : ABCDEFGH cube (figure F7 : face avant ABCD, face arrière EFGH, arêtes [AE], [BF], [CG], [DH]). 1. Calculer AB⃗ + CG⃗ ; BF⃗ + HG⃗ ; EH⃗ + CB⃗. 2. Calculer AB⃗ + AE⃗ + FG⃗ ; BF⃗ + BA⃗ + EH⃗ ; AB⃗ + GF⃗ + DH⃗.
  - Vérification du lecteur : 1. AF⃗ ; AF⃗ ; 0⃗. 2. AG⃗ ; BH⃗ ; DF⃗.
- **Activité 2** (p.160) : ABCDEF prisme à base triangulaire (figure F8 : bases ABC et DEF, arêtes [AD], [BE], [CF]). 1. a. Déterminer AB⃗ + AD⃗. b. Déterminer AE⃗ + BC⃗. 2. G défini par AG⃗ = AB⃗ + AC⃗ + AD⃗. Montrer que G est le symétrique de D par rapport au milieu I de l'arête [EF].
  - Vérification du lecteur : AE⃗ ; AF⃗ ; AG⃗ = AE⃗ + AF⃗ − AD⃗ (juste).

**2.2 Multiplication d'un vecteur par un réel** (p.160-161)

Texte (p.160) : « Soit 𝒟 une droite de l'espace. De façon analogue au plan, la donnée de deux points distincts de 𝒟 permet de munir la droite d'un repère affine (A, B) de sorte qu'à tout point M de 𝒟, on associe un unique réel α, appelé abscisse de M dans le repère (A, B). »

- **Activité 1** (p.161) : dessiner un tétraèdre ABCD, puis construire M, P, I et G tels que AM⃗ = −(1/2)AB⃗ ; BP⃗ = (1/3)BD⃗ ; 2IC⃗ + CD⃗ = 0⃗ ; AG⃗ − 2GI⃗ = 0⃗. (Lecteur : I milieu de [CD] ; G centre de gravité de ACD.)
- **Activité 2** (p.161) : simplifier 2(u⃗ − 3v⃗) + 3v⃗ − u⃗ ; √3(u⃗ + 3v⃗) − 3(√3 v⃗ − (1/√3)u⃗). (Lecteur : u⃗ − 3v⃗ ; 2√3 u⃗.)
- **Activité 3** (p.161) : ABCD tétraèdre ; G₁, G₂, G₃ et G₄ centres de gravité respectifs des faces ABC, ACD, ABD et BCD. 1. a. Calculer G₁A⃗ + G₁B⃗ + G₁C⃗. b. En déduire DG₁⃗ à l'aide de DA⃗, DB⃗ et DC⃗. 2. Calculer DG₁⃗ + BG₂⃗ + CG₃⃗ + AG₄⃗. 3. a. Exprimer G₁G₂⃗ à l'aide de BD⃗. b. G₂G₃⃗ à l'aide de BC⃗. c. G₃G₄⃗ à l'aide de AC⃗.
  - Vérification du lecteur : 0⃗ ; DG₁⃗ = (1/3)(DA⃗ + DB⃗ + DC⃗) ; 2. 0⃗ ; 3. (1/3)BD⃗ ; −(1/3)BC⃗ ; (1/3)AC⃗.

**3. Vecteurs colinéaires – Repère cartésien d'une droite** (p.162)

- **Activité 1** (p.162) : A point de l'espace, u⃗ vecteur non nul, B le point tel que u⃗ = AB⃗. 1. Déterminer l'ensemble des points M tels que AM⃗ et u⃗ sont colinéaires. 2. v⃗ vecteur non nul et colinéaire à u⃗, C un point distinct de A et B. Quel est l'ensemble des points M tels que CM⃗ et v⃗ sont colinéaires ?
- **Activité 2** (p.162) : 1. Dessiner un cube ABCDEFGH. Placer J tel que EJ⃗ = (3/4)AC⃗ et I tel que JI⃗ = EF⃗. 2. K tel que AK⃗ = 3AC⃗ + 4AB⃗. Montrer que (EI) est parallèle à (AK). 3. M et N les points de ℰ tels que EFIJABMN soit un parallélépipède. Montrer que A, C et N sont alignés.
  - Vérification du lecteur : EI⃗ = (3/4)AC⃗ + AB⃗, donc AK⃗ = 4EI⃗ ; AN⃗ = EJ⃗ = (3/4)AC⃗.
- **Activité 3** (p.162) : ABCD tétraèdre (figure F9), I milieu de [AB], J milieu de [AC], E et F tels que CE⃗ = (1/2)BC⃗ et AF⃗ = DE⃗. 1. Déterminer la droite 𝒟(C, IJ⃗). 2. Déterminer le point O, intersection de (IJ) et (AE). 3. Déterminer les droites 𝒟₁(O, DA⃗ + DE⃗), 𝒟₂(O, (1/2)BC⃗), 𝒟₃(E, DF⃗ − DA⃗).
  - Vérification du lecteur : 1. (BC) ; 2. O milieu de [AE] ; 3. (DF) ; (IJ) ; (DE).

**4. Combinaison linéaire – Repère cartésien d'un plan** (p.163-165)

- **Activité 1** (p.163) : dessiner un tétraèdre ABCD. Placer : 1. M tel que 4MA⃗ = −3AB⃗ + AC⃗ ; 2. N tel que −NA⃗ + NB⃗ + ND⃗ = 0⃗ ; 3. P tel que 2PC⃗ + PB⃗ − PD⃗ = 0⃗.
  - Vérification du lecteur : AM⃗ = (3/4)AB⃗ − (1/4)AC⃗ ; AN⃗ = AB⃗ + AD⃗ ; CP⃗ = (1/2)DB⃗.
- **Activité 2** (p.163) : ABCD tétraèdre, I et J milieux respectifs de [AB] et [CD]. 1. Montrer que 2IJ⃗ = AC⃗ + BD⃗. 2. Exprimer IJ⃗ en fonction de AD⃗ et BC⃗. (Lecteur : IJ⃗ = (1/2)(AD⃗ + BC⃗).)
- **Activité 3** (p.163) : u⃗ et v⃗ vecteurs de 𝒲 ; e⃗ = 2u⃗ − 3v⃗, f⃗ = u⃗ + (1/2)v⃗, g⃗ = −u⃗ + 5v⃗. 1. Calculer e⃗ + 2g⃗, puis exprimer v⃗ en fonction de e⃗ et g⃗. 2. Calculer « g⃗ = −u⃗ + 5v⃗ » [sic, lire 5e⃗ + 3g⃗], puis exprimer u⃗ en fonction de e⃗ et g⃗. 3. En déduire que f⃗ est une combinaison linéaire de e⃗ et g⃗.
  - Vérification du lecteur : e⃗ + 2g⃗ = 7v⃗ ; 5e⃗ + 3g⃗ = 7u⃗ ; f⃗ = (11/14)e⃗ + (4/7)g⃗.
- **Activité 4** (p.163) : A, B et C trois points non alignés, 𝒫 le plan (ABC). 1. M un point de 𝒫. La droite Δ passant par M et parallèle à (AC) coupe (AB) en H. La droite Δ' passant par M et parallèle à (AB) coupe (AC) en K. Montrer qu'il existe un unique couple (x, y) de réels tel que AM⃗ = xAB⃗ + yAC⃗. 2. α et β deux réels et N le point tel que AN⃗ = αAB⃗ + βAC⃗. Montrer que N appartient à 𝒫.
- (Pas d'activité 5 : le manuel passe de 4 à 6.)
- **Activité 6** (p.164) : ABCDEFGH parallélépipède (figure F10). 1. Dire si la famille est liée : a. {GH⃗, BE⃗, AE⃗} ; b. {EC⃗, EB⃗, FG⃗} ; c. {EC⃗, EB⃗, EH⃗} ; d. {AG⃗, AB⃗, AF⃗}. 2. Déterminer 𝒫(E, EF⃗, HC⃗), 𝒫'(D, AB⃗, GC⃗).
  - Vérification du lecteur : a. liée ; b. liée ; c. liée ; d. non liée. 2. HC⃗ = EB⃗, donc 𝒫 = (ABFE) ; GC⃗ = HD⃗, donc 𝒫' = (DCGH).
- **Activité 7** (p.164) : O, A et B trois points non alignés, C et D deux points distincts de ℰ. 1. On suppose (CD) parallèle au plan (OAB). a. Montrer qu'il existe un unique point E du plan (OAB) tel que CD⃗ = OE⃗. b. En déduire que {OA⃗, OB⃗, CD⃗} est une famille liée. 2. On suppose {OA⃗, OB⃗, CD⃗} liée. Montrer que (CD) est parallèle au plan (OAB). 3. A et B deux points distincts, u⃗, v⃗ et w⃗ trois vecteurs non nuls tels que v⃗ et w⃗ soient non colinéaires. Montrer que 𝒟(A, u⃗) est parallèle au plan 𝒫(B, v⃗, w⃗), si et seulement si, {u⃗, v⃗, w⃗} est liée.
- **Activité 8** (p.165) : A et B deux points distincts, u⃗, v⃗ non colinéaires et u'⃗, v'⃗ non colinéaires. Montrer que 𝒫(A, u⃗, v⃗) et 𝒫'(B, u'⃗, v'⃗) sont parallèles, si et seulement si, {u⃗, v⃗, u'⃗} et {u⃗, v⃗, v'⃗} sont liées.
- **Activité 9** (p.165) : ABCDEFGH parallélépipède. Montrer que les plans (ACF) et (DEG) sont parallèles.
- **Activité 10** (p.165) : SABCD pyramide dont la base est un parallélogramme ; I, J, K et L milieux des arêtes [SA], [SB], [SC], [SD] (lus sur la figure F11). 1. Montrer que (IK) est parallèle au plan (ABC). 2. Montrer que 𝒫(L, AC⃗, JK⃗) et (ABC) sont parallèles. 3. Donner un vecteur directeur de la droite passant par S et parallèle à l'intersection des plans (CIL) et (AJK). (Lecteur : BC⃗.)

**5. Bases – Repères cartésiens** (p.165-168)

- **Activité 1** (p.165) : ABCDEFGH cube (figure F12), O centre de la face EFGH, I milieu de [BF]. La famille est-elle liée ? Justifier. 1. {AB⃗, AD⃗, AE⃗} ; 2. {OI⃗, OD⃗, OF⃗} ; 3. {OI⃗, OD⃗, OE⃗}.
  - Vérification du lecteur : non ; oui (tous dans le plan (BDHF)) ; non.
- **Activité 2** (p.166) : O, I, J et K quatre points non coplanaires, M un point quelconque de ℰ. On mène de M la droite Δ parallèle à (OK) et le plan 𝒫 parallèle au plan (OIJ). 1. a. Montrer que Δ coupe (OIJ) en un point qu'on notera H. b. Montrer [que] la droite (OK) coupe 𝒫 en un point qu'on notera T. c. En déduire l'existence d'un unique triplet (x, y, z) de réels tel que OM⃗ = xi⃗ + yj⃗ + zk⃗. 2. Préciser (x, y, z) : a. M = O ; b. M = I ; c. M = J ; d. M = K ; e. M milieu de [JK] ; f. M symétrique de I par rapport à J. 3. i⃗ = OI⃗, j⃗ = OJ⃗, k⃗ = OK⃗ et u⃗ un vecteur quelconque. Montrer qu'il existe un unique triplet (x, y, z) de réels tel que u⃗ = xi⃗ + yj⃗ + zk⃗.
  - Vérification du lecteur : e. (0, 1/2, 1/2) ; f. (−1, 2, 0). Encadré bleu : « Le point H est le projeté de M sur le plan (OIJ) parallèlement à la droite (OK). Le point T est le projeté de M sur la droite (OK) parallèlement au plan (OIJ). »
- **Activité 3** (p.167) : ABCDMNPQ cube formé de huit petits cubes identiques (figure F13). Repère cartésien (O, OI⃗, OJ⃗, OK⃗). 1. Donner les coordonnées de A, B, Q, R, S et T. 2. Déterminer les points L(1, 1, 1), X(0, −1, 1), Y(−1, 0, −1) et Z(1, −1, 0).
  - Vérification du lecteur (I vers l'avant, J vers la droite, K vers le haut) : A(1, −1, −1), B(1, 1, −1), Q(−1, −1, 1), R(0, 1, 1), S(0, −1, −1), T(−1, 0, 1). L = N ; X = milieu de [MQ] ; Y = milieu de [CD] ; Z = E.
- **Activité 4** (p.167) : (i⃗, j⃗, k⃗) base de 𝒲 ; u⃗(a, b, c), v⃗(a', b', c') et α un réel. Déterminer les composantes de u⃗ + v⃗ et de αu⃗.
- **Activité 5** (p.167) : (O, i⃗, j⃗, k⃗) repère cartésien. 1. a. M(x, y, z), N(x', y', z'). Déterminer les composantes de MN⃗. b. Déterminer les coordonnées du milieu I de [MN]. 2. A(2, −1, 1/2). a. Déterminer les coordonnées du point B tel que AB⃗(−1, 2, 1). b. Placer A et B. c. I milieu de [OA]. Déterminer les coordonnées du point J tel que IJ⃗ = OI⃗ + AB⃗.
  - Vérification du lecteur : B(1, 1, 3/2) ; I(1, −1/2, 1/4) ; J(1, 1, 3/2), donc J = B.
- **Activité 6** (p.168) : ABCDEFGH cube de centre O, I, J, K, L, S et T centres des faces (figure F14). 1. Repère (A, AB⃗, AD⃗, AE⃗). a. Déterminer les coordonnées de O, I, J, K, L, S et T. b. Montrer que O est le milieu de [ST]. c. Montrer que IJKL est un parallélogramme de centre O. 2. Repère (I, IJ⃗, IL⃗, IS⃗). Déterminer les coordonnées de K, T et O.
  - Vérification du lecteur (sur cette figure les arêtes sont [AE], [BH], [CG], [DF]) : 1. O(1/2, 1/2, 1/2), I(1/2, 0, 1/2), J(1, 1/2, 1/2), K(1/2, 1, 1/2), L(0, 1/2, 1/2), S(1/2, 1/2, 0), T(1/2, 1/2, 1). 2. K(1, 1, 0), T(1, 1, −1), O(1/2, 1/2, 0).

**6. Déterminant de trois vecteurs** (p.168-169)

- **Activité 1** (p.168) : ℬ = (i⃗, j⃗, k⃗) base de 𝒲. 1. Calculer det_ℬ(i⃗, j⃗, k⃗). 2. r⃗(1, −1, 2), s⃗(0, 2, 1), t⃗(1, 1, 1). Calculer det_ℬ(r⃗, s⃗, t⃗). (Lecteur : 1 ; −4.)
- **Activité 2** (p.168) : ABCDEFGH cube (figure F15, disposition de F7). 1. a. AB⃗, AD⃗ et AE⃗ forment-ils une base ? Justifier. b. Déterminer les composantes de AB⃗, AD⃗ et AE⃗ dans la base ℬ = (BC⃗, BA⃗, BF⃗). c. En déduire det_ℬ(AB⃗, AD⃗, AE⃗). 2. Reprendre la question précédente pour AF⃗, DH⃗ et EF⃗.
  - Vérification du lecteur : 1. oui ; (0, −1, 0), (1, 0, 0), (0, 0, 1) ; déterminant 1. 2. (0, −1, 1), (0, 0, 1), (0, −1, 0) ; déterminant 0, pas une base.
- **Activité 3** (p.169) : ℬ = (i⃗, j⃗, k⃗) base de 𝒲. e⃗ = i⃗ + j⃗, f⃗ = i⃗ + k⃗ et g⃗ = k⃗ + j⃗. 1. Montrer que (e⃗, f⃗, k⃗) [sic, sans doute (e⃗, f⃗, g⃗)] est aussi une base de 𝒲. On la notera ℬ'. 2. Déterminer les composantes de i⃗, j⃗ et k⃗ dans la base ℬ'.
  - Vérification du lecteur : les deux triplets sont des bases (déterminants −1 et −2). Avec (e⃗, f⃗, k⃗) : i⃗(0, 1, −1), j⃗(1, −1, 1), k⃗(0, 0, 1). Avec (e⃗, f⃗, g⃗) : i⃗(1/2, 1/2, −1/2), j⃗(1/2, −1/2, 1/2), k⃗(−1/2, 1/2, 1/2).
- **Activité 4** (p.169) : repère cartésien ; A(1, 2, 0), B(0, −1, 1), C(−1, 0, 2) et D(1, 0, 0). Montrer que A, B, C et D sont coplanaires. (Lecteur : déterminant 0, juste.)
- **Activité 5** (p.169) : ABCDEFGH cube d'arête 1 (figure F16). P et Q tels que EP⃗ = (1/3)EH⃗, AQ⃗ = (1/3)AC⃗ ; I milieu de [AE], J milieu de [PQ], K centre de la face CDHG. Repère (A, AB⃗, AD⃗, AE⃗). 1. Déterminer les coordonnées de I, J et K. En déduire qu'ils sont alignés. 2. J, Q, K et H sont-ils coplanaires ? 3. I, P, Q et K sont-ils coplanaires ?
  - Vérification du lecteur : I(0, 0, 1/2), J(1/6, 1/3, 1/2), K(1/2, 1, 1/2), IK⃗ = 3IJ⃗ ; 2. non (déterminant −1/9) ; 3. oui ((IK) et (PQ) se coupent en J).
- **Activité 6** (p.169) : ABCD tétraèdre régulier ; CE⃗ = (1/2)BC⃗ et AF⃗ = DE⃗. 1. I et J milieux respectifs de [AB] et [AC]. Quelle est la nature des quadrilatères ECIJ et ADEF ? 2. En considérant une base adéquate, montrer que DI⃗, DJ⃗ et DF⃗ sont linéairement dépendants.
  - Vérification du lecteur : deux parallélogrammes ; DF⃗ = −DI⃗ + 3DJ⃗.
- **Activité 7** (p.169) : ABCD tétraèdre tel que DA = 3, DB = 2 et DC = 4. M, N et P appartiennent respectivement aux arêtes [DA], [DB] et [DC], DM = DN = DP = 1. Repère cartésien (D, DM⃗, DN⃗, DP⃗). 1. Déterminer les coordonnées de A, B et C. 2. I et J milieux respectifs de [AB] et [CD], L tel que BL⃗ = (2/3)BC⃗. I, J, M et L sont-ils coplanaires ?
  - Vérification du lecteur : A(3, 0, 0), B(0, 2, 0), C(0, 0, 4) ; I(3/2, 1, 0), J(0, 0, 2), L(0, 2/3, 8/3), M(1, 0, 0) ; oui (déterminant 0).

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.158) : « • Lorsque deux bipoints (A, B) et (C, D) [sic, lire (D, C)] sont tels que [AC] et [BD] ont le même milieu, alors ces bipoints représentent un même vecteur de l'espace, noté AB⃗ ou DC⃗.
> • Les bipoints (M, M) où M est un point quelconque de l'espace représentent le vecteur nul, noté 0⃗.
> • L'ensemble des vecteurs de l'espace est noté 𝒲. »

> **Conséquence** (p.158) : « Soit A, B, C et D quatre points de ℰ tels que A, B et C ne soient pas alignés. Alors AB⃗ = DC⃗, si et seulement si, ABCD est un parallélogramme. »

> **Définition** (p.158) : « On appelle norme d'un vecteur u⃗ et on note ‖u⃗‖, le réel positif défini par ‖u⃗‖ = AB, où A et B sont deux points quelconques tels que u⃗ = AB⃗. »

> **Théorème** (p.159) : « Soit O un point de ℰ. Pour tout vecteur u⃗ de 𝒲 il existe un unique point M de ℰ tel que OM⃗ = u⃗. »

> **Définition** (p.159) : « Soient O un point de ℰ, u⃗ et v⃗ deux vecteurs de 𝒲. Soit A, B et C les points de ℰ tels que u⃗ = OA⃗, v⃗ = OB⃗ et [OC] et [AB] ont le même milieu. On appelle vecteur somme de u⃗ et v⃗, le vecteur w⃗ = OC⃗. On note u⃗ + v⃗ = w⃗. »

> **Conséquence** (p.159) : « Pour tous points A, B et C de ℰ, AB⃗ + BC⃗ = AC⃗ (Relation de Chasles).
> Soit A, B, C et D quatre points de ℰ tels que A, B et C ne sont pas alignés. Alors ABCD est un parallélogramme, si et seulement si, AB⃗ + AD⃗ = AC⃗. »

> **Propriétés** (p.160 ; « L'addition des vecteurs de l'espace vérifie les mêmes propriétés que l'addition des vecteurs du plan. ») : « • Pour tous vecteurs u⃗, v⃗ et w⃗ de 𝒲, u⃗ + v⃗ = v⃗ + u⃗, u⃗ + 0⃗ = u⃗, (u⃗ + v⃗) + w⃗ = u⃗ + (v⃗ + w⃗).
> • Pour tout vecteur u⃗ de l'espace, il existe un unique vecteur v⃗ de l'espace tel que u⃗ + v⃗ = 0⃗.
> Le vecteur v⃗ tel que u⃗ + v⃗ = 0⃗ s'appelle vecteur opposé de u⃗ et se note –u⃗. »

> **Notation** (p.160, hors encadré) : « Soit A et B deux points de l'espace. L'opposé du vecteur AB⃗ est noté BA⃗. »

> **Définition** (p.161) : « • Soient O un point de ℰ, u⃗ un vecteur non nul de l'espace et α un réel. Soit A le point de ℰ tel que u⃗ = OA⃗ et M le point de la droite (OA) d'abscisse α dans le repère (O, A). On appelle vecteur produit de u⃗ par α et on note αu⃗ le vecteur w⃗ tel que w⃗ = OM⃗. α0⃗ = 0⃗. »

> **Conséquence** (p.161) : « Soit A, B deux points distincts, α un réel et M un point de l'espace. Alors AM⃗ = αAB⃗, si et seulement si, les points A, M et B sont alignés et M a pour abscisse α dans le repère (A, B). »

> **Propriétés** (p.161 ; « La multiplication des vecteurs de l'espace par un réel vérifie les mêmes propriétés que la multiplication des vecteurs du plan par un réel. ») : « Pour tous vecteurs u⃗ et v⃗ de l'espace et pour tous réels α et β,
> • (α + β)u⃗ = αu⃗ + βu⃗, α(βu⃗) = (α.β)u⃗ et α(u⃗ + v⃗) = αu⃗ + αv⃗.
> • 1u⃗ = u⃗ et (−1)u⃗ = −u⃗.
> • (−α)u⃗ = −(αu⃗).
> • αu⃗ = 0⃗, si et seulement si, u⃗ = 0⃗ ou α = 0. »

> **Définition** (p.162) : « Deux vecteurs de l'espace sont dits colinéaires si l'un est le produit de l'autre par un réel. »

> **Théorème** (p.162) : « Soit A un point de l'espace et u⃗ un vecteur non nul. L'ensemble des points M tels que AM⃗ et u⃗ soient colinéaires est une droite, appelée droite passant par A et de vecteur directeur u⃗. Le couple (A, u⃗) est appelé repère cartésien de la droite 𝒟(A, u⃗). De plus, M appartient à 𝒟(A, u⃗), si et seulement si, il existe un unique réel α tel que AM⃗ = αu⃗. »

> **Conséquence** (p.162) : « Soit A et B deux points de l'espace, u⃗ et v⃗ deux vecteurs non nuls. Alors 𝒟(A, u⃗) est parallèle à 𝒟(B, v⃗), si et seulement si, les vecteurs u⃗ et v⃗ sont colinéaires. »

> **Définition** (p.163) : « Soient u⃗, v⃗ et w⃗ trois vecteurs de 𝒲. On dit que w⃗ est une combinaison linéaire de u⃗ et v⃗, s'il existe deux réels α et β tels que w⃗ = αu⃗ + βv⃗.
> Lorsque l'un des vecteurs u⃗, v⃗ et w⃗ est une combinaison linéaire des deux autres, on dit que les vecteurs u⃗, v⃗ et w⃗ sont linéairement dépendants ou encore que la famille {u⃗, v⃗, w⃗} est liée. »

> **Théorème** (p.164 ; préparé par l'activité 4) : « Soit A un point de l'espace et u⃗ et v⃗ deux vecteurs non colinéaires. L'ensemble des points M tels que AM⃗ soit combinaison linéaire de u⃗ et v⃗ est un plan, appelé plan passant par A et de vecteurs directeurs u⃗ et v⃗. Le triplet (A, u⃗, v⃗) est appelé repère cartésien du plan 𝒫(A, u⃗, v⃗). Un point M appartient au plan 𝒫(A, u⃗, v⃗), si et seulement si, il existe un unique couple de réels (x, y) tel que AM⃗ = xu⃗ + yv⃗. »

> **Conséquence** (p.164) : « Soient O, A, B et C quatre points de E. O, A, B et C sont coplanaires, si et seulement si, {OA⃗, OB⃗, OC⃗} est liée. »

> **Propriété** (p.164 ; démontrée par l'élève dans l'activité 7) : « Soit A et B deux points distincts de ℰ et u⃗, v⃗ et w⃗ trois vecteurs non nuls tels que v⃗ et w⃗ soient non colinéaires. Alors la droite 𝒟(A, u⃗) est parallèle au plan 𝒫(B, v⃗, w⃗), si et seulement si, la famille {u⃗, v⃗, w⃗} est liée. »

> **Propriété** (p.165 ; démontrée par l'élève dans l'activité 8) : « Soit A et B deux points distincts de ℰ, u⃗ et v⃗ deux vecteurs non colinéaires et u'⃗ et v'⃗ deux vecteurs non colinéaires. Alors 𝒫(A, u⃗, v⃗) et 𝒫'(B, u'⃗, v'⃗) sont parallèles, si et seulement si, {u⃗, v⃗, u'⃗} et {u⃗, v⃗, v'⃗} sont liées. »

> **Définition** (p.165) : « Soient i⃗, j⃗ et k⃗ trois vecteurs de 𝒲. Le triplet (i⃗, j⃗, k⃗) est une base de 𝒲, si la famille {i⃗, j⃗, k⃗} n'est pas liée.
> Soit O un point de ℰ. On dit que (O, i⃗, j⃗, k⃗) est un repère cartésien de ℰ si (i⃗, j⃗, k⃗) est une base de 𝒲. »

> **Vocabulaire** (p.166, hors encadré) : « Lorsque la famille de vecteurs {u⃗, v⃗, w⃗} n'est pas liée, on dit que c'est une famille libre. »

> **Conséquence** (p.166) : « Soient A, B, C et D quatre points de ℰ. Le triplet (AB⃗, AC⃗, AD⃗) est une base de 𝒲, si et seulement si, les points A, B, C et D ne sont pas coplanaires. »

> **Théorème** (p.166 ; démontré par l'élève dans l'activité 2) : « Soit O un point de E et (i⃗, j⃗, k⃗) est [sic] une base de 𝒲.
> • Pour tout vecteur u⃗ de 𝒲 il existe un unique triplet (x, y, z) de réels tel que u⃗ = xi⃗ + yj⃗ + zk⃗. Le triplet (x, y, z) s'appelle le triplet de composantes du vecteur u⃗ dans la base (i⃗, j⃗, k⃗) et on note u⃗(x, y, z) [en colonne].
> • Pour tout point M de l'espace il existe un unique triplet (x, y, z) de réels tel que OM⃗ = xi⃗ + yj⃗ + zk⃗. Le triplet (x, y, z) s'appelle le triplet de coordonnées du point M dans le repère (O, i⃗, j⃗, k⃗). »

> **Vocabulaire** (p.167, hors encadré) : « Si (x, y, z) est le triplet des coordonnées de M dans le repère (O, i⃗, j⃗, k⃗), alors x s'appelle l'abscisse de M dans ce repère et (O, i⃗) est l'axe des abscisses. y s'appelle l'ordonnée de M dans ce repère et (O, j⃗) est l'axe des ordonnées. z s'appelle la côte [sic, lire cote] de M dans ce repère et (O, j⃗) [sic, lire (O, k⃗)] est l'axe des côtes [sic, lire cotes]. »

> **Encadré** (p.167 ; préparé par l'activité 4) : « Soit (i⃗, j⃗, k⃗) une base de 𝒲. Soit u⃗(a, b, c), v⃗(a', b', c') deux vecteurs de 𝒲, α et β deux réels. Les composantes de αu⃗ + βv⃗ dans la base (i⃗, j⃗, k⃗) sont (αa + βa', αb + βb', αc + βc') [en colonne]. »

> **Encadré bleu, milieu** (p.167) : « Soit (O, i⃗, j⃗, k⃗) un repère cartésien de ℰ et M(x, y, z) et N(x', y', z') deux points de ℰ. Le milieu de [MN] a pour coordonnées ((x + x')/2, (y + y')/2, (z + z')/2). »

> **Définition** (p.168) : « Soit ℬ = (i⃗, j⃗, k⃗) une base de 𝒲 et (u⃗, v⃗, w⃗) un triplet de vecteurs de 𝒲 tels que u⃗(a, b, c), v⃗(a', b', c') et w⃗(a'', b'', c'') [en colonnes]. On appelle déterminant de (u⃗, v⃗, w⃗) dans la base ℬ, et on note det_ℬ(u⃗, v⃗, w⃗) = |a a' a'' ; b b' b'' ; c c' c''| [tableau 3 × 3, une colonne par vecteur] le réel a(b'c'' – c'b'') – b(a'c'' – c'a'') + c(a'b'' – b'a''). »

> **Théorème (admis)** (p.169) : « Un triplet de vecteurs de 𝒲 forme une base, si et seulement si, son déterminant relativement à une base quelconque de 𝒲 est différent de 0. »

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.171)

- **Situation 1** : ABCD tétraèdre ; I, J, K, L, M et N milieux respectifs des arêtes [AB], [AC], [AD], [BC], [BD] et [CD] ; G₁, G₂, G₃ et G₄ centres de gravité respectifs des faces BCD, ACD, ABD et ABC. 1. Montrer qu'il existe un unique point G tel que GA⃗ + GB⃗ + GC⃗ + GD⃗ = 0⃗. 2. a. Montrer que G, I et N sont alignés. b. Montrer que (IN), (JM) et (KL) sont concourantes. 3. a. Montrer que G, G₁ et A sont alignés. b. Montrer que (AG₁), (BG₂), (CG₃) et (DG₄) sont concourantes. 4. Montrer que GG₁⃗ + GG₂⃗ + GG₃⃗ + GG₄⃗ = 0⃗.
  - Vérification du lecteur : G milieu de [IN], [JM], [KL] ; AG⃗ = (3/4)AG₁⃗ ; GG₁⃗ = −(1/3)GA⃗.
- **Situation 2** : ABCDA'B'C'D' cube de centre O et d'arête 1 (figure F18). I, J, K, L, M et N milieux respectifs de [AB], [AD], [DD'], [C'D'], [B'C'] et [BB']. Repère (A, AB⃗, AD⃗, AA'⃗). 1. Déterminer les coordonnées de O, I, J, K, L, M et N. 2. Montrer que O, I, J, K, L, M et N sont coplanaires. 3. Montrer que les segments [IL], [JM], et [KM] [sic, lire [KN]] se coupent en leurs milieux. 4. Montrer que IJKLMN est un hexagone régulier. Déterminer son centre.
  - Vérification du lecteur : O(1/2, 1/2, 1/2), I(1/2, 0, 0), J(0, 1/2, 0), K(0, 1, 1/2), L(1/2, 1, 1), M(1, 1/2, 1), N(1, 0, 1/2) ; tous vérifient x + y − z = 1/2 ; côté √2/2 ; centre O.

### QCM (p.170) : « Cocher la réponse exacte. »

Données : OIQPNMRS parallélépipède (figure F17), J milieu de l'arête [ON], O milieu de [KP]. La droite (KR) coupe le plan (IOJ) en T. (O, OI⃗, OJ⃗, OK⃗) repère cartésien de ℰ.

1. ☐ OK⃗ = OP⃗ ; ☐ KO⃗ = MR⃗ ; ☐ SJ⃗ = −(1/2)RI⃗.
2. ☐ {OT⃗, OJ⃗, OS⃗} est liée ; ☐ {MR⃗, KO⃗, KR⃗} est liée ; ☐ {OT⃗, OP⃗, OS⃗} est liée.
3. ☐ M(1, 2, 0) ; ☐ R(1, 1, −1) ; ☐ T(1/2, 1/2, 0).
4. ☐ OS⃗(0, 2, −1) ; ☐ NO⃗(0, 2, 0) ; ☐ MR⃗(0, 0, 1).
5. ☐ det_ℬ(OM⃗, IQ⃗, RT⃗) ≠ 0 ; ☐ det_ℬ(TJ⃗, RS⃗, OP⃗) ≠ 0 ; ☐ det_ℬ(MN⃗, IQ⃗, RP⃗) ≠ 0.

**Réponses (complément du lecteur)** : coordonnées I(1, 0, 0), J(0, 1, 0), K(0, 0, 1), N(0, 2, 0), M(1, 2, 0), P(0, 0, −1), Q(1, 0, −1), R(1, 2, −1), S(0, 2, −1), T(1/2, 1, 0). 1 → KO⃗ = MR⃗ ; 2 → {MR⃗, KO⃗, KR⃗} ; 3 → M(1, 2, 0) ; 4 → OS⃗(0, 2, −1) ; 5 → la troisième (valeur 2 ; les deux autres sont nuls). ℬ = (OI⃗, OJ⃗, OK⃗), non précisé dans l'énoncé.

### Vrai ou faux (p.170) : « Répondre par vrai ou faux en justifiant la réponse. »

1. Si deux droites ont deux vecteurs directeurs colinéaires alors ces deux droites sont strictement parallèles.
2. Si les vecteurs u⃗, v⃗ et w⃗ sont linéairement dépendants alors deux de ces vecteurs sont colinéaires.
3. Si ℬ = (u⃗, v⃗, w⃗) est une base de 𝒲 alors det_ℬ(u⃗, v⃗, w⃗) ≠ 0.
4. Si (u⃗, v⃗, w⃗) est une base de 𝒲 et u'⃗ est un vecteur non nul colinéaire à u⃗, alors (u'⃗, v⃗, w⃗) est une base de 𝒲.
5. Si (u⃗, v⃗, w⃗) est une base de 𝒲 alors la droite 𝒟(A, u⃗ + v⃗) est parallèle au plan 𝒫(B, v⃗, w⃗).

**Réponses (complément du lecteur)** : 1 F (elles peuvent être confondues) ; 2 F (u⃗, v⃗ non colinéaires et w⃗ = u⃗ + v⃗) ; 3 V (il vaut 1) ; 4 V ; 5 F ({u⃗ + v⃗, v⃗, w⃗} est libre : la droite est sécante au plan).

### Exercices et problèmes (p.172-174) : 19 exercices

- **Ex. 1** (p.172) : ABCDEFGH parallélépipède. 1. a. Exprimer BH⃗ en fonction de BA⃗, BC⃗ et BF⃗. b. I centre de gravité de ACF. Montrer que I, B et H sont alignés. 2. J centre de gravité de DEG. Montrer que J, B et H sont alignés. (Lecteur : BH⃗ = BA⃗ + BC⃗ + BF⃗ ; BI⃗ = (1/3)BH⃗ ; BJ⃗ = (2/3)BH⃗.)
- **Ex. 2** (p.172) : ABCD tétraèdre ; AP⃗ = 2AB⃗ ; AQ⃗ = 2AD⃗ ; CR⃗ = 2CD⃗ ; CS⃗ = 2CB⃗. Nature du quadrilatère PQRS ? (Lecteur : parallélogramme, PQ⃗ = SR⃗ = 2BD⃗.)
- **Ex. 3** (p.172) : ABCDEFGH cube. Déterminer P, Q et R tels que AP⃗ = EF⃗ + CH⃗ ; AQ⃗ = AG⃗ − BF⃗ ; DR⃗ = (1/2)(AG⃗ + HB⃗). (Lecteur : P = E ; Q = C ; R = C.)
- **Ex. 4** (p.172) : ABCDEFGH cube (figure F19). I milieu de [AE], J milieu de [GH], O milieu de [CH]. 1. a. Montrer que IJ⃗ = AO⃗. b. En déduire que (IJ) est parallèle au plan (ACH). 2. Exprimer IJ⃗ à l'aide de AC⃗ et AH⃗. 3. Déterminer 𝒟(O, IJ⃗), 𝒟'(G, IJ⃗ + OF⃗). (Lecteur : IJ⃗ = (1/2)(AC⃗ + AH⃗) ; (AO) ; IJ⃗ + OF⃗ = AF⃗ = DG⃗, donc (DG).)
- **Ex. 5** (p.172) : SABC tétraèdre. 1. Faire une figure et placer E et F tels que SE⃗ = SA⃗ + SB⃗ et SF⃗ = 2CA⃗ + SB⃗. 2. Montrer que (EF) est parallèle au plan (SAC). (Lecteur : EF⃗ = 2CA⃗ − SA⃗.)
- **Ex. 6** (p.172) : A, B, C et D non coplanaires, T tel que 2AT⃗ + CB⃗ = AB⃗ + 4AD⃗. Montrer que A, C, D et T sont coplanaires. (Lecteur : 2AT⃗ = AC⃗ + 4AD⃗.)
- **Ex. 7** (p.172) : SABCD pyramide de base ABCD parallélogramme (figure F20). BM⃗ = (1/3)BS⃗, CN⃗ = (1/3)CS⃗ et AP⃗ = (2/3)AB⃗. 1. Montrer que (MN) est parallèle au plan (SAD). 2. Montrer que les plans (MNP) et (SAD) sont parallèles. (Lecteur : MN⃗ = (2/3)BC⃗ ; MP⃗ = (1/3)SA⃗.)
- **Ex. 8** (p.172) : ABCD tétraèdre. G et G' centres de gravité respectifs de ABC et BCD. O, I et J milieux respectifs de [BC], [AB] et [BD]. 1. Montrer que AD⃗ = 3GG'⃗. 2. Déterminer l'intersection des plans (OAD) et (CIJ). (Lecteur : la droite (GG').)
- **Ex. 9** (p.172) : repère cartésien. 1. Représenter A(−1, 1/3, 0) ; B(0, −1/4, −1/3) ; C(−1/2, −1/2, −1/2) ; D(0, −2/5, 0). 2. Déterminer les composantes de 2AB⃗ + AF⃗ [sic : F n'est pas défini, lire AD⃗] ; 2AB⃗ − BD⃗ + 2CA⃗ ; −AB⃗ − 3BC⃗ + 2CD⃗.
  - Vérification du lecteur : avec AD⃗ : (3, −19/10, −2/3) ; (1, 13/20, 0) ; (3/2, 23/15, 11/6).
- **Ex. 10** (p.172) : base (i⃗, j⃗, k⃗). Vérifier si (u⃗, v⃗, w⃗) est une base : a. u⃗(8, 1, −4), v⃗(1, 8, −4), w⃗(4, −4, 7) ; b. u⃗(−√3/3, √3/3, √3/3), v⃗(−√2/2, 0, √2/2), w⃗(−√6/6, −√6/3, √6/6).
  - Vérification du lecteur : a. déterminant 441, base ; b. déterminant 0, ce n'est pas une base.
- **Ex. 11** (p.173) : ABCDEFGH cube (figure F21), I et J milieux respectifs de [EG] et [AF]. Repère (A, AB⃗, AD⃗, AE⃗). 1. Coordonnées de H, I et J. 2. Montrer que AH⃗ et IJ⃗ sont colinéaires. 3. En déduire que (IJ) est parallèle au plan (ADE). 4. Montrer que les plans (IJE) et (ADE) sont sécants suivant une droite ℒ dont on précisera un point et un vecteur directeur.
  - Vérification du lecteur : H(0, 1, 1), I(1/2, 1/2, 1), J(1/2, 0, 1/2) ; IJ⃗ = −(1/2)AH⃗ ; ℒ passe par E, de vecteur directeur AH⃗.
- **Ex. 12** (p.173) : ABCDEFGH parallélépipède (figure F22). I, J et K milieux respectifs de [AC], [AD] et [AH]. 1. G et G' centres de gravité respectifs de CDH et IJK [G désigne aussi un sommet : à renommer]. Montrer que AG⃗ = 2AG'⃗. 2. O milieu de [EC]. Montrer que OIJK est un parallélogramme. (Lecteur : OI⃗ = KJ⃗ = (1/2)EA⃗.)
- **Ex. 13** (p.173) : ABCDA'B'C'D' cube. « On désigne par I, J, K, L, M, N et O les milieux respectifs des segments [AD], [BC], [DD'], [CC'], [A'D'] et [A'B']. » [sic : 7 points pour 6 segments ; O n'est pas défini.] En considérant un repère convenable : 1. A, J, K et L sont-ils coplanaires ? 2. M, D, B' et J sont-ils coplanaires ? 3. N, O, I et L sont-ils coplanaires ?
  - Vérification du lecteur (M milieu de [A'D'], N milieu de [A'B']) : 1. non (déterminant 1/4) ; 2. oui (parallélogramme) ; 3. indécidable sans O ; oui si O est le milieu de [B'C'] (ou le centre du cube). ⚠️ Question 3 à compléter avant reprise.
- **Ex. 14** (p.173) : base (i⃗, j⃗, k⃗) ; u⃗(−2, 3, −1), v⃗(1, −1, −2), w⃗(4, −2, −18) et A(1, 1, 4). 1. u⃗, v⃗ et w⃗ sont-ils linéairement dépendants ? 2. M(5, −1, −14). M appartient-il au plan 𝒫(A, u⃗, v⃗) ? (Lecteur : oui, w⃗ = 2u⃗ + 8v⃗ ; oui, AM⃗ = w⃗.)
- **Ex. 15** (p.173) : ABCDEFGH cube, n entier naturel non nul ; BI⃗ = (1/(n+1))BC⃗, CJ⃗ = (1/(n+1))CD⃗ et GK⃗ = (1/n)GH⃗. 1. n = 2. a. Faire une figure et placer I, J et K. b. Exprimer IJ⃗ et FK⃗ à l'aide de BC⃗ et CD⃗. c. F, I, J et K sont-ils coplanaires ? 2. F, I, J et K sont-ils coplanaires quelle [« quelque » sic] que soit la valeur de n ?
  - Vérification du lecteur : n = 2 : IJ⃗ = (2/3)BC⃗ + (1/3)CD⃗, FK⃗ = BC⃗ + (1/2)CD⃗ = (3/2)IJ⃗ ; en général FK⃗ = ((n+1)/n)IJ⃗ : toujours coplanaires.
- **Ex. 16** (p.173) : repère cartésien ; A(1, 3, 0), B(3, 1, 0), C(4, 4, 0) et D(4, 4, 0) [sic : C = D]. DI⃗ = (2/5)DA⃗, DJ⃗ = (1/6)DC⃗ et DL⃗ = (2/5)DB⃗. 1. Coordonnées de I, J et L. 2. Représenter A, B, C, D, I, J et L. 3. I, J, L et D sont-ils coplanaires ?
  - ⚠️ Énoncé défectueux : C et D confondus, tout est dans le plan z = 0. À la lettre : I(14/5, 18/5, 0), L(18/5, 14/5, 0), J = D. La valeur voulue pour D (cote non nulle) n'est pas retrouvable ; en choisir une si l'exercice est repris.
- **Ex. 17** (p.173) : ABCD tétraèdre tel que AB = AC = AD = 1. I, J, K, L, M et N milieux respectifs de [AB], [CD], [AC], [BD], [AD] et [BC]. Repère convenable. 1. Montrer que INJM est un parallélogramme. 2. O centre de INJM. a. « Montrer que BM⃗ = (1/3)BS⃗, CN⃗ = (1/3)CS⃗ et AP⃗ = (2/3)AB⃗ » [sic : formule recopiée de l'exercice 7, sans objet ici ; à ignorer]. b. Montrer que (KL) passe par O. 3. G centre de gravité de BCD. Montrer que (AG) passe par O.
  - Vérification du lecteur : dans (A, AB⃗, AC⃗, AD⃗), O(1/4, 1/4, 1/4), G(1/3, 1/3, 1/3).
- **Ex. 18** (p.174) : A(1, 2, −1), B(−1, 3, 2) et C(3, 1, 5). 1. Montrer que A, B et C ne sont pas alignés. 2. D(5, x, y). Peut-on déterminer x et y tels que A, B et D soient alignés ? 3. E(z, 4, 3). Peut-on déterminer z tel que A, B, C et E soient coplanaires ? (Lecteur : x = 0, y = −7 ; z = −3.)
- **Ex. 19** (p.174) : « Dans la figure ci-contre » [figure absente de la page], ABCDA'B'C'D' est un cube d'arête 2. I, J, K et L milieux respectifs de [AB], [AD], [CC'] et [AA']. Repère (A, AI⃗, AJ⃗, AL⃗). 1. Coordonnées des sommets du cube. 2. Reproduire la figure et placer M(−1, 2, 0) et N(2, −1, 0). 3. Montrer que (IJ) coupe (CD) et (BC) respectivement en M et N. 4. Placer les points d'intersection respectifs E et F des droites (KM) et (KN) avec chacune des droites (DD') et (BB'). 5. a. Exprimer DE⃗ et BF⃗ à l'aide de CK⃗. b. En déduire les coordonnées de E et F. 6. Déterminer la section du cube par le plan (IJK).
  - Vérification du lecteur : A(0, 0, 0), B(2, 0, 0), C(2, 2, 0), D(0, 2, 0), A'(0, 0, 2), B'(2, 0, 2), C'(2, 2, 2), D'(0, 2, 2) ; K(2, 2, 1) ; DE⃗ = BF⃗ = (1/3)CK⃗ ; E(0, 2, 1/3), F(2, 0, 1/3) ; section : pentagone IJEKF.

### Avec l'ordinateur (p.174)

ABCD tétraèdre, G son isobarycentre (GA⃗ + GB⃗ + GC⃗ + GD⃗ = 0⃗), S le point de [AB] tel que AS⃗ = (3/4)AB⃗. M variable sur l'arête [AB] privé[e] de S. Déterminer l'ensemble des points T [nommés N dans la suite], intersection du plan (BCD) et de la droite (MG).

Étapes (logiciel de géométrie dans l'espace) : 1. Créer A, B, C et D comme points libres de l'espace, puis le tétraèdre ABCD comme polyèdre convexe défini par ses sommets. 2. Créer le milieu I de [AB]. 3. Créer G comme barycentre des points pondérés (A, 1), (B, 1), (C, 1) et (D, 1). 4. Créer S comme image de B par l'homothétie de centre A et de rapport 3/4. 5. Créer un point libre M sur [AB] puis la droite (MG), le plan (BCD). 6. Créer le point d'intersection N de (MG) et du plan (BCD). 7. Faire varier M et proposer une conjecture concernant l'ensemble des points N.
- Vérification du lecteur : pour M = S, (MG) est parallèle à (BCD). N décrit la droite passant par B et le milieu de [CD], privée des points strictement compris entre B et le centre de gravité de BCD (M = A donne ce centre de gravité, M = B donne B).

### Math-culture (p.175) : Qu'est-ce qu'une couleur

Le sigle RGB (imprimé « la sigle » [sic]) : rouge, vert (green), bleu. Rouge + vert = jaune (Y) ; bleu + vert = cyan (C) ; rouge + bleu = magenta (M) ; d'où CMY. Les trois ensemble donnent le blanc (W) ; l'absence de lumière, le noir (K). Par superposition d'encres : jaune + magenta = rouge ; jaune + cyan = vert ; magenta + cyan = bleu ; les trois = noir. Dans la définition RGB, les couleurs sont les points d'un cube : noir (0, 0, 0), blanc (1, 1, 1) au sommet opposé ; une couleur est le vecteur (R, G, B) d'origine (0, 0, 0). (Image : cube des couleurs, axes R, G, B.)

### Notations et vocabulaire du manuel

- ℰ : ensemble des points de l'espace (parfois imprimé E) ; 𝒲 : ensemble des vecteurs de l'espace. Vecteurs AB⃗, u⃗, 0⃗ ; norme ‖u⃗‖.
- Droite **𝒟(A, u⃗)**, plan **𝒫(A, u⃗, v⃗)**. « repère affine (A, B) », « repère cartésien » d'une droite, d'un plan, de l'espace (O, i⃗, j⃗, k⃗).
- Famille {u⃗, v⃗, w⃗} **liée / libre** (accolades) ; « linéairement dépendants » ; base (i⃗, j⃗, k⃗) (parenthèses), notée ℬ.
- Composantes d'un vecteur (en colonne, sans signe =) ; coordonnées d'un point M(x, y, z) ; abscisse, ordonnée, cote.
- det_ℬ(u⃗, v⃗, w⃗), barres verticales, développement suivant la première colonne.
- Le terme « vecteurs coplanaires » n'est pas employé : « points coplanaires », « famille liée ».

### Figures

- **F1 (p.157, act. 1)** : tétraèdre, A en haut, B à gauche, D à droite, C en bas ; [BD] en pointillés ; parallélogramme IJKL en vert ; diagonales [IK] et [LJ] en rouge se coupant en O ; [CG] passant par O.
- **F2 (p.157, act. 2)** : même disposition, K au-dessus de A sur la demi-droite [DA), segment [IJ].
- **F3 (p.157, act. 3)** : triangle ABC et point P hors du plan : sommets d'un parallélépipède ; [AA'], [BB'], [CC'] en rouge, concourants en O.
- **F4 (p.158)** : deux parallélogrammes ABCD (bleu) et ABFE (jaune) de côté commun [AB] ; [DE] et [CF] tracés.
- **F5 (p.159, act. 2)** : cube, face avant ABFE (A bas gauche, B bas droite, F haut droite, E haut gauche), face arrière DCGH ; solide IJKLMNOP en rouge.
- **F6 (p.159, act. 3)** : trois parallélépipèdes empilés : ABCD-IJKL en haut, CDEF-KLMN au milieu, EFGH-MNOP en bas. Arêtes transversales [AI], [BJ], [CK], [DL], [EM], [FN], [GO], [HP]. Figure de la définition (p.159) : O, A, B, C avec C tel que [OC] et [AB] aient le même milieu.
- **F7 (p.160, act. 1)** : cube, face avant ABCD (A bas gauche, B bas droite, C haut droite, D haut gauche), face arrière EFGH (E derrière A, F derrière B, G derrière C, H derrière D).
- **F8 (p.160, act. 2)** : prisme, triangle ABC en bas (B à gauche, C à droite, A devant), triangle DEF en haut ; [BC] en pointillés.
- **F9 (p.162)** : tétraèdre A (haut), B (droite), C (arrière), D (bas) ; I sur [AB], J sur [AC] ; E sur la demi-droite [BC) au-delà de C ; F en haut à gauche ; quadrilatère AFED.
- **F10 (p.164, act. 6)** : parallélépipède, face du haut A (arrière gauche), B (arrière droite), F (avant droite), E (avant gauche) ; dessous D, C, G, H. Arêtes [AD], [BC], [FG], [EH].
- **F11 (p.165, act. 10)** : pyramide, S en haut, base A (avant gauche), B (avant droite), C (arrière), D (gauche) ; I sur [SA], J sur [SB], K sur [SC], L sur [SD].
- **F12 (p.165, act. 1)** : cube, base ABCD (B avant gauche, C avant droite, D arrière droite, A arrière gauche), dessus F, G, H, E ; O centre du dessus ; triangle OID en pointillés rouges.
- **F13 (p.167, act. 3)** : cube ABCDMNPQ (base ABCD : A avant gauche, B avant droite, C arrière droite, D arrière gauche ; dessus M, N, P, Q), découpé en 8 petits cubes. O centre ; I centre de la face avant, J centre de la face droite, K centre du dessus. E, F milieux de [AM], [BN] ; H, G milieux de [DQ], [CP] ; R milieu de [NP], S milieu de [AD], T milieu de [PQ]. La lettre G apparaît deux fois (aussi au milieu de [CD]) [sic].
- **F14 (p.168, act. 6)** : cube, dessus A (arrière gauche), D (arrière droite), C (avant droite), B (avant gauche) ; dessous E, F, G, H sous A, D, C, B. I centre de la face gauche, K de la face droite, J de la face avant, L de la face arrière, S du dessus, T du dessous ; octaèdre SIJKLT teinté.
- **F15 (p.168, act. 2)** : même disposition que F7.
- **F16 (p.169, act. 5)** : cube, base ABCD (A avant gauche, B avant droite, C arrière droite, D arrière gauche), dessus E, F, G, H ; P sur [EH], Q sur [AC], J milieu de [PQ], K intersection de [DG] et [CH], I sur [AE].
- **F17 (p.170)** : parallélépipède, dessus O (arrière gauche), N (arrière droite), M (avant droite), I (avant gauche) ; dessous P, S, R, Q ; K au-dessus de O avec OK = OP ; J milieu de [ON] ; [KR] coupe la face du dessus en T.
- **F18 (p.171)** : cube, dessus A (arrière gauche), B (arrière droite), C (avant droite), D (avant gauche) ; dessous A', B', C', D' ; hexagone IJKLMN en rouge, centre O.
- **F19 (p.172, ex. 4)** : même disposition que F7.
- **F20 (p.172, ex. 7)** : pyramide, base B (avant gauche), C (avant droite), D (arrière droite), A (arrière gauche) ; M sur [SB], N sur [SC], P sur [AB].
- **F21 (p.173, ex. 11)** : même disposition que F16 ; triangle EIJ teinté. **F22 (p.173, ex. 12)** : même disposition que F10.
- **F23 (p.174)** : tétraèdre hachuré ABCD, plan (BCD) vert, droite (MG) bleue coupant le plan en N, S sur [AB].

### Bornes de scope (chapitre 21)

- ✅ INCLUS : vecteurs de l'espace, égalité, somme, Chasles, produit par un réel ; colinéarité, droite 𝒟(A, u⃗) ; combinaison linéaire, famille liée ou libre, plan 𝒫(A, u⃗, v⃗) ; parallélisme droite/droite, droite/plan, plan/plan par les vecteurs ; base, repère cartésien, composantes, coordonnées, milieu ; déterminant 3 × 3 et critère de base / de coplanarité ; alignement et coplanarité ; centre de gravité d'une face, isobarycentre d'un tétraèdre.
- ⛔ NON traité dans ce chapitre : repère orthonormé, distance et norme en coordonnées, produit scalaire et produit vectoriel (chapitre 22) ; représentations paramétriques et équations cartésiennes (chapitre 23) ; barycentres pondérés dans l'espace en théorie ; règle de Sarrus et propriétés du déterminant (échange de colonnes, linéarité) ; équation d'un plan par det = 0 (chapitre 23).

### Lecture

- Pages vues en image : 156 à 175 (toutes). Figures des p.159, 160, 162, 167 à 174 et formules des ex. 9, 10, 14 agrandies. Réponses du lecteur contrôlées par calcul machine (déterminants, coordonnées).
- Erreurs imprimées : p.158, définition, bipoints « (C, D) » pour (D, C) ; p.159, « milieux respectives » ; p.163 act. 3, 2, « Calculer g⃗ = −u⃗ + 5v⃗ » pour 5e⃗ + 3g⃗ ; p.163-164, pas d'activité 5 ; p.166, « Montrer la droite » et « (i⃗, j⃗, k⃗) est une base » ; p.167, « côte » pour cote et axe des cotes (O, j⃗) pour (O, k⃗), lettre G en double ; p.169 act. 3, (e⃗, f⃗, k⃗) sans doute pour (e⃗, f⃗, g⃗) ; p.171 situation 2, « [KM] » pour [KN] ; p.172 ex. 9, F non défini ; p.173 ex. 13, 7 points pour 6 segments ; p.173 ex. 16, C = D ; p.173 ex. 17, 2.a, formule de l'ex. 7 ; p.173 ex. 15, « quelque soit » ; p.174 ex. 19, figure annoncée absente ; p.174 Avec l'ordinateur, T puis N ; p.175, « la sigle », « repectivement ».
- `[?]` : ex. 13 (définition de O) et ex. 16 (coordonnées de D) non retrouvables.

## 2.22 Chapitre 22 : Produit scalaire – Produit vectoriel dans l'espace (manuel 222344P00, tome 2, chapitre 10, p.176-196)

**Page de garde (p.176)** : tome 2, chapitre 10. Titre exact : « Produit scalaire – Produit vectoriel dans l'espace » (p.177). Citation : « Ce qui est affirmé sans preuve peut être nié sans preuve. » (Euclide).

Plan du manuel : 1. Définition du produit scalaire ; 2. Propriétés du produit scalaire ; 3. Orthogonalité (3.1 Définition ; 3.2 Vecteur normal à un plan) ; 4. Base orthonormée – Repère orthonormé ; 5. Produit vectoriel (5.1 Orientation de l'espace et d'un plan de l'espace ; 5.2 Définition et propriétés du produit vectoriel de deux vecteurs ; 5.3 Expression analytique du produit vectoriel de deux vecteurs). Puis QCM – Vrai – Faux, Mobiliser ses compétences (3 situations), Exercices et problèmes (22), Avec l'ordinateur, Math-culture.

⚠️ **Trois énoncés faux dans ce chapitre** (détail plus bas) : p.191 situation 3, question 1 (associativité du produit vectoriel) ; p.193 ex. 12 (NP⃗ = JP⃗ et (QR) // (FC)) ; p.192 ex. 9, 4.b (aire sans maximum).

### Pour commencer (p.177)

- **Activité 1** (p.177) : 1. ABCD parallélogramme d'aire S. Montrer que S = AB.BC.sin(ABĈ). 2. A' le point tel que ABA'C soit un parallélogramme et S' l'aire de ABA'C. Montrer que S = S'.
- **Activité 2** (p.177) : cube ABCDEFGH d'arête 1, repère (A, AB⃗, AD⃗, AE⃗). 1. I et J centres de gravité respectifs des triangles AHF et BDG. a. Calculer les coordonnées de I et J. b. Exprimer IJ⃗ à l'aide de EC⃗. 2. a. Position relative des plans (AHF) et (BDG) ? b. Déterminer l'axe du cercle circonscrit au triangle AFH. c. Déterminer la droite perpendiculaire aux plans (AHF) et (BDG) et passant par E. d. En déduire la droite perpendiculaire aux plans (AHF) et (BDG) et passant par I.
  - Vérification du lecteur : I(1/3, 1/3, 2/3), J(2/3, 2/3, 1/3), IJ⃗ = (1/3)EC⃗ ; plans parallèles ; pour b, c, d : la droite (EC).

### Cours : activités

**1. Définition du produit scalaire** (p.178-179)

- **Activité 1** (p.178) : O et O' deux points de l'espace, u⃗, v⃗ non colinéaires ; A, A', B et B' tels que u⃗ = OA⃗ = O'A'⃗ et v⃗ = OB⃗ = O'B'⃗. 1. Montrer que les plans (OAB) et (O'A'B') sont parallèles. 2. Montrer que O'A'.O'B'.cos(A'O'B'̂) = OA.OB.cos(AOB̂). 3. H projeté orthogonal de B sur (OA) et Δ la droite parallèle à (OO') passant par H. a. Montrer que Δ et (O'A') sont sécantes. Soit H' leur point d'intersection. b. Montrer que (B'H') est perpendiculaire à (O'A'). c. Montrer que OA.OH = O'A'.O'H' (imprimé « O'A',O'H' » [sic]). (Figure F1.)
- **Activité 2** (p.179) : ABCDA'B'C'D' pavé non droit (figure F2) tel que AB = 2, AA' = 5 et BAA'̂ = π/3. Calculer AB⃗ . CC'⃗. (Lecteur : 5.)
- **Activité 3** (p.179) : ABCDEFGH cube d'arête a (figure F3). Exprimer à l'aide de a : AE⃗ . BG⃗ ; EH⃗ . CB⃗ ; CD⃗ . BE⃗ ; CD⃗ . BF⃗. (Lecteur : a² ; −a² ; a² ; 0.)
- **Activité 4** (p.179) : A, B et C non alignés, AB = a et AC = √3 a. Δ droite perpendiculaire au plan (ABC) en A et D un point de Δ tel que le triangle ABD soit isocèle en A. 1. Calculer DA⃗ . DB⃗ et CA⃗ . CD⃗ à l'aide de a. 2. Donner une mesure de l'angle ADĈ. (Lecteur : a² ; 3a² ; π/3.)

**2. Propriétés du produit scalaire** (p.179-180). « Les propriétés du produit scalaire dans le plan restent valable[s] dans l'espace. »

- **Activité 1** (p.179) : ABCDEFGH cube d'arête a (figure F3). 1. Exprimer à l'aide de a : AB⃗ . AE⃗ ; AB⃗ . DH⃗ ; AB⃗ . AF⃗ ; AB⃗ . DG⃗ ; AB⃗ . CH⃗ ; AC⃗ . DF⃗ ; AG⃗ . DF⃗ ; AG⃗ . EC⃗. 2. O milieu de [EC]. Exprimer AE⃗ . AO⃗ ; OA⃗ . OG⃗ ; OH⃗ . OC⃗.
  - Vérification du lecteur : 1. 0 ; 0 ; a² ; a² ; −a² ; 0 ; a² ; a². 2. a²/2 ; −3a²/4 ; −a²/4.
- **Activité 2** (p.180) : u⃗ et v⃗ vecteurs de 𝒲. 1. Montrer que |u⃗ . v⃗| ≤ ‖u⃗‖ × ‖v⃗‖. 2. Montrer que |u⃗ . v⃗| = ‖u⃗‖ × ‖v⃗‖, si et seulement si, u⃗ et v⃗ sont colinéaires. 3. a. Montrer que ‖u⃗ + v⃗‖ ≤ ‖u⃗‖ + ‖v⃗‖. b. Dans quel cas a-t-on ‖u⃗ + v⃗‖ = ‖u⃗‖ + ‖v⃗‖ ? (Lecteur : u⃗ et v⃗ colinéaires de même sens, ou l'un nul.)

**3. Orthogonalité. 3.1 Définition** (p.180-181)

- **Activité 1** (p.180) : O, A et B non alignés, H projeté orthogonal de B sur (OA). Montrer que OA⃗ . OB⃗ = OA⃗ . OH⃗.
- **Activité 2** (p.181) : ABCD tétraèdre tel que AB = CD = a. I, J, K et L milieux respectifs de [AD], [BC], [AC] et [BD]. 1. Montrer que AB⃗ + DC⃗ = 2IJ⃗ et que AB⃗ − DC⃗ = 2KL⃗. 2. Montrer que (IJ) et (LK) sont orthogonales. 3. a. Nature du quadrilatère IKJL ? b. Calculer à l'aide de a la longueur des côtés de IKJL. 4. Trouver une condition nécessaire et suffisante pour que IKJL soit un carré.
  - Vérification du lecteur : losange de côté a/2 ; carré si et seulement si (AB) et (CD) sont orthogonales.

**3.2 Vecteur normal à un plan** (p.181-183)

- **Activité 1** (p.181) : 𝒟(A, n⃗) droite et 𝒫(O, u⃗, v⃗) plan. Montrer que 𝒟(A, n⃗) est orthogonale à 𝒫(O, u⃗, v⃗), si et seulement si, n⃗ . u⃗ = 0 et n⃗ . v⃗ = 0.
- **Activité 2** (p.181) : A et B deux points, n⃗, n'⃗ deux vecteurs non nuls. Montrer que 𝒟(A, n⃗) et 𝒟'(B, n'⃗) sont orthogonales à un même plan 𝒫, si et seulement si, n⃗ et n'⃗ sont colinéaires.
- **Activité 3** (p.181-182) : ABCD tétraèdre régulier d'arête a et O l'isobarycentre des sommets (OA⃗ + OB⃗ + OC⃗ + OD⃗ = 0⃗). 1. Calculer AB⃗ . CD⃗. 2. Montrer que deux quelconques des arêtes opposées sont orthogonales. 3. A' centre de gravité de BCD. a. Établir que A, A' et O sont alignés. b. Calculer 3AA'⃗ . BC⃗. c. En déduire que (OA) est orthogonale au plan (BCD). 4. Montrer que (OB), (OC) et (OD) sont respectivement orthogonales aux plans (ADC), (ADB) et (ABC). (Lecteur : 0 ; 0.)
- **Activité 4** (p.182) : 𝒫 et 𝒫' deux plans passant respectivement par A et B, de vecteurs normaux respectifs n⃗ et n'⃗. Montrer que 𝒫 et 𝒫' sont perpendiculaires, si et seulement si, n⃗ et n'⃗ sont orthogonaux. 1. On suppose 𝒫 et 𝒫' perpendiculaires. Δ droite contenue dans 𝒫 et perpendiculaire à 𝒫'. a. Que représente n'⃗ pour la droite Δ ? b. En déduire que n⃗ et n'⃗ sont orthogonaux. 2. On suppose n⃗ et n'⃗ orthogonaux. a. Montrer que 𝒟(A, n'⃗) est contenue dans 𝒫. b. Justifier que 𝒟(A, n'⃗) est perpendiculaire à 𝒫'. c. Position relative de 𝒫 et 𝒫' ?
- **Activité 5** (p.182-183) : 𝒫 et 𝒫' plans perpendiculaires, d'intersection (BC) (figure F4). A point de 𝒫 tel que ABC soit équilatéral ; D et E points de 𝒫' tels que BCDE soit un carré. G centre de gravité de ABC, O centre de BCDE, I milieu de [BC], Δ axe du cercle circonscrit à ABC, Δ' axe du cercle circonscrit à BCDE. 1. a. Vecteur directeur de Δ. b. Vecteur directeur de Δ'. c. Montrer que Δ et Δ' sont orthogonales. 2. a. Montrer que Δ est parallèle à (OI). b. Montrer que Δ' est parallèle à (GI). c. En déduire que Δ et Δ' se coupent en un point, noté J. 3. Montrer que IOJG est un rectangle.
  - Vérification du lecteur : Δ dirigée par CD⃗ (ou IO⃗), Δ' dirigée par IA⃗ ; J est équidistant des cinq points A, B, C, D, E.

**4. Base orthonormée – Repère orthonormé** (p.183-184)

- **Activité 1** (p.183) : (i⃗, j⃗, k⃗) base orthonormée ; u⃗(a, b, c), v⃗(a', b', c'). 1. a. Montrer que u⃗ . v⃗ = aa' + bb' + cc'. b. Montrer que ‖u⃗‖ = √(a² + b² + c²). 2. M(x, y, z), M'(x', y', z') dans (O, i⃗, j⃗, k⃗) orthonormé. Montrer que MM' = √((x − x')² + (y − y')² + (z − z')²).
- **Activité 2** (p.183) : base orthonormée. Dans chacun des cas, déterminer un vecteur u⃗ : u⃗ . i⃗ = −1 ; u⃗ . j⃗ = 2 ; u⃗ . k⃗ = 1 ; u⃗ . i⃗ = −1 et u⃗ . j⃗ = 2 ; u⃗ . i⃗ = −1 et u⃗ . k⃗ = 1 ; u⃗ . j⃗ = 2 et u⃗ . k⃗ = 1 ; u⃗ . i⃗ = −1, u⃗ . j⃗ = 2 et u⃗ . k⃗ = 1. (Lecteur : (−1, 2, 1) convient à tous les cas et est la seule solution du dernier.)
- **Activité 3** (p.184) : repère orthonormé ; A(3, 0, 0), B(−3, 6, 1), C(0, 9, 1) et D(6, 3, 0). 1. Montrer que A, B, C et D sont coplanaires. 2. Montrer que ABCD est un rectangle. (Lecteur : AB⃗ = DC⃗ = (−6, 6, 1), AD⃗ = (3, 3, 0) ; juste.)
- **Activité 4** (p.184) : A(√5, 0, 0), B(0, 2, 0) et C(0, 0, √6) ; A' milieu de [BC], G centre de gravité de ABC. 1. Coordonnées de A' et de G, puis OG⃗ . AA'⃗. 2. (OG) et (AA') sont-elles orthogonales ? (Lecteur : A'(0, 1, √6/2), G(√5/3, 2/3, √6/3) ; 0 ; oui.)
- **Activité 5** (p.184) : ABCDA'B'C'D' cube de centre O et d'arête 1 (figure F5). I, J, K, L, M et N milieux respectifs de [AB], [AD], [DD'], [C'D'], [B'C'] et [BB']. Repère orthonormé (A, AB⃗, AD⃗, AA'⃗). 1. Coordonnées de O, I, J, K, L, M et N. 2. Montrer que O, I, J, K, L, M et N sont coplanaires. 3. Montrer que IJKLMN est un hexagone régulier de centre O. 4. Montrer que I, J, K, L, M et N sont équidistants de A'. 5. Montrer que A'O⃗ est normal au plan (IJK). 6. Calculer le volume de la pyramide A'IJKLMN de base l'hexagone IJKLMN.
  - Vérification du lecteur : coordonnées : voir chapitre 21, situation 2 ; distance à A' : √5/2 ; aire de l'hexagone 3√3/4 ; A'O = √3/2 ; volume 3/8.
- **Activité 6** (p.184) : cube ABCDA'B'C'D' d'arête 1, repère orthonormé (A, AB⃗, AD⃗, AA'⃗). 1. a. Calculer AC et AC'. b. Valeur approchée de l'angle BAC'̂. 2. B se projette orthogonalement sur (AC') en H. a. En prenant pour plan de la figure le plan (ABC'D'), dessiner le rectangle ABC'D' et le point H. b. Calculer BH puis AH. c. Exprimer AH⃗ en fonction de AC⃗ [sic, lire AC'⃗]. d. En déduire les coordonnées de H. 3. a. Calculer DH⃗ . AC'⃗. b. En déduire que (DH) est orthogonale à (AC'). 4. Montrer que (A'H) est orthogonale à (AC'). 5. Montrer que les plans (AC'B) et (HDA') sont orthogonaux.
  - Vérification du lecteur : √2, √3 ; ≈ 54,7° ; BH = √6/3, AH = √3/3 ; AH⃗ = (1/3)AC'⃗ ; H(1/3, 1/3, 1/3) ; 0.

**5. Produit vectoriel. 5.1 Orientation de l'espace et d'un plan de l'espace** (p.185-186)

- **Activité 1** (p.185) : l'espace est muni d'un repère direct (O, i⃗, j⃗, k⃗). Préciser les bases directes et les bases indirectes : (i⃗, j⃗, k⃗) ; (i⃗, k⃗, j⃗) ; (j⃗, k⃗, i⃗) ; (i⃗, −j⃗, k⃗) ; (i⃗, j⃗, −k⃗) ; (−i⃗, j⃗, −k⃗). (Lecteur : D ; I ; D ; I ; I ; D.)
- **Activité 2** (p.186) : espace orienté ; ABCDIJKL parallélépipède et SIJKL pyramide (figure F7). 1. Donner trois exemples de repères directs. 2. Trois exemples de repères indirects. (Lecteur : (O, OI⃗, OJ⃗, OS⃗) est direct, (O, OJ⃗, OI⃗, OS⃗) est indirect.)
- **Activité 3** (p.186) : u⃗ et v⃗ non colinéaires, O et O' deux points de ℰ ; A, A', B, B' tels que u⃗ = OA⃗ = O'A'⃗ et v⃗ = OB⃗ = O'B'⃗. 1. Montrer que les plans (OAB) et (O'A'B') sont parallèles. 2. d réel strictement positif. a. Montrer qu'il existe un unique point C de ℰ tel que OC⃗ ⊥ OA⃗, OC⃗ ⊥ OB⃗, OC = d et le repère (O, OA⃗, OB⃗, OC⃗) est direct. b. C' le point tel que O'C'⃗ ⊥ O'A'⃗, O'C'⃗ ⊥ O'B'⃗, O'C' = d et le repère (O', O'A'⃗, O'B'⃗, O'C'⃗) est direct. Montrer que OC⃗ = O'C'⃗.

**5.2 Définition et propriétés du produit vectoriel de deux vecteurs** (p.186-188)

- **Activité 1** (p.186) : repère orthonormé direct ; A(8, −4, 1) et B(9, 0, 9). 1. Vérifier que le triangle OAB est rectangle et isocèle en A. 2. u⃗ = OA⃗, v⃗ = OB⃗ et w⃗ = 9(−4i⃗ − 7j⃗ + 4k⃗). a. Vérifier que w⃗ est orthogonal à u⃗ et v⃗. b. Vérifier que ‖w⃗‖ = ‖u⃗‖.‖v⃗‖.sin(AOB̂).
  - Vérification du lecteur : OA = AB = 9, OB = 9√2 ; ‖w⃗‖ = 81 ; w⃗ = u⃗ ∧ v⃗.
- **Activité 2** (p.187) : A, B et C non alignés. Ensemble des points M de l'espace tels que AB⃗ ∧ CM⃗ = 0⃗ ? (Lecteur : la droite passant par C et parallèle à (AB).)
- **Activité 3** (p.187) : A, B et C non alignés, D tel que AB⃗ ∧ AC⃗ = AD⃗ et D' tel que AC⃗ ∧ AB⃗ = AD'⃗. 1. Montrer que AB⃗ ∧ AC⃗ est non nul. 2. Montrer que D' est le symétrique de D par rapport à A.
- **Activité 4** (p.187) : ABCDEFGH cube d'arête 1 (figure F8). Déterminer AB⃗ ∧ AD⃗ ; AB⃗ ∧ DH⃗ ; FE⃗ ∧ FG⃗ ; DC⃗ ∧ CB⃗ ; FE⃗ ∧ DC⃗ ; HF⃗ ∧ DC⃗.
  - Vérification du lecteur (orientation usuelle de la figure) : EA⃗ ; AD⃗ ; AE⃗ ; AE⃗ ; 0⃗ ; EA⃗.
- **Activité 5** (p.188) : même cube, d'arête a. Déterminer HF⃗ ∧ HD⃗ ; FC⃗ ∧ EF⃗ ; DF⃗ ∧ AB⃗. (Lecteur : a.CA⃗ ; a.AH⃗ ; a.HA⃗.)

**5.3 Expression analytique du produit vectoriel de deux vecteurs** (p.188-189)

- **Activité 1** (p.188) : (i⃗, j⃗, k⃗) base orthonormée directe. 1. Déterminer i⃗ ∧ j⃗, j⃗ ∧ k⃗ et i⃗ ∧ k⃗. 2. u⃗(a, b, c), v⃗(a', b', c'). Montrer que u⃗ ∧ v⃗ = (bc' − cb')i⃗ + (ca' − ac')j⃗ + (ab' − ba')k⃗. (Lecteur : k⃗ ; i⃗ ; −j⃗.)
- **Activité 2** (p.188) : repère orthonormé direct ; A(1, 0, −1), B(1, −2, 1) et C(0, −1, 2). 1. Déterminer AB⃗ . AC⃗ et AB⃗ ∧ AC⃗. 2. En déduire une valeur approchée à 0.1 près de la mesure de l'angle géométrique BAĈ.
  - Vérification du lecteur : 8 ; (−4, −2, −2) ; cos = 8/√88 ≈ 0,853 ; ≈ 0,55 rad (31,5°).
- **Activité 3** (p.188) : repère orthonormé direct ; A(1, 2, −1), B(4, 0, 1) et C(1, 3, −2). 1. Coordonnées de D tel que ABCD soit un parallélogramme. 2. Aire du parallélogramme ABCD. (Lecteur : D(−2, 5, −4) ; 3√2.)
- **Activité 4** (p.189) : 1. ABCD tétraèdre et H le pied de la hauteur issue de A, « dans le triangle ABC » [sic, lire dans le tétraèdre ABCD : H est le projeté orthogonal de A sur (BCD)]. a. Montrer que (BC⃗ ∧ BD⃗) . BA⃗ = (BC⃗ ∧ BD⃗) . HA⃗. b. Montrer que |(BC⃗ ∧ BD⃗) . BA⃗| = ‖BC⃗ ∧ BD⃗‖.‖HA⃗‖. c. En déduire que le volume du tétraèdre ABCD est égal à (1/6)|(BC⃗ ∧ BD⃗) . BA⃗|. 2. Repère orthonormé direct. Volume de ABCD avec A(−2, 3, 4), B(0, −1, 1), C(2, 0, −4) et D(−3, 5, 0).
  - Vérification du lecteur : BC⃗ ∧ BD⃗ = (29, 17, 15) ; produit scalaire 55 ; volume 55/6.
- **Activité 5 : Distance d'un point à une droite** (p.189) : 1. 𝒟 droite de repère (B, u⃗) et A un point n'appartenant pas à 𝒟. H projeté orthogonal de A sur 𝒟. a. Montrer que AB⃗ ∧ u⃗ = AH⃗ ∧ u⃗. b. En déduire que AH = ‖AB⃗ ∧ u⃗‖/‖u⃗‖. 2. Repère orthonormé direct. Calculer AH avec A(−2, 3, 4), B(0, −1, 1) et u⃗(−2, 3, 1).
  - Vérification du lecteur : AB⃗ ∧ u⃗ = (5, 4, −2) ; AH = √45/√14 = 3√70/14 ≈ 1,79.

### Cours : résultats à retenir (VERBATIM)

> **Définition** (p.178) : « Soient u⃗ et v⃗ deux vecteurs et soit α la mesure en radians de l'angle géométrique déterminé par deux représentants quelconques de même origine des vecteurs u⃗ et v⃗. On appelle produit scalaire de u⃗ par v⃗ et on note u⃗ . v⃗, le réel défini par
> u⃗ . v⃗ = ‖u⃗‖.‖v⃗‖.cos α si u⃗ et v⃗ sont non nuls,
> u⃗ . v⃗ = 0 si l'un des vecteurs u⃗ ou v⃗ est nul. »

> **Conséquences** (p.178) : « • Pour tout vecteur u⃗ de 𝒲, u⃗ . u⃗ = ‖u⃗‖². (Lorsque ‖u⃗‖ = 1, on dit que le vecteur u⃗ est unitaire). ‖u⃗‖ = 0, si et seulement si, u⃗ = 0⃗.
> • Pour tout vecteur u⃗ non nul de 𝒲, le vecteur (1/‖u⃗‖)u⃗ est unitaire.
> • Pour touts [sic] points O, A et B de ℰ, OA⃗ . OB⃗ = OA.OB.cos(AOB̂). »

> **Propriétés** (p.179 ; admises) : « Pour tous vecteurs u⃗, v⃗, w⃗ et x⃗ de 𝒲 et tous réels α et β,
> u⃗ . v⃗ = v⃗ . u⃗.
> u⃗ . (v⃗ + w⃗) = u⃗ . v⃗ + u⃗ . w⃗ ; (u⃗ + x⃗) . (v⃗ + w⃗) = u⃗ . v⃗ + u⃗ . w⃗ + x⃗ . v⃗ + x⃗ . w⃗.
> (−u⃗) . v⃗ = −(u⃗ . v⃗) ; (αu⃗) . v⃗ = α(u⃗ . v⃗) ; (αu⃗) . (βv⃗) = αβ(u⃗ . v⃗). »

> **Propriétés** (p.180 ; démontrées par l'élève dans l'activité 2) : « Pour tous vecteurs u⃗ et v⃗ de 𝒲,
> • |u⃗ . v⃗| ≤ ‖u⃗‖ × ‖v⃗‖ (Inégalité de Cauchy Schwarz). |u⃗ . v⃗| = ‖u⃗‖ × ‖v⃗‖, si et seulement si, u⃗ et v⃗ ont [sic, lire sont] colinéaires.
> • ‖u⃗ + v⃗‖ ≤ ‖u⃗‖ + ‖v⃗‖ (Inégalité de Minkowski). »

> **Définition** (p.180) : « Deux vecteurs u⃗ et v⃗ de 𝒲 sont dits orthogonaux si u⃗ . v⃗ = 0 et on note u⃗ ⊥ v⃗. »

> **Propriété** (p.180 ; démontrée par l'élève dans l'activité 1) : « Soit O, A et B trois points de l'espace et H le projeté orthogonal de B sur (OA). Alors OA⃗ . OB⃗ = OA⃗ . OH⃗. »

> **Théorème** (p.180 ; sans démonstration imprimée) : « Soit A et B deux points de l'espace et u⃗, v⃗ deux vecteurs non nuls de 𝒲. Alors les droites 𝒟(A, u⃗) et 𝒟'(B, v⃗) sont orthogonales, si et seulement si, u⃗ . v⃗ = 0. »

> **Définition** (p.181) : « Soit A un point de l'espace, n⃗ un vecteur non nul et 𝒫 un plan. On dit que le vecteur n⃗ est normal au plan 𝒫 si la droite 𝒟(A, n⃗) est orthogonale à 𝒫. »

> **Conséquence** (p.181 ; « découle de la définition précédente ») : « Soit A un point de l'espace et n⃗ un vecteur non nul. Il existe un unique plan passant par A et de vecteur normal n⃗. »

> **Propriété** (p.181 ; activité 1) : « Un vecteur non nul n⃗ est normal à 𝒫(O, u⃗, v⃗), si et seulement si, n⃗ . u⃗ = 0 et n⃗ . v⃗ = 0. »

> **Propriété** (p.181 ; activité 2) : « Deux vecteurs non nuls n⃗ et n'⃗ sont normaux à un même plan, si et seulement si, ils sont colinéaires. »

> **Propriété** (p.182 ; activité 4 pour les plans) : « Deux droites sont orthogonales, si et seulement si, leurs vecteurs directeurs respectifs sont orthogonaux.
> Deux plans sont perpendiculaires, si et seulement si, leurs vecteurs normaux respectifs sont orthogonaux. »

> **Définition** (p.183) : « • Une base (i⃗, j⃗, k⃗) de 𝒲 est dite orthogonale si les vecteurs i⃗, j⃗ et k⃗ sont orthogonaux deux à deux.
> • Un repère (O, i⃗, j⃗, k⃗) de ℰ est dit orthogonal si la base (i⃗, j⃗, k⃗) est orthogonale.
> • Une base (i⃗, j⃗, k⃗) de 𝒲 est dite orthonormée si les vecteurs i⃗, j⃗ et k⃗ sont unitaires et orthogonaux deux à deux.
> • Un repère (O, i⃗, j⃗, k⃗) de ℰ est dit orthonormé si la base (i⃗, j⃗, k⃗) est orthonormée. »

> **Propriétés** (p.183 ; démontrées par l'élève dans l'activité 1) : « Soit (O, i⃗, j⃗, k⃗) un repère orthonormé de l'espace. Pour tous vecteurs u⃗(x, y, z), v⃗(x', y', z'), u⃗ . v⃗ = xx' + yy' + zz' et ‖u⃗‖ = √(x² + y² + z²).
> Pour tous points M(x, y, z), M'(x', y', z'), MM' = √((x − x')² + (y − y')² + (z − z')²). »

> **Orientation de l'espace** (p.185, texte hors encadré) : « Soit (O, i⃗, j⃗, k⃗) un repère cartésien de l'espace. Considérons les points I, J et K de l'espace tels que i⃗ = OI⃗, j⃗ = OJ⃗ et k⃗ = OK⃗. Un observateur d'Ampère pour ce repère est un personnage placé le long de (OK), les pieds en O et qui regarde dans la direction de (OI). Le plan (OIK) partage l'espace en deux demi-espaces ; l'un est à gauche de l'observateur et l'autre est à sa droite.
> • Si (OJ) est dans le demi-espace placé à gauche de l'observateur, on dit que le repère est direct.
> • Si (OJ) est dans le demi-espace placé à droite de l'observateur, on dit que le repère est indirect.
> Orienter l'espace c'est choisir l'un de ces repères.
> • On dit que l'espace est orienté dans le sens direct s'il est muni d'un repère direct.
> • On dit que l'espace est orienté dans le sens indirect s'il est muni d'un repère indirect.
> Nous admettrons qu'étant donné une base (i⃗, j⃗, k⃗), le repère (O, i⃗, j⃗, k⃗) a toujours la même orientation quelque [sic] soit le point O de l'espace.
> • On dit que la base (i⃗, j⃗, k⃗) est directe, dans le cas où le repère (O, i⃗, j⃗, k⃗) est direct.
> • On dit que la base (i⃗, j⃗, k⃗) est indirecte, dans le cas où le repère (O, i⃗, j⃗, k⃗) est indirect.
> • Permuter deux vecteurs change l'orientation d'une base. »

> **Orientation d'un plan de l'espace orienté** (p.186, hors encadré) : « Soit 𝒫 un plan de l'espace orienté et O un point de 𝒫. On considère la perpendiculaire Δ à 𝒫 en O, un point C de Δ distinct de O, deux points A et B de 𝒫 tels que O, A et B ne soient pas alignés. Le repère cartésien (O, OA⃗, OB⃗) de 𝒫 est dit direct (respectivement indirect) si (O, OA⃗, OB⃗, OC⃗) est un repère cartésien direct (respectivement indirect) de ℰ. »

> **Encadré** (p.186 ; préparé par l'activité 3) : « Soit 𝒫 un plan. Pour toute base (i⃗, j⃗) de 𝒫 et tout réel d > 0, il existe un unique vecteur k⃗ vérifiant ‖k⃗‖ = d ; k⃗ . i⃗ = k⃗ . j⃗ = 0 ; la base (i⃗, j⃗, k⃗) est directe. »
> Suite (hors encadré) : « L'orientation du plan 𝒫 est donc déterminée par la donnée d'un vecteur normal. »

> **Définition** (p.187) : « Soient u⃗ et v⃗ deux vecteurs et soit α la mesure en radians de l'angle géométrique déterminé par deux représentants quelconques de même origine de u⃗ et de v⃗. On appelle produit vectoriel de u⃗ par v⃗ et on note u⃗ ∧ v⃗, le vecteur défini comme suit
> • si u⃗ et v⃗ sont colinéaires alors u⃗ ∧ v⃗ = 0⃗,
> • si u⃗ et v⃗ ne sont pas colinéaires alors
>   . u⃗ ∧ v⃗ orthogonal à u⃗ et à v⃗,
>   . (u⃗, v⃗, u⃗ ∧ v⃗) est une base directe,
>   . ‖u⃗ ∧ v⃗‖ = ‖u⃗‖.‖v⃗‖.sin α. »

> **Conséquences** (p.187) : « Pour tous vecteurs u⃗ et v⃗ de 𝒲,
> • u⃗ ∧ u⃗ = 0⃗.
> • u⃗ ∧ v⃗ = 0⃗, si et seulement si, u⃗ et v⃗ sont colinéaires.
> Pour tous points A, B et C distincts d'un plan orienté par un vecteur normal et unitaire k⃗,
> • AB⃗ ∧ AC⃗ = ‖AB⃗‖.‖AC⃗‖ sin(AB⃗, AC⃗̂) k⃗. » (Ici l'angle est l'angle orienté.)

> **Propriété** (p.187 ; préparée par l'activité 3) : « Pour tous vecteurs u⃗ et v⃗ de 𝒲, u⃗ ∧ v⃗ = −(v⃗ ∧ u⃗). »

> **Propriétés** (p.188 ; sans démonstration) : « Pour tous vecteurs u⃗, v⃗ et w⃗ de 𝒲, et pour tous réels a et b, au⃗ ∧ bv⃗ = ab(u⃗ ∧ v⃗) ; u⃗ ∧ (v⃗ + w⃗) = u⃗ ∧ v⃗ + u⃗ ∧ w⃗. »

> **Propriété** (p.188 ; démontrée par l'élève dans l'activité 1) : « L'espace est muni d'une base orthonormée directe (i⃗, j⃗, k⃗). Pour tous vecteurs u⃗(a, b, c) et v⃗(a', b', c'), u⃗ ∧ v⃗ = (bc' – cb')i⃗ + (ca' – ac')j⃗ + (ab' – ba')k⃗. »

> **Résultats d'activités, non encadrés mais réutilisables** (p.189) : volume d'un tétraèdre ABCD = (1/6)|(BC⃗ ∧ BD⃗) . BA⃗| ; distance de A à la droite 𝒟(B, u⃗) : AH = ‖AB⃗ ∧ u⃗‖/‖u⃗‖.

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.191)

- **Situation 1** : ABCDA'B'C'D' cube de centre O et d'arête 1 (figure F9). I, J, K, I', J' et K' milieux respectifs de [BC'], [BD], [AB'], [AD'], [A'C'] et [DC']. Repère orthonormé (A, AB⃗, AD⃗, AA'⃗). 1. Coordonnées de I, J, K, I', J' et K'. 2. Calculer les distances I'J, JK' et I'K'. En déduire que JI'K' est équilatéral. 3. Montrer que toutes les faces de l'octaèdre IJKI'J'K' sont des triangles équilatéraux. 4. Montrer que [II'], [JJ'] et [KK'] se coupent en leur milieu O. 5. Calculer IK⃗ . IK'⃗ et JK⃗ . JK'⃗. 6. En déduire la nature des quadrilatères IKI'K' et JKJ'K' et calculer leurs aires. 7. Calculer JJ'⃗ . II'⃗ et II'⃗ . KK'⃗. 8. Calculer le volume de l'octaèdre IJKI'J'K'.
  - Vérification du lecteur : I(1, 1/2, 1/2), J(1/2, 1/2, 0), K(1/2, 0, 1/2), I'(0, 1/2, 1/2), J'(1/2, 1/2, 1), K'(1/2, 1, 1/2) ; distances √2/2 ; produits scalaires nuls ; carrés d'aire 1/2 ; volume 1/6.
- **Situation 2** : cube ABCDA'B'C'D' d'arête 1 (figure F10). I, J, K et L sur [AB], [BC], [CD] et [AD] tels que AI = AL = CJ = CK = 3/4. I', J', K' et L' sur [A'B'], [B'C'], [C'D'] et [A'D'] tels que A'I' = A'L' = C'J' = C'K' = 3/4. Repère orthonormé (A, AB⃗, AD⃗, AA'⃗). 1. Coordonnées des huit points. 2. Montrer que IJKLI'J'K'L' est un parallélépipède. 3. Montrer que IJKL et I'J'K'L' sont des rectangles. 4. a. Montrer que II'⃗ est normal au plan (I'J'L'). b. En déduire que IJKLI'J'K'L' est un parallélépipède rectangle.
  - Vérification du lecteur : I(3/4, 0, 0), J(1, 1/4, 0), K(1/4, 1, 0), L(0, 3/4, 0) ; mêmes points avec z = 1 pour I', J', K', L'.
- **Situation 3** : 1. (i⃗, j⃗, k⃗) base orthonormée directe, u⃗(a, b, c), v⃗(a', b', c') et w⃗(a'', b'', c''). « Montrer que (u⃗ ∧ v⃗) ∧ w⃗ = u⃗ ∧ (v⃗ ∧ w⃗). » 2. ABC triangle rectangle en A. Quel est l'ensemble des points M de l'espace tels que AM⃗ ∧ AB⃗ = AC⃗ ?
  - ⚠️ **Question 1 fausse** : le produit vectoriel n'est pas associatif. Contre-exemple : u⃗ = v⃗ = i⃗, w⃗ = j⃗ : (i⃗ ∧ i⃗) ∧ j⃗ = 0⃗ mais i⃗ ∧ (i⃗ ∧ j⃗) = −j⃗. **Ne pas reprendre.** (L'identité juste est (u⃗ ∧ v⃗) ∧ w⃗ = (u⃗ . w⃗)v⃗ − (v⃗ . w⃗)u⃗.)
  - Question 2 (lecteur) : la droite parallèle à (AB) passant par M₀ tel que AM₀⃗ = (1/AB²)(AB⃗ ∧ AC⃗).

### QCM (p.190) : « L'ensemble des vecteurs de l'espace est muni d'une base quelconque. Cocher la réponse exacte. »

1. u⃗(1, 1, 1), v⃗(0, −2, −2), w⃗(0, 4, 4). Alors : ☐ u⃗ et v⃗ sont colinéaires ; ☐ u⃗ et w⃗ sont colinéaires ; ☐ v⃗ et w⃗ sont colinéaires.
2. Le produit scalaire des vecteurs u⃗(1, −1, 1) et v⃗(−2, 2, −2) est égal à : ☐ 2‖u⃗‖² ; ☐ −2‖u⃗‖² ; ☐ −6.
3. v⃗(0, −2, −2) et w⃗(0, 1, 1) ; alors ‖v⃗ + w⃗‖ est égale à : ☐ ‖w⃗‖ ; ☐ 2‖w⃗‖ ; ☐ 3‖w⃗‖.
4. Si (u⃗, v⃗, w⃗) est une base orthogonale alors u⃗ . (v⃗ + 2w⃗) est égal à : ☐ 0 ; ☐ −1 ; ☐ 2.
5. Si (u⃗, v⃗, w⃗) est une base orthonormée alors u⃗ . (v⃗ + 2u⃗) est égal à : ☐ 0 ; ☐ 2 ; ☐ 1.

**Réponses (complément du lecteur)** : 1 → v⃗ et w⃗ (w⃗ = −2v⃗) ; 2 → −2‖u⃗‖² (v⃗ = −2u⃗, vrai dans toute base ; « −6 » n'est exact que si la base est orthonormée : dans ce cas les deux options seraient justes, ne pas reprendre sans préciser) ; 3 → ‖w⃗‖ ; 4 → 0 ; 5 → 2.

### Vrai ou faux (p.190) : « Soit u⃗, v⃗ et w⃗ trois vecteurs non nuls de ℰ [sic, lire 𝒲] et A, B deux points distincts de l'espace. Répondre par vrai ou faux en justifiant la réponse. »

1. Si u⃗ est orthogonal à w⃗ et v⃗ est orthogonal à w⃗, alors u⃗ et v⃗ sont colinéaires.
2. Si u⃗ est orthogonal à v⃗ et u⃗ est orthogonal à w⃗, alors (u⃗, v⃗, w⃗) est une base de 𝒲.
3. Si u⃗ est orthogonal à v⃗ et v⃗ est normal à un plan 𝒫, alors la droite 𝒟(A, u⃗) est parallèle à 𝒫.
4. Si u⃗ ∧ v⃗ = 0⃗ alors l'un des vecteurs u⃗ ou v⃗ est nul.
5. Si u⃗ ∧ v⃗ = u⃗ ∧ w⃗ alors v⃗ = w⃗.

**Réponses (complément du lecteur)** : 1 F (i⃗ et j⃗, orthogonaux à k⃗) ; 2 F (v⃗ = w⃗ possible) ; 3 V ; 4 F (vecteurs colinéaires non nuls) ; 5 F (w⃗ = v⃗ + u⃗).

### Exercices et problèmes (p.192-194) : 22 exercices

- **Ex. 1** (p.192) : parallélépipède [« parallélépipédique » sic] rectangle ABCDEFGH tel que AB = 1, AD = √3 et CAĜ = π/4. 1. a. Montrer que ACG est rectangle isocèle. b. Calculer AG. 2. Calculer AB⃗ . AG⃗ et en déduire CAB̂. (Lecteur : AC = CG = 2, AG = 2√2 ; AB⃗ . AG⃗ = AB⃗ . AC⃗ = 1 ; CAB̂ = π/3.)
- **Ex. 2** (p.192) : tétraèdre régulier SABC tel que AB = 1, H orthocentre de ABC. 1. Montrer que HA⃗ . HB⃗ = HB⃗ . HC⃗ = HC⃗ . HA⃗. 2. a. Déterminer l'axe du cercle circonscrit au triangle ABC. b. Calculer SA⃗ . HA⃗, SB⃗ . HB⃗ et SC⃗ . HC⃗. (Lecteur : −1/6 ; (SH) ; 1/3 chacun.)
- **Ex. 3** (p.192) : tétraèdre régulier ABCD. 1. a. Calculer AB⃗ . CD⃗. b. Position relative de (AB) et (CD) ? 2. E et F milieux respectifs de [AD] et [BC]. a. Montrer que EF⃗ = (1/2)(AB⃗ + DC⃗). b. Calculer EF⃗ . BC⃗ et en déduire la position relative de (EF) et (BC). (Lecteur : 0 ; orthogonales et non coplanaires ; 0 ; perpendiculaires en F.)
- **Ex. 4** (p.192) : cube ABCDEFGH. 1. Calculer AB⃗ . AH⃗. 2. a. Écrire AF⃗ . AH⃗ en fonction de AB. b. En déduire cos FAĤ. (Lecteur : 0 ; AB² ; 1/2.)
- **Ex. 5** (p.192) : quatre points A, B, C et D de ℰ. Montrer que CA² − CB² = DA² − DB² est une condition nécessaire et suffisante pour que (AB) et (CD) soient orthogonales.
- **Ex. 6** (p.192) : u⃗ et v⃗ de 𝒲. Montrer que u⃗ . v⃗ = (1/4)(‖u⃗ + v⃗‖² − ‖u⃗ − v⃗‖²).
- **Ex. 7** (p.192) : repère orthonormé. Calculer AB, AC, BC, ABĈ, ACB̂ et BAĈ : a. A(1, 1, 1) ; B(1, 2, 3) ; C(−1, 3, −2). b. A(2, −3, 5) ; B(0, 1, 0) ; C(0, 0, −1). c. A(1, 0, 0) ; B(0, 2, 0) ; C(0, 0, 3).
  - Vérification du lecteur (AB ; AC ; BC ; angles en B, C, A) : a. √5 ; √17 ; √30 ; 42,7° ; 21,6° ; 115,7°. b. 3√5 ; 7 ; √2 ; 96,1° ; 72,4° ; 11,6°. c. √5 ; √10 ; √13 ; 60,3° ; 37,9° ; 81,9°.
- **Ex. 8** (p.192) : repère orthonormé ; A(1, √2, 1), B(√6, −√3, 0), C(−1, −√2, 3) et D(1, 1, 1). u⃗ = (1/2)OA⃗, v⃗ = (1/3)OB⃗ et w⃗ = (1/(2√3))OC⃗. 1. Faire une figure. 2. a. Montrer que (O, u⃗, v⃗, w⃗) est un repère orthonormé de ℰ. b. Coordonnées de D dans (O, u⃗, v⃗, w⃗).
  - Vérification du lecteur : énoncé juste ; D((2 + √2)/2, (√6 − √3)/3, (2 − √2)/(2√3)).
- **Ex. 9** (p.192) : repère orthonormé, x réel tel que 0 < x < 1. M(x, 0, 0), N(x, 0, x), P(0, x, 0) et Q(0, x, x). 1. Montrer que M, N, P et Q sont coplanaires. 2. Montrer que MNQP est un rectangle. 3. Existe-t-il x tel que MNQP est un carré ? 4. S(x) aire du rectangle MNQP. a. Exprimer S(x) en fonction de x. b. Déterminer la valeur de x pour laquelle l'aire S(x) est maximale.
  - ⚠️ Vérification du lecteur : MN = x, MP = x√2, donc jamais un carré ; S(x) = √2 x², strictement croissante sur ]0, 1[ : **pas de maximum**, la question 4.b est sans réponse avec ces points. À modifier avant reprise.
- **Ex. 10** (p.192-193) : ABC rectangle en A tel que AB = 2a et AC = a (a > 0). Δ droite passant par A et perpendiculaire au plan (ABC). S le point de D [sic, lire Δ] tel que AS = a. 1. Calculer en fonction de a BC, SB et SC. 2. E point du segment [AB], 𝒫 le plan 𝒫(E, BC⃗, AS⃗). F, G et H points d'intersection de 𝒫 respectivement avec (SB), (SC) et (AC). a. Montrer que (EH) et (BC) sont parallèles. b. Montrer que (GF) et (BC) sont parallèles. (Lecteur : a√5 ; a√5 ; a√2.)
- **Ex. 11** (p.193) : repère orthonormé ; A(1, −2, 4), B(1, 0, 0) et u⃗(1, −3, 2). H projeté orthogonal de B sur 𝒟(A, u⃗). 1. Faire une figure. 2. a. Coordonnées de H. b. En déduire la distance BH. (Lecteur : H(0, 1, 2) ; √6.)
- **Ex. 12** (p.193) : cube ABCDEFGH ; GM⃗ = (1/4)GH⃗, EN⃗ = (1/4)EF⃗ et BP⃗ = (1/4)BA⃗. I et J milieux respectifs de [AB] et [HG]. 1. Faire une figure. 2. Montrer que MN⃗ = CI⃗ et NP⃗ = JP⃗ [sic, lire JC⃗]. 3. Q et R milieux respectifs de [BC] et [GC]. Montrer que le plan (MNP) coupe le plan (ABC) suivant la droite (PQ). 4. K milieu de [FC]. a. Montrer que (QR) est parallèle à (FC) [sic, lire (BG)]. b. En déduire que (MNP) coupe (FGC) suivant (QR). 5. Montrer que la section du cube par le plan (PMN) est le pentagone MNPQR.
  - ⚠️ Vérification du lecteur, dans (A, AB⃗, AD⃗, AE⃗) : M(3/4, 1, 1), N(1/4, 0, 1), P(3/4, 0, 0), Q(1, 1/2, 0), R(1, 1, 1/2). MN⃗ = CI⃗ = (−1/2, −1, 0) juste. NP⃗ = (1/2, 0, −1) = JC⃗, et non JP⃗ = (1/4, −1, −1). QR⃗ = (0, 1/2, 1/2) = (1/2)BG⃗, non colinéaire à FC⃗ = (0, 1, −1). K, milieu de [FC], est aussi celui de [BG]. La question 5 est juste.
- **Ex. 13** (p.193) : A, B, C et D de ℰ. G barycentre de (A, 2) et (B, 3), G' barycentre de (C, 1) et (D, 4). Déterminer l'ensemble des points M de ℰ tel[s] que ‖2MA⃗ + 3MB⃗‖ = ‖MC⃗ + 4MD⃗‖. (Lecteur : MG = MG' ; si G ≠ G', plan médiateur de [GG'].)
- **Ex. 14** (p.193) : tétraèdre ABCD ; E, F, G et H milieux respectifs de [AD], [BC], [AB] et [CD]. 1. a. Montrer que 2EF⃗ = AC⃗ + DB⃗. b. Montrer que 2GH⃗ = AC⃗ + BD⃗. 2. Calculer EF⃗ . GH⃗ en fonction de AC et BD. (Lecteur : (AC² − BD²)/4.)
- **Ex. 15** (p.193) : sur trois droites deux à deux orthogonales concourantes en O, on place A, B et C tels que OA = OB = 1 et OC = 2. 1. Faire une figure. Repère (O, OA⃗, OB⃗, (1/2)OC⃗). 2. a. Calculer AB⃗ . AC⃗. b. En déduire BAĈ. 3. K(x, y, z) projeté orthogonal de O sur le plan (ABC). a. Montrer que x = y = 2z. b. Calculer le déterminant de (KA⃗, KB⃗, KC⃗). c. En déduire les coordonnées de K. 4. Montrer que K est l'orthocentre de ABC.
  - Vérification du lecteur : 1 ; cos = 1/√10, ≈ 71,6° ; déterminant 0 (points coplanaires) ; K(4/9, 4/9, 2/9).
- **Ex. 16** (p.193) : (u⃗, v⃗, w⃗) base de 𝒲 et i⃗ = (1/‖u⃗‖)u⃗. 1. λ réel et v'⃗ = λi⃗ + v⃗. a. Pour quelle valeur de λ, v'⃗ est-il orthogonal à i⃗ ? b. En déduire un vecteur unitaire j⃗ orthogonal à i⃗. 2. w'⃗ = w⃗ − (i⃗ . w⃗)i⃗ − (j⃗ . w⃗)j⃗. a. Montrer que w'⃗ est orthogonal à i⃗ et j⃗. b. En déduire un vecteur k⃗ tel que (i⃗, j⃗, k⃗) est une base orthonormée de 𝒲. (Lecteur : λ = −i⃗ . v⃗ ; j⃗ = v'⃗/‖v'⃗‖ ; k⃗ = w'⃗/‖w'⃗‖.)
- **Ex. 17** (p.194) : cube ABCDA'B'C'D' d'arête 1 (figure F11), repère orthonormé (A, AB⃗, AD⃗, AA'⃗). x réel, 0 < x < 1. I, J, K, L, M et N appartiennent respectivement aux arêtes [AB], [BC], [CC'], [C'D'], [D'A'] et [AA'], AI = AN = CJ = CK = D'L = D'M = x. 1. Coordonnées de I, J, K, L, M et N. 2. Montrer qu'ils sont coplanaires. 3. Montrer que l'hexagone IJKLMN est la section du cube par le plan passant par I et parallèle au plan (BA'C'). 4. a. Calculer IJ, JK, KL, LM, MN et NI en fonction de x. b. En déduire que le périmètre de l'hexagone est indépendant de x. 5. a. Montrer que MLKJ et MJIN sont deux trapèzes isocèles. b. h et h' longueurs des hauteurs respectives des trapèzes MLKJ et MJIN. Exprimer h et h' en fonction de x. c. En déduire que l'aire de l'hexagone est S(x) = (√3/2)(−2x² + 2x + 1). d. Déterminer x pour que S(x) soit maximale.
  - Vérification du lecteur : I(x, 0, 0), J(1, 1 − x, 0), K(1, 1, x), L(x, 1, 1), M(0, 1 − x, 1), N(0, 0, x), dans le plan X − Y + Z = x ; IJ = KL = MN = √2(1 − x), JK = LM = NI = √2 x ; périmètre 3√2 ; h = √6 x/2, h' = √6(1 − x)/2 ; S(x) juste ; maximum en x = 1/2, valeur 3√3/4.
- **Ex. 18** (p.194) : base orthonormée de 𝒲. Trouver un vecteur w⃗ orthogonal aux deux vecteurs u⃗ et v⃗ : a. u⃗(1, 2, −4) et v⃗(−2, 3, 1) ; b. u⃗(2, 1, −1) et v⃗(1, −1, 3) ; c. u⃗(1 + √2, −√2, 1 − √2) et v⃗(−1, 2 − √2, 3 − 2√2).
  - Vérification du lecteur (base directe) : a. (14, 7, 7) ou (2, 1, 1) ; b. (2, −7, −3) ; c. **u⃗ et v⃗ sont colinéaires** (v⃗ = (1 − √2)u⃗), u⃗ ∧ v⃗ = 0⃗ : tout vecteur orthogonal à u⃗ convient, par exemple (√2, 1 + √2, 0).
- **Ex. 19** (p.194) : A, B, C et D de l'espace orienté. Démontrer que AB⃗ ∧ AC⃗ + AC⃗ ∧ AD⃗ + AD⃗ ∧ AB⃗ est égal : 1. à BC⃗ ∧ BD⃗ ; 2. à CD⃗ ∧ CB⃗ ; 3. à DB⃗ ∧ DC⃗.
- **Ex. 20** (p.194) : A et B deux points distincts. Ensemble des points M tels que : 1. MA⃗ ∧ MB⃗ = 0⃗ ; 2. (2MA⃗ + 3MB⃗) ∧ (MA⃗ + MB⃗) = 0⃗. (Lecteur : la droite (AB) dans les deux cas.)
- **Ex. 21** (p.194) : cube ABCDEFGH tel que (A, AB⃗, AD⃗, AE⃗) soit orthonormé direct. I milieu de [EF], K centre du carré ADHE. 1. a. Vérifier que BK⃗ = IG⃗ ∧ IA⃗. b. En déduire l'aire du triangle IGA. 2. Calculer le volume du tétraèdre ABIG. (Lecteur : BK⃗(−1, 1/2, 1/2), juste ; √6/4 ; 1/6.)
- **Ex. 22** (p.194) : cube ABCDEFGH tel que (D, DC⃗, DE⃗, DA⃗) soit orthonormé direct. I milieu de [EF], K centre du carré ADHE [I et K ne servent pas]. 1. Donner un représentant de chacun des vecteurs FE⃗ ∧ FG⃗ et DC⃗ ∧ CB⃗. 2. J milieu de [BG]. Donner un représentant de DB⃗ ∧ DC⃗ et AB⃗ ∧ AJ⃗. 3. Comparer les vecteurs DB⃗ ∧ AH⃗ et AC⃗.
  - Vérification du lecteur : ici [DE] est une arête : le cube n'est **pas** nommé comme dans l'ex. 21 (arêtes [AH], [BG], [CF], [DE] ; le carré se lit alors ADEH). FE⃗ ∧ FG⃗ = DE⃗ ; DC⃗ ∧ CB⃗ = ED⃗ ; DB⃗ ∧ DC⃗ = DE⃗ ; AB⃗ ∧ AJ⃗ = (1/2)DA⃗ ; DB⃗ ∧ AH⃗ = −AC⃗. Refaire la figure avec cette disposition.

### Avec l'ordinateur (p.195)

Repère orthonormé (O, i⃗, j⃗, k⃗), logiciel Géospace.
1. On fixe un point A de l'axe (O, i⃗) et un point B de l'axe (O, j⃗) distincts tous [deux] de O. D droite passant par B et parallèle à (O, i⃗), M point variable sur D. On vérifie que OA⃗ ∧ OM⃗ ne varie pas lorsque M se déplace sur D. (Lecteur : OA⃗ ∧ OM⃗ = OA⃗ ∧ OB⃗, car BM⃗ est colinéaire à OA⃗.)
2. Deux cercles C₁ et C₂ de centre O, situés dans le plan (O, i⃗, j⃗). A variable sur C₁, B variable sur C₂. C défini par OC⃗ = OA⃗ ∧ OB⃗. On affiche l'aire A' du triangle OAB et les composantes de OC⃗. À l'aide des flèches de direction, observer le résultat A' = (1/2)‖OA⃗ ∧ OB⃗‖ lorsque A et B se déplacent.

### Math-culture (p.196) : Histoire des déterminants

- Les déterminants apparaissent en Occident à partir du XVIᵉ siècle, bien avant les matrices (XIXᵉ siècle). Les Chinois furent les premiers à utiliser des tableaux de nombres et un algorithme appelé aujourd'hui élimination de Gauss-Jordan.
- Cardan, 1545, *Ars Magna* : règle pour les systèmes de deux équations à deux inconnues (*regula de modo*).
- Kowa Seki (Japon) et Leibniz (Allemagne) donnent presque simultanément les premiers exemples de taille supérieure. En 1678, Leibniz étudie un système de trois équations à trois inconnues et donne la formule de développement suivant une colonne ; il ne publie pas ces travaux.
- La découverte de Seki reste sans lendemain, à cause de la coupure du Japon avec le monde extérieur. (Portrait de Seki.)

### Notations et vocabulaire du manuel

- Produit scalaire **u⃗ . v⃗** (point) ; produit vectoriel **u⃗ ∧ v⃗** (le même signe ∧ que le PGCD). Pas de « × » pour le produit vectoriel.
- ‖u⃗‖, vecteur unitaire, u⃗ ⊥ v⃗ ; « angle géométrique » de deux vecteurs, mesuré en radians ; AOB̂ avec un chapeau.
- « droites orthogonales » (coplanaires ou non), « plans perpendiculaires », « droite orthogonale à un plan » ; « vecteur normal à un plan ».
- Base / repère « orthogonal », « orthonormé » ; « direct », « indirect » ; observateur d'Ampère.
- « axe du cercle circonscrit » : droite perpendiculaire au plan du triangle passant par le centre du cercle.
- Expression analytique (coordonnées). L'expression « produit mixte » n'est pas employée.

### Figures

- **F1 (p.178)** : quatre dessins : deux plans parallèles, triangle OAB dans le plan du haut, O'A'B' dans celui du bas ; cas angle aigu (gauche) et angle obtus (droite) ; avec puis sans H et H'. Hauteurs [BH], [B'H'].
- **F2 (p.179, act. 2)** : pavé oblique, base ABCD (A avant gauche, B avant droite), dessus A'B'C'D' décalé vers la droite.
- **F3 (p.179, act. 3 et act. 1)** : cube, base A (avant gauche), B (avant droite), C (arrière droite), D (arrière gauche) ; dessus E, F, G, H au-dessus de A, B, C, D.
- **Figure du théorème (p.180)** : plan, droite passant par A de vecteur u⃗ dans le plan, droite verticale passant par B de vecteur v⃗, parallèles menées par un même point avec angle droit.
- **F4 (p.182, act. 5)** : plan horizontal 𝒫 avec triangle équilatéral ABC (rose), plan vertical 𝒫' avec carré BCDE (bleu), arête commune (BC).
- **F5 (p.184, act. 5)** : même figure que chapitre 21, situation 2 (dessus ABCD, dessous A'B'C'D', hexagone IJKLMN).
- **F6 (p.185)** : repère direct : K vers le haut, J vers la droite, I vers l'avant. Repère indirect : K vers le haut, I vers la droite, J vers l'avant. Petit bonhomme debout sur (OK).
- **F7 (p.186, act. 2)** : parallélépipède aplati, dessus I (avant droite), J (arrière droite), K (arrière gauche), L (avant gauche), dessous A, B, C, D sous I, J, K, L ; O centre de IJKL ; S au-dessus de O. Figure voisine : plan 𝒫, O, A, B, et C sur la perpendiculaire Δ.
- **F8 (p.187, act. 4 ; p.188, act. 5)** : cube, face avant A (bas gauche), B (bas droite), C (haut droite), D (haut gauche) ; face arrière E, F, G, H derrière A, B, C, D.
- **F9 (p.191, situation 1)** : cube, dessus A (arrière gauche), B (arrière droite), C (avant droite), D (avant gauche), dessous A', B', C', D' ; octaèdre bleu des centres des faces.
- **F10 (p.191, situation 2)** : même cube, prisme IJKLI'J'K'L' teinté.
- **F11 (p.194, ex. 17)** : cube, base A (avant gauche), B (avant droite), C (arrière droite), D (arrière gauche), dessus A', B', C', D' ; le sommet B' est étiqueté « C » par erreur [sic] ; triangle BA'C' noir, hexagone IJKLMN en rouge pointillé.
- **F12 (p.195)** : deux copies d'écran : droite D passant par B, point M, vecteur OC⃗ ; deux cercles concentriques dans le plan (Oxy), triangle OAB hachuré, C sur l'axe vertical.

### Bornes de scope (chapitre 22)

- ✅ INCLUS : produit scalaire dans l'espace (définition par le cosinus, propriétés, projection, Cauchy-Schwarz, Minkowski) ; droites orthogonales ; vecteur normal, droite orthogonale à un plan, plans perpendiculaires ; repère orthonormé, u⃗ . v⃗, norme et distance en coordonnées ; orientation (observateur d'Ampère) ; produit vectoriel : définition, antisymétrie, bilinéarité, expression analytique ; aire d'un parallélogramme et d'un triangle ; volume d'un tétraèdre ; distance d'un point à une droite ; section d'un cube par un plan.
- ⛔ NON traité dans ce chapitre : équations de droites, de plans et de sphères, distance d'un point à un plan (chapitre 23) ; produit mixte nommé et volume d'un parallélépipède par ce produit ; double produit vectoriel (l'énoncé de la p.191 est faux) ; applications du plan et de l'espace (translation, homothétie) ; angle de deux plans.

### Lecture

- Pages vues en image : 176 à 196 (toutes). Figures des p.182, 184, 186, 191, 194 et formules des p.184, 191, 192, 193, 194 agrandies. Réponses du lecteur contrôlées par calcul machine.
- **Énoncés faux** : p.191 situation 3, 1 (associativité) ; p.193 ex. 12, 2 (NP⃗ = JP⃗ pour JC⃗) et 4.a ((FC) pour (BG)) ; p.192 ex. 9, 4.b (pas de maximum).
- Autres erreurs imprimées : p.178, « O'A',O'H' », « touts points » ; p.179, « restent valable » ; p.180, « ont colinéaires » ; p.184 act. 6, 2.c, AC⃗ pour AC'⃗ ; p.185, « quelque soit » ; p.189 act. 4, « dans le triangle ABC » ; p.190, QCM 2 à deux réponses possibles et « vecteurs de ℰ » ; p.192, « parallélépipédique rectangle », « Existe t-il », « le point de D » pour Δ ; p.194, sommet B' étiqueté C.
- À surveiller : ex. 18.c (vecteurs colinéaires) ; ex. 22 (cube nommé autrement).
- Aucun `[?]` restant.

## 2.23 Chapitre 23 : Équations de droites et de plans. Équation d'une sphère (manuel 222344P00, tome 2, chapitre 11, p.197-216)

**Page de garde (p.197)** : tome 2, chapitre 11, dernier chapitre du tome. Titre exact : « Equations de droites et de plans . Equation d'une sphère » (p.198). Citation : « L'essence des mathématiques, c'est la liberté. » (Cantor).

Plan du manuel : 1. Représentation paramétrique d'une droite de l'espace ; 2. Représentation paramétrique d'un plan de l'espace ; 3. Équation cartésienne d'un plan de l'espace ; 4. Positions relatives de droites et plans ; 5. Équations cartésiennes dans un repère orthonormé ; 6. Droites et plan perpendiculaires ; 7. Distance d'un point à un plan ; 8. La sphère (8.1 Définition ; 8.2 Intersection d'une sphère et d'un plan). Puis QCM – Vrai – Faux, Mobiliser ses compétences (2 situations), Exercices et problèmes (24), Avec l'ordinateur, Math-culture.

⚠️ **Un énoncé faux** : p.207, § 8.1 activité 1 (« = 4 » imprimé, lire « = 16 »).

### Pour commencer (p.198)

- **Activité 1** : repère cartésien (O, i⃗, j⃗, k⃗) ; A(1, 1, 2) et u⃗(1, −2, 1). 1. Tracer la droite 𝒟 passant par A et de vecteur directeur u⃗. 2. a. Placer B(−1, 2, 0). Ce point appartient-il à 𝒟 ? b. Déterminer le point C de 𝒟 dont la côte [sic, cote] est nulle. (Lecteur : non ; C(−1, 5, 0).)
- **Activité 2** : ABCDEFGH cube de côté 1, I milieu de [BC], repère (A, AB⃗, AD⃗, AE⃗). 1. a. Composantes de CF⃗, CH⃗ et CI⃗. b. I appartient-il au plan (CFH) ? Justifier. 2. La droite (IG) coupe le plan (CFH) en M. a. Placer M. b. Coordonnées de M.
  - Vérification du lecteur : (0, −1, 1), (−1, 0, 1), (0, −1/2, 0) ; non ; M(1, 2/3, 1/3).
- **Activité 3** : repère orthonormé direct ; A(1, 1, 0), B(1, 0, 1) et C(0, 1, 1). 1. Composantes de AC⃗ ∧ AB⃗. 2. G(2/3, 2/3, 2/3). a. Montrer que (OG) est perpendiculaire au plan (ABC). b. G appartient-il au plan (ABC) ? (Lecteur : (1, 1, 1) ; oui, plan x + y + z = 2.)

### Cours : activités

**1. Représentation paramétrique d'une droite de l'espace** (p.199-200). La numérotation imprimée passe de l'activité 2 à l'activité 4.

- **Activité 1** (p.199) : A, B et C trois points distincts. Ensemble des points M tels que : 1. AM⃗ = αAB⃗ ; α ∈ ℝ. 2. AM⃗ = αBC⃗ + AB⃗ ; α ∈ ℝ. 3. CM⃗ = αCB⃗ ; α ≥ 0. (Lecteur : droite (AB) ; droite (BC) ; demi-droite [CB).)
- **Activité 2** (p.199) : 𝒟 droite passant par A(3, −1, 0) et de vecteur directeur u⃗(1, −2, 1). 1. Montrer que M(x, y, z) appartient à 𝒟, si et seulement si, il existe un réel α tel que x − 3 = α, y + 1 = −2α, z = α. 2. a. S(2, 2, 5) appartient-il à 𝒟 ? b. T(1, 3, 2) appartient-il à 𝒟 ? 3. A(x₀, y₀, z₀), u⃗(a, b, c) avec (a, b, c) ≠ (0, 0, 0). Donner une condition nécessaire et suffisante sur x, y et z pour que M(x, y, z) appartienne à 𝒟(A, u⃗). (Lecteur : non ; non, α = −2 donnerait z = −2.)
- **Activité 4** (p.200) : 𝒟 : x = −1 + 2α, y = 4 + 2α, z = 3 + 6α ; α ∈ ℝ. 1. a. Déterminer un point de 𝒟 d'abscisse supérieure à 100. b. Un point de 𝒟 d'ordonnée négative. c. Un vecteur directeur de 𝒟 dont la composante suivant i⃗ est égale à 10. 2. Le système x = −1 + 30t, y = 2 + 30t, z = −3 + 90t ; t ∈ ℝ, est-il une représentation paramétrique de 𝒟 ? 3. Représentation paramétrique de la droite 𝒟' parallèle à 𝒟 et passant par E(−1, −2, −4).
  - Vérification du lecteur : par exemple (101, 106, 309) ; (−7, −2, −15) ; (10, 10, 30) ; non : droite parallèle à 𝒟, mais (−1, 2, −3) ∉ 𝒟 ; 𝒟' : x = −1 + t, y = −2 + t, z = −4 + 3t.
- **Activité 5** (p.200) : cube ABCDEFGH, I et J centres des faces ABCD et BCGF, O centre de gravité du triangle BEG. Repère (E, EF⃗, EH⃗, EA⃗). 1. a. Coordonnées de A, F, D, I et J. b. Position relative des droites (IJ) et (AF). 2. Représentation paramétrique de la droite 𝒟(D, IJ⃗ + AD⃗).
  - Vérification du lecteur : A(0, 0, 1), F(1, 0, 0), D(0, 1, 1), I(1/2, 1/2, 1), J(1, 1/2, 1/2) ; parallèles (AF⃗ = 2IJ⃗) ; x = α/2, y = 1 + α, z = 1 − α/2. Le point O ne sert pas.

**2. Représentation paramétrique d'un plan de l'espace** (p.200-201)

- **Activité 1** (p.200) : A, B et C non alignés. Ensemble des points M tels que AM⃗ = αAB⃗ + βBC⃗ ; α, β ∈ ℝ. (Lecteur : le plan (ABC).)
- **Activité 2** (p.200) : A(2, 0, 1), u⃗(1, −2, 1) et v⃗(1, −1, 3). 1. Vérifier que u⃗ et v⃗ ne sont pas colinéaires. 2. 𝒫 plan passant par A et de vecteurs directeurs u⃗ et v⃗. a. Montrer que M(x, y, z) appartient à 𝒫, si et seulement si, il existe deux réels α et β tels que x − 2 = α + β, y = −2α − β, z − 1 = α + 3β. b. L(2, 1, 5) appartient-il à 𝒫 ? c. E(7, −3, 5) appartient-il à 𝒫 ? (Lecteur : 𝒫 : 5x + 2y − z − 9 = 0 ; non ; non.)
- **Activité 3** (p.201) : A(x₀, y₀, z₀), u⃗(a, b, c), v⃗(a', b', c') non colinéaires. Montrer que M(x, y, z) appartient au plan 𝒫(A, u⃗, v⃗), si et seulement si, il existe deux réels α et β tels que x − x₀ = αa + βa', y − y₀ = αb + βb', z − z₀ = αc + βc'.
- **Activité 4** (p.201) : 𝒫 : x = 1 + α − β, y = −1 + 2α + β, z = 2 − 2α ; α et β ∈ ℝ. 1. Trois points non alignés A, B et C de 𝒫. 2. Une autre représentation paramétrique de 𝒫. (Lecteur : par exemple (1, −1, 2), (2, 1, 0), (0, 0, 2) ; 𝒫 : 2x + 2y + 3z − 6 = 0.)
- **Activité 5** (p.201) : 𝒟 : x = −1 + 2α, y = 4 + 2α, z = 3 − 6α ; α ∈ ℝ, et T(2, 2, 1). 1. Vérifier que T n'appartient pas à 𝒟. 2. 𝒫 plan défini par 𝒟 et T. a. Un couple de vecteurs directeurs de 𝒫. b. Une représentation paramétrique de 𝒫. (Lecteur : (1, 1, −3) et (3, −2, −2) ; x = −1 + α + 3β, y = 4 + α − 2β, z = 3 − 3α − 2β ; 𝒫 : 8x + 7y + 5z − 35 = 0.)

**3. Équation cartésienne d'un plan de l'espace** (p.202-203)

- **Activité 1** (p.202) : A(x₀, y₀, z₀), u⃗(α, β, γ), v⃗(α', β', γ') non colinéaires, M(x, y, z) quelconque. 1. Calculer dét(AM⃗, u⃗, v⃗). 2. En déduire une condition nécessaire et suffisante sur x, y, z pour que M appartienne au plan 𝒫(A, u⃗, v⃗). (Lecteur : ce déterminant est nul.)
- **Activité 2** (p.202) : équation cartésienne du plan passant par O et de vecteurs directeurs : 1. i⃗ et j⃗ ; 2. i⃗ et k⃗ ; 3. k⃗ et j⃗. (Lecteur : z = 0 ; y = 0 ; x = 0.)
- **Activité 3** (p.202) : a, b, c et d réels ; ensemble 𝒫 des points M(x, y, z) vérifiant ax + by + cz + d = 0. 1. Déterminer 𝒫 lorsque a = b = c = 0. On suppose dans la suite que a ≠ 0. 2. Montrer que 𝒫 n'est pas vide. 3. A(x₀, y₀, z₀) un point de 𝒫, M(x, y, z) un point de l'espace. a. Vérifier que M appartient à 𝒫, si et seulement si, a(x − x₀) + b(y − y₀) + c(z − z₀) = 0. b. On pose u⃗(−b, a, 0) et v⃗(−c, 0, a). Vérifier que u⃗ et v⃗ ne sont pas colinéaires et calculer dét(AM⃗, u⃗, v⃗). 4. Quel est alors l'ensemble 𝒫 ?
  - Lecteur : 1. vide si d ≠ 0, tout l'espace si d = 0 ; 3.b. a[a(x − x₀) + b(y − y₀) + c(z − z₀)] ; 4. le plan 𝒫(A, u⃗, v⃗).
- **Activité 4** (p.203) : 𝒫 : 2x + y − z = 0. 1. Trois points non alignés de 𝒫. 2. En déduire deux vecteurs directeurs de 𝒫. (Lecteur : par exemple O, (1, 0, 2), (0, 1, 1).)

**4. Positions relatives de droites et plans** (p.203-204)

- **Activité 1** (p.203) : parallélépipède ABCDEFGH, J milieu de [FH] (figure F1). On se propose de montrer que (DJ) coupe le plan (ACH) au point O milieu de [DJ]. Repère (A, AB⃗, AD⃗, AE⃗). 1. Représentation paramétrique de (DJ). 2. Équation cartésienne du plan (ACH). 3. Conclure.
  - Vérification du lecteur : D(0, 1, 0), J(1/2, 1/2, 1) ; x = t, y = 1 − t, z = 2t ; (ACH) : x − y + z = 0 ; O(1/4, 3/4, 1/2), juste.
- **Activité 2** (p.203) : 1. Équation du plan passant par A(2, −1, 2) et parallèle au plan 𝒫(O, k⃗, j⃗). 2. Équation du plan passant par O et parallèle au plan 𝒫(A, i⃗, k⃗). 3. Équation du plan passant par le milieu I de [OA] et parallèle au plan 𝒫(O, k⃗, j⃗). (Lecteur : x = 2 ; y = 0 ; x = 1.)
- **Activité 3** (p.203) : u⃗(1, −1, 1) et v⃗(1, 2, 1) ; A(0, 0, −1) et B(1, 2, 0). 1. a. Montrer que u⃗, v⃗ et AB⃗ sont linéairement dépendants. b. En déduire que 𝒟(A, u⃗) et 𝒟(B, v⃗) sont coplanaires. 2. a. Vérifier que u⃗ et v⃗ ne sont pas colinéaires. b. En déduire que 𝒟(A, u⃗) et 𝒟(B, v⃗) sont sécantes et déterminer les coordonnées de leur point d'intersection. (Lecteur : AB⃗ = v⃗ ; le point d'intersection est A lui-même, (0, 0, −1).)
- **Activité 4** (p.204) : 𝒟 : x = −1 − α, y = 2 + α, z = 1 − 2α ; α ∈ ℝ et 𝒟' : x = 1 + t, y = 2 − t, z = 1 − 3t ; t ∈ ℝ. 1. Montrer que 𝒟 et 𝒟' ne sont pas coplanaires. 2. Équation cartésienne du plan 𝒫 contenant 𝒟 et parallèle à 𝒟'. 3. Équation du plan ℱ contenant 𝒟' et parallèle à 𝒟. 4. Équation du plan ℛ passant par A(1, −1, −2) et parallèle à 𝒟 et à 𝒟'.
  - Vérification du lecteur : 𝒫 : x + y − 1 = 0 ; ℱ : x + y − 3 = 0 ; ℛ : x + y = 0.
- **Activité 5** (p.204) : 𝒫 : x + 2y − z + 2 = 0 et 𝒫' : x − y + 3z + 1 = 0. 1. Montrer que I(−3, 1, 1) appartient à chacun des plans. 2. Montrer que le système {x + 2y − z + 2 = 0 ; x − y + 3z + 1 = 0} est équivalent au système {x = −4/3 − (5/3)z ; y = −1/3 + (4/3)z} ; z ∈ ℝ. 3. En déduire une représentation paramétrique de la droite 𝒟, intersection de 𝒫 et 𝒫'. (Lecteur : juste ; x = −4/3 − (5/3)t, y = −1/3 + (4/3)t, z = t, ou x = −3 − 5t, y = 1 + 4t, z = 1 + 3t.)
- **Activité 6** (p.204) : OABCDEFG parallélépipède rectangle d'arêtes 4, 5 et 6 (figure F2). 1. Pour chacune des droites (OC) ; (DE) ; (BC) ; (GF) ; (OF) ; déterminer deux plans qui la contiennent puis en donner un système d'équations cartésiennes. 2. Identifier chacune des droites 𝒟₁ : x = y = 0 ; 𝒟₂ : y = z = 0 ; 𝒟₃ : x = y = z.
  - Vérification du lecteur (OA = 4 selon i⃗, OC = 6 selon j⃗, OG = 5 selon k⃗, vecteurs unitaires) : x = 0 et z = 0 ; x = 4 et z = 5 ; y = 6 et z = 0 ; x = 0 et z = 5 ; x = 0 et 5y − 6z = 0. 𝒟₁ = (OG), 𝒟₂ = (OA), 𝒟₃ droite passant par O et dirigée par i⃗ + j⃗ + k⃗ (ce n'est pas une diagonale du pavé).

**5. Équations cartésiennes dans un repère orthonormé** (p.205-206)

- **Activité 1** (p.205) : O et A deux points distincts. Ensemble des points M tels que OM⃗ . OA⃗ = 0. (Lecteur : plan passant par O et perpendiculaire à (OA).)
- **Activité 2** (p.205) : A(1, 1, −1) et u⃗(1, −2, 1). Équation cartésienne du plan passant par A et de vecteur normal u⃗. (Lecteur : x − 2y + z + 2 = 0.)
- **Activité 3** (p.205) : A(1, 1, −1), B(−1, 1, 1) et C(2, 0, 3). 1. Vérifier que A, B et C ne sont pas alignés. 2. Composantes de AB⃗ ∧ AC⃗. 3. En déduire une équation cartésienne du plan (ABC). (Lecteur : (2, 10, 2), base directe ; x + 5y + z − 5 = 0.)
- **Activité 4** (p.205) : E(0, 2, 0) et S(8, 8, 6). Équation cartésienne du plan médiateur du segment [ES]. (Lecteur : 4x + 3y + 3z − 40 = 0.)
- **Activité 5** (p.205) : 𝒫 : ax + by + cz + d = 0 et A(x₀, y₀, z₀) un point de 𝒫. 1. n⃗(a, b, c). a. Montrer que pour tout point M(x, y, z) appartenant à 𝒫, AM⃗ . n⃗ = 0. b. En déduire que n⃗ est normal à 𝒫.
- **Activité 6** (p.206) : 𝒫 : 2x − y + z + 2 = 0 et A(1, 0, −1). 1. Équation du plan passant par A et parallèle à 𝒫. 2. Équation du plan passant par O et perpendiculaire à 𝒫. (Lecteur : 2x − y + z − 1 = 0 ; il y en a une **infinité**, « du plan » est à lire « d'un plan », par exemple x + 2y = 0.)

**6. Droites et plan perpendiculaires** (p.206)

- **Activité 1** : 1. S point de l'espace, u⃗ vecteur non nul. Identifier l'ensemble 𝒟 des points M tels que SM⃗ ∧ u⃗ = 0⃗. 2. Repère orthonormé direct ; S(1, 9, 0), u⃗(6, 8, 2), M(x, y, z). a. Composantes de SM⃗ ∧ u⃗ en fonction de x, y et z. b. Représentation paramétrique de 𝒟.
  - Vérification du lecteur : droite 𝒟(S, u⃗) ; (2y − 8z − 18, −2x + 6z + 2, 8x − 6y + 46) ; x = 1 + 3t, y = 9 + 4t, z = t.
- **Activité 2** : 𝒫 : 6x − 7y + 7z + 8 = 0. 1. Représentation paramétrique de la droite passant par O et perpendiculaire à 𝒫. 2. En déduire les coordonnées du projeté orthogonal de O sur 𝒫. (Lecteur : x = 6t, y = −7t, z = 7t ; t = −4/67 ; (−24/67, 28/67, −28/67).)
- **Activité 3** : A(2, 0, 1), B(−1, 1, 1) et C(0, 2, 1). 1. Composantes de AB⃗ ∧ AC⃗. 2. En déduire que A, B et C ne sont pas alignés. 3. Représentation paramétrique de la droite passant par B et perpendiculaire au plan (ABC). (Lecteur : (0, 0, −4) ; x = −1, y = 1, z = 1 + t.)
- **Activité 4** : cube ABCDEFGH d'arête 1 (figure F3), I milieu de [BF], repère (A, AB⃗, AD⃗, AE⃗). 1. Déterminer AH⃗ ∧ AI⃗. 2. Équation cartésienne du plan (HAI). 3. La droite (AG) est-elle contenue dans le plan (HAI) ? (Lecteur : (1/2, 1, −1) ; x + 2y − 2z = 0 ; non.)

**7. Distance d'un point à un plan** (p.207)

- **Activité 1** : repère orthonormé ; A(x₀, y₀, z₀), 𝒫 : ax + by + cz + d = 0, H projeté orthogonal de A sur 𝒫 (figure F4). 1. Montrer que pour tout point M de 𝒫, AM ≥ AH. « La distance AH est appelée distance du point A au plan 𝒫. » 2. a. En utilisant les composantes de HA⃗ et n⃗(a, b, c), montrer que HA⃗ . n⃗ = ax₀ + by₀ + cz₀ + d. b. En utilisant la définition du produit scalaire, montrer que |HA⃗ . n⃗| = HA.‖n⃗‖. c. En déduire que HA = |ax₀ + by₀ + cz₀ + d|/√(a² + b² + c²).
- **Activité 2** : 𝒫 : 2x − 2y + z + 3 = 0. Ensemble des points M(x, y, z) de l'espace dont la distance à 𝒫 est égale à 2. (Lecteur : réunion des deux plans 2x − 2y + z − 3 = 0 et 2x − 2y + z + 9 = 0.)

**8. La sphère. 8.1 Définition** (p.207-208)

- **Activité 1** (p.207) : A(1, −1, 1) et B(1, 3, 1) ; S la sphère de centre A et de rayon AB. Montrer que S est l'ensemble des points M(x, y, z) tels que (x − 1)² + (y + 1)² + (z − 1)² = 4 [sic].
  - ⚠️ **Énoncé faux** : AB = 4, donc le second membre est AB² = **16**.
- **Activité 2** (p.208) : ensemble des points M(x, y, z) tels que : 1. x² + y² + z² − 2x + 2z + 2y = 1 ; 2. x² + y² + z² − 2x + 2z + 2y + 4 = 0 ; 3. x² + y² + z² − 2x + 2z + 2y + 3 = 0. (Lecteur : sphère de centre (1, −1, −1) et de rayon 2 ; vide ; le point (1, −1, −1).)
- **Activité 3** (p.208) : A(1, −1, 1) et B(1, 3, 1). Ensemble des points M(x, y, z) tels que MA⃗ . MB⃗ = 0. (Lecteur : sphère de centre (1, 1, 1) et de rayon 2.)

**8.2 Intersection d'une sphère et d'un plan** (p.209)

- **Activité 1** : S : x² + y² + z² = 1. 1. Centre et rayon de S. 2. 𝒫 : x + y + z + 2 = 0. a. Distance de O à 𝒫. b. Que peut-on conjecturer sur l'intersection de S et 𝒫 ? 3. ℱ : x + y + z + 1 = 0 : mêmes questions. 4. ℛ : x + y + z + √3 = 0 : mêmes questions.
  - Vérification du lecteur : O, 1 ; 2√3/3 > 1, vide ; √3/3 < 1, cercle de centre (−1/3, −1/3, −1/3) et de rayon √6/3 ; 1, un point (−√3/3, −√3/3, −√3/3).
- **Activité 2** : S : x² + y² + z² − 2x = 1. Étudier la position relative de S avec chacun des plans 𝒫 : x + y = 0 ; ℱ : x = 1 ; ℛ : z = 0.
  - Vérification du lecteur : centre (1, 0, 0), rayon √2 ; 𝒫 : cercle de centre (1/2, −1/2, 0) et de rayon √6/2 ; ℱ et ℛ : cercles de centre (1, 0, 0) et de rayon √2.

### Cours : résultats à retenir (VERBATIM)

> **Théorème** (p.199 ; activité 2) : « L'espace est muni d'un repère cartésien (O, i⃗, j⃗, k⃗). Soit le point A(x₀, y₀, z₀) et le vecteur u⃗(a, b, c) tel que (a, b, c) ≠ (0, 0, 0). L'ensemble des points M(x, y, z) vérifiant
> x = x₀ + αa
> y = y₀ + αb ; α ∈ ℝ,
> z = z₀ + αc
> est la droite 𝒟(A, u⃗). Le système précédent est appelé représentation paramétrique de la droite 𝒟(A, u⃗). »

> **Théorème** (p.201 ; activité 3) : « L'espace est muni d'un repère cartésien (O, i⃗, j⃗, k⃗). Soit le point A(x₀, y₀, z₀) et u⃗(a, b, c), v⃗(a', b', c') deux vecteurs non colinéaires. L'ensemble des points M(x, y, z) vérifiant le système
> x − x₀ = αa + βa'
> y − y₀ = αb + βb' ; α et β deux réels
> z − z₀ = αc + βc'
> est le plan 𝒫(A, u⃗, v⃗). Le système précédent est appelé représentation paramétrique du plan 𝒫(A, u⃗, v⃗). »

> **Théorème** (p.202 ; activité 1) : « L'espace est muni d'un repère cartésien (O, i⃗, j⃗, k⃗). Pour tout plan 𝒫, il existe quatre réels a, b, c et d vérifiant (a, b, c) ≠ (0, 0, 0) et tels que M(x, y, z) appartient à 𝒫, si et seulement si, ax + by + cz + d = 0. L'équation ax + by + cz + d = 0 est appelée équation cartésienne de 𝒫. »

> **Théorème** (p.203 ; activité 3) : « Soit (O, i⃗, j⃗, k⃗) un repère cartésien de l'espace et a, b, c et d quatre réels tels que (a, b, c) ≠ (0, 0, 0). L'ensemble des points M(x, y, z) vérifiant ax + by + cz + d = 0 est un plan. »

> **Théorème** (p.204 ; sans démonstration, un exemple dans l'activité 5) : « L'espace est muni d'un repère cartésien (O, i⃗, j⃗, k⃗). L'ensemble des points M(x, y, z) tels que {ax + by + cz + d = 0 ; a'x + b'y + c'z + d' = 0} est une droite, si et seulement si, les triplets (a, b, c) et (a', b', c') ne sont pas proportionnels. »

> **Théorème** (p.205 ; sans démonstration) : « Soit A un point de l'espace et n⃗ un vecteur non nul. L'ensemble des points M de l'espace tels que AM⃗ . n⃗ = 0 est le plan passant par A et de vecteur normal n⃗. »

> **Propriété** (p.205 ; activité 5) : « L'espace est muni d'un repère orthonormé (O, i⃗, j⃗, k⃗). Si un plan 𝒫 a pour équation ax + by + cz + d = 0, alors le vecteur n⃗(a, b, c) est normal à 𝒫. »

> **Propriété** (p.207 ; activité 1) : « L'espace est muni d'un repère orthonormé (O, i⃗, j⃗, k⃗). Soit un plan 𝒫 d'équation ax + by + cz + d = 0 et A(x₀, y₀, z₀) un point de l'espace. La distance de A à 𝒫, notée d(A, 𝒫), est le réel |ax₀ + by₀ + cz₀ + d|/√(a² + b² + c²). »

> **Définition** (p.207) : « Soit I un point de l'espace et R un réel strictement positif. La sphère de centre I et de rayon R est l'ensemble des points M de l'espace tels que IM = R. »

> **Théorème** (p.208) : « L'espace est muni d'un repère orthonormé (O, i⃗, j⃗, k⃗). Soit A(x₀, y₀, z₀) un point de l'espace et R un réel strictement positif. L'ensemble des points M(x, y, z) tels que (x − x₀)² + (y − y₀)² + (z − z₀)² = R² est la sphère de centre A et de rayon R. »

> **Théorème** (p.208 ; exemples dans l'activité 2) : « L'espace est muni d'un repère orthonormé (O, i⃗, j⃗, k⃗). Soit a, b, c et d quatre réels. On pose h = (a² + b² + c²)/4 − d et on note A(−a/2, −b/2, −c/2). L'ensemble des point[s] M(x, y, z) de l'espace tels que x² + y² + z² + ax + by + cz + d = 0 est
> • l'ensemble vide si h < 0,
> • le point A si h = 0,
> • la sphère de centre A et de rayon √h si h > 0. »

> **Théorème** (p.208 ; exemple dans l'activité 3) : « Soit A et B deux points distincts de l'espace. L'ensemble des points M tels que MA⃗ . MB⃗ = 0 est la sphère de diamètre [AB]. »

> **Théorème** (p.209 ; conjecturé dans l'activité 1, sans démonstration) : « L'espace est muni d'un repère orthonormé (O, i⃗, j⃗, k⃗). Soit S une sphère de centre A et de rayon R. Soit 𝒫 un plan, h la distance de A à 𝒫 et H le projeté orthogonal de A sur 𝒫. Alors l'intersection de S et 𝒫
> • est vide si h > R,
> • est réduite au point H si h = R,
> • est le cercle de rayon √(R² − h²) et de centre H si h < R. »

### Exercices résolus

Aucun exercice résolu imprimé dans ce chapitre.

### Mobiliser ses compétences (p.211)

- **Situation 1 : Distance d'un point à une droite.** A un point de l'espace, 𝒟 une droite, 𝒫 le plan passant par A et perpendiculaire à 𝒟, H le point d'intersection de 𝒫 et 𝒟. 1. Montrer que pour tout point M de 𝒟, AM ≥ AH. « La distance AH est alors la plus petite distance du point A à un point quelconque de 𝒟. AH est appelée la distance du point A à la droite 𝒟. » 2. Repère orthonormé ; 𝒟 : x = 1 + 2t, y = −1 + t, z = t ; t ∈ ℝ et A(−1, 1, 1). a. Montrer que 2x + y + z = 0 est une équation cartésienne de 𝒫. b. Coordonnées de H. c. En déduire la distance de A à 𝒟.
  - Vérification du lecteur : juste ; H(2/3, −7/6, −1/6) (t = −1/6) ; √318/6 ≈ 2,97.
- **Situation 2 : Perpendiculaire commune à deux droites.** I. Δ et Δ' deux droites non parallèles de vecteurs directeurs respectifs u⃗, u'⃗ et v⃗ = u⃗ ∧ u'⃗. 𝒫 le plan contenant la droite 𝒟 [sic, lire Δ] et de vecteurs directeurs u⃗ et v⃗, 𝒫' le plan contenant Δ' et de vecteurs directeurs u'⃗ et v⃗. 1. Montrer que 𝒫 et 𝒫' sont sécants suivant une droite 𝒟. 2. Montrer que 𝒟 est perpendiculaire à chacune des droites Δ et Δ'. 3. Montrer que 𝒟 est la seule perpendiculaire commune à Δ et Δ'. 4. 𝒟 coupe Δ en I et Δ' en J. Montrer que pour tout point M de Δ et pour tout point N de Δ', MN ≥ IJ. « La distance IJ est alors appelée la distance entre les droites D et D' [sic, lire Δ et Δ']. » II. Repère orthonormé ; Δ : x = 1 + α, y = α, z = −α ; α ∈ ℝ et Δ' : x = 2 − t, y = −1 + t, z = −1 + 2t ; t ∈ ℝ. 1. Système d'équations cartésiennes de la perpendiculaire commune à Δ et à Δ'. 2. Distance entre Δ et Δ'.
  - Vérification du lecteur : v⃗(3, −1, 2) ; x − 5y − 4z − 1 = 0 et 2x + 4y − z − 1 = 0 ; I(6/7, −1/7, 1/7), J(9/7, −2/7, 3/7) ; distance √14/7.

### QCM (p.210) : « L'espace est muni d'un repère orthonormé (O, i⃗, j⃗, k⃗). Cocher la réponse exacte. »

1. 𝒟 : x = 1 − α, y = −2 + 2α, z = α ; α ∈ ℝ. Alors : ☐ A(1, 0, 0) ∈ 𝒟 ; ☐ u⃗(2, −4, −2) est un vecteur directeur de 𝒟 ; ☐ A(−1, 2, 1) ∈ 𝒟.
2. 𝒫 : x = 1 − 2α − 3β, y = 2 + 2β, z = −1 − α + 2β ; α, β ∈ ℝ et 𝒟 : x = 1 − 2t, y = −2, z = −t ; t ∈ ℝ. Alors : ☐ 𝒟 et 𝒫 sont strictement parallèles ; ☐ 𝒟 et 𝒫 sont sécants ; ☐ 𝒟 est incluse dans 𝒫.
3. Le plan 𝒫 : x + 2y − 2z + 10 = 0 est perpendiculaire à la droite : ☐ {x + 2y − 2z = 2 ; y − 3z + 1 = 0} ; ☐ {2x − y = 2 ; 2x + z = 1} ; ☐ x = 1 + α, y = 2 − 2α, z = −2 + 2α ; α ∈ ℝ.
4. La droite 𝒟 passant par O et de vecteur directeur k⃗ est parallèle au plan : ☐ 𝒫 : z = 2 ; ☐ 𝒫 : y + z = 2 ; ☐ 𝒫 : x + y = 2.
5. La droite 𝒟 passant par O et de vecteur directeur u⃗(0, 1, 1) est orthogonale au plan : ☐ 𝒫 : x = 0 ; ☐ 𝒫 : −x + y + z = 2 ; ☐ 𝒫 : y + z = 2.

**Réponses (complément du lecteur)** : 1 → u⃗(2, −4, −2) ; 2 → strictement parallèles (𝒫 : 2x + 7y − 4z − 20 = 0) ; 3 → deuxième droite (vecteur directeur (1, 2, −2)) ; 4 → x + y = 2 ; 5 → y + z = 2.

### Vrai ou faux (p.210) : « L'espace est muni d'un repère (O, i⃗, j⃗, k⃗). Répondre par vrai ou faux en justifiant la réponse. »

1. Toute équation de la forme ax + by + cz + d = 0 est celle d'un plan.
2. Tout système d'équations de la forme {ax + by + cz + d = 0 ; a'x + b'y + c'z + d' = 0} est celui d'une droite.
3. Si ax + by + cz + d = 0 est l'équation d'un plan alors le vecteur n⃗(a, b, c) est normal à ce plan.
4. L'ensemble des points M(x, y, z) de l'espace tels que x² + y² + z² + ax + by + cz + d = 0 est une sphère.
5. Soit A et B deux points distincts de ℰ. L'ensemble des points M tels que MA⃗ . MB⃗ = 0 est la sphère de diamètre [AB].

**Réponses (complément du lecteur)** : 1 F (a = b = c = 0) ; 2 F (triplets proportionnels) ; 3 F (le repère n'est pas supposé orthonormé ; vrai s'il l'est) ; 4 F (vide ou un point si h ≤ 0) ; 5 V.

### Exercices et problèmes (p.212-214) : 24 exercices

Ex. 1 à 8 : repère cartésien. Ex. 9 et 10 : « un repère ». Ex. 13 à 17 et 19 à 24 : repère orthonormé.

- **Ex. 1** (p.212) : A(1, 2, 2), B(−1, 2, −1) et C(0, 0, 1). 1. Représentation paramétrique des droites (AB), (AC) et (BC). 2. Représentation paramétrique des droites 𝒟(A, AB⃗ + AC⃗), 𝒟(A, AB⃗ − 2BC⃗). (Lecteur : vecteurs directeurs (−2, 0, −3), (−1, −2, −1), (1, −2, 2) ; (−3, −2, −4), (−4, 4, −7).)
- **Ex. 2** (p.212) : mêmes points. 1. Représentation paramétrique du plan (ABC). 2. Représentation paramétrique des plans 𝒫(C, AB⃗, AB⃗ + AC⃗), 𝒫(O, AB⃗ − 2BC⃗, AB⃗ + 2BC⃗). (Lecteur : (ABC) : 6x − y − 4z + 4 = 0 ; le premier plan du 2 est (ABC) ; AB⃗ + 2BC⃗ = (0, −4, 1).)
- **Ex. 3** (p.212) : A(0, −1, −2) et Δ : x = 1 + α, y = 2 − α, z = −1 − α ; α ∈ ℝ. 1. Montrer que A et Δ définissent un plan 𝒫. 2. Représentation paramétrique de 𝒫. (Lecteur : A ∉ Δ ; vecteurs (1, −1, −1) et (1, 3, 1) ; x − y + 2z + 3 = 0.)
- **Ex. 4** (p.212) : A(1, 0, −1), B(−2, 1, 3) et C(0, −1, 0). 1. Montrer que ces trois points sont non alignés. 2. Équation cartésienne du plan (ABC). (Lecteur : 5x − y + 4z − 1 = 0.)
- **Ex. 5** (p.212) : 𝒫 : x − y + z − 3 = 0. 1. Vérifier que A(0, 0, 3), B(3, 0, 0) et C(0, −3, 0) appartiennent à 𝒫. 2. Représentation paramétrique de 𝒫. (Lecteur : x = α, y = −β, z = 3 − α − β.)
- **Ex. 6** (p.212) : 𝒟 : x = −3α, y = 2 − α, z = −1 + 2α ; α ∈ ℝ et 𝒫 : 2x + z = 0. 1. Déterminer un point commun à 𝒟 et 𝒫. 2. 𝒟 est-elle incluse dans 𝒫 ? (Lecteur : (3/4, 9/4, −3/2) ; non.)
- **Ex. 7** (p.212) : Δ : x = 1 − 2α, y = α, z = −1 − α ; α ∈ ℝ et Δ' : {x + y − z + 1 = 0 ; y + z − 1 = 0}. 1. Montrer que Δ et Δ' sont strictement parallèles. 2. Équation cartésienne du plan 𝒫 contenant ces deux droites. (Lecteur : 2x + 5y + z − 1 = 0.)
- **Ex. 8** (p.212) : Δ : x = 1 − α, y = −2 + 2α, z = α ; α ∈ ℝ et Δ' : x = 2t, y = t, z = 1 + t ; t ∈ ℝ. Montrer que Δ et Δ' sont coplanaires et déterminer une équation cartésienne du plan qui les contient. (Lecteur : sécantes en (0, 0, 1) ; x + 3y − 5z + 5 = 0.)
- **Ex. 9** (p.212) : intersection des plans 𝒫 et 𝒫'. a. 𝒫 : 2x + 3y − 4 = 0 et 𝒫' : 3x − 2z + 2 = 0. b. 𝒫 : x − y + 2z = 1 et 𝒫' : 3x − 2y + 5z = 6. (Lecteur : a. x = 2 + 6t, y = −4t, z = 4 + 9t ; b. x = 4 − t, y = 3 + t, z = t.)
- **Ex. 10** (p.212) : A(2, 0, −1), B(1, −1, 0) et C(0, 1, 4). 1. a. Montrer que A, B et C ne sont pas alignés. b. Équation cartésienne du plan (ABC). 2. D(3, −1, −2). a. D appartient-il au plan (ABC) ? b. Équation cartésienne du plan P passant par D et parallèle au plan (ABC). (Lecteur : 2x − y + z − 3 = 0 ; non ; 2x − y + z − 5 = 0.)
- **Ex. 11** (p.213) : cube ABCDEFGH, repère (A, AB⃗, AD⃗, AE⃗). CM⃗ = (1/4)CD⃗, DN⃗ = (1/4)DH⃗ et BP⃗ = (1/4)BF⃗. 1. Exprimer MN⃗ à l'aide de CD⃗ et DH⃗. 2. Représentation paramétrique du plan (MNP). 3. a. Représentation paramétrique de la droite (AE). b. Montrer que (MNP) et (AE) sont sécants. Q leur point d'intersection. c. Coordonnées de Q.
  - Vérification du lecteur : MN⃗ = (3/4)CD⃗ + (1/4)DH⃗ ; (MNP) : 4x + 4y + 12z − 7 = 0 ; Q(0, 0, 7/12).
- **Ex. 12** (p.213) : tétraèdre régulier ABCD, repère (A, AB⃗, AC⃗, AD⃗). AI⃗ = (1/2)AB⃗, BJ⃗ = (2/3)BC⃗ et CK⃗ = (3/4)CD⃗. 1. Équation cartésienne du plan (IJK). 2. Montrer que (AD) coupe le plan (IJK) en un point L. 3. Coordonnées de L. (Lecteur : 12x + 3y + 7z − 6 = 0 ; L(0, 0, 6/7).)
- **Ex. 13** (p.213) : 𝒫 : x − y + z − 2 = 0 et 𝒫' : 2x + y − z + 2 = 0. 1. Montrer que 𝒫 et 𝒫' sont perpendiculaires. 2. A(1, 1, 1). a. Distance de A à chacun des plans 𝒫 et 𝒫'. b. En déduire la distance de A à la droite d'intersection de 𝒫 et 𝒫'. (Lecteur : √3/3 ; 2√6/3 ; √3.)
- **Ex. 14** (p.213) : Δ : x = −1 + 2α, y = 1 − 3α, z = α ; α ∈ ℝ et Δ' : x = −t, y = 1 + t, z = 1 − 2t ; t ∈ ℝ. 1. Représentation paramétrique de la perpendiculaire commune à Δ et Δ'. 2. Distance entre Δ et Δ'.
  - Vérification du lecteur : x = −3/5 + 5s, y = 8/5 + 3s, z = −1/5 − s ; pieds (−41/35, 44/35, −3/35) et (−3/5, 8/5, −1/5) ; distance 4√35/35.
- **Ex. 15** (p.213) : A(1, 0, 1), B(−1, −1, 2), C(2, 3, −2) et D(1, 2, 3). 1. Vérifier que A, B, C et D ne sont pas coplanaires. 2. a. Équation cartésienne du plan (ABC). b. Distance de D au plan (ABC). 3. a. Aire du triangle ABC. b. Volume du tétraèdre ABCD. (Lecteur : y + z − 1 = 0 ; 2√2 ; 5√2/2 ; 10/3.)
- **Ex. 16** (p.213) : 𝒫 : x − 2y + z + 7 = 0 et A(2, 1, −1). 1. Représentation paramétrique de la droite 𝒟 passant par A et perpendiculaire à 𝒫. 2. Coordonnées du point d'intersection de 𝒟 et 𝒫. 3. En déduire la distance de A à 𝒫. Contrôler le résultat par un calcul direct. (Lecteur : x = 2 + t, y = 1 − 2t, z = −1 + t ; (1, 3, −2) ; √6.)
- **Ex. 17** (p.213) : A(0, 2, 1), B(3, 0, 2) et C(1, 2, 0). 1. Placer A, B et C. 2. Équation cartésienne du plan (ABC). 3. Équation cartésienne du plan 𝒫 passant par C et de vecteur normal AB⃗. (Lecteur : x + 2y + z − 5 = 0 ; 3x − 2y + z + 1 = 0.)
- **Ex. 18** (p.213) : cube ABCDEFGH de côté 1, I et J milieux respectifs de [AB] et [BC], repère orthonormé (A, AB⃗, AD⃗, AE⃗). 1. Sans justifications, équation cartésienne de chacun des plans (ABC), (ABE) et (ADE). 2. a. Équation cartésienne du plan (CFH). b. En déduire que AG⃗ est un vecteur normal au plan (CFH). 3. a. Équation cartésienne du plan (IJG). b. E appartient-il au plan (IJG) ? (Lecteur : z = 0 ; y = 0 ; x = 0 ; x + y + z − 2 = 0 ; 2x − 2y + z − 1 = 0 ; oui.)
- **Ex. 19** (p.214) : 𝒟 droite passant par A(3, −1, 2) et de vecteur directeur u⃗(−2, 1, 1) ; B(3, 1, −2). 1. Équation cartésienne du plan 𝒫 contenant B et perpendiculaire à 𝒟. 2. a. Coordonnées du point d'intersection de 𝒟 et 𝒫. b. En déduire la distance de B à 𝒟. (Lecteur : −2x + y + z + 7 = 0 ; (11/3, −4/3, 5/3) ; √174/3.)
- **Ex. 20** (p.214) : A(2, 0, 1), B(−1, 1, 2), C(3, 2, 2) ; 𝒫 le plan perpendiculaire à (AB) passant par B. 1. Montrer que ABC est rectangle en A. 2. a. Représentation paramétrique de la droite D passant par C et parallèle à (AB). b. Coordonnées du point H intersection de 𝒟 et 𝒫. c. Nature du quadrilatère ABHC ? (Lecteur : x = 3 − 3t, y = 2 + t, z = 2 + t ; H(0, 3, 3) ; rectangle de côtés √11 et √6.)
- **Ex. 21** (p.214) : 𝒫 : −x + y + z + 1 = 0 et 𝒫' : x + 2y − z + 2 = 0. 1. Montrer que 𝒫 et 𝒫' sont perpendiculaires. 2. A(1, 0, 1). a. Distance d de A au plan 𝒫. b. Distance d' de A au plan 𝒫'. c. En déduire la distance de A à la droite d'intersection de 𝒫 et 𝒫'. (Lecteur : √3/3 ; √6/3 ; 1.)
- **Ex. 22** (p.214) : ensemble des points M(x, y, z). 1. x² + y² + z² − 2x + 4y − 6z = 0. 2. x² + y² + z² − 2x + 4y − 6z + 15 = 0. 3. x² + y² + z² − 2x + 4y − 6z + 14 = 0. (Lecteur : sphère de centre (1, −2, 3) et de rayon √14 ; vide ; le point (1, −2, 3).)
- **Ex. 23** (p.214) : A(0, 1, 0), B(0, 0, 1) et C(1, 1, 1) ; S la sphère de centre A et de rayon 2. Intersection de S : 1. avec le plan (ABC) ; 2. avec le plan passant par A et perpendiculaire à (AB) ; 3. avec le plan passant par C et perpendiculaire à (AB).
  - Vérification du lecteur : 1. plan x − y − z + 1 = 0, cercle de centre A et de rayon 2 ; 2. plan y − z − 1 = 0, cercle de centre A et de rayon 2 ; 3. plan y − z = 0, cercle de centre (0, 1/2, 1/2) et de rayon √14/2.
- **Ex. 24** (p.214) : intersection de la sphère S et du plan 𝒫. 1. S : x² + y² + z² − 4x + 6y − 2z − 2 = 0 et 𝒫 : x + y + z − 4 = 0. 2. S sphère de centre O et de rayon 2, 𝒫 plan passant par O et de vecteur normal u⃗(−2, 1, 1). 3. S : (x − 1)² + (y − 1)² + (z − 1)² = 1 et 𝒫 : x = 1 − 2α + β, y = 1 − β, z = 2 − 3β ; α et β ∈ ℝ.
  - Vérification du lecteur : 1. centre (2, −3, 1), R = 4, h = 4√3/3, cercle de centre (10/3, −5/3, 7/3) et de rayon 4√6/3 ; 2. cercle de centre O et de rayon 2 ; 3. 𝒫 : 3y − z − 1 = 0, h = √10/10, cercle de centre (1, 7/10, 11/10) et de rayon 3√10/10.

### Avec l'ordinateur (p.215)

Repère orthonormé, logiciel GeospacW. A(a, 0, 0) avec a ≥ 0 [lire a > 0], points mobiles B(0, b, 0) et C(0, 0, c) tels que b ≤ a ; c ≥ a et bc = 2a². Étudier les variations de la distance du point O au plan (ABC) lorsque b varie dans l'intervalle [0, a] [lire ]0, a]] pour une valeur de a fixée.
1. Créer une variable réelle positive a, puis une autre b dans [0, a]. 2. Créer A(a, 0, 0), B(0, b, 0) puis C(0, 0, 2a²/b). 3. Créer le triangle ABC en tant que polygone. 4. Créer la droite [D] perpendiculaire au plan ABC en O, puis le point d'intersection H de D et du plan ABC. 5-6. Afficher a, b et la longueur OH. 7. Piloter a et b au clavier ; pour a donné, faire varier b et conjecturer la valeur de b pour laquelle OH est maximale. 8. Exprimer en fonction de a et b la distance dₐ(b) du point O au plan ABC. 9. Étudier les variations de la fonction qui à b associe dₐ(b). Démontrer votre conjecture.
- Vérification du lecteur : dₐ(b) = 2a²b/(2a² + b²) ; croissante sur ]0, a] (le maximum sur ]0, +∞[ serait en b = a√2) ; maximum pour b = a, valeur 2a/3. La copie d'écran affiche a = 1.8, b = 1.5, OH ≈ 1.113 : conforme.

### Math-culture (p.216) : René Descartes (1596-1650)

- Son apport principal : appliquer les méthodes de l'algèbre aux problèmes traditionnels de la géométrie, pratiqués sans changement majeur depuis l'Antiquité grecque (Apollonius, Archimède). Il exprime les relations géométriques entre droites et courbes par des équations algébriques et fonde ainsi la géométrie analytique.
- Citation de *La Géométrie* : « Ainsi, voulant résoudre quelque problème, on doit d'abord le considérer comme déjà fait, et donner des noms à toutes les lignes qui semblent nécessaires pour le construire, aussi bien à celles qui sont inconnues qu'aux autres. Puis, sans considérer aucune différence entre ces lignes connues et inconnues, on doit parcourir la difficulté selon l'ordre qui montre, le plus naturellement de tous, en quelle sorte elles dépendent mutuellement les unes des autres... »
- Portrait de Descartes et figure de deux plans sécants (points A, B, C, D, E, G, H, I, J, K, L, f, h).

### Notations et vocabulaire du manuel

- « représentation paramétrique » d'une droite (paramètre α ou t) et d'un plan (paramètres α et β) ; « équation cartésienne » d'un plan ; « système d'équations cartésiennes » d'une droite.
- Droite **𝒟(A, u⃗)** ; plan **𝒫(A, u⃗, v⃗)** ; autres plans notés ℱ, ℛ, 𝒫'. Sphère S.
- Vecteurs en colonne, points en ligne. dét(AM⃗, u⃗, v⃗) avec accent.
- **d(A, 𝒫)** : distance d'un point à un plan ; « plan médiateur » d'un segment ; « perpendiculaire commune » ; « distance entre deux droites ».
- « strictement parallèles », « sécants », « incluse dans » ; « linéairement dépendants ».
- Le mot « tangent » n'est pas employé pour le cas h = R : « réduite au point H ».

### Figures

- **F1 (p.203, act. 1)** : parallélépipède, base A (avant gauche), B (avant droite), C (arrière droite), D (arrière gauche), dessus E, F, G, H au-dessus de A, B, C, D ; triangle ACH en pointillés rouges ; J milieu de [FH] ; point I marqué au milieu de [AC], non cité dans l'énoncé.
- **F2 (p.204, act. 6)** : pavé droit, O arrière gauche en bas, A avant gauche, B avant droite, C arrière droite ; dessus D au-dessus de A, E de B, F de C, G de O. i⃗ vers A, j⃗ vers C, k⃗ vers G. Cotes : AB = 6, AD = 5, DG = 4.
- **F3 (p.206, act. 4)** : cube, base A (avant gauche), B (avant droite), C, D (arrière), dessus E, F, G, H. I n'est pas dessiné.
- **F4 (p.207, act. 1)** : plan 𝒫 en perspective, A au-dessus, H et M dans le plan, segments [AH] et [AM].
- **F5 (p.215)** : copie d'écran : axes, triangle ABC hachuré, O, H.
- Aucune figure pour les droites paramétrées ni pour les intersections sphère-plan.

### Bornes de scope (chapitre 23)

- ✅ INCLUS : représentation paramétrique d'une droite et d'un plan ; équation cartésienne d'un plan (par déterminant, par vecteur normal, par produit vectoriel) ; droite comme intersection de deux plans ; positions relatives de droites et plans ; droite perpendiculaire à un plan, projeté orthogonal ; distance d'un point à un plan, d'un point à une droite ; perpendiculaire commune et distance de deux droites (situation 2, ex. 14) ; plan médiateur ; équation d'une sphère, reconnaissance de x² + y² + z² + ax + by + cz + d = 0 ; sphère de diamètre [AB] ; intersection d'une sphère et d'un plan.
- ⛔ NON traité dans ce chapitre : intersection d'une sphère et d'une droite, de deux sphères ; plan tangent nommé et son équation ; équation d'un cercle de l'espace en tant que notion ; systèmes linéaires généraux 3 × 3 et intersection de trois plans ; translations et homothéties de l'espace ; angle de deux plans.

### Lecture

- Pages vues en image : 197 à 216 (toutes). Formules et figures des p.200, 203, 204, 213, 214 et 215 agrandies. Réponses du lecteur contrôlées par calcul machine.
- **Énoncé faux** : p.207, § 8.1 act. 1 : « = 4 » pour « = 16 » (AB = 4).
- Autres erreurs imprimées : p.198, « côte » pour « cote » ; p.199-200, pas d'activité 3 au § 1 ; p.206, « représention », et act. 6, « du plan » alors qu'il y en a une infinité ; p.208, « l'ensemble des point » ; p.211 situation 2, « contenant la droite 𝒟 » pour Δ, « les droites D et D' » pour Δ et Δ' ; p.213 ex. 13, « En déduire le distance » ; p.214 ex. 20, droite notée D puis 𝒟 ; p.215, a ≥ 0 et b dans [0, a] alors que b ≠ 0.
- À surveiller : p.200 act. 5, point O inutile ; p.203 act. 3, le point d'intersection est le point A donné ; p.210, Vrai ou faux 3, la réponse dépend du repère.
- Aucun `[?]` restant.

## 3. Notes pédagogiques / méthode

Démarche du manuel : une activité amène chaque résultat, l'encadré vient après ; beaucoup de démonstrations sont guidées dans les
activités. Les démonstrations faites et les résultats admis sont indiqués dans chaque chapitre.

## 4. Chapitrage retenu (→ `manifest/3eme-sec-math.json`)

| # | slug | notion | manuel élève |
| --- | --- | --- | --- |
| 1 | `01-generalites-fonctions` | Généralités sur les fonctions | `222343` · p.5–20 |
| 2 | `02-continuite` | Continuité | `222343` · p.21–39 |
| 3 | `03-limites-et-continuite` | Limites et continuité | `222343` · p.40–55 |
| 4 | `04-limites-comportements-asymptotiques` | Limites et comportements asymptotiques | `222343` · p.56–79 |
| 5 | `05-nombre-derive` | Nombre dérivé | `222343` · p.80–99 |
| 6 | `06-fonction-derivee` | Fonction dérivée | `222343` · p.100–117 |
| 7 | `07-exemples-etude-fonctions` | Exemples d'étude de fonctions | `222343` · p.118–135 |
| 8 | `08-fonctions-trigonometriques` | Fonctions trigonométriques | `222343` · p.136–155 |
| 9 | `09-suites-reelles` | Suites réelles | `222343` · p.156–172 |
| 10 | `10-limites-suites-reelles` | Limites de suites réelles | `222343` · p.173–191 |
| 11 | `11-statistiques` | Statistiques | `222343` · p.192–220 |
| 12 | `12-probabilites` | Probabilités | `222343` · p.221–238 |
| 13 | `13-produit-scalaire-plan` | Produit scalaire dans le plan | `222344` · p.5–24 |
| 14 | `14-angles-orientes` | Angles orientés | `222344` · p.25–48 |
| 15 | `15-trigonometrie` | Trigonométrie | `222344` · p.49–69 |
| 16 | `16-rotations` | Rotations | `222344` · p.70–90 |
| 17 | `17-nombres-complexes` | Nombres complexes | `222344` · p.91–108 |
| 18 | `18-denombrement` | Dénombrement | `222344` · p.109–125 |
| 19 | `19-divisibilite` | Divisibilité dans ℕ | `222344` · p.126–142 |
| 20 | `20-nombres-premiers` | Nombres premiers | `222344` · p.143–155 |
| 21 | `21-vecteurs-espace` | Vecteurs de l'espace | `222344` · p.156–175 |
| 22 | `22-produits-scalaire-vectoriel-espace` | Produit scalaire – Produit vectoriel dans l'espace | `222344` · p.176–196 |
| 23 | `23-droites-plans-sphere` | Équations de droites et de plans. Équation d'une sphère | `222344` · p.197–216 |

## 5. Sources croisées

- **Manuel élève** : `222343` et `222344`, lus en entier. **Guide enseignant** et **Taybah** : aucun au corpus pour ce niveau.

## 6. Incertitudes / erreurs imprimées

Elles sont listées, avec la valeur juste, dans la sous-section « Lecture » de chaque chapitre. Aucun énoncé signalé là ne se
reprend tel quel. Rapports de relecture : `FableEtudes/campagnes/math-3eme-sec-math/r7/`.
