# Mathématiques — 3ème année secondaire, section Sciences de l'informatique · programme officiel CNP

> **Source** (manuel élève seul — pas de guide enseignant au corpus pour ce couple) : « **MATHÉMATIQUES — 3ème année de l'enseignement secondaire — Section : Sciences de l'informatique** » (République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code **`222371`**, tome P00, 355 pages ; pages imprimées = pages du PDF (décalage nul). « Conforme aux nouveaux programmes » (préface, p.3). Coordinatrice : Hikma Smida ; auteurs : Amor Jeridi, Khalifa Turki, Mohamed Hédi Abderrahim, Farah Guetet ; évaluateurs : Jâafar Ben Yazid, Sliman Hassayoun.
>
> **Lu le** : 2026-12-25, en entier, par trois lecteurs opus (couche texte `pdftotext -layout` et image 110 dpi, zooms 220–300 dpi au besoin). La couche texte perd les fractions, exposants, racines, barres et tableaux : toutes les formules viennent de l'image.
>
> **subject id** : `math-3eme-sec-info` · **gradeSlug** : `3eme-sec-info` · **langue** : fr.
>
> ⚠️ **Pas de page de réponses** dans le manuel : les résultats marqués « (complément du lecteur) » sont à re-résoudre, jamais à recopier comme clé.
>
> ⚠️ **Erreurs imprimées** : marquées `[sic]`, récapitulées dans « Écarts constatés » à la fin de chaque chapitre ; ne jamais les reprendre.
>
> **Audit R-7 (2026-12-26)** : relecture intégrale des 349 pages de chapitres sur image, par trois relecteurs à contexte vierge ; 0 correction de fond, 2 de forme ; rapports dans `FableEtudes/campagnes/maths-3eme-sec-info/audits/`.

## 1. Cadre

Chaque chapitre du manuel suit le même plan (préface, p.3–4) : activités préliminaires, activités de découverte, « L'essentiel du cours », « Auto évaluation », travaux pratiques, « Avec l'outil informatique », exercices et problèmes, « Mathématiques et culture ». Propre à la section : la logique mathématique, l'arithmétique avec le raisonnement par récurrence, les systèmes de numération, et des programmes ou feuilles de calcul dans presque chaque chapitre.

## 4. Chapitrage retenu (→ alimente `manifest/3eme-sec-info.json`, sujet `math-3eme-sec-info`)

| # | slug | chapitre du manuel | pages |
| --- | --- | --- | --- |
| 1 | `01-suites-reelles` | Les suites réelles | 7–32 |
| 2 | `02-generalites-fonctions` | Généralités sur les fonctions numériques à variable réelle | 33–58 |
| 3 | `03-limites-continuite-branches-infinies` | Limites, continuité, branches infinies | 59–86 |
| 4 | `04-derivabilite` | Dérivabilité d'une fonction | 87–111 |
| 5 | `05-fonctions-derivees-applications` | Fonctions dérivées, applications | 112–135 |
| 6 | `06-fonctions-polynomes` | Étude de fonctions 1 : exemples de fonctions polynômes | 136–161 |
| 7 | `07-fonctions-rationnelles-irrationnelles-trigonometriques` | Étude de fonctions 2 : exemples de fonctions rationnelles, irrationnelles et trigonométriques | 162–192 |
| 8 | `08-trigonometrie` | Trigonométrie | 193–216 |
| 9 | `09-produit-scalaire` | Produit scalaire dans le plan | 217–240 |
| 10 | `10-systemes-equations-lineaires` | Systèmes d'équations linéaires | 241–264 |
| 11 | `11-logique-mathematique` | La logique mathématique | 265–282 |
| 12 | `12-arithmetique` | Arithmétique | 283–304 |
| 13 | `13-systemes-de-numeration` | Systèmes de numération | 305–319 |
| 14 | `14-denombrement` | Dénombrement | 320–338 |
| 15 | `15-probabilite` | Probabilité | 339–355 |

Pages hors chapitres : 1–6 (titre, préface, sommaire). Le sommaire (p.5–6) place les chapitres 1 à 7 en « Première partie » et 8 à 15 en « Deuxième partie ».

---

## 2.1 Chapitre 1 — Les suites réelles (manuel 222371, p.7–32)

**Page de garde (p.7)** — « Première partie », bandeau « Les Suites Réelles », numéro 1. Plan imprimé :
« I) Généralités sur les suites · II) Suites arithmétiques · III) Suites géométriques · IV) Limite d'une suite
géométrique · V) Suites récurrentes du type Uₙ₊₁= aUₙ + b · Travaux pratiques · Avec l'outil informatique ·
Exercices et problèmes · Mathématiques et culture ».

**Plan du chapitre**

- **I. Généralités sur les suites** (p.8–10) : Activités préliminaires 1–3 (p.8) · Activités de découverte 4–5
  (p.8–9) · L'essentiel du cours (p.9) · Auto évaluation 1–3 (p.10).
- **II. Suites arithmétiques** (p.10–14) : Activités préliminaires 1–3 (p.10–11) · Activités de découverte 4–6
  (p.11–12) · L'essentiel du cours (p.12–13) · Auto évaluation 1–6 (p.13–14).
- **III. Suites géométriques** (p.14–17) : Activités préliminaires 1–3 (p.14–15) · Activités de découverte 4–5
  (p.15) · L'essentiel du cours (p.15–16) · Auto évaluation 1–7 (p.17).
- **IV. Limite d'une suite géométrique** (p.18–21) : Activités préliminaires 1–3 (p.18) · Activités de découverte
  4–7 (p.18–20) · L'essentiel du cours (p.20–21) · Auto évaluation 1–2 (p.21).
- **V) Suites récurrentes du type uₙ₊₁ = auₙ + b** (p.22–24) : Activités préliminaires 1–4 (p.22) · L'essentiel du
  cours (p.23) · Auto évaluation 1–4 (p.24). Pas de rubrique « Activités de découverte ».
- **Travaux pratiques** TP1–TP3 (p.25) · **Avec l'outil informatique** 1–5 (p.26) · **Exercices et problèmes**
  1–18 (p.27–31) · **Mathématiques et culture** (p.32).

### Prérequis et activités préliminaires

Le manuel n'a pas de rubrique « Prérequis » : chaque partie s'ouvre par ses « Activités préliminaires »
(transcrites ci-dessous dans leur partie). Elles supposent connus : le calcul d'un terme d'une suite, les suites
arithmétiques et géométriques (nature, raison), la droite et son équation, les vecteurs colinéaires, les puissances.

### I. Généralités sur les suites

**Activités préliminaires (p.8)**

- **Act. 1** (p.8) : v : IN → IR, n ↦ vₙ = 4n + 5. 1) Calculer v₀, v₁, v₂, v₁₀ et v₁₀₀. 2) Exprimer vₙ₊₁, vₙ₋₁ et v₂ₙ en
  fonction de n.
- **Act. 2** (p.8) : (uₙ) définie sur IN par uₙ = (n² − 3)/2. 1) Écrire en fonction de n : a. Aₙ = u₂ₙ + 2uₙ + (uₙ)² ;
  b. Bₙ = uₙ₊₁ + uₙ + 1 ; c. Cₙ = uₙ₋₁ − uₙ − 1. 2) Calculer Aₙ, Bₙ et Cₙ pour n = 1.
- **Act. 3** (p.8) : (tₙ) « définie sur IR » [sic] par tₙ = 2 − 1/3ⁿ. 1) Calculer t₀ et t₁. 2) Trouver une relation
  entre tₙ₊₁ et tₙ indépendante de n. 3) En déduire t₂, t₃, t₄ et t₅.

**Activités de découverte (p.8–9)**

- **Act. 4** (p.8) : la figure définit une suite u à l'aide de la courbe (C) d'équation y = 12/(1 + x) (courbe
  décroissante ; u₀, …, u₆ reportés sur l'axe des ordonnées par pointillés depuis les abscisses 0, 1, …, 6).
  1) Expliciter uₙ en fonction de n. 2) (vₙ) définie pour tout entier naturel n par vₙ = 2 − u₂ₙ : a. exprimer vₙ en
  fonction de n ; b. tracer la représentation graphique d'une fonction permettant la représentation des termes de
  (vₙ) ; c. représenter sur l'axe des ordonnées les six premiers termes de (vₙ).
- **Act. 5** (p.9) : courbe (C) d'une fonction f dans un repère (O, i⃗, j⃗) (part de l'origine, monte à un maximum
  d'environ 2,25 pour x proche de 3, puis redescend vers 0). 1) Représenter sur l'axe des ordonnées les dix premiers
  termes de la suite (Fₙ) définie par Fₙ = f(n) (n ∈ IN). 2) Classer par ordre croissant les termes représentés.
  3) Déterminer graphiquement deux réels a et b indépendants de n tels que pour tout entier naturel n : a ≤ Fₙ ≤ b.

**L'essentiel du cours (p.9) — VERBATIM**

> **Suites réelles — Définition** — « On appelle suite réelle définie à partir de l'entier naturel k, toute
> application u de {k, k+1,k+2,…} dans IR . u : {k, k+1,k+2,…} → IR, n ↦ u(n) »
>
> **Notation et vocabulaire** — « Dans le cas des suites on préfère la notation indicielle uₙ (on lit «u indice n »
> à la notation fonctionnelle u(n) ( on lit «u de n » ) uₙ s'appelle terme général de la suite u. La suite est alors
> notée (uₙ)ₙ≥ₖ ou tout simplement (uₙ) lorsque u est définie sur IN . Il faut alors distinguer les écritures uₙ et
> (uₙ), la première désigne un réel alors que la seconde désigne une suite » (« un réel » et « suite » soulignés ;
> parenthèse non fermée à l'impression.)
>
> **Suites particulières** — « suite constante : tous les termes de la suite sont égaux » ; « suite nulle : tous les
> termes de la suite sont égaux à 0 »
>
> **Représentation graphique d'une suite** — « Le plan étant rapporté à un repère. On appelle représentation
> graphique d'une suite réelle u définie sur l'ensemble {k, k+1,k+2,…} (k ∈ IN ), l'ensemble des points Mₙ(n,uₙ) où
> n ∈ {k, k+1,k+2,…}. Les termes uₖ , uₖ₊₁ , … sont alors représentés sur l'axe des ordonnées. »

**Auto évaluation (p.10)**

- **1.** (QCM, « Cocher la réponse correcte ») 1) uₙ = 3ⁿ ; u₂ₙ est égal à : a. 2 × 3ⁿ ; b. 9ⁿ ; c. 3 × 2ⁿ.
  2) vₙ = n² − 1 ; vₙ₋₁ est égal à : a. n² − 2 ; b. (n − 1)² − 1 ; c. (n − 1)² − 2 ; et vₙ₊₁ est égal à : a. n² + 1 ;
  b. n² ; c. (n + 1)² − 1.
- **2.** (Vrai/Faux) u définie sur IN par uₙ = 3(−1)ⁿ. 1) u est une suite constante ; 2) v définie par vₙ = u₂ₙ est
  une suite constante ; 3) w définie par wₙ = u₂ₙ₊₁ est une suite constante ; 4) t définie par tₙ = vₙ + wₙ est la
  suite nulle.
- **3.** v : n ↦ vₙ = (2n − 3)/(n − 4). 1) À partir de quel entier la suite v est-elle définie ? 2) Représenter
  graphiquement v. 3) Vérifier graphiquement que pour tout entier n tel que vₙ est défini on a 2 ≤ vₙ ≤ 7, puis
  prouver ce résultat par le calcul.

### II. Suites arithmétiques

**Activités préliminaires (p.10–11)**

- **Act. 1** (p.10) : sur IN, Uₙ = −4n − 2 et Vₙ = n² + 1. 1) Calculer U₁, U₂, U₃, V₁, V₂ et V₃. 2) Montrer que pour
  tout n la différence Uₙ₊₁ − Uₙ est une constante (indépendante de n). A-t-on le même résultat pour (Vₙ) ? 3) Quelle
  est la nature de la suite (Uₙ) ?
- **Act. 2** (p.11) : un élève de 3ème année de base compte de 3 en 3 en partant de 1. 1) Déterminer les 5ème, 19ème et
  24ème nombres énoncés. 2) Un camarade prend la relève à partir du 24ème nombre et compte jusqu'au nombre 103 ; quel
  est le 6ème nombre énoncé ? 3) a. Combien de nombres les deux camarades ont-ils donnés ? b. Vérifier tous les
  résultats à l'aide d'un tableur.
- **Act. 3** (p.11) : nombres pairs non nuls rangés par ordre croissant, p₁ le premier, p₂ le second, …, pₙ le nième.
  Figure : rectangles emboîtés sur quadrillage, de coin O, de largeurs 1, 2, 3, 4, 5, …, n et de hauteurs 2, 3, 4, 5,
  6, …, n + 1 (bandes en équerre colorées). 1) Donner une interprétation graphique de p₁, p₂, p₃, …, pₙ puis de
  p₁ + p₂, p₁ + p₂ + p₃, p₁ + p₂ + p₃ + p₄. 2) Que peut-on conjecturer sur la somme Sₙ = p₁ + p₂ + … + pₙ ? 3) a. Nature
  de la suite (pₙ) ? b. En déduire l'expression de Sₙ en fonction de n.

**Activités de découverte (p.11–12)**

- **Act. 4** (p.11) : (Uₙ) arithmétique de raison a, de représentation graphique {Mₙ(n, uₙ), n ∈ IN} dans un repère
  (O, i⃗, j⃗). 1) Montrer que pour tout entier naturel non nul n les points Mₙ₋₁, Mₙ et Mₙ₊₁ sont alignés (on pourra
  vérifier que les vecteurs MₙMₙ₋₁ et MₙMₙ₊₁ sont colinéaires). 2) Montrer que si n, p et k sont trois entiers naturels
  quelconques, les points Mₙ, Mₚ et Mₖ sont alignés. 3) En déduire que tous les points Mₙ sont alignés sur une même
  droite.
- **Act. 5** (p.11) : (uₙ) arithmétique de raison 1/2 et de premier terme u₀ = −3. 1) Exprimer uₙ en fonction de n.
  2) Montrer que les points Mₙ(n, uₙ) (n ∈ IN) appartiennent à une même droite Δ dont on donnera l'équation
  cartésienne dans (O, i⃗, j⃗).
- **Act. 6** (p.12) : (aₙ) représentée par des points situés sur la droite Δ de la figure (Δ coupe l'axe des
  ordonnées en 3 et passe par (1 ; 1), (2 ; −1), (4 ; −5)). 1) Déterminer a₀, a₁, a₂, a₃ et a₄. 2) Trouver l'équation de Δ
  et en déduire aₙ en fonction de n. 3) Montrer que (aₙ) est arithmétique et donner sa raison.

**L'essentiel du cours (p.12–13) — VERBATIM**

> **Suites arithmétiques — Définition** (p.12) — « Une suite u définie sur IN est dite arithmétique s'il existe un réel
> r tel que pour tout n ∈ IN on a : uₙ₊₁ = uₙ + r. r est la raison de la suite et u₀ est son premier terme »
>
> **Terme général d'une suite arithmétique** — « si (uₙ) est une suite arithmétique de premier terme u₀ et de raison r
> et si n et p sont deux entiers naturels alors on a : uₙ = uₚ + (n−p)r. En particulier : uₙ = u₀ + nr »
>
> **Somme de termes consécutifs d'une suite arithmétique** — « Si (uₙ) est une suite arithmétique de premier terme u₀
> et de raison r et si n et p sont deux entiers naturels tels que p ≤ n alors on a :
> uₚ + uₚ₊₁ +…+ uₙ = (n − p + 1)(uₚ + uₙ)/2. (n–p+1) est le nombre de termes de la somme ; uₚ est le premier terme de la
> somme ; uₙ est le dernier terme de la somme. En particulier u₀ + u₁ +…+ uₙ = (n + 1)(u₀ + uₙ)/2 »
>
> **Représentation graphique des termes d'une suite arithmétique :** (p.13) — « Soit u une suite arithmétique de
> premier terme u₀ et de raison r on a pour tout n ∈ IN , uₙ = nr + u₀ donc u est la restriction sur IN de l'application
> affine : f : IR → IR, x ↦ rx + u₀ dont la représentation selon un repère du plan est la droite Δ : y = rx + u₀ par
> suite les points Mₙ(n,uₙ) sont alignés et les termes de (uₙ) sont les ordonnées des points de Δ dont les abscisses
> sont des entiers naturels. » (figure : Δ croissante, M₀ à M₄, u₀ = −1 et u₂ = 2 sur le dessin.)

**Auto évaluation (p.13–14)**

- **1.** (QCM) (uₙ) arithmétique de raison r, vₙ = u₂ₙ : a. (vₙ) n'est pas arithmétique ; b. (vₙ) arithmétique de
  raison r ; c. (vₙ) arithmétique de raison 2r.
- **2.** (QCM) (uₙ) arithmétique de raison r, vₙ = uₙ + a (a ∈ IR) : a. (vₙ) n'est pas arithmétique ; b. arithmétique de
  raison a ; c. arithmétique de raison r ; d. arithmétique de raison a + r.
- **3.** (p.14) Calculer : 1) la somme des nombres impairs compris entre 100 et 200 ;
  2) S = 2 + 7/4 + 3/2 + 5/4 + 1 + 3/4 + 1/2 + 1/4 ; 3) T = 13,207 + 13,305 + 13,403 + 13,501 + 13,599 + 13,697.
- **4.** (p.14) Calculer le nombre des années « bessextiles » [sic] depuis 1600 jusqu'à 2004. Encadré : « "Année
  bessextile : année qui comporte un jour de plus en février, soit 366 jours, et qui revient tout les quatre ans. • Pour
  être bissextile, une année doit avoir son millésime divisible par 4. Toutefois celles dont le millésime est divisible
  par 100 ne sont bessextiles, 1700, 1800 et 1900 ne l'ont pas été" D'après "Le petit Larousse". » [sic]
- **5.** (p.14) (aₙ) arithmétique de raison α et de premier terme a₁. 1) Calculer a₂₀ lorsque a₅ = 10 et α = 2.
  2) Calculer α lorsque a₂₂ = 0 et a₉ = 169.
- **6.** (p.14) (uₙ) définie sur IN*, Sₙ = u₁ + u₂ + … + uₙ et on suppose Sₙ = 3n² + 5n. 1) Calculer u₁, u₂ et u₃.
  2) a. Exprimer Sₙ₋₁ en fonction de n ; b. exprimer uₙ en fonction de n. 3) Montrer que (uₙ) est arithmétique ; raison et
  premier terme. 4) Représenter dans un même repère (O, i⃗, j⃗) les deux suites (uₙ) (n ∈ IN*) et (Sₙ) (n ∈ IN*).

### III. Suites géométriques

**Activités préliminaires (p.14–15)**

- **Act. 1** (p.14) : sur IN, Uₙ = −3(1,2)ⁿ et Vₙ = 3 − n². 1) Calculer U₁, U₂, U₃, V₁, V₂ et V₃. 2) Montrer que pour
  tout n le quotient Uₙ₊₁/Uₙ est une constante (indépendante de n). A-t-on le même résultat pour (Vₙ) ? 3) Nature de (Uₙ) ?
  4) (Wₙ) définie sur IN par Wₙ = U₂ₙ : montrer qu'elle est géométrique, donner raison et premier terme.
- **Act. 2** (p.15) : à dix ans un palmier mesure 2 m ; de cet âge jusqu'à 25 ans sa hauteur augmente annuellement de
  10 %. 1) Modéliser par une suite géométrique. 2) Hauteurs à 11, 12, 15, 20 et 25 ans (calculatrice, arrondis à deux
  décimales). 3) À quel âge la hauteur dépassera-t-elle le double de celle à 10 ans ?
- **Act. 3** (p.15) : a, b, c, d, e, f, g et h termes consécutifs d'une suite géométrique de raison 1/2. 1) Exprimer
  f, g et h en fonction de a, puis a, b et c en fonction de e. 2) On suppose e = 1 : calculer a puis
  Sₙ = a + b + c + d + e + f + g + h et Tₙ = a − b + c − d + e − f + g − h.

**Activités de découverte (p.15)**

- **Act. 4** : suite géométrique u, u₀ = 9 et q = 2/3. 1) Tracer dans (O, i⃗, j⃗) les droites D : y = (2/3)x et
  Δ : y = x. 2) Représenter les cinq premiers termes ainsi : placer u₀ sur l'axe des abscisses ; u₁ est l'ordonnée du
  point de D d'abscisse u₀ ; à l'aide de Δ reporter u₁ sur l'axe des abscisses ; u₂ est l'ordonnée du point de D
  d'abscisse u₁ ; reporter u₂ sur l'axe des abscisses à l'aide de Δ ; …
- **Act. 5** : méthode analogue pour les cinq premiers termes de la suite géométrique u₀ = 9 et q = −2/3.

**L'essentiel du cours (p.15–16) — VERBATIM**

> **Suites géométriques — Définition** (p.15) — « Une suite u définie sur IN est géométrique s'il existe un réel q tel
> que pour tout n ∈ IN On a : Uₙ₊₁ = q uₙ. q est la raison de la suite et u₀ est son premier terme »
>
> **Terme général d'une suite géométrique** (p.15) — « Si (uₙ) est une suite géométrique de premier terme u₀ et de
> raison q non nul et si n et p sont deux entiers naturels alors on a : uₙ = qⁿ⁻ᵖ uₚ. En particulier : uₙ = qⁿ u₀ »
>
> **Somme des termes d'une suite géométrique** (p.16) — « Si (uₙ) est une suite géométrique de premier terme u₀ et de
> raison q ≠ 0 et si n et p sont deux entiers naturels tels que p ≤ n alors on a : • pour q ≠ 1 :
> uₚ + uₚ₊₁ +…+ uₙ = uₚ (1 − qⁿ⁻ᵖ⁺¹)/(1 − q). uₚ est le premier terme de la somme ; (n–p+1) est le nombre de termes de la
> somme. En particulier u₀ + u₁ + … + uₙ = u₀ (1 − qⁿ⁺¹)/(1 − q) • pour q = 1, (uₙ) est une suite constante et on a :
> u₀ + u₁ + … + uₙ = (n+1)u₀ ; uₚ + uₚ₊₁ + … + uₙ = (n–p+1)uₚ »
>
> **Représentation graphique des termes d'une suite géométrique :** (p.16) — « Soit u une suite géométrique de premier
> terme u₀ et de raison q ≠ 0. On considère les droites D : y = qx et Δ : y = x selon un repère du plan et on représente
> les termes de la suite u sur les axes du repère de la manière suivante : » (deux figures, « q < 0 » et « q > 0 », avec
> Uₙ, Uₙ₊₁, Uₙ₊₂ ; la figure « q > 0 » est fausse, voir Écarts.)

**Auto évaluation (p.17)**

- **1.** (QCM) (uₙ) géométrique de raison q, vₙ = u₂ₙ : a. non géométrique ; b. géométrique de raison q ; c. géométrique
  de raison q².
- **2.** (QCM) uₙ = (3²ⁿ × 5³ⁿ)/2ⁿ : a. arithmétique ; b. géométrique ; c. ni l'une ni l'autre.
- **3.** (QCM) v₀ = 1 et vₙ₊₁ = (−2)ⁿ vₙ : a. géométrique de raison (−2)ⁿ ; b. géométrique de raison −2 ; c. n'est pas
  géométrique.
- **4.** (gₙ) géométrique de raison t et de premier terme g₁. 1) Calculer t sachant que g₄₅ = 100 et g₅₀ = 3200.
  2) Calculer g₁₀ sachant que g₁₅ = 32 et t = −0,5.
- **5.** Calculer : a. S = 1/8 − 1/16 + 1/32 − … + 1/131072 ; b. R = √4 + √12 + √36 + … + √78732.
- **6.** Une balle lancée avec force rebondit au sol ; après le premier rebond elle atteint 2,5 m. 1) Après chaque rebond
  elle perd 25 % de hauteur : au bout de combien de rebonds la hauteur sera-t-elle inférieure à 0,5 cm ? (calculatrice
  ou tableur Excel). 2) La balle est lancée d'une hauteur de 1,50 m : quelle distance totale aura-t-elle parcourue ? (On
  ne considère que les rebonds de hauteur supérieure à 0,5 cm.)
- **7.** Représenter graphiquement sur l'axe des ordonnées les cinq premiers termes de la suite géométrique V de raison
  −1/√2 et de premier terme V₀ = √2.

### IV. Limite d'une suite géométrique

**Activités préliminaires (p.18)**

- **Act. 1** : [1)] Classer par ordre croissant : a. 0,9 ; (0,9)² ; (0,9)³ ; (0,9)⁴ ; (0,9)⁵ ; b. 1,4 ; (1,4)² ; (1,4)³ ;
  (1,4)⁴ ; (1,4)⁵. 2) Déterminer à la calculatrice deux entiers p et q tels que (0,9)ᵖ < 0,1 et (1,4)^q > 10000.
- **Act. 2** : x réel, 0 < x < 1. 1) Montrer que 0 < x² < x < 1. 2) p entier naturel non nul : a. montrer que
  1 − xᵖ = (1 − x)(1 + x + x² + … + xᵖ⁻¹) ; b. en déduire xᵖ < 1. 3) m et n entiers naturels, 0 < m < n : vérifier que
  xᵐ − xⁿ = xᵐ(1 − xⁿ⁻ᵐ) et déduire que xⁿ < xᵐ.
- **Act. 3** : z réel, z > 1. 1) Montrer que pour tout entier naturel n on a zⁿ ≤ zⁿ⁺¹. 2) m et n entiers naturels,
  0 < m < n : comparer zⁿ et zᵐ.

**Activités de découverte (p.18–20)**

- **Act. 4** (p.18) : uₙ = 1,1ⁿ. 1) a. Compléter le tableau (calculatrice ou tableur, deux décimales) pour n = 0, 1, 2,
  9, 10, 19, 20, 24, 25, 26, 38, 39, 40 ; b. montrer que pour tout entier naturel n, uₙ < uₙ₊₁. 2) aₙ = 1,1ⁿ − n :
  a. montrer que pour n ≥ 25, aₙ < aₙ₊₁ (« On montre que aₙ₊₁ − aₙ = 0,1(1,1ⁿ − 10) ») ; b. montrer que pour n ≥ 39 on a
  (1,1)ⁿ > n (« On remarque que a₃₉ > 0 »). 3) Que peut-on conjecturer sur uₙ pour les valeurs grandes de n ?
- **Act. 5** (p.19) : suite géométrique U₀ = 8, Uₙ₊₁ = (3/4)Uₙ. 1) La figure (Δ : y = x, D : y = (3/4)x) représente U₀, U₁,
  U₂ : la reproduire et compléter avec U₃, U₄, U₅ ; que prévoir du comportement de Uₙ quand n devient de plus en plus
  grand ? 2) a. Tableau de Uₙ pour n = 10, 20, 30, 40 (valeurs approchées décimales) ; b. vérifier que uₙ devient de plus
  en plus proche de 0. 3) Déterminer à la calculatrice un entier p tel que Uₚ ≤ 0,001 ; vérifier que (n ∈ IN et n ≥ p)
  ⇒ Uₙ < 0,001 [sic]. Bilan imprimé (hors encadré) : « Généralement, on montre que si ε est un réel strictement positif,
  il existe un entier p tel que : ( n ∈ IN et n ≥ p) ⇒ |Uₙ|< ε On dit que la suite u tend vers 0 quand n tend vers +∞ et
  on écrit : lim n→+∞ Uₙ = 0 »
- **Act. 6** (p.20) : (wₙ) géométrique, w₀ = 1, raison 3/2. 1) La figure (D : y = (3/2)x, Δ : y = x) représente w₀, w₁, w₂,
  w₃ : compléter avec w₄, w₅, w₆ ; prévoir le comportement de wₙ ; conjecturer la limite quand n tend vers +∞. 2) Trouver
  à la calculatrice un entier p tel que : pour tout entier n, si n ≥ p, alors wₙ > 10⁴. Bilan imprimé : « Plus
  généralement , on montre que si A est un réel strictement positif, il existe un entier p tel que : ( n ∈ IN et n ≥ p)
  ⇒ wₙ > A On dit que la suite w tend vers + ∞ quand n tend vers + ∞ et on écrit lim n→+∞ wₙ = +∞ »
- **Act. 7** (p.20) : (tₙ) géométrique, t₀ = −1/4, raison −2. 1) Calculer tₙ en fonction de n. 2) Tableau de tₙ pour n = 1,
  2, 3, 4, 20, 21, 22, 100, 101, 102. 3) Conjecturer la limite de |tₙ| ; peut-on dire que tₙ tend vers +∞ quand n tend
  vers +∞ ? Bilan imprimé : « Lorsque n dévient [sic] de plus en plus grand, |tₙ| augmente indéfiniment mais les termes
  tₙ sont alternativement positifs et négatifs. La suite (tₙ) n'a pas de limite »

**L'essentiel du cours (p.20–21) — VERBATIM**

> **Théorème ( admis) :** — « Soit (uₙ) une suite géométrique de premier terme non nul u₀ et de raison q.
> • Si –1 < q < 1 alors lim n→+∞ uₙ = 0
> • Si q > 1 alors lim n→+∞ Uₙ = { +∞ si u₀ > 0 ; – ∞ si u₀ < 0 }
> • Si q = 1, alors la suite u est constante et on a lim n→+∞ uₙ = u₀
> • Si q ≤ -1, alors la suite u n'admet pas de limite lorsque n tend vers + ∞ »
>
> « En particulier, on a les résultats suivants : • Si -1 < q < 1 alors lim n→+∞ qⁿ = 0 • Si q > 1, alors
> lim n→+∞ qⁿ = +∞ • Si q = 1, alors lim n→+∞ qⁿ = 1 • Si q ≤ -1, alors la suite (qⁿ) n'admet pas de limite lorsque n
> tend vers +∞ »

**Auto évaluation (p.21)**

- **1.** uₙ = (√2)⁻ⁿ, vₙ = (−√2)ⁿ, wₙ = −(1/5)(−1,001)ⁿ et xₙ = −((π + 1)/4)ⁿ⁻¹. 1) Vérifier que ces suites sont
  géométriques ; premier terme et raison de chacune. 2) Déterminer leurs limites éventuelles quand n tend vers +∞.
- **2.** U géométrique de raison −2/π et de premier terme π ; feuille Excel des 26 premiers termes + graphique.
  1) Vérifier graphiquement que pour tout n ≥ 4 on a −1 < Uₙ < 1. 2) Pour quelles valeurs de n a-t-on : a. |Uₙ| ≤ 0,001 ;
  [b.] |Uₙ| ≤ 0,0001 ? 3) Déterminer la limite de U quand n tend vers +∞. Données imprimées (indices à partir de 1) :

| n | Uₙ | n | Uₙ |
|---|---|---|---|
| 1 | 3.1415927 | 14 | −0.00886322 |
| 2 | −2 | 15 | 0.0056425 |
| 3 | 1.27323953 | 16 | −0.00359213 |
| 4 | −0.81056945 | 17 | 0.00228682 |
| 5 | 0.51602453 | 18 | −0.00145583 |
| 6 | −0.32851141 | 19 | 0.00092681 |
| 7 | 0.20913686 | 20 | −0.00059003 |
| 8 | −0.13314066 | 21 | 0.00037562 |
| 9 | 0.08475997 | 22 | −0.00023913 |
| 10 | −0.05395987 | 23 | 0.00015223 |
| 11 | 0.03435192 | 24 | −9.6915E-05 |
| 12 | −0.02186911 | 25 | 6.1698E-05 |
| 13 | 0.01392231 | 26 | −3.9278E-05 |

### V. Suites récurrentes du type uₙ₊₁ = auₙ + b

**Activités préliminaires (p.22)**

- **Act. 1** : u₁ = 0,9 ; u₂ = 0,99 ; u₃ = 0,999 ; … ; uₙ = 0,99…9 (n chiffres égaux à 9). 1) Montrer que uₙ est la somme
  de n termes d'une suite géométrique (aₙ) ; raison et premier terme. 2) Montrer que pour tout entier n ≥ 1,
  uₙ₊₁ = (1/10)(uₙ + 9). 3) Exprimer uₙ en fonction de n. 4) Limite de (aₙ) ; conjecturer celle de uₙ.
- **Act. 2** : u₀ = 5 et uₙ₊₁ = 2uₙ − 3 pour tout entier n (« appelée relation de récurrence »). 1) Calculer u₁, u₂ et
  u₃. Peut-on calculer directement u₁₀ ? 2) Tracer dans (O, i⃗, j⃗) D : y = 2x − 3 et Δ : y = x. 3) Représenter les cinq
  premiers termes de u sur l'axe des abscisses.
- **Act. 3** : (Uₙ) n ∈ IN : U₀ = 3, Uₙ₊₁ = −(1/2)Uₙ + 3. 1) Calculer U₁ et U₂ ; vérifier que U n'est ni arithmétique ni
  géométrique. 2) Vₙ = Uₙ − 2 : a. montrer que (Vₙ) est géométrique de raison −1/2 ; b. écrire Vₙ en fonction de n, en
  déduire Uₙ ; c. calculer U₁₀.
- **Act. 4** : u₀ = 1 et uₙ₊₁ = −(1/3)uₙ + 4 pour tout entier n. 1) Tracer dans le repère orthonormé (O, i⃗, j⃗) Δ : y = x
  et D : y = −(1/3)x + 4, puis représenter les cinq premiers termes. 2) Conjecturer la limite de uₙ. 3) x₀ abscisse du
  point d'intersection de D et Δ, vₙ = uₙ − x₀ : montrer que (vₙ) est géométrique puis exprimer vₙ et uₙ en fonction de n.
  4) Limite de vₙ ; que prévoir pour celle de uₙ ? Bilan imprimé : « On a uₙ= vₙ+ x₀ et lim n→+∞ vₙ = 0 on admet que
  lim n→+∞ uₙ = x₀ »

**L'essentiel du cours (p.23) — VERBATIM**

> **Définition** — « Soit f une fonction numérique à variable réelle. Une suite u définie sur IN par la donnée de son
> premier terme u₀ et la relation uₙ₊₁ = f(uₙ) pour tout n ∈ IN est dite une suite récurrente et l'égalité uₙ₊₁ = f(uₙ)
> s'appelle relation de récurrence »
>
> **Remarques** — « 1- Pour calculer un terme de rang donné d'une suite récurrente, il faut calculer successivement tous
> les termes qui le précèdent. 2- l'égalité uₙ₊₁ = 2 uₙ – 3 pour tout entier n ∈ IN peut s'écrire sous la forme :
> uₙ = 2 uₙ₋₁ – 3 pour tout entier n ∈ IN* ou encore : uₙ₋₁ = 2 uₙ₋₂ – 3 pour tout entier n ≥ 2 … »
>
> **Cas où f est une fonction affine** — « Soit la fonction affine f : IR → IR, x ↦ ax+b et la suite u définie par son
> premier terme et la relation de récurrence : uₙ₊₁ = f(uₙ) »
>
> **Cas particuliers:** — « a = 0, u est une suite constante ; a = 1, u est une suite arithmétique de raison b ; b = 0 ,
> u est une suite géométrique de raison a »
>
> **Cas général :** — « a ≠ 0 , a ≠ 1 et b ≠ 0. L'étude de u se fait dans ce cas à l'aide d'une suite géométrique
> auxiliaire, l'expression du terme général de u est de la forme uₙ = vₙ + α où (vₙ) est une suite géométrique et α est
> la constante réelle vérifiant f(α) = α, de plus :
> 1- Si lim n→+∞ vₙ = 0 alors lim n→+∞ uₙ = α
> 2- Si lim n→+∞ vₙ = + ∞ alors lim n→+∞ uₙ = + ∞
> 3- Si lim n→+∞ vₙ = – ∞ alors lim n→+∞ uₙ = – ∞
> 4- Si (vₙ) n'admet pas une limite quand n tend vers + ∞ il en est de même pour la suite u »

**Auto évaluation (p.24)**

- **1.** (QCM) uₙ = 5ⁿ − 2 est une suite : a. arithmétique ; b. géométrique ; c. récurrente du type uₙ₊₁ = auₙ + b.
- **2.** (aₙ) définie par a₀ et aₙ₊₁ = −(2/3)aₙ + 5 pour tout entier naturel n. 1) Peut-on trouver une valeur α de a₀ telle
  que (aₙ) soit constante ? 2) On suppose a₀ ≠ α et bₙ = aₙ − α (n ∈ IN) : montrer que bₙ₊₁ = −(2/3)bₙ, en déduire aₙ en
  fonction de n puis la limite de aₙ.
- **3.** Au 1er janvier 2000 une ville compte 50 000 habitants ; chaque année la population augmente de 2 % et 1000
  nouveaux habitants s'y installent définitivement. Calculer (calculatrice) la population au 1er janvier 2010.
- **4.** Figure : droites x ↦ x et x ↦ f(x), f affine passant par (1 ; 0) et (−1 ; −1). u₀ = 5 et uₙ₊₁ = f(uₙ).
  1) Représenter u₁, u₂, u₃ et u₄ sur l'axe des abscisses. 2) Expliciter f(x) et calculer uₚ pour p ∈ {1, 2, 3, 4}.
  3) Vérifier que uₙ₊₁ + 1 = (1/2)(uₙ + 1). 4) Déduire uₙ puis Sₙ = u₀ + u₁ + … + uₙ en fonction de n. 5) Limites de uₙ et
  de Sₙ quand n tend vers +∞.

### Travaux pratiques (p.25)

- **TP1 — « Ecriture fractionnaire d'un rationnel connaissant son développement décimal illimité périodique »** : (Uₙ)
  définie sur IN* par Uₙ = 365 × 10⁻³ⁿ et d = 2,365… (365 souligné = période). 1) a. Calculer 2 + U₁, 2 + U₁ + U₂ et
  2 + U₁ + U₂ + U₃ ; b. vérifier que d = lim n→+∞ (2 + U₁ + U₂ + … + Uₙ). 2) En déduire d sous la forme a/b, a ∈ IN, b ∈ IN*.
- **TP2 — deux contrats de primes** : Contrat A, prime en fin d'année : 2500 dinars la 1ère année puis + 300 dinars par
  an. Contrat B, prime en fin de semestre : 1000 dinars le 1er semestre puis + 100 dinars par semestre. Choix définitif,
  contrat de 12 ans : lequel choisir ? « Stratégie de résolution » : 1) aₙ somme perçue à la fin de la nième année
  (A) : a. montrer que aₙ = 300n + 2200 ; b. calculer Sₙ = a₁ + a₂ + … + aₙ. 2) tₙ somme perçue à la fin du nième semestre
  (B), bₙ somme perçue à la fin de la nième année (B) : a. vérifier que bₙ = t₂ₙ + t₂ₙ₋₁ et prouver que bₙ = 400n + 1700 ;
  b. calculer Tₙ = b₁ + b₂ + … + bₙ. 3) Calculer Tₙ − Sₙ et conclure.
- **TP3 — Intérêts composés** : 10 000 dinars placés au 1er janvier 2000 à intérêt composé au taux t (à la fin de chaque
  année les intérêts sont ajoutés au capital) ; cₙ capital au 1er janvier 2000 + n. 1) Montrer que (cₙ) est géométrique ;
  raison. 2) t = 6 % : a. calculer c₅, c₁₀ et c₁₅ ; b. au bout de quelle année le capital sera-t-il supérieur au double du
  capital initial ?

### Avec l'outil informatique (p.26)

**A. Programmation**

- **1** : a réel donné, u₀ = a et « uₙ₊₁=(0,8) uₙ+2 » (n ∈ IN). 1) Établir un algorithme calculant uₙ et la somme
  Sₙ = u₁ + u₂ + … + uₙ connaissant n et a. 2) a. Le traduire en un programme informatique ; b. l'utiliser pour
  conjecturer la limite de uₙ.
- **2** : v₀ = 1 et vₙ₊₁ = (3/4)vₙ − 2. Établir un algorithme de calcul de T = uₚ + uₚ₊₁ + … + uₙ [sic, pour v] pour p et n
  donnés.

**B. Utilisation d'un tableur**

- **3** : u arithmétique de raison −10, u₀ = 5. Avec EXCEL : 1) valeurs de uₙ pour n de 1 à 50 ; 2) S = u₀ + u₁ + … + u₅₀ ;
  3) représenter graphiquement u.
- **4** : mêmes questions avec u₀ = 2 et uₙ = (3/8)uₙ₋₁ − 1/2.
- **5** : 15 000 dinars placés le 1er janvier 2000 au taux annuel de 6,5 %, intérêts cumulés au capital ; cₙ capital au
  1er janvier 2000 + n. 1) Compléter au tableur le tableau Année 2000 → 2010 / Capital en 1000 D (15 en 2000).
  2) Représenter graphiquement (cₙ).

### Exercices et problèmes (p.27–31)

- **Ex. 1** (p.27) : sur IN, uₙ = (4 + (−1)ⁿ n)/(1 + n). 1) Représenter les dix premiers termes dans un repère orthonormé
  (unité 2 cm). 2) vₙ = u₂ₙ et wₙ = u₂ₙ₊₁ : a. expressions en fonction de n ; b. vérifier que 1 < vₙ ≤ 4 et −1 < wₙ ≤ 3/2.
  3) Déduire que tous les termes de u sont compris entre deux réels à préciser.
- **Ex. 2** (p.27) : f sur IR₊, f(x) = (1/4)(x² − 1). 1) Tracer (C). 2) tₙ = f(n) : représenter Mₙ(n, tₙ), n ∈ {0,…,6}.
  3) Iₙ milieu de [MₙMₙ₊₂] : a. représenter Iₙ pour n ∈ {0,1,2,3,4} ; b. coordonnées de Iₙ ; c. justifier que les points
  Iₙ représentent une suite réelle à déterminer.
- **Ex. 3** (p.27) : Uₙ = n² et Vₙ = Uₙ₊₁ − Uₙ. 1) Montrer que (Vₙ) est arithmétique. 2) Calculer
  Sₙ = V₆ + V₇ + V₈ + … + Vₙ. 3) Déterminer n sachant que Sₙ = 220.
- **Ex. 4** (p.27) : spirale carrée sur quadrillage, points M₀, M₁, M₂, M₃ ; aₙ longueur entre Mₙ₋₁ et Mₙ (unité : un
  carreau). Lecture de la figure : segments successifs 1, 1, 2, 2 (M₀M₁) ; 3, 3, 4, 4 (M₁M₂) ; 5, 5, 6, 6 (M₂M₃).
  1) Calculer a₁, a₂, a₃. 2) Conjecturer la nature de (aₙ). 3) Longueur entre M₀ et Mₙ.
- **Ex. 5** (p.28) : a, b, c réels distincts, a ≠ 0, termes consécutifs d'une suite géométrique de raison q ; 3a, 2b et c
  termes consécutifs d'une suite arithmétique. 1) Montrer que (q − 2)² − 1 = 0. 2) Déterminer q.
- **Ex. 6** (p.28) : U géométrique à termes négatifs, U₀ < U₁ < U₂ < U₃ … < Uₙ < Uₙ₊₁ < … 1) Prouver que q ∈ ]0,1[.
  2) On suppose U₀ + U₁ + U₂ = −19/9 et U₀U₂ = 4/9 : a. montrer que 6q² − 13q + 6 = 0 ; b. vérifier que
  (3q − 2)(2q − 3) = 6q² − 13q + 6 ; c. calculer q puis Uₙ en fonction de n.
- **Ex. 7** (p.28) : résoudre dans IR : 1 + (2x/(2x + 1)) + (2x/(2x + 1))² + (2x/(2x + 1))³ + … + (2x/(2x + 1))⁹ = 0.
- **Ex. 8** (p.28) : 64 joueurs, tournoi individuel de tennis, le perdant est éliminé. 1) Nombre de parties du a. 1er,
  b. 2ème, c. 3ème tour. 2) Nombre total de parties. 3) Mêmes questions avec 2ⁿ participants, n entier naturel non nul.
- **Ex. 9** (p.28) : au 01/01/2000 un journal compte 12 000 abonnés ; chaque mois 1000 abonnements arrivent à échéance,
  dont 750 renouvelés, et 320 nouveaux sont souscrits. u₁, u₂, …, u₁₂, u₁₃, … nombres d'abonnés aux 01/01/2000,
  01/02/2000, …, 01/12/2000, 01/01/2001, … 1) Calculer u₂ et u₃. 2) a. Montrer que (uₙ) est arithmétique, raison ;
  b. calculer u₁₂ ; c. nombre d'abonnés au 01/12/2006.
- **Ex. 10** (p.29) : village de 3123 habitants en 1995, diminution de 12 % tous les ans ; Pₙ population de l'année n
  (arrondis à l'entier le plus proche). 1) P₁₉₉₅, P₁₉₉₆, P₁₉₉₇. 2) Justifier que (Pₙ) est géométrique, raison.
  3) Calculer P₂₀₀₆. 4) « En quelle année le nombre d'habitants commencera-t-il à diminuer du moins des deux tiers par
  rapport à 1995 ? » 5) Représenter Pₙ de 1995 à 2007.
- **Ex. 11** (p.29) : ABC rectangle en A, AB = AC = a. À droite, triangles rectangles isocèles dont le côté est la moitié
  du précédent (aires aₙ ; a₀ = aire de ABC) ; à gauche, côté double du précédent (aires bₙ). 1) a. a₁ et b₁ en fonction
  de a₀ ; b. nature de (aₙ) et (bₙ). 2) Aₙ = a₀ + a₁ + a₂ + … + aₙ et Bₙ = a₀ + b₁ + b₂ + … + bₙ : calculer si elles existent
  les limites de a. aₙ ; b. bₙ ; c. Aₙ ; d. Bₙ quand n → +∞.
- **Ex. 12** (p.30) : le vieil Ehsene, ses enfants, petits-enfants et arrière-petits-enfants forment, lui compris, un
  groupe de 400 personnes ; chacun a eu le même nombre d'enfants (sauf les arrière-petits-enfants), tous en vie. Combien
  Ehsene a-t-il eu d'enfants ? (« d'après les jeux mathématiques d'Eureka »)
- **Ex. 13** (p.30) : U₁ = 6 ; 3Uₙ₊₁ − 2Uₙ = 3. 1) Calculer U₂, U₃ et U₄ ; vérifier que U n'est ni arithmétique ni
  géométrique. 2) Vₙ = Uₙ − 3 (n ∈ IN*) : a. calculer V₁ puis montrer que 3Vₙ₊₁ − 2Vₙ = 0 ; b. nature de V, puis limites
  de Vₙ et Uₙ.
- **Ex. 14** (p.30) : U₀ = 5, Uₙ₊₁ = (Uₙ + 4)/3. 1) a. Représenter les cinq premiers termes ; b. conjecturer lim Uₙ.
  2) a. Déterminer le réel α pour que (Uₙ₊₁ − α)/(Uₙ − α) soit constant lorsque n varie dans IN ; b. en tirer une suite
  géométrique (Vₙ), raison et premier terme V₀ ; c. limites de Vₙ puis de Uₙ.
- **Ex. 15** (p.30) : U₀ = 6, 3Uₙ₊₁ − 2Uₙ = 3. 1) Calculer U₁, U₂ ; en déduire que (Uₙ) n'est ni arithmétique ni
  géométrique. 2) Représenter les cinq premiers termes. 3) Vₙ = Uₙ + α, α ∈ IR : a. α pour que (Vₙ) soit géométrique ;
  b. Vₙ puis Uₙ en fonction de n ; c. Sₙ = U₀ + … + Uₙ, S'ₙ = V₀ + … + Vₙ : calculer S'ₙ puis Sₙ ; d. limites de Vₙ, Uₙ, S'ₙ, Sₙ.
- **Ex. 16** (p.31) : f affine par morceaux donnée par sa courbe (passe par (−1 ; 0), (0 ; 2), sommet (1 ; 4), (9 ; 0)) et
  Δ : y = x. U₀ = −3/2 et Uₙ₊₁ = f(Uₙ). 1) Représenter les six premiers termes ; conjecturer la limite. 2) Vérifier que
  f(x) = 2x + 2 si x ≤ 1, −(1/2)x + 9/2 si x ≥ 1, puis calculer U₀, …, U₅. 4) [sic, pas de 3)] Vérifier que pour n ≥ 3 on a
  Uₙ₊₁ − 3 = −(1/2)(Uₙ − 3). 5) Avec une suite auxiliaire, exprimer Uₙ en fonction de n puis donner la limite de U.
- **Ex. 17** (p.31) : 1) Écrire a = 1,5023… (23 souligné = période) sous forme fractionnaire (voir TP n°1). 2) a. Vérifier
  que b = 25/22 n'est pas décimal ; b. montrer que b est une somme infinie de nombres décimaux (limite à l'infini de la
  somme des n premiers termes d'une suite dont les termes sont décimaux).
- **Ex. 18** (p.31) : loyer de 1200 D la première année ; augmentation annuelle de 5 % sur la totalité du montant payé
  l'année précédente, plus 100 D de frais d'entretien. 1) Modéliser par une suite récurrente. 2) Salaire de 400 D par mois
  la première année puis + 5 % par an : durée possible du contrat, le loyer ne pouvant dépasser le tiers du salaire ?
  (calculatrice ou tableur).

Réponses recalculées (complément du lecteur) : Ex. 3 n = 15 · Ex. 4 a₁ = 6, a₂ = 14, a₃ = 22 (raison 8) · Ex. 5 q = 3 (q = 1
exclu, réels distincts) · Ex. 6 q = 2/3, U₀ = −1 · Ex. 7 x = −1/4 · Ex. 9 raison 70, 17 810 abonnés au 01/12/2006 · Ex. 12
7 enfants · Ex. 14 α = 2 · Ex. 16 U₀…U₅ = −3/2, −1, 0, 2, 7/2, 11/4, limite 3 · Ex. 18 cinq ans.

### Mathématiques et culture (p.32)

« APERCU HISTORIQUE » : les Grecs (suite des nombres premiers ; Archimède et les suites « croisées » des longueurs de
polygones inscrits et exinscrits) ; Léonard de Pise dit Fibonacci (1175-1240), u₀ = 1, u₁ = 1 et uₙ₊₁ = uₙ + uₙ₋₁
(population de lapins) ; Nicolas Oresme (1320-1382) et Nicolas Chuquet (1445-1500). « AL – KALASADI » : page du manuscrit
« ATTABSIRA ALWADHIHA FI MASAËL ALÂDAD AL-LAÏHA », trouvé à Matmata, texte arabe et traduction de la règle de la somme
des termes d'une suite arithmétique : multiplier la raison par le nombre de termes moins un, ajouter deux fois le premier
terme, multiplier par la moitié du nombre de termes. Exemples : trois nombres, premier 3, raison 2 → 15 ; 3, 6, 9, 12, 15,
18 → 63.

### Vocabulaire et notations officiels

- « suite réelle », « terme général », « notation indicielle », « suite constante », « suite nulle », « raison », « premier
  terme », « somme de termes consécutifs », « suite récurrente », « relation de récurrence », « suite géométrique
  auxiliaire », « tend vers », « n'admet pas de limite », « développement décimal illimité périodique », « intérêt composé ».
- Notations : suite u ou (uₙ) ou (uₙ)ₙ≥ₖ ou (Uₙ)ₙ∈IN ; majuscules et minuscules mélangées pour une même suite ; ensembles
  IN, IN*, IR ; intervalles ]0,1[ ; limite écrite « lim uₙ » avec « n → +∞ » dessous ; repère (O, i⃗, j⃗) ; période d'un
  développement décimal SOULIGNÉE (2,365…) ; milliers « 10.000 » ou « 12 000 ».

### Bornes de scope

- ✅ INCLUS : suite définie à partir d'un rang k ; terme général, somme de p à n et représentation graphique des suites
  arithmétiques et géométriques ; construction sur les axes avec D et Δ : y = x ; limite de qⁿ et d'une suite géométrique
  (théorème admis, quatre cas) ; suites uₙ₊₁ = auₙ + b par suite auxiliaire vₙ = uₙ − α ; limite de sommes géométriques
  (en exercices) ; modélisation (intérêts, population) ; algorithme, programme, tableur.
- ⛔ ABSENT (grep sur les 355 pages) : « suite croissante / décroissante / monotone » (seule la comparaison uₙ < uₙ₊₁
  apparaît) ; « convergente », « divergente » ; suites adjacentes ; théorème d'encadrement pour les suites ; notation Σ.
- ⛔ ABSENT DU CHAPITRE : suite majorée / minorée / bornée (mots au ch. 2 pour les fonctions seulement) ; raisonnement par
  récurrence (il n'apparaît que bien plus loin, p.283 et suivantes) ; limite d'une suite arithmétique ou d'une suite
  quelconque ; opérations sur les limites de suites ; définition de la limite dans l'encadré (la formulation avec ε et A
  n'est que dans les bilans des Act. 5 et 6).

### Écarts constatés

- **p.16, figure « q > 0 »** : elle reproduit la figure « q < 0 » (droite D : y = qx DÉCROISSANTE, Uₙ₊₁ négatif). Erreur
  grave d'illustration : pour q > 0 la droite D monte et les termes gardent le signe de u₀.
- **p.23, « a = 0, u est une suite constante »** : exact seulement à partir du rang 1 (uₙ = b pour n ≥ 1), sauf si u₀ = b.
- **p.8, Act. 3** : « définie sur IR » [sic] → définie sur IN.
- **p.14, Auto-éval. 4** : « bessextile(s) » [sic, bissextile], « tout les quatre ans » [sic], « ne sont bessextiles »
  [sic, « ne sont pas »] ; la règle citée omet l'exception des multiples de 400 (1600 et 2000 sont bissextiles). Nombre
  de 1600 à 2004 inclus : 102 − 3 = 99 (complément du lecteur).
- **p.18, Act. 1** : le « 1) » manque avant « Classer » ; Act. 4 « Monter » [sic, montrer].
- **p.19, Act. 5 3)** : « Uₚ ≤ 0,001 … ⇒ Uₙ < 0,001 » : inégalités large puis stricte, sans conséquence ici.
- **p.21, Auto-éval. 2** : question « d. » [sic, b.] ; indices du tableau à partir de n = 1 (U₁ = π), alors que le cours
  prend u₀ comme premier terme. xₙ (exercice 1) : premier terme −4/(π + 1) si n part de 0, −1 si n part de 1 (non précisé).
- **p.25, TP1** : « n ↦ +∞ » [sic, n → +∞].
- **p.26, 1** : « uₙ+2 » est composé avec un « +2 » réduit ; à lire 0,8·uₙ + 2 (limite 10) et non uₙ₊₂. **2** : la suite est
  nommée v puis u. « Ou note » [sic, On note].
- **p.29, Ex. 10** : « diminuer du moins des deux tiers » [sic, d'au moins deux tiers].
- **p.31, Ex. 16** : numérotation 1), 2), 4), 5).
- **p.32** : « intervenir le nombre » : le symbole (π) manque ; parenthèse non fermée après 1382.

### Notions du chapitre

1. Suite réelle : définition, notation (uₙ), terme général, représentation graphique (p.8–10).
2. Suite arithmétique : raison, terme général uₙ = uₚ + (n − p)r, points alignés (p.10–13).
3. Somme de termes consécutifs d'une suite arithmétique (p.12–14).
4. Suite géométrique : raison, terme général uₙ = qⁿ⁻ᵖuₚ, construction avec D et Δ (p.14–16).
5. Somme de termes d'une suite géométrique (p.16–17).
6. Limite d'une suite géométrique, limite de qⁿ (p.18–21).
7. Suite récurrente uₙ₊₁ = auₙ + b : cas particuliers, suite auxiliaire, limite (p.22–24).
8. Modéliser et programmer : primes, intérêts composés, populations, écriture fractionnaire, tableur (p.24–31).

---

## 2.2 Chapitre 2 — Généralités sur les fonctions numériques à variable réelle (manuel 222371, p.33–58)

**Page de garde (p.33)** — « Généralités Sur Les Fonctions Numériques A Variable Réelle », numéro 2. Plan imprimé :
« I) Fonction numérique à variable réelle · II) Sens de variation d'une fonction · III) Opérations sur les fonctions ·
IV) Comparaison de fonctions et extrema · V) Eléments de symétrie · Travaux pratiques · Avec l'outil informatique ·
Exercices et problèmes · Mathématiques et culture ».

**Plan du chapitre**

- **I. Fonction numérique à variable réelle** (p.34–36) : Activités préliminaires 1–2 (p.34) · Activités de découverte
  3–6 (p.34–35) · L'essentiel du cours (p.35) · Auto évaluation 1–4 (p.36).
- **II. Sens de variation d'une fonction** (p.37–38) : Activité préliminaire 1 (p.37) · Activités de découverte 2–5
  (p.37) · L'essentiel du cours (p.38) · Auto évaluation 1–2 (p.38).
- **III. Opérations sur les fonctions** (p.39–42) : Activités de découverte 1–5 (p.39–40) · L'essentiel du cours
  (p.40–41, deux encadrés) · Auto évaluation 1–4 (p.41–42). Pas d'activités préliminaires.
- **IV. Comparaison de fonctions et extrema** (p.42–46) : Activités préliminaires 1–5 (p.42–43) · L'essentiel du cours
  (p.43–45) · Auto évaluation 1–4 (p.45–46). Pas de rubrique « découverte ».
- **V. Eléments de symétrie** (p.46–48) : Activités préliminaires 1–2 (p.46) · Activités de découverte 3–4 (p.46–47) ·
  L'essentiel du cours (p.47–48) · Auto évaluation 1–2 (p.48).
- **Travaux pratiques** TP1–TP5 (p.49–50) · **Avec l'outil informatique** 1–3 (p.51) · **Exercices et problèmes** 1–24
  (p.52–57) · **Mathématiques et cultures** (p.58).

### Prérequis et activités préliminaires

Pas de rubrique « Prérequis ». Supposés connus : image et antécédent, fonctions affines, trinôme et parabole, hyperbole,
valeur absolue, racine carrée, signe d'un trinôme, symétries axiale et centrale, translation.

### I. Fonction numérique à variable réelle

**Activités préliminaires (p.34)**

- **Act. 1** : 1) cercle (C) de centre fixe O, de rayon variable r : a. dans quel ensemble peut varier r ? b. périmètre p
  en fonction de r ; c. aire du disque en fonction de p. 2) Rectangle quelconque : a. dans quel ensemble peut varier son
  périmètre p ? b. la donnée de p détermine-t-elle son aire ? c. peut-on écrire l'aire comme fonction du périmètre ?
- **Act. 2 — « Principe du levier »** : levier AB d'appui O, masse M suspendue en A, m en B. a. m = 2 kg et M = 20 kg
  fixées, O variable : déterminer à l'équilibre OB en fonction de OA. b. M = 15 kg et OA = 20 cm, m variable : m en
  fonction de OB à l'équilibre.

**Activités de découverte (p.34–35)**

- **Act. 3** (p.34) : f : IR → IR, x ↦ x² − x + 2. Compléter : 1 a pour image … ; 3 est l'antécédent de … ; 7/4 est
  l'image de … ; l'image de 0 est … ; les antécédents de 2 sont … ; le plus petit des réels f(−2) et f(0) est … ; le plus
  grand des réels f(0) et f(2) est …
- **Act. 4** (p.34–35) : 1) f : IR → IR, x ↦ 2x − 5 : a. nature de f ; b. nature de sa courbe ; c. la tracer dans un repère
  cartésien (O, i⃗, j⃗). 2) g(x) = x² − 3x + 5 sur IR : nature de sa courbe ; la tracer dans un repère orthogonal (O, u⃗, v⃗).
- **Act. 5** (p.35) : courbe (C) d'une fonction f définie sur IR (allure cubique : minimum ≈ −4 en −2, f(0) = −1, maximum
  ≈ 2,6 vers x = 2, zéros vers −3,5 ; 0,4 ; 3,4). Lire graphiquement : f(−2), f(1), f(2) ; les antécédents de 0 et de −1 ;
  l'ordre de f(−2), f(0), f(2) ; le signe de f(x) pour x ∈ [1,3] ; le nombre de solutions dans ]−4,3[ de f(x) = 0 ; dans
  ]−4,4[ de f(x) = −4 ; l'ensemble des réels f(x) pour x ∈ [−3,3].
- **Act. 6** (p.35) : ensemble de définition de f : x ↦ 2 ; g : x ↦ −3x + 1 ; h : x ↦ x² − 2x + 5 ;
  u : x ↦ (2x + 1)/(3x − 5) ; v : x ↦ √(2x + 3).

**L'essentiel du cours (p.35) — VERBATIM**

> **Définition 1** — « Soit D une partie de IR. On appelle fonction numérique à variable réelle f de D vers IR, un procédé
> qui à tout réel x de D fait correspondre au plus un réel noté f(x). »
>
> **Remarque** — « Par abus de langage, une fonction numérique à variable réelle est dite, tout simplement, fonction. »
>
> **Définition 2** — « On appelle ensemble de définition d'une fonction f, l'ensemble de tous les réels x pour lesquels
> f(x) existe. »
>
> **Remarque** — « Une fonction est déterminée par son ensemble de définition et l'image de tout réel de cet ensemble. »
>
> **Définition 3** — « Le plan est rapporté à un repère cartésien (O, i⃗, j⃗). Si f est une fonction définie sur un ensemble
> D; l'ensemble (C) des points M(x,f(x)) où x est un élément de D est dit représentation graphique ou courbe
> représentative de la fonction f. (C) = {M(x,f(x)) , x ∈ D}. Ainsi, pour tout point M(x,y) du plan, M ∈ (C) ⇔ (x ∈ D et
> y = f(x)) »

**Auto évaluation (p.36)**

- **1.** Parmi trois courbes, lesquelles sont représentatives d'une fonction ? (fig. 1 : sinusoïde ; fig. 2 : courbe à
  branches de type tangente, asymptotes verticales pointillées ; fig. 3 : boucle ouverte, plusieurs ordonnées pour un x.)
- **2.** Pour trois courbes (fig. 1 : deux branches disjointes ; fig. 2 : arc en boucle ; fig. 3 : ligne brisée en
  zigzag), tracer un repère (O, i⃗, j⃗) tel que la courbe soit celle d'une fonction.
- **3.** Ensemble de définition : a) x + 1 + 1/x ; b) √(1 − x) ; c) (2x − 1)/(x − 1) ; d) (x + 1)/(|x| − 2) ;
  e) √x + √(2 − x) ; f) 1/(|x| + 1) ; g) x/(x + 2) − 1/(x − 2) ; h) (x² + 1)/(x − 3).
- **4.** (cm) Rectangle ABCD, AB = 4, BC = 3 ; M variable sur [AB] privé de A et B ; S aire du disque de centre A et
  tangent à [DM]. 1) Figure. 2) d = AM : définir la fonction f qui à d associe S.

### II. Sens de variation d'une fonction

**Activité préliminaire (p.37)**

- **Act. 1** : 1) comment varie le volume d'un cylindre de base fixe si sa hauteur augmente ? 2) comment varie, en
  fonction du temps, la distance au sol d'un solide en chute libre ? 3) comment varie l'aire d'une plaque rectangulaire si
  son périmètre augmente ?

**Activités de découverte (p.37)**

- **Act. 2** : sur IR, f : x ↦ −6x + 4 et g : x ↦ 3x² − 6x + 4. 1) a. Sens de variation de f et g sur IR ; b. comparer
  f(x) et g(x). 2) Ordonner sans calcul f(−10), g(−20), f(−20) et g(−30).
- **Act. 3** : courbe d'une fonction f définie sur IR (minimum −3 en −1, f(0) = −1, maximum 1 en 1) : en déduire le sens
  de variation de f.
- **Act. 4** : f(x) = (2x − 3)/(x − 1) sur IR − {1} : sens de variation sur ]−∞,1[ et sur ]1,+∞[.
- **Act. 5** : f définie sur un ensemble D ; pour x₁ ≠ x₂ dans D, T = (f(x₂) − f(x₁))/(x₂ − x₁). 1) Montrer que f est
  croissante sur D si et seulement si pour tous x₁ ≠ x₂ de D on a T ≥ 0. 2) Idem : décroissante si et seulement si T ≤ 0.

**L'essentiel du cours (p.38) — VERBATIM**

> **Définitions** — « Soit f une fonction définie sur D. * La fonction f est dite strictement croissante sur D si, pour
> tout x₁ de D et tout x₂ de D tels que x₁ < x₂, on a f(x₁) < f(x₂). * La fonction f est dite strictement décroissante sur
> D si, pour tout x₁ de D et tout x₂ de D tels que x₁ < x₂, on a f(x₁) > f(x₂). * La fonction f est dite croissante sur D
> si, pour tout x₁ de D et tout x₂ de D tels que x₁ ≤ x₂, on a f(x₁) ≤ f(x₂). * La fonction f est dite décroissante sur D
> si, pour tout x₁ de D et tout x₂ de D tels que x₁ ≤ x₂, on a f(x₁) ≥ f(x₂). * La fonction f est dite strictement monotone
> sur D si f est strictement croissante ou strictement décroissante sur D. * La fonction f est dite monotone sur D si f est
> croissante ou décroissante sur D. »
>
> **Taux de variation** — « Soit f une fonction définie sur D. Pour tous réels x₁ et x₂ distincts de D, le réel
> T = (f(x₂) − f(x₁))/(x₂ − x₁) est appelé taux de variation (ou d'accroissement) de f entre x₁ et x₂. »

**Auto évaluation (p.38)**

- **1.** (Q.C.M., « Une réponse ou plus peuvent être valables ») a. f : x ↦ −2x + 3 est : croissante sur IR₊ ; décroissante
  sur IR₋ ; décroissante sur IR ; on ne peut rien dire. b. f : x ↦ −x² + 1 est : décroissante sur IR ; croissante sur IR₋ ;
  croissante sur IR₊ ; on ne peut rien dire.
- **2.** f(t) = t³ − t² + t + 2 sur IR. a. Montrer que pour tous réels x et y :
  f(x) − f(y) = (x − y)[(x + (1/2)y − 1/2)² + (3/4)(y − 1/3)² + 2/3]. b. En déduire que f est strictement croissante sur IR.

### III. Opérations sur les fonctions

**Activités de découverte (p.39–40)**

- **Act. 1** : sur IR − {2}, A(x) = (−x² + 3x − 1)/(x − 2) et B(x) = x − 2. 1) Calculer A(x) + B(x). 2) Vérifier que
  A(x) − B(x) = −2x + 3 + 1/(x − 2). 3) Déterminer f, f(x) = A(x)B(x).
- **Act. 2** : sur IR, F(x) = x² − 3x + 2 et G(x) = x² − 1. 1) Vérifier que F(x) = (x − 1)(x − 2). 2) Pour G(x) ≠ 0,
  H(x) = F(x)/G(x) : simplifier H(x) et donner l'ensemble de définition de H.
- **Act. 3** : 1) tracer dans un repère orthogonal la courbe (C) de f(x) = x² + 2x − 1. 2) t(x) = x² + 2x + 2 : a. tracer
  (C') ; b. écrire t(x) en fonction de f(x) ; c. comment obtenir (C') à partir de (C) ?
- **Act. 4** : 1) recopier la figure ((C₁) droite, (C₂) hyperbole, tangentes en (1 ; 1)). 2) (C₁) : f(x) = −x + 2 ;
  p(x) = −3x + 6 : a. tracer sa courbe ; b. écrire p(x) en fonction de f(x). 3) (C₂) : g(x) = 1/x sur IR* ;
  s(x) = f(x) + g(x) sur IR*, courbe (C₃) : a. allure de (C₃) ; b. la valider à l'aide d'un logiciel.
- **Act. 5** (p.40) : f et g définies sur D, α réel positif ; R(x) = −f(x), S(x) = f(x) + g(x), P(x) = αf(x). 1) Montrer :
  f croissante ⇒ R décroissante ; f décroissante ⇒ R croissante ; f et g croissantes ⇒ S croissante ; f et g décroissantes
  ⇒ S décroissante ; f croissante ⇒ P croissante ; f décroissante ⇒ P décroissante (toujours sur D). 2) Peut-on prévoir le
  sens de variation de S si f est croissante et g décroissante sur D ?

**L'essentiel du cours (p.40–41) — VERBATIM**

> **Somme de deux fonctions** (p.40) — « Si f et g sont deux fonctions définies sur un ensemble de réels D, on définit sur D
> la fonction somme de f et g qu'on note f+g par f+g : D → IR, x ↦ f(x)+g(x). On a alors pour tout x de D,
> (f+g)(x)=f(x)+g(x) »
>
> **Produit d'une fonction par un réel** — « Si f est une fonction définie sur un ensemble D et α un réel, on définit sur D
> la fonction produit de f par le réel α qu'on note αf par αf : D → IR, x ↦ α.f (x). On a alors pour tout x de D,
> (αf) (x)= α.f (x) »
>
> **Produit de deux fonctions** — « Si f et g sont deux fonctions définies sur un ensemble D, on définit sur D la fonction
> produit de f et g qu'on note f×g par f×g : D → IR, x ↦ f(x).g(x). On a alors pour tout x de D, (f×g)(x)=f(x).g(x) »
>
> **Quotient de deux fonctions** — « Si f et g sont deux fonctions définies sur un ensemble D et si de plus pour tout x de D
> on a g(x) ≠ 0, on définit sur D la fonction quotient de f par g qu'on note f/g par f/g : D → IR, x ↦ f(x)/g(x).
> C'est-à-dire : pour tout x de D, (f/g)(x) = f(x)/g(x) »
>
> **Fonctions polynômes** (p.41) — « On appelle fonction polynôme toute fonction P définie sur IR par :
> P(x) = aₙxⁿ+aₙ₋₁xⁿ⁻¹+…+a₀ , où aₙ , aₙ₋₁,…, a₀ sont des réels. Si aₙ ≠ 0, on dit que n est le degré de P. »
>
> **Polynômes particuliers** — « Si n = 1, P est dit fonction binôme. Si n = 2, P est dit fonction trinôme. »
>
> **Fonctions rationnelles** — « On appelle fonction rationnelle toute fonction f de IR vers IR telle que :
> f(x) = u(x)/v(x), où u et v sont des fonctions polynômes. »
>
> **Théorème** — « La somme de deux fonctions croissantes sur un ensemble D est croissante sur cet ensemble. La somme de
> deux fonctions décroissantes sur un ensemble D est décroissante sur cet ensemble. Le produit par un réel positif d'une
> fonction croissante sur un ensemble D est croissante [sic] sur cet ensemble. Le produit par un réel positif d'une fonction
> décroissante sur un ensemble D est décroissante [sic] sur cet ensemble. L'opposé d'une fonction croissante sur un ensemble
> D est décroissante [sic] sur cet ensemble. »

**Auto évaluation (p.41–42)**

- **1.** f(x) = √x et g(x) = √x/(x + 1). 1) Ensembles de définition. 2) Déterminer f + g et f − g. 3) Déterminer f×g et
  tracer sa courbe dans un repère orthogonal (O, i⃗, j⃗).
- **2.** f(x) = (1 − 3x)² − (1 − 3x)(2x − 3) et g(x) = (x − 2)² − (4x − 3)². 1) a. Nature de f et g ; b. les écrire sous
  forme de produits de facteurs du premier degré. 2) h(x) = f(x)/g(x) : [a.] nature de h ; b. ensemble de définition D ;
  c. simplifier h(x) pour x ∈ D.
- **3.** (p.42) 1) Justifier que f(x) = x² + 3x − 5 et g(x) = −1/x + 3 sont strictement croissantes sur ]0,+∞[.
  2) h : x ↦ 1/x − 2x² − 6x + 7 : a. exprimer h(x) en fonction de f(x) et g(x) sur ]0,+∞[ ; b. en déduire que h est
  strictement décroissante sur ]0,+∞[.
- **4.** (p.42) f(x) = (x² − x − 5)/(x − 2) sur IR − {2}. 1) Vérifier que f(x) = x + 1 − 3/(x − 2). 2) a. Sens de variation
  de x ↦ 1/(x − 2) sur ]2,+∞[ ; b. en déduire que f est strictement croissante sur ]2,+∞[.

### IV. Comparaison de fonctions et extrema

**Activités préliminaires (p.42–43)**

- **Act. 1** : 1) sur IR, f(x) = 2x² − x et g(x) = x³ : résoudre dans IR f(x) ≤ g(x). 2) De IR dans IR, f : x ↦ √((x − 1)²),
  g : x ↦ |x − 1|, h : x ↦ x − 1 : vérifier que pour tout réel x, f(x) = g(x) et h(x) ≤ f(x).
- **Act. 2** : courbes (C₁) : y = x² et (C₂) : y = −x − 1. 1) Montrer graphiquement que a. x² + x + 1 = 0 n'a pas de
  solutions dans IR ; b. pour tout réel x, x² > −x − 1. 2) Retrouver ces résultats algébriquement.
- **Act. 3** : f(x) = 4(x + 1)² − (3x − 2)² sur IR, courbe (C) : étudier le signe de f(x), en déduire la position relative
  de (C) par rapport à l'axe des abscisses.
- **Act. 4** (p.43) : f(x) = 2(x − 3)², g(x) = −(x − 2)² et h(x) = (x − 3)³ sur IR. 1) Comparer f(x) et g(x) ; que dire des
  courbes ? 2) Comparer f(x) et h(x) ; que dire des courbes ?
- **Act. 5** (p.43) : courbe d'une fonction f définie sur IR (maximum ≈ 4 en −2, minimum local 0 en 0, maximum local
  ≈ 0,6 en 1). 1) Déterminer graphiquement le réel t tel que pour tout x ∈ IR, f(x) ≤ f(t). 2) Un intervalle ouvert I
  contenant 0 tel que pour tout x ∈ I, f(x) ≥ f(0).

**L'essentiel du cours (p.43–45) — VERBATIM**

> « Soient f et g deux fonctions définies sur D »
>
> **Egalité de fonctions** — « Les fonctions f et g sont dites égales sur D si pour tout x de D, on a f(x) = g(x). On écrit
> f = g sur D. »
>
> **Restriction d'une fonction** — « Soit D' une partie de D. La fonction h définie sur D' par h(x) = f(x) pour tout x de D'
> est appelée restriction de f sur D'. On la note f|D'. On a alors f|D' : D' → IR, x ↦ f(x), autrement f|D' = f sur D' »
> (D' en indice.)
>
> **Comparaison de fonctions** — « • f est dite supérieure à g sur D, si pour tout x de D, on a f(x) ≥ g(x). On écrit f ≥ g
> sur D. • f est dite inférieure à g sur D, si pour tout x de D, on a f(x) ≤ g(x) On écrit f ≤ g sur D. »
>
> **Signe d'une fonction** — « • f est dite positive sur D, si pour tout x de D, on a f(x) ≥ 0 On écrit f ≥ 0 sur D. • f est
> dite négative sur D, si pour tout x de D, on a f(x) ≤ 0 On écrit f ≤ 0 sur D. »
>
> **Illustration graphique** (p.44) — « Les courbes (C) et (C') ci-dessous sont les représentations graphiques respectives de
> deux fonctions f et g dans un repère (O, i⃗, j⃗) du plan. […] On a : • f ≥ g sur ]–∞,2] • f ≤ 0 sur [1,2] • g ≥ 0 sur
> [0,1] ∪ [2,+∞[ » (figure : (C) parabole par (0 ; 2), (1 ; 0), (2 ; 0) ; (C') cubique de zéros 0, 1, 2.)
>
> **Fonction majorée, fonction minorée, fonction bornée.** — « • f est dite majorée sur D s'il existe un réel M tel que pour
> tout x de D, f(x) ≤ M. • f est dite minorée sur D s'il existe un réel m tel que pour tout x de D, f(x) ≥ m. • f est dite
> bornée sur D si elle est à la fois majorée et minorée. »
>
> **Maximums** — « • On dit que f admet un maximum local en x₀ égal à f(x₀) s'il existe un intervalle ouvert I inclus dans D,
> contenant x₀ tel que: pour tout x de I, f(x) ≤ f(x₀). • Si pour tout x de D, f(x) ≤ f(x₀), on dit que f(x₀) est un maximum
> global de f sur D. »
>
> **Minimums** — « • On dit que f admet un minimum local en x₀ égal à f(x₀) s'il existe un intervalle ouvert I inclu [sic]
> dans D, contenant x₀ tel que pour tout x de I, f(x) ≥ f(x₀). • Si pour tout x de D, f(x) ≥ f(x₀), on dit que f(x₀) est un
> minimum global de f sur D. »
>
> **Extremums** — « Un minimum ou un maximum est dit extremum. »
>
> **Illustration graphique** (p.45) — « La courbe (C) ci-dessous est la représentation graphique, dans un repère (O, i⃗, j⃗) du
> plan, d'une fonction f. […] On a: • Tout réel M supérieur à 4 est un majorant de f. • 4 est un maximum global de f. • 1 est
> un maximum local de f. • 0 est un minimum local de f. • f est majorée et non minorée. » (figure : segment croissant jusqu'à
> (−2 ; 4), arc de parabole par (0 ; 0) et (1 ; 1), puis palier à la hauteur 1.)

**Auto évaluation (p.45–46)**

- **1.** Ensembles de définition de f et g ; a-t-on f = g ? a) f(x) = √(x − 1)·√(x − 2), g(x) = √((x − 1)(x − 2)) ;
  b) f(x) = 1/(x − 2) − 1/(x + 2), g(x) = 4/(x² − 4).
- **2.** f(x) = |x² + x − 2|/(x − 1) et g(x) = x + 2. 1) Ensembles de définition. 2) Factoriser A(x) = x² + x − 2 (« on
  remarquera que A(x) = x² − 1 + x − 1 »). 3) Comparer f et g. 4) Comparer leurs restrictions sur ]1,+∞[.
- **3.** Courbe en ligne brisée d'une fonction f définie sur IR (par (−2 ; 5), (−1 ; 2), (2 ; 2), pente −3/2 ensuite, zéro
  vers 3,3). 1) Restrictions de f sur ]−∞,−1], [−1,2] et [2,+∞[. 2) Résoudre graphiquement puis algébriquement f(x) = x − 1.
- **4.** (p.46) Courbe d'une fonction définie sur IR (minimum ≈ −0,7 en −1 ; maximum local ≈ 2 en 1 ; minimum local ≈ 1,5
  en 2 ; zéros vers −1,4 et −0,4) : sens de variation, signe, valeurs approchées des extremums.

### V. Eléments de symétrie

**Activités préliminaires (p.46)**

- **Act. 1** : 1) f(x) = −2x² + 1 sur IR, courbe (C), repère orthogonal (O, i⃗, j⃗) : a. tracer (C), préciser son axe de
  symétrie ; b. vérifier que pour tout x ∈ IR, f(−x) = f(x) ; que peut-on en déduire pour f ? 2) g(x) = 3/x sur IR*, courbe
  (C'), repère orthogonal (O, u⃗, v⃗) : a. tracer (C'), préciser son centre de symétrie ; b. vérifier que pour tout x ∈ IR*,
  g(−x) = −g(x) ; que peut-on en déduire pour g ?
- **Act. 2** : montrer que la courbe d'une fonction paire dans un repère orthogonal est symétrique par rapport à l'axe des
  ordonnées et que celle d'une fonction impaire est symétrique par rapport à l'origine du repère.

**Activités de découverte (p.46–47)**

- **Act. 3** : 1) f(x) = x² + 4x + 1 sur IR : a. paire ? impaire ? b. tracer la parabole (C), axe de symétrie ; c. vérifier
  que pour tout x ∈ IR, f(−4 − x) = f(x). 2) g « définie sur IR » [sic] par g(x) = (2x − 1)/(x − 3), courbe (C') : a. paire ?
  impaire ? b. tracer l'hyperbole (C'), centre de symétrie ; c. vérifier que pour tout x ∈ IR − {3}, (6 − x) ∈ IR − {3} et
  g(6 − x) = 4 − g(x).
- **Act. 4** (p.47) : 1) f définie sur D non vide, (C) sa courbe dans un repère orthogonal, a réel, (Δ) : x = a. Montrer que
  (S_Δ(C) = (C)) ⇔ (pour tout x ∈ D, 2a − x ∈ D et f(2a − x) = f(x)). 2) g définie sur D' non vide, courbe (C'), I(a,b).
  Montrer que (S_I(C') = (C')) ⇔ (pour tout x ∈ D', 2a − x ∈ D' et g(2a − x) = 2b − g(x)).

**L'essentiel du cours (p.47–48) — VERBATIM**

> « f désigne une fonction définie sur une partie non vide D de IR et (C) désigne sa courbe représentative dans un repère
> orthogonal (O, i⃗, j⃗) »
>
> **Fonction paire** — « • La fonction f est dite paire si, pour tout x ∈ D, on a : { – x ∈ D et f(–x) = f(x) } • Si f est
> paire alors (C) est symétrique par rapport à l'axe des ordonnées. »
>
> **Axe de symétrie** — « • Une droite Δ : x = a, (a ∈ IR) est un axe de symétrie de la courbe (C), si S_Δ(C)=(C) (S_Δ étant
> la symétrie axiale d'axe (Δ)) • La droite Δ : x = a est un axe de symétrie de la courbe (C) si et seulement si pour tout
> x ∈ D, on a : { 2a–x ∈ D et f(2a–x) = f(x) } »
>
> **Fonction impaire** (p.48) — « • La fonction f est dite impaire si, pour tout x ∈ D, on a : { – x ∈ D et f(–x) = –f(x) }
> • Si f est impaire alors (C) est symétrique par rapport à l'origine O du repère. »
>
> **Centre de symétrie** — « • Un point I(a,b), (a ∈ IR, b∈IR) est un centre de symétrie de la courbe (C), si S_I(C)=(C)
> (S_I étant la symétrie centrale de centre I.) • La [sic] point I(a,b) est un centre de symétrie de la courbe (C) si et
> seulement si pour tout x ∈ D, on a : { 2a–x ∈D et f(2a–x) = 2b – f(x) } »

**Auto évaluation (p.48)**

- **1.** Ensemble de définition et parité : f : x ↦ 3x − 2 ; g : x ↦ −x² + 3 ; h : x ↦ 3x² − x + 1 ; u : x ↦ −3x³ − x ;
  v : x ↦ 3x⁴ − 2x² + 2 ; w : x ↦ √(x + 3) ; p : x ↦ (x² − 1)/x ; q : x ↦ (x − 2)/(x + 3) ; r : x ↦ (x² + 1)/(x² − 1).
- **2.** Repère orthogonal. a. Ensemble de définition ; le point est-il centre de symétrie ? f : x ↦ (x² − x + 2)/(x − 1),
  J(1,1) ; g : x ↦ (x − 2)/(x + 3), J(−3,1). b. Ensemble de définition ; l'axe est-il axe de symétrie ?
  u : x ↦ (x² + 1)/(x² − 1), axe des ordonnées ; v : x ↦ √(x + 3), Δ : x = −3 ; w : x ↦ |x − 2|, Δ : x = 2 ;
  p : x ↦ (x − 3)² + 1, Δ : x = 3.

### Travaux pratiques (p.49–50)

- **TP1** : ABC rectangle en B, AB = 6, BC = 4,5 ; I sur [AC], AI = 5. M part de A et parcourt le bord ABCA ; x distance
  parcourue. 1) Calculer AC, vérifier 0 ≤ x ≤ 18. 2) a. Calculer IC. b. f fonction qui à x associe IM : déterminer, sans
  expliciter f(x), le sens de variation de f.
- **TP2** : corde de 160 m délimitant avec le bord de la plage un rectangle ABCD de baignade (schéma : bouées A et B au
  large, plage en bas). 1) « On pose AB = x et y la distance de deux points A et B de la plage. » [sic] a. y en fonction de x ;
  b. aire de ABCD en fonction de x. Quelle distance AB rend l'aire maximale ?
- **TP3** : consommation c(v) en l/100 km d'une voiture selon la vitesse moyenne v en km/h, courbe (C) (0 à l'origine,
  maximum ≈ 9,6 vers 40 km/h, minimum ≈ 6 vers 90 km/h, 14 vers 130 km/h). « Quels sont les renseignements utiles qu'on peut
  recueillir à partir de ce graphique ? »
- **TP4** (p.50) : nombre de personnes contaminées n jours après le premier cas, courbe de 0 à 15 jours, maximum 500 au
  10ème jour. 1) Durée de la maladie ? 2) Après combien de jours le plus grand nombre de personnes, et quel nombre ?
- **TP5** (p.50) : trajet A → B → A en 2 h, distance d(t) à la ville A (0 km à t = 0, 100 km à 1 h, 0 km à 2 h, axe de
  symétrie t = 1 h). Expliquer et commenter : « Le parcours de l'automobiliste présente une symétrie dans le temps. »

### Avec l'outil informatique (p.51)

- **1** : f « application de IR vers IR » [sic], f(x) = √(x + 1). Tableur : f(x) pour x = −1 ; −0,7 ; −0,4 ; −0,1 ; 0 ; 0,3 ;
  0,5 ; 0,8 ; 1,1 ; 1,4 ; 1,7 ; 2 ; « 1,3 » [sic, 2,3] ; 2,7 ; 3. Placer les points dans un repère orthogonal ; allure de (C) ;
  la préciser avec un logiciel ; symétrique (C') par rapport à l'axe des abscisses ; conjecture sur la nature de (C) ∪ (C').
- **2** : sur IR*, f(x) = (x² − x − 2)/x et g(x) = f(−x). 1) Tracer (C) avec un logiciel. 2) u = f + g, v = f − g, courbes
  (C₁), (C₂) : a. déterminer u et v ; b. nature de (C₁), la tracer ; c. tracer (C₂) et vérifier qu'elle est symétrique par
  rapport à l'origine. 3) x réel non nul : a. que représente M(x, f(x)) pour M₁(x, u(x)) et M₂(x, v(x)) ? b. le prouver.
- **3** : f(x) = (x² + 2x + 2)/(x + 1) sur IR − {−1}. 1) Tableur : images de −3, −29/10, …, −11/10, −9/10, −8/10, …, 0, 1/10,
  …, 1 ; conjecturer le sens de variation sur [−3,−2], [−2,−1[, ]−1,0], [0,1]. 2) Tracer avec un logiciel et retrouver la
  conjecture. Logiciels cités : « Géogebra, Graphe-Easy, Menumath, Cabri géomètre II, Graphmatica, Géoplan,… »

### Exercices et problèmes (p.52–57)

- **Ex. 1** (p.52) : ensemble de définition : a. x² − x + 2 ; b. f(t) = 2t + 3 + 1/t ; c. f(y) = (y + 1)/(y² − 4) ;
  d. 1 − x + 3/(x² + 1) ; e. √(1 − |x|) ; f. √(x/(x + 1)) ; g. x/(|x − 1| − 1) ; h. (x − 2)/(|x| − a), a ∈ IR₋ ;
  i. f(x) = 1/(x + 2) si x < −2, x² + 1 si x ≥ −2.
- **Ex. 2** (p.52) : f(x) = |2x + 1|/(2|x| + 1). a. Ensemble de définition ; b. f(−4) et f(0) ; c. antécédent de 0 ; d. écrire
  f(x) sans valeur absolue.
- **Ex. 3** (p.52) : repère orthonormé, A(0,4), B(2,2), C(2,0) ; M de (Ox) d'abscisse x ∈ IR − {0,2,4} ; S(x) aire de ABM.
  1) Montrer que les aires du trapèze OABC et des triangles AOM et BCM sont 6, 2|x| et |2 − x|. 2) S(x) suivant que x < 0 ;
  0 ≤ x ≤ 2 ; 2 < x. 3) Représenter S.
- **Ex. 4** (p.52) : f(x) = (x − 1)(x − 3). a. Construire (C), repère orthonormé. b. M ∈ (C) d'abscisse x, N et P ses projetés
  orthogonaux sur (x'x) et (y'y) : aire a(x) du rectangle ONMP ; pour quelles valeurs de x est-elle nulle ?
- **Ex. 5** (p.52) : tableau d'une application affine, x : −5, −2, 1, 4, 7, 10 ; y : −2, 1, 2, 4, 6, 8. Une erreur dans la ligne
  des y : la corriger. Si l'erreur était dans la ligne des x, comment corriger ?
- **Ex. 6** (p.53) : f(x) = x² − 1, g(x) = (x + 1)/(x − 1), h(x) = 2x + 1 : associer à chacune sa courbe ((C) parabole, (C')
  hyperbole, (C'') droite).
- **Ex. 7** (p.53) : repère orthonormé, A(0,2), B(3,4), M d'abscisse x sur [Ox). 1) Aire de ABM pour x = 2 puis x = 4.
  2) L'exprimer en fonction de x. 3) Représenter cette fonction pour x positif.
- **Ex. 8** (p.53) : f(x) = √(1 − x²). 1) Pour quelles valeurs de x est-elle définie ? 2) « Montrer que M(x , y) ∈ (C) si et
  seulement si : −1 ≤ x ≤ 1 ; x² + y² = 1. » [sic, voir Écarts] 3) Représenter f.
- **Ex. 9** (p.53) : parabole (zéros 1 et 3, f(0) = −2, sommet d'abscisse 2). 1) Sens de variation sur [−1,3]. 2) Résoudre
  graphiquement dans [−1,3] f(x) = 0. 3) f(x) ≤ −2 dans [−1,3]. 4) f polynôme du second degré : déterminer f(x).
- **Ex. 10** (p.54) : f définie sur IR, a et b réels, g(x) = f(x + a) + b, courbes (C), (C') : montrer que (C') est l'image de
  (C) par une translation, vecteur à déterminer.
- **Ex. 11** (p.54) : variations : a. f(x) = x(2 − x) sur [1,+∞[ et ]−∞,1] ; b. f(x) = x² − 2/x sur ]0,1].
- **Ex. 12** (p.54) : f croissante sur IR, u(x) = f(x) − f(−x), v(x) = f(−x). a. Vérifier f = u + v. b. Montrer u croissante et
  v décroissante sur IR.
- **Ex. 13** (p.54) : f(x) = |3x| − |2x − 2| + 2 − x : sens de variation, courbe.
- **Ex. 14** (p.54) : 1) g(x) = x² − 2x + 2 : a. A(0,2) et B(3,5) sur la courbe ; b. sens de variation sur ]−∞,1], [1,+∞[ ;
  c. en déduire g(x) ≥ 1. 2) h(x) = (ax − 4)/(x + b), courbe passant par A et B : a. a et b ; b. sens de variation sur
  ]−∞,2[ ; c. représenter g et h ; d. vérifier que A, B et C(1,1) sont les points communs ; e. résoudre graphiquement
  g(x) ≥ h(x).
- **Ex. 15** (p.54) : f(x) = (−1 + √(1 + x²))/x et g(x) = x/2. a. Montrer que pour tout x ∈ IR*, f(x) = x/(1 + √(1 + x²)).
  b. Comparer f et g sur ]0,+∞[ puis sur ]−∞,0[.
- **Ex. 16** (p.55) : courbes (C) (parabole, minimum −1 en 0) et (C') (cubique) de f et g. 1) Points d'intersection ((−1 ; 0)
  et (1 ; 0) sur la figure). 2) Résoudre graphiquement f(x) ≥ g(x).
- **Ex. 17** (p.55) : f majorée, minorée sur I ? a. 2x + 1, I = IR ; b. x², I = IR ; c. 1/(x + 1), I = [0,1] ; d. x + 1/x,
  I = ]−∞,−1] (« On pourra vérifier que f croissante sur I »).
- **Ex. 18** (p.55) : f : x ↦ √x + 9/√x − 2. 1) Ensemble de définition. 2) Montrer que pour tout x ∈ ]0,+∞[, f(x) ≥ √x − 2 ; en
  déduire que f n'est pas majorée. 3) Proposer un minorant de f sur ]0,+∞[.
- **Ex. 19** (p.55) : droite munie d'un repère (O, i⃗), A, B, M d'abscisses −1, 2, x ; f(x) = 3MB − 2MA. 1) f(x) en fonction de x
  (trois intervalles). 2) Représenter f. 3) a. Minimum ; b. nombre de solutions de f(x) = k selon k. 4) f(x) < −2 et
  f(x) ≥ 0. 5) a. Tracer y = x et y = −x ; b. résoudre f(x) = x, f(x) = −x, puis f(x) ≥ x et f(x) < −x.
- **Ex. 20** (p.56) : 1) ensemble de définition puis parité « sans calculer l'image de −x » : f : x ↦ (x + 2)/(x − 3) ;
  g : x ↦ √(2x − √2) ; h : x ↦ −x + 3/(x − 1). 2) Ensemble de définition et parité : u : x ↦ (x³ − x)/(|x| − 2) ;
  v : x ↦ (x² − 1)/(|x| + 1) ; w : x ↦ (x² + x − 1)/(|x| − 1).
- **Ex. 21** (p.56) : 1) f définie sur IR, u(x) = (f(x) + f(−x))/2, v(x) = (f(x) − f(−x))/2 : a. parité de u et v ; b. en déduire
  que f est la somme d'une fonction paire et d'une impaire. 2) f, g définies sur D, λ ∈ IR* : tableau à remplir par « paire »,
  « impaire », « ni paire ni impaire », « on ne peut pas conclure » : lignes (paire, paire), (impaire, impaire), (paire,
  impaire) ; colonnes f + g, f×g, λ×f, |f| (les deux dernières absentes de la 3ème ligne).
- **Ex. 22** (p.56) : 1) centre de symétrie ? x ↦ (x² + 2x − 1)/(x + 1), I(−1,0) ; g : x ↦ (2x − 2)/(x + √3), J(−√3,2). 2) Axe de
  symétrie ? u : x ↦ |x² − 2x + 5|, Δ : x = 2 ; v : x ↦ x² − 2x + 5, Δ : x = 2 ; w : x ↦ 2/(x − π), Δ : x = π ;
  p : x ↦ 2/|x − π|, Δ : x = π. (Ensemble de définition demandé à chaque fois.)
- **Ex. 23** (p.56–57) : repère orthonormé, A(1,2), P de (Ox) d'abscisse x > 1, Q de (Oy) avec A, P, Q alignés, S(x) aire de
  OPQ. 1) Montrer que S(x) = x²/(x − 1). 2) a. Vérifier que S(x) = x + 1 + 1/(x − 1) ; b. sens de variation sur ]1,2] et
  [2,+∞[ ; c. où placer P pour que l'aire soit la plus petite possible ?
- **Ex. 24** (p.57) : rectangle d'aire 4, x l'un de ses côtés. 1) Périmètre P(x), domaine de définition. 2) P(x) augmente sur
  [2,+∞[. 3) P(x) diminue sur ]0,2]. 4) Minimum de P(x) et valeur de x.

Réponses recalculées (complément du lecteur) : Ex. 3 S(x) = |x − 4| · Ex. 5 y = 0 au lieu de 1 (pente 2/3) ; ou x = −1/2 au
lieu de −2 · Ex. 7 aire x + 3 (5 puis 7) · Ex. 9 f(x) = −(2/3)(x − 1)(x − 3) · Ex. 10 vecteur −a i⃗ + b j⃗ · Ex. 13 f(x) = −2x
(x ≤ 0), 4x (0 ≤ x ≤ 1), 4 (x ≥ 1) · Ex. 14 a = 3, b = −2 · Ex. 19 f(x) = 8 − x (x ≤ −1), 4 − 5x (−1 ≤ x ≤ 2), x − 8 (x ≥ 2),
minimum −6 · Ex. 22 u et v : non (axe x = 1), w : non, p : oui · Ex. 23 P(2 ; 0), aire 4 · Ex. 24 minimum 8 en x = 2.

### Mathématiques et culture (p.58, bandeau « Mathématiques et cultures »)

« La notion de fonction à travers l'Histoire » : tables babyloniennes ; Thomas « Bradycardie » [sic] (1290–1349) et Nicole
Oresme (1323–1382), précurseur du repérage graphique (« latitude », « longitude ») ; Descartes, Newton ; Leibniz (1673,
« functio ») ; Jean Bernoulli (1698, 1718 : « On appelle fonction d'une grandeur variable, une quantité qui se compose d'une
certaine manière de cette grandeur et de constantes ») ; Euler (1748, « expression analytique ») ; Lagrange ; puis Cauchy,
Bolzano, Dirichlet, Riemann, Weierstrass, Cantor, Lebesgue.

### Vocabulaire et notations officiels

- « fonction numérique à variable réelle », « ensemble de définition » (jamais « domaine » dans le cours ; « domaine de
  définition » à l'Ex. 24), « image », « antécédent », « représentation graphique ou courbe représentative », « strictement
  croissante / croissante », « monotone », « taux de variation (ou d'accroissement) », « fonction somme, produit, quotient »,
  « fonction polynôme », « degré », « fonction binôme », « fonction trinôme », « fonction rationnelle », « restriction »,
  « majorée, minorée, bornée », « majorant », « minorant » (Ex. 18), « maximum / minimum local, global », « extremum »
  (pluriels imprimés « extrema » en titre, « extremums » en encadré), « paire », « impaire », « axe / centre de symétrie ».
- Notations : f : D → IR, x ↦ f(x) ; IR − {2}, IR*, IR₊, IR₋ ; ]−∞,1[ avec virgule ; (C), (C') ; f+g, αf, f×g, f/g ; f|D' ;
  f ≥ g sur D ; S_Δ, S_I ; I(a,b) ; repères (O, i⃗, j⃗) ou (O, u⃗, v⃗), « cartésien », « orthogonal », « orthonormé ».

### Bornes de scope

- ✅ INCLUS : ensemble de définition (fraction, racine, valeur absolue, morceaux) ; lecture graphique ; monotonie par
  définition et par taux de variation ; opérations et monotonie d'une somme, d'un produit par un réel positif, d'un opposé ;
  égalité, restriction, comparaison, signe ; majorée, minorée, bornée ; extremums locaux et globaux ; parité ; axe x = a et
  centre I(a,b) ; translation de courbe (Act. 3 et Ex. 10).
- ⛔ ABSENT de tout le manuel (grep) : fonction injective, surjective, bijective ; prolongement (le seul « prolong » est dans
  les pages d'avant-propos).
- ⛔ ABSENT DU CHAPITRE : composée de fonctions (non définie) ; fonction réciproque ; tableau de variation (aucun
  tableau imprimé) ; dérivée ; sens de variation d'un produit ou d'un quotient (aucun énoncé) ; fonction périodique ;
  « opposé d'une fonction décroissante » (dans l'Act. 5 mais oublié dans le théorème).

### Écarts constatés

- **p.53, Ex. 8, erreur mathématique** : l'équivalence imprimée oublie y ≥ 0. Énoncé juste : M(x,y) ∈ (C) si et seulement si
  −1 ≤ x ≤ 1, y ≥ 0 et x² + y² = 1 (demi-cercle supérieur).
- **p.46, Act. 3 2)** : g « définie sur IR » [sic] → sur IR − {3} (corrigé de fait en c., p.47).
- **p.51, 1** : √(x + 1) n'est pas une application de IR vers IR : définie sur [−1,+∞[. Tableau : « 1;7 » [sic, 1,7] et
  « 1,3 » entre 2 et 2,7 [sic, 2,3].
- **p.49, TP2** : « y la distance de deux points A et B de la plage » [sic] → distance de A (ou de B) à la plage ; alors
  x + 2y = 160.
- **p.35, Définition 1** : « au plus un réel » : c'est la convention du manuel (f peut ne pas être définie partout sur D).
- **p.41** : « est croissante / décroissante » accordé avec « fonction » au lieu de « le produit », « l'opposé » ; question
  2) sans « a. ». Produit par « un réel positif » : avec un réel nul, la fonction est constante (croissante au sens large).
- **p.38, Auto-éval. 1** : « peuvent être valables » [sic]. **p.44** « inclu » [sic]. **p.48** « La point » [sic].
  **p.54** « le point A, B et C » [sic]. **p.53** « 4 Sachant » sans parenthèse.
- **p.56, Ex. 22 1)** : la première fonction n'a pas de nom.
- **p.58** : « Bradycardie » → Bradwardine ; « lettre grecque j » → φ (police perdue).
- Les lectures graphiques précédées de ≈ sont des lectures du lecteur sur l'image, non des données imprimées.

### Notions du chapitre

1. Fonction, ensemble de définition, courbe représentative, lecture graphique (p.34–36).
2. Sens de variation : définitions, taux de variation (p.37–38).
3. Opérations sur les fonctions ; fonctions polynômes et rationnelles (p.39–41).
4. Sens de variation d'une somme, d'un produit par un réel, d'un opposé (p.40–42).
5. Égalité, restriction, comparaison et signe de fonctions (p.42–45).
6. Fonction majorée, minorée, bornée ; extremums locaux et globaux (p.43–46).
7. Parité : fonction paire, fonction impaire (p.46–48).
8. Axe et centre de symétrie d'une courbe (p.46–48).

---

## 2.3 Chapitre 3 — Limites, continuité, branches infinies (manuel 222371, p.59–86)

**Page de garde (p.59)** — « Limites, Continuité, Branches Infinies », numéro 3. Plan imprimé : « I) Limite finie d'une
fonction en un point · II) Continuité · III) Limites infinies, limites à l'infini · IV) Branches infinies · Avec l'outil
informatique · Travaux pratiques · Exercices et problèmes · Mathématiques et culture ».

**Plan du chapitre**

- **I. Limite finie d'une fonction en un point** (p.60–63) : Activités préliminaires 1–2 (p.60) · Activités de découverte
  3–5 (p.60–61) · L'essentiel du cours (p.62–63) · Auto évaluation 1–3 (p.63).
- **II. Continuité** (p.63–68) : Activités de découverte 1–6 (p.63–65) · L'essentiel du cours (p.65–66) · Auto évaluation
  1–4 (p.66–68, dont la fonction partie entière).
- **III) Limites infinies, limites à l'infini** (p.68–73) : Activités de découverte 1–8 (p.68–71) · L'essentiel du cours
  (p.71–72) · Auto évaluation 1–2 (p.73).
- **IV) Branches infinies** (p.73–78) : Activités de découverte 1–6 (p.73–76) · L'essentiel du cours (p.77–78) · Auto
  évaluation 1–2 (p.78).
- **Travaux pratiques** un TP (p.79) · **Avec l'outil informatique** 1–2 (p.80) · **Exercices et problèmes** 1–21
  (p.81–85) · **Mathématiques et culture** (p.86).

### Prérequis et activités préliminaires

Pas de rubrique « Prérequis ». Seule la partie I a des « Activités préliminaires » (intervalle ouvert de centre et de rayon
donnés ; fonction avec valeur absolue bornée et monotone). Supposés connus : ch. 2 (ensemble de définition, courbe,
restriction, polynômes, fonctions rationnelles), distance d'un point à une droite des axes, coefficient directeur.

### I. Limite finie d'une fonction en un point

**Activités préliminaires (p.60)**

- **Act. 1** : 1) a. Intervalle ouvert de centre 2 et de rayon 0,1 ; b. de centre −5 et de rayon 0,02. 2) Centre et rayon de
  ]1,2[, ]0,4[, ]−1,1[ et ]−3,−2[.
- **Act. 2** : f définie sur [−2,1[∪]1,2] par f(x) = (x − 1)²/|x − 1|. 1) a. f(x) sans valeur absolue ; b. montrer que f est
  bornée. 2) f strictement monotone sur [−2,1[ et sur ]1,2]. 3) Construire la courbe (repère orthogonal). 4) À l'aide de la
  courbe, un intervalle I centré en 1 tel que pour tout x ∈ I, f(x) ∈ ]−0.2,0.2[.

**Activités de découverte (p.60–61)**

- **Act. 3** (p.60) : courbe (C) d'une fonction f définie sur IR − {2} (point ouvert en (2 ; 3), maximum 4 en 1, f(−1) = 0,
  f(0) = 3). 1) Représenter l'intervalle ouvert J de centre 3 et de rayon 1/2 sur l'axe des ordonnées, puis un intervalle
  ouvert I de centre 2 tel que pour tout x ∈ I, f(x) ∈ J. 2) Est-ce possible pour J de rayon plus petit ? 3) Vérifier que f(x)
  se rapproche de 3 lorsque x se rapproche de 2. Bilan imprimé : « On dit que la limite de f(x) lorsque x tend vers 2 est
  égale 3 [sic] et on écrit lim x→2 f(x) = 3. »
- **Act. 4** (p.61) : sur IR − {3}, f(x) = x − 2 si x < 3, −x + 4 si x > 3. a. Tableau pour x = 2,8 ; 2,9 ; 2,98 ; 2,99 ;
  3,01 ; 3,02 ; 3,1 ; 3,2. b. Vérifier que f(x) se rapproche de 1 quand x se rapproche de 3 ; donner lim x→3 f(x). c. Tracer
  la courbe. d. J ouvert de centre 1 et de rayon 1/2 : trouver graphiquement I ouvert de centre 3 tel que pour tout x ∈ I,
  f(x) ∈ J.
- **Act. 5** (p.61) : sur IR − {1}, f(x) = −x + 1 si x < 1, x − 2 si x > 1 (courbe donnée). 1) Conjecture graphique quand x
  s'approche de 1. 2) a. Tableau pour x = 0,6 ; 0,7 ; 0,8 ; 0,9 ; 0,99 ; 1,01 ; 1,1 ; 1,2 ; 1,3 ; 1,4 ; b. existe-t-il un réel
  L tel que f(x) se rapproche de L quand x se rapproche de 1 en restant inférieur à 1 ? c. un réel L' pour x supérieur à 1 ?
  3) a. J ouvert de centre 0 : trouver I de la forme ]a,1[ avec f(x) ∈ J ; b. K ouvert de centre −1 : trouver H de la forme
  ]1,b[ avec f(x) ∈ K. Bilan imprimé : « On dit que f(x) tend vers L lorsque x tend vers 1 par valeurs inférieures et f(x) tend
  vers L' lorsque x tend vers 1 par valeurs supérieures. Et on dit que la limite à gauche de f en 1 est égale à L et que la
  limite à droite de f en 1 est égale à L' et on note lim x→1⁻ f(x) = L et lim x→1⁺ f(x) = L' . »

**L'essentiel du cours (p.62–63) — VERBATIM**

> **Limite finie en un réel** — « Soient x₀ et L deux réels, f une fonction définie sur intervalle ouvert contenant x₀. (sauf
> peut-être en x₀) La fonction f a pour limite le réel L lorsque x tend vers x₀, si pour tout intervalle ouvert J contenant L,
> il existe un intervalle ouvert I contenant x₀ tel que si x ∈ I-{x₀}, f(x) ∈ J. On note lim x→x₀ f(x) = L ou encore
> lim x₀ f = L »
>
> « Si une fonction f a pour limite un réel en un point x₀, cette limite est unique. »
>
> **Limite à gauche** — « Soient x₀ et L deux réels et f une fonction définie sur intervalle ouvert de la forme ]a, x₀[. La
> fonction f a pour limite à gauche en x₀ le réel L si pour tout intervalle ouvert J contenant L, il existe un réel α (α < x₀)
> tel que si x ∈ ]α, x₀[, f(x) ∈ J. On note lim x→x₀⁻ f(x) = L ou encore lim x₀⁻ f = L (Lorsque x se rapproche de x₀ en restant
> inférieur à x₀, f(x) se rapproche de L) »
>
> **Limite à droite** — « Soient x₀ et L deux réels et f une fonction définie sur intervalle ouvert de la forme ]x₀,b[. La
> fonction f a pour limite à droite en x₀ le réel L si pour tout intervalle ouvert J contenant L, il existe un réel α (α > x₀)
> tel que si x ∈ ]x₀,α[, f(x) ∈ J. On note lim x→x₀⁺ f(x) = L ou encore lim x₀⁺ f = L (Lorsque x se rapproche de x₀ en restant
> supérieur à x₀, f(x) se rapproche de L) »
>
> **Théorème** (p.63) — « Soient x₀ et L deux réels. Une fonction f a pour limite L en x₀ si et seulement si sa limite à
> gauche et sa limite à droite en x₀ sont égales à L. On a alors lim x→x₀ f(x) = L ⇔ lim x→x₀⁻ f (x) = [lim] x→x₀⁺ f(x) = L »
> (le second « lim » manque à l'impression.)

**Auto évaluation (p.63)**

- **1.** Sur IR − {1}, f(x) = −2 si x < 1, x − 3 si x > 1 : déterminer lim x→1 f(x).
- **2.** f : IR → IR, x ↦ |x|/x. a. Limites à gauche et à droite en 0, si elles existent ; b. f a-t-elle une limite en 0 ?
- **3.** Sur IR, f(x) = x − 1 si x < −2, x² + x − 3 si x ≥ −2. a. Construire la courbe (repère orthogonal) ; b. déterminer, si
  elles existent, lim x→−2⁺ f(x) et lim x→−2⁻ f(x).

### II. Continuité

**Activités de découverte (p.63–65)**

- **Act. 1** (p.63) : f(x) = 2x² − x − 3 sur IR. Tableau (calculatrice ou Excel) pour x = 1,90 ; 1,95 ; 1,96 ; 1,97 ; 1,98 ;
  1,99 ; 1,999 ; 2,001 ; 2,01 ; 2,02 ; 2,03 ; 2,04 ; 2,05 ; 2,1. 1) De quel réel L se rapproche f(x) quand x se rapproche de 2 ?
  2) Vérifier lim x→2 f(x) = f(2). « On dit que f est continue au point 2. »
- **Act. 2** (p.64) : courbe d'une fonction définie sur IR (parabole par (0 ; 0), (1 ; −1), (2 ; 0), (3 ; 3)). a. J ouvert de
  centre f(3) : trouver I ouvert de centre 3 tel que pour tout x ∈ I, f(x) ∈ J ; b. en déduire que f est continue au point 3.
- **Act. 3** (p.64) : f : IR → IR, x ↦ −2x + 3. 1) Vérifier que (D) est sa représentation. 2) a. Vérifier que si
  x ∈ ]2 − 10⁻³, 2 + 10⁻³[ alors f(x) ∈ ]−1 − 10⁻², −1 + 10⁻²[ ; b. vérifier graphiquement lim x→2 f(x) = f(2) ; c. conclure.
- **Act. 4** (p.64) : 1) f(x) = −x² + x − 2 sur IR : a. tracer (C) ; b. vérifier graphiquement lim x→−1 f(x) = f(−1).
  2) Choisir un trinôme du second degré g et un réel x₀ : a. nature de sa courbe ; b. vérifier graphiquement que g est
  continue en x₀.
- **Act. 5** (p.64–65) : f(x) = x − 1 et g(x) = x + 2 sur IR. 1) Vérifier que f et g sont continues en −3. 2) De même
  s = f + g, u = 7f et p = f×g. 3) q(x) = (x − 1)/(x + 2) sur IR − {−2} : a. tracer sa courbe ; b. vérifier graphiquement que
  f/g est continue en −3.
- **Act. 6** (p.65) : f(x) = −3x² + 6x − 1 sur IR. 1) Tracer la courbe. 2) Déterminer I = {f(x), x ∈ ]−∞,−1[},
  J = {f(x), x ∈ [−1,2]} et K = {f(x), x ≥ 3}. 3) Choisir un intervalle et déterminer son image ; que conjecturer sur l'image
  d'un intervalle par une fonction continue ?

**L'essentiel du cours (p.65–66) — VERBATIM**

> **Continuité en un point — Définitions** (p.65) — « Soit x₀ un réel et f une fonction définie sur intervalle ouvert contenant
> x₀. La fonction f est dite continue en x₀, si pour tout intervalle ouvert J contenant f(x₀), il existe un intervalle ouvert I
> contenant x₀ tel que si x ∈ I, f(x) ∈ J. Si f est définie sur un intervalle ouvert contenant x₀, On a : f est continue en x₀
> si et seulement si lim x→x₀ f(x) = f(x₀) »
>
> « • Une fonction f définie sur un intervalle de la forme ]a, x₀] (a < x₀) est dite continue à gauche en x₀ si,
> lim x→x₀⁻ f(x) = f(x₀). Une fonction f définie sur un intervalle de la forme [x₀, b[ (b>x₀) est dite continue à droite en x₀
> si, lim x→x₀⁺ f(x) = f(x₀) • Une fonction qui n'est pas continue en un point est dite discontinue en ce point. »
>
> **Conséquences** (p.65–66) — « • Une fonction f est continue en un point si et seulement si elle est continue à gauche et
> continue à droite en ce point. • Une fonction non définie en un point est discontinue en ce point. »
>
> **b. Opérations sur les fonctions continues en un point** (p.66) — « Soient x₀ et α deux réels et f et g deux fonctions
> continues en x₀. • Les fonctions f + g, αf et f × g sont continues en x₀. • Si de plus g(x₀) est différent de 0 alors la
> fonction f/g est continue en x₀. • La fonction | f | est continue en x₀ • Si de plus f(x₀) ≥ 0 alors la fonction √f est
> continue en x₀ » (condition insuffisante, voir Écarts.)
>
> **Continuité sur un intervalle — Définitions** (p.66) — « • Une fonction est dite continue sur un intervalle ouvert si elle
> est continue en tout point de cet intervalle. • Une fonction est dite continue sur un intervalle [a,b[ si elle est continue
> sur ]a,b[ et continue à droite en a. • Une fonction est dite continue sur un intervalle ]a,b] si elle est continue sur ]a,b[
> et continue à gauche en b. • Une fonction est dite continue sur un intervalle [a,b] si elle est continue sur ]a,b[, continue
> à droite en a et continue à gauche en b. »
>
> **Conséquences** — « • Les fonctions polynômes sont continues sur IR • Les fonctions rationnelles sont continues sur tout
> intervalle où elles sont définies. »
>
> **Théorème** — « L'image par une fonction continue d'un intervalle est un intervalle. »

**Auto évaluation (p.66–68)**

- **1.** 1) Continues en 1 ? a. x ↦ 2/(x + 1) ; b. x ↦ 2/(x − 1) ; c. x ↦ (5x − 5)/(x² + 3x − 4) si x ≠ 1, 1 si x = 1 ;
  d. x ↦ 2x² − x + 1 si x < 1, −3x + 5 si x ≥ 1 ; e. x ↦ 2x − 5 si x < 1, −3x + 6 si x ≥ 1. 2) Définir sur IR deux fonctions
  égales sur IR*, l'une continue en 0, l'autre discontinue en 0.
- **2.** (p.67) Tracer la courbe d'une fonction f : continue sur IR − {−2,3} ; continue à gauche en −2 ; discontinue à droite en
  −2 ; discontinue à gauche en 3 ; discontinue à droite en 3.
- **3.** (p.67) (C₁) de f (parabole : 3 en 0, zéros 1 et 3, minimum −1 en 2) et (C₂) de g (cubique : 3 en 0, zéro 3, 4,4 environ en
  2). F(x) = g(x) si x < 0, f(x) si 0 ≤ x ≤ 2, g(x) si x > 2. 1) Tracer la courbe de F. 2) Étudier graphiquement la
  continuité de F sur IR.
- **4.** « (La fonction partie entière) » (p.67–68) : « Pour tout réel x, l'unique entier relatif n vérifiant n ≤ x < n +1 est
  la partie entière de x; on le note E(x). La fonction E : IR → ℤ, x ↦ E(x) est la fonction partie entière. » 1) Tracer la
  courbe de la restriction de E à [−2,4]. 2) n entier relatif, −2 < n < 4 : vérifier lim x→n⁻ E(x) = n − 1 et
  lim x→n⁺ E(x) = n ; E admet-elle une limite en n ? continuité à droite et à gauche en n. 3) a. x₀ réel non entier de ]−2,4[ :
  vérifier lim x→x₀ E(x) = E(x₀) ; b. conclure.

### III. Limites infinies, limites à l'infini

**Activités de découverte (p.68–71)**

- **Act. 1** (p.68) : courbe de f(x) = 1/x sur IR*. a. Que dire de 1/x lorsque x tend vers 0 par valeurs supérieures ? b. par
  valeurs inférieures ? c. de quelle valeur se rapproche 1/x lorsque |x| devient de plus en plus grand ? Bilan imprimé :
  « 1/x tend vers +∞ lorsque x tend vers 0 par valeurs supérieures (ou par valeurs positives dans ce cas) et on note
  lim x→0⁺ (1/x) = +∞ » ; de même lim x→0⁻ (1/x) = −∞, lim x→+∞ (1/x) = 0, lim x→−∞ (1/x) = 0.
- **Act. 2** (p.68–69) : 1) tableaux de √x et 1/√x pour x = 10⁴, 10⁸, 10¹⁶, 10³⁰, et de 1/√x pour x = 10⁻⁴, 10⁻⁸, 10⁻¹⁶,
  10⁻³⁰. [2)] a. Que dire de √x quand x devient de plus en plus grand ? b. De quelle valeur se rapproche 1/√x ? c. Que dire de
  1/√x quand x se rapproche de 0 ? 3) Conjecturer lim x→+∞ √x, lim x→+∞ 1/√x et lim x→0⁺ 1/√x.
- **Act. 3** (p.69) : 1) a. représenter u(x) = 2x + 3 et v(x) = −3x + 5 ; b. lire leurs limites en +∞ et −∞. 2) F(x) = ax + b :
  limites en +∞ et −∞ suivant le signe de a. 3) f(x) = x² − 4x + 1 et g(x) = −3x² + 6x − 1 : b. lire leurs limites en +∞ et
  −∞. 4) G(x) = ax² + bx + c, a ≠ 0 : limites en +∞ et −∞ suivant le signe de a.
- **Act. 4** (p.69) : 1) f(x) = x + 1, g(x) = x² + x, h(x) = −x + 1, k(x) = −x² + 2x + 2 : calculer (f+g)(x) et (h+k)(x).
  2) Vérifier qu'en +∞ : a. lim f = +∞, lim g = +∞ et lim (f+g) = +∞ ; b. lim h = −∞, lim k = −∞ et lim (h+k) = −∞. 3) x₀ réel,
  +∞ ou −∞ ; prévoir lim (u+v) dans les cas (lim u, lim v) = (L, L'), (L, +∞), (L, −∞), (+∞, +∞), (−∞, −∞).
- **Act. 5** (p.70) : 1) u(x) = 3x + 3, v(x) = −2x + 5 : limites de u, v et uv en +∞ (a.) puis en −∞ (b.). 2) Prévoir lim (uv)
  pour (L, L'), (L > 0, +∞), (L < 0, +∞), (+∞, +∞), (−∞, −∞), (+∞, −∞).
- **Act. 6** (p.70) : prévoir lim (1/u) pour lim u = L ≠ 0, 0⁺, 0⁻, +∞, −∞ ; et lim (u/v) pour (L, L' ≠ 0), (L ≥ 0, +∞),
  (L ≤ 0, +∞), (+∞, L ≥ 0), (+∞, L ≤ 0).
- **Act. 7** (p.70–71) : u(x) = 2x³ − x² + 3x + 1, v(x) = (x² + x + 1)/(x + 1), w(x) = (x² + x − 2)/(x − 1),
  q(x) = ((x + 1)/(x − 2))·(2/x − x/2). 1) Peut-on déterminer avec les résultats précédents lim x→+∞ u(x), lim x→+∞ v(x),
  lim x→1 w(x) et lim x→2 q(x) ? 2) a. Vérifier que pour x ∈ IR*, u(x) = 2x³(1 − 1/(2x) + 3/(2x²) + 1/(2x³)) ; en déduire
  lim x→+∞ u(x). « On montre de façon analogue que la limite en +∞ (en –∞) d'une fonction polynôme est égale à la limite en +∞
  (en –∞) de son monôme du plus haut degré. » b. (p.71) Vérifier que v(x) = x²(1 + 1/x + 1/x²)/(x(1 + 1/x)), en déduire
  « lim x→+∞ w(x) » [sic, v]. Énoncé analogue pour une fonction rationnelle (quotient des monômes du plus haut degré).
  c. Vérifier que pour x ∈ IR − {1}, w(x) = (x − 1)(x + 2)/(x − 1), en déduire lim x→1 w(x). d. Vérifier que pour
  x ∈ IR − {0,2}, q(x) = ((x + 1)/(x − 2))·((2 − x)(2 + x)/(2x)), en déduire lim x→2 q(x).
- **Act. 8** (p.71) : tableau à conjecturer : lim |f| pour lim f = L, +∞, −∞ ; et, « Si f est positive sur un intervalle ouvert
  contenant x₀ », lim √f dans les mêmes cas.

**L'essentiel du cours (p.71–72) — VERBATIM**

> **Limites de fonctions usuelles** (p.71) — « lim x→0⁺ (1/x) = +∞ • lim x→0⁻ (1/x) = – ∞ • lim x→+∞ (1/x) = 0 •
> lim x→−∞ (1/x) = 0 • lim x→+∞ (√x) = + ∞ • lim x→+∞ (1/√x) = 0 • lim x→0⁺ (1/√x) = +∞ »
>
> **Opérations sur les limites** — « Soient f et g deux fonctions définies sur un ensemble D et a un réel non nul. x₀ désignant
> un réel, + ∞ ou – ∞ . On a : » (tableau ci-dessous, p.72)

| lim f (x₀) | lim g (x₀) | lim (f+g) | lim (af) | lim (f×g) | lim (f/g) |
|---|---|---|---|---|---|
| L | L' ≠ 0 | L + L' | aL | L × L' | L/L' |
| L ≠ 0 | 0 | L | aL | 0 | +∞ ou −∞ |
| 0 | 0 | 0 | 0 | 0 | ■ |
| +∞ | L' ≠ 0 | +∞ | +∞ ou −∞ | +∞ ou −∞ | +∞ ou −∞ |
| +∞ | 0 | +∞ | +∞ ou −∞ | ■ | +∞ ou −∞ |
| L ≠ 0 | −∞ | −∞ | aL | +∞ ou −∞ | 0 |
| +∞ | +∞ | +∞ | ∞ | +∞ | ■ |
| −∞ | −∞ | −∞ | ∞ | +∞ | ■ |
| +∞ | −∞ | ■ | ∞ | −∞ | ■ |

(■ = case bleu foncé VIDE dans le manuel, sans légende : le cas où l'on ne peut pas conclure directement.)

| lim f (x₀) | L | +∞ | −∞ |
|---|---|---|---|
| lim \|f\| | \|L\| | +∞ | +∞ |
| lim √f, « Si f est positive lorsque x tend vers x₀ » | √L | +∞ | (vide) |

> (p.72) « • La limite en +∞ ( respectivement en -∞) d'une fonction polynôme est égale à la limite en +∞ ( respectivement en
> -∞) de son monôme du plus haut degré. • La limite en +∞ ( respectivement en -∞) d'une fonction rationnelle est égale à la
> limite en +∞ ( respectivement en -∞) du quotient du monôme du plus haut degré du numérateur sur le monôme du plus haut degré
> du dénominateur. »

**Auto évaluation (p.73)**

- **1.** Limites aux bornes de l'ensemble de définition : 2x − 1000 ; −5x + 1000 ; 7x² − 2x + 11 ; −3x² + 4x + 3 ;
  x³ − 2x + 5 ; x⁵ + x⁴ − x³ − 2x + 5 ; x³ − 2|x| − 1 ; x² + 1/x.
- **2.** Limites, si elles existent : (x² + 2x + 1)/(x + 1) en −1 ; (x² − 2x + 1)/(x − 1) en 1 ; |x − 1|/(x² − 2x + 1) en 1 ;
  (2x + 1)/(x − 1) en 1 ; (x² + 2x + 1)/(x + 1) en +∞ ; (2x² + 1)/(x² − 1) en +∞ ; (1/x)(x² − 1/x) en +∞ ;
  √(x + 1) − √x en +∞ ; |x| − x² en +∞.

### IV. Branches infinies

**Activités de découverte (p.73–76)**

- **Act. 1** (p.73) : courbes (C₁), (C₂), (C₃) de f, g, h définies sur IR, IR et ]−2,+∞[. 1) On donne lim −∞ f = +∞,
  lim +∞ f = +∞, lim −∞ g = −6, lim +∞ g = −6, lim −2⁺ h = −∞ et lim +∞ h = 2. Vérifier qu'on ne peut achever le traçage d'aucune
  de ces courbes. « On dit que chacune de ces courbes admet des branches infinies. »
- **Act. 2** (p.74) : f(x) = (x + 1)/(x − 2) sur IR − {2}, repère orthonormé. 1) a. lim −∞ f, lim +∞ f, lim 2⁻ f, lim 2⁺ f ;
  b. vérifier que (C) admet quatre branches infinies. 2) a. Tracer Δ : x = 2 et Δ' : y = 1 ; b. tracer (C). 3) M(x, f(x)), A et
  B ses projetés orthogonaux sur Δ et Δ' : b. AM et BM en fonction de x ; c. limites de AM en 2⁻ et 2⁺, de BM en −∞ et +∞ ;
  d. interpréter. « (On dit que Δ est une asymptote verticale de la courbe (C) et que Δ' est une asymptote horizontale de cette
  courbe). »
- **Act. 3** (p.74–75) : f(x) = (x² + 1)/(x − 1) sur IR − {1}. a. Montrer que f(x) = x + 1 + 2/(x − 1). b. lim 1⁻ f, lim 1⁺ f,
  lim x→+∞ (f(x) − (x+1)), lim x→−∞ (f(x) − (x+1)). c. Interpréter. « (On dit que la droite Δ : y = x + 1 est une asymptote
  oblique de la courbe (C)). »
- **Act. 4** (p.75) : f(x) = x² − (3/2)x − 1 sur IR. 1) Limites en −∞ et +∞ ; asymptotes verticales ou horizontales ? 2) a. a et b
  réels : limites de f(x) − (ax + b) en +∞ et −∞ ; b. asymptotes obliques ? 3) M(x, f(x)), x ≠ 0 : a. vérifier que le
  coefficient directeur de (OM) est f(x)/x ; b. montrer que lim x→+∞ f(x)/x et lim x→−∞ f(x)/x sont infinies. « On dit que la
  courbe (C) admet deux branches paraboliques de direction celle de l'axe des ordonnées l'une au voisinage de – ∞ et l'autre au
  voisinage de +∞. »
- **Act. 5** (p.76) : f « définie sur IR » [sic] par f(x) = √x. [1)] Limite en +∞ ; asymptotes verticales ou horizontales ?
  2) x ≠ 0, M(x, f(x)) : a. coefficient directeur de (OM) ; b. montrer lim x→+∞ f(x)/x = 0. « [On] dit que la courbe (C) admet
  une branche parabolique de direction celle de l'axe des abscisses au voisinage de +∞. »
- **Act. 6** (p.76) : courbe d'une fonction définie sur IR (plonge depuis +∞ à gauche, minimum ≈ −1,8 vers −1,5, puis croissance
  lente à droite) : vérifier que (C) admet deux branches paraboliques et donner leurs directions.

**L'essentiel du cours (p.77–78) — VERBATIM**

> « Soit f une fonction définie sur un ensemble non vide de réels D et (C) sa courbe représentative dans un repère orthogonal. »
>
> **Branches infinies** — « Lorsque D contient un intervalle de la forme ]a,+∞[ ou un intervalle de la forme ]- ∞,b[ ou lorsque
> la limite à gauche ou la limite à droite de f en un réel x₀ est infinie, on dit que la courbe (C) admet une branche infinie. »
>
> **Asymptote verticale** — « Lorsque la limite à gauche ou la limite à droite de la fonction f en un réel x₀ est infinie, on dit
> que la droite Δ d'équation x = x₀ est une asymptote verticale de la courbe (C). »
>
> **Asymptote horizontale** — « Lorsque la limite de la fonction f en +∞ ou en –∞ est un réel L, on dit que la droite Δ
> d'équation y = L est une asymptote horizontale de la courbe (C). »
>
> **Asymptote oblique** — « Lorsque pour un réel non nul a et un réel b, la limite de (f(x)-(ax+b)) en +∞ ou en –∞ est nulle, on
> dit que la droite Δ d'équation y = ax+b est une asymptote oblique de la courbe (C). »
>
> **Branche parabolique de direction (y'Oy)** — « Lorsque la limite de f en+∞ (resp. –∞ )est infinie et lim x→+∞ f(x)/x
> (resp. lim x→−∞ f(x)/x) est infinie, on dit que la courbe (C) admet une branche parabolique de direction celle de l'axe des
> ordonnées au voisinage de +∞ (resp. –∞ ) »
>
> **Branche parabolique de direction (x'Ox)** (p.78) — « Lorsque la limite de f en +∞ (resp. –∞) est infinie et
> lim x→+∞ f(x)/x (resp. lim x→−∞ f(x)/x) est nulle. on dit que la courbe (C) admet une branche parabolique de direction celle de
> l'axe des abscisses au voisinage de +∞ (resp. – ∞). »

**Auto évaluation (p.78)**

- **1.** Reprendre (C₁), (C₂), (C₃) de « l'activité préliminaire n°1 » [sic, activité de découverte 1, p.73] : asymptotes verticales ou horizontales, branches paraboliques ?
- **2.** Branches infinies : 1) f(x) = (3x − 3)/(x − 2) sur IR − {2} ; 2) f(x) = (x² − 3)/(x + 2) sur IR − {−2} (« On écrira f(x)
  sous la forme ax + b + c/(x + 2) ») ; 3) ensemble de définition et branches infinies de f(x) = x³ − x² + 1 et
  g(x) = √(x + 2).

### Travaux pratiques (p.79)

- **TP** : jardin arrosé deux fois par semaine. Premier arrosage, une heure, fonction f : segment (C) de (0 ; 0) à
  (60 mn ; 150 l). Deuxième arrosage, trois heures, fonction g dont une partie de la courbe (C') est en escalier : 0,1 l sur les
  5 premières secondes, puis + 0,1 l toutes les 5 s (0,2 à partir de 5 s, …, 1,3 à partir de 60 s). 1) a. Ensembles de définition
  de f et g ; b. expliciter f(x) et g(x). 2) Décrire les deux modalités d'arrosage, expliquer le phénomène réel. 3) Quantité
  d'eau consommée pendant une semaine.

### Avec l'outil informatique (p.80)

- **1** : f(x) = (x² − x + 1)/(x − 1) sur IR − {1}. 1) a. Choisir un entier naturel N ; au tableur, le plus petit entier naturel P
  tel que x > P ⇒ f(x) > N ; interpréter. b. Le plus petit entier naturel n tel que 0 < x − 1 < 10⁻ⁿ ⇒ f(x) > N ; interpréter.
  c. Le plus petit entier naturel P tel que x > P ⇒ 0 < |f(x) − x| < 10⁻ⁿ ; interpréter. 2) a. Tracer (C) au logiciel ; b. lire
  l'asymptote verticale et l'asymptote oblique. 3) Retrouver les résultats de la première question.
- **2** : f(x) = x(x + 2)/(x + 1)² sur IR − {−1}. 1) Construire la courbe au logiciel. 2) Lire les limites aux bornes. 3) Valider.

### Exercices et problèmes (p.81–85)

- **Ex. 1** (p.81) : a. lim x→2 (2x − 3) ; b. lim x→1 (x² − x + 2) ; c. lim x→2 (x + 1)/(x − 3) ; d. lim x→0 |x² − 1| ;
  e. lim x→1⁻ x/(x − 1) ; f. lim x→−1 (x + 1 + 1/x).
- **Ex. 2** (p.81) : trois courbes ; sens de variation sur IR, extremums, limite en x₀ ? a. x₀ = 0 (deux demi-droites, l'une montant
  vers (0 ; 0), l'autre descendant de (0 ; 1)) ; b. x₀ = 2 (ligne en V, minimum 0 en 2) ; c. x₀ = −1 (demi-droite montant à
  (−1 ; 0) puis courbe de type racine par (0 ; 1)).
- **Ex. 3** (p.81) : limite éventuelle : a. (x² − 1)/(x − 1), x₀ = 1 ; b. |x² − 4|/(x − 2), x₀ = 2 ; c. x(x + 1)/|x|, x₀ = 0.
- **Ex. 4** (p.81) : f(x) = x² − x − 1 si x ≤ 1, x − 1 si x > 1. 1) lim x→−2 f(x), lim x→3 f(x). 2) lim x→1⁻ f(x), lim x→1⁺ f(x) ;
  limite en 1 ?
- **Ex. 5** (p.82) : f(x) = (x² − 1)/(x² − 5x + 4). 1) a. Vérifier x² − 5x + 4 = (x − 1)(x − 4) ; b. ensemble de définition D.
  2) Simplifier f(x). 3) lim x→−2 f(x), lim x→1 f(x).
- **Ex. 6** (p.82) : f(x) = |x² − 4|/(x − 2). 1) Ensemble de définition. 2) a. lim x→−2 f(x), lim x→0 f(x) ; b. lim x→2⁻ f(x),
  lim x→2⁺ f(x) ; limite en 2 ?
- **Ex. 7** (p.82) : réel a pour que f ait une limite en x₀ : a. 3x² + x + a si x ≤ 0, x + 2 si x > 0, x₀ = 0 ; b. x/2 + 1 si x < 2,
  x² − 2ax − 6 si x ≥ 2, x₀ = 2.
- **Ex. 8** (p.82) : continuité en x₀ : a. x² − x + 3, x₀ = −1 ; b. (x + 1)/(x − 2), x₀ = 1/2 ; c. 2x + 3 + 1/(x + 2), x₀ = −2 ;
  d. 1/x si x < −1, x² − 3x − 5 si x ≥ −1, x₀ = −1 ; e. x² − 2x si x ≤ 2, 6/(x + 1) si x > 2, x₀ = 2.
- **Ex. 9** (p.82) : f(x) = (x² + |x|)/x si x ≠ 0 et f(0) = 1 : continuité en 0.
- **Ex. 10** (p.83) : f(x) = x/(x + 1) si x ≤ 0, √x si x > 0. 1) Ensemble de définition. 2) Continuité en 0.
- **Ex. 11** (p.83) : f(x) = x² + 3x + 2 si x < −1, √(x + 1) si x ≥ −1. 1) Ensemble de définition. 2) Continuité en −2 et en 0.
  3) Continuité en −1.
- **Ex. 12** (p.83) : f(x) = (x² + 3x − 4)/(x + 4) si x ≠ −4, f(−4) = a (a ∈ IR). 1) Ensemble de définition. 2) a. Vérifier
  x² + 3x − 4 = (x − 1)(x + 4) ; b. a pour que f soit continue en −4.
- **Ex. 13** (p.83) : limites en +∞ et −∞ : a. (x³ − 1)(x + 1) − x⁴ ; b. x²/(x² + 1) ; c. √|x|/x ; d. (−3x² + x + 1)/(x − 1) ;
  e. (x² − 3)/(x + 1).
- **Ex. 14** (p.83) : f : x ↦ (x² − 1)/(|x| − 1). 1) Ensemble de définition. 2) Limites, si elles existent, en −1, 1, +∞, −∞.
- **Ex. 15** (p.84) : f(x) = (√(1 + x) − 1)/x si x ≠ 0, f(0) = 1/2 ; g(x) = 1/(1 + √(1 + x)). [1)] Ensembles de définition.
  2) Montrer que f = g. 3) Limite de g en +∞. 4) Continuité de f en 0.
- **Ex. 16** (p.84) : 1/R = 1/R₁ + 1/R₂ (résistances non nulles en parallèle), R₁ = 5 ohms : de quelle valeur s'approche R lorsque
  a. R₂ devient de plus en plus petit ? b. de plus en plus grand ?
- **Ex. 17** (p.84) : courbe (hyperbole, asymptotes x = 1 et y = 1, zéro −2, f(0) = −2) : limites en 1⁻, 1⁺, −∞, +∞.
- **Ex. 18** (p.84) : courbe (asymptotes tracées x = −1, x = 1, y = 2, y = −2). 1) Limites en 1⁻, 1⁺, (−1)⁻, (−1)⁺. 2) Limites en −∞ et
  +∞. 3) Asymptotes de (C).
- **Ex. 19** (p.85) : asymptotes : a. (x + 2)/(x + 3) ; b. 1/(x − 2) ; c. x/(|x| − 1) ; d. 1/x si x < 1, (2x + 1)/(x + 2) si « x 1 »
  [sic, x ≥ 1] ; e. x + 1/x ; f. 2x + 3 + 4/(x + 2).
- **Ex. 20** (p.85) : ensemble de définition et branches infinies : u(x) = −2x³ − x² + x − 2 ; v(x) = √(−2x + 1) ;
  w(x) = √(x + 1) − √x.
- **Ex. 21** (p.85) : f(x) = (x³ − 1)/(x² − x) si x ≠ 0 et x ≠ 1, f(1) = a, f(0) = b. 1) a pour que f soit continue en 1. 2) Existe-t-il b
  tel que f soit continue en 0 ? 3) Asymptotes éventuelles.

Réponses recalculées (complément du lecteur) : Ex. 5 lim x→1 f(x) = −2/3 · Ex. 6 lim −4 à gauche, 4 à droite · Ex. 7 a = 2 ; a = −1 ·
Ex. 8 d. continue (−1), e. discontinue (0 et 2) · Ex. 9 discontinue (limite −1 à gauche) · Ex. 12 a = −5 · Ex. 13 a. f(x) = x³ − x − 1 ·
Ex. 14 f(x) = |x| + 1, limites 2, 2, +∞, +∞ · Ex. 16 0 et 5 ohms · Ex. 21 a = 3 ; non ; x = 0 et y = x + 1.

### Mathématiques et culture (p.86)

La limite, « concept central en analyse » : longtemps jugée intuitive ; Simon L'Huillier (1750–1840) et l'abréviation « lim. » ;
Weierstrass (1815–1897), définition correcte et notation x → sous le symbole lim vers 1850 ; Ian Stewart (né en 1945) et le « jeu »
des joueurs Epsilon (choisit ε > 0, impose |f(x) − l| < ε) et Eta (cherche η > 0). Portraits de Weierstrass et de Stewart.

### Vocabulaire et notations officiels

- « tend vers », « se rapproche de », « limite finie en un réel », « limite à gauche / à droite », « par valeurs inférieures /
  supérieures », « continue en x₀ », « continue au point 2 », « continue à gauche / à droite », « discontinue », « partie entière »,
  « branche infinie », « asymptote verticale / horizontale / oblique », « branche parabolique de direction (y'Oy) » ou « de direction
  celle de l'axe des ordonnées », « au voisinage de +∞ », « monôme du plus haut degré », « intervalle ouvert de centre … et de
  rayon … ».
- Notations : lim avec x → x₀ dessous, ou forme abrégée lim f avec x₀ seul dessous ; x₀⁻, x₀⁺ (ou 1⁻, (−1)⁺) ; L et L' pour les limites
  (l seulement p.86) ; point étudié noté x₀ ; E(x) partie entière ; ■ case vide pour l'indétermination.

### Bornes de scope

- ✅ INCLUS : définition de la limite et de la continuité par intervalles ouverts I et J ; limites à gauche et à droite ; continuité en un
  point, sur un intervalle ; opérations ; |f| et √f ; partie entière ; limites infinies et à l'infini ; polynômes et fonctions
  rationnelles ; levée d'indétermination par simplification (x − 1, x + 4…) ou par quantité conjuguée (√(x+1) − √x, demandée en
  exercices sans méthode écrite) ; asymptotes et branches paraboliques.
- ⛔ ABSENT de tout le manuel (grep) : théorème des valeurs intermédiaires nommé ou énoncé, dichotomie, prolongement par
  continuité (Ex. 12, 15 et 21 en donnent l'idée sans le mot), bijection.
- ⛔ ABSENT DU CHAPITRE : l'expression « forme indéterminée » (cases vides sans nom ; le mot n'apparaît qu'à la p.161) ; limite et continuité
  d'une composée ; théorème d'encadrement ; limites trigonométriques ; définition formelle avec ε et η (seulement en culture) ;
  définition écrite d'une limite infinie ou à l'infini (décrite par activité) ; branche parabolique de direction y = ax ; position
  relative de la courbe et de l'asymptote.

### Écarts constatés

- **p.66, √f continue en x₀ « si de plus f(x₀) ≥ 0 »** : insuffisant quand f(x₀) = 0 (ex. f(x) = −x² en 0 : √f n'existe qu'en 0). Juste :
  f(x₀) > 0, ou f positive sur un intervalle ouvert contenant x₀ (c'est la condition du tableau p.72).
- **p.63, théorème** : le second « lim » (x → x₀⁺) manque.
- **p.72, tableau** : « +∞ ou −∞ » pour L ≠ 0 sur 0, et +∞ sur 0, suppose que g garde un signe constant près de x₀ ; sinon pas de limite
  (ex. 1/x en 0). Colonne « af » : « ∞ » sans signe (le signe dépend de a). Cas absents : lim f = −∞ avec g de limite finie ;
  L et +∞ ; 0 et ±∞.
- **p.71, Act. 7 b.** : « x ∈ IR* − {1} » → IR* − {−1} ; « en déduire lim w(x) » → lim v(x). **p.70** : une fonction « p » est annoncée mais
  jamais définie ; Act. 6 « +∞ ou ∞ » [sic, ou −∞].
- **p.60, Act. 2 4) et Act. 3 1)** : « pour tout x ∈ I » alors que f n'est pas définie au centre de I ; lire x ∈ I − {1}, I − {2}.
- **p.60** « est égale 3 » [sic]. **p.63** « rapporoche » [sic]. **p.62, 65** « définie sur intervalle ouvert » [sic]. **p.82** « condidère »
  [sic]. **p.83** « da la fonction » [sic]. **p.85** « est définies » [sic].
- **p.69, Act. 2** : « 2) » absent ; **Act. 3 3) a.** n'a pas de consigne (« représenter graphiquement » manque).
- **p.74, Act. 2 3)** : commence à b. **p.76, Act. 5** : f(x) = √x est définie sur IR₊, non sur IR ; « 1) » et « On » manquent.
- **p.76, Act. 6** : à droite la courbe semble s'aplatir vers y ≈ 2,2 : sur la figure, rien ne distingue une branche parabolique de direction
  (x'Ox) d'une asymptote horizontale. Doute à ne pas transformer en exercice.
- **p.66, b.** : il n'y a pas de « a. ». **p.80, 1 c.** : « entier naturel IN » [sic, n]. **p.85, Ex. 19 d.** : symbole ≥ perdu.
- **Ordre** : le plan annonce « Avec l'outil informatique » avant « Travaux pratiques » ; dans les pages c'est l'inverse.

### Notions du chapitre

1. Limite finie en un point, limites à gauche et à droite (p.60–63).
2. Continuité en un point, à gauche, à droite ; partie entière (p.63–68).
3. Continuité sur un intervalle, opérations, image d'un intervalle (p.65–67).
4. Limites infinies et limites à l'infini, fonctions usuelles (p.68–69, 71).
5. Opérations sur les limites, |f| et √f (p.69–72).
6. Limites des polynômes et des fonctions rationnelles, cas à transformer (p.70–73).
7. Asymptotes verticale, horizontale, oblique (p.73–78).
8. Branches paraboliques (p.75–78).

---

## 2.4 Chapitre 4 — Dérivabilité d'une fonction (manuel 222371, p.87–111)

**Page de garde (p.87)** — « Dérivabilité D'une Fonction », numéro 4. Plan imprimé : « I) Dérivabilité en un point ·
II) Dérivabilité à droite, dérivabilité à gauche · III) Dérivabilité sur un intervalle · Travaux pratiques · Avec l'outil
informatique · Exercices et problèmes · Mathématiques et culture ».

**Plan du chapitre**

- **I. Dérivabilité en un point** (p.88–93) : Activités préliminaires 1–3 (p.88) · Activités de découverte 4–8 (p.89–90) ·
  L'essentiel du cours (p.90–92) · Auto évaluation 1–5 (p.92–93).
- **II. Dérivabilité à droite, dérivabilité à gauche** (p.93–98) : Activités préliminaires 1–2 (p.93) · Activités de
  découverte 3–4 (p.94) · L'essentiel du cours (p.94–95) · Auto évaluation 1–6 (p.96–98).
- **III. Dérivabilité sur un intervalle** (p.98–101) : Activités préliminaires 1–2 (p.98–99) · Activités de découverte 3–5
  (p.99) · L'essentiel du cours (p.100) · Auto évaluation 1–2 (p.100–101).
- **Travaux pratiques** TP1–TP3 (p.102–103) · **Avec l'outil informatique** (p.104) · **Exercices et problèmes** 1–20
  (p.105–110) · **Mathématiques et culture** (p.111).

### Prérequis et activités préliminaires

Pas de rubrique « Prérequis » ; chaque partie ouvre sur ses « Activités préliminaires ». Supposés connus : taux
d'accroissement (ch. 2, p.38), limites finies et infinies (ch. 3), équation et coefficient directeur d'une droite.

### I. Dérivabilité en un point

**Activités préliminaires (p.88)**

- **Act. 1** : f définie sur un intervalle ouvert I, a et a + h dans I, h ≠ 0. « Le taux d'accroissement de f entre a et a + h
  est : t(h) = (f(a + h) − f(a))/h ». Limite de t(h) quand h tend vers 0 : 1) f : x ↦ 4x², a = −√5 ; 2) f : x ↦ 1/(x − 3),
  a = 4 ; 3) f : x ↦ √(1 − x), a = 5/9.
- **Act. 2** : tracer et donner l'équation cartésienne, repère orthogonal (O, i⃗, j⃗) : a. Δ₁ = (AB), A(2, −5), B(−1, 4) ;
  b. Δ₂ = (CD), C(−3, −4), D(−3, 0) ; c. Δ₃ horizontale passant par E(1, −2) ; d. Δ₄ verticale passant par F(3, −3) ; e. Δ₅
  passant par G(0, 5), coefficient directeur −1/2 ; f. Δ₆ parallèle à T : y = 2x − 1 passant par H(−3, 2).
- **Act. 3** : m, p, q, r réels, m < p < 0 < q < r, coefficients directeurs des quatre droites de la figure (Δ₁ descend
  lentement, Δ₄ en pointillés descend fortement, Δ₂ monte, Δ₃ monte plus fortement). Associer. (Réponse : Δ₄ m, Δ₁ p, Δ₂ q,
  Δ₃ r — complément du lecteur.)

**Activités de découverte (p.89–90)**

- **Act. 4** (Vitesse instantanée d'un mobile, p.89) : M se déplace sur une droite D munie d'un repère (O, u⃗), d(t) distance
  parcourue ; vitesse moyenne entre t₁ et t₂ (t₁ ≠ t₂) : V(t₁,t₂) = (d(t₂) − d(t₁))/(t₂ − t₁). On suppose d(t) = 2t² − t + 1.
  1) Compléter V(1,t) pour t = 0 ; 0,5 ; 0,7 ; 0,9 ; 1,1 ; 1,3 ; 1,5 ; conjecture lorsque t s'approche de 1. 2) t ≠ 1 : exprimer
  V(1,t) en fonction de t, montrer que t ↦ V(1,t) a une limite finie L (« vitesse instantanée de M à l'instant 1 »). 3) Montrer
  que la vitesse instantanée à l'instant t₀ est 4t₀ − 1. Bilan imprimé : « on dit que la fonction d est dérivable en t₀, le réel
  4t₀ – 1 s'appelle nombre dérivé de la fonction d au point t₀ et se note d'(t₀). On a donc :
  d'(t₀) = lim t→t₀ (d(t) − d(t₀))/(t − t₀) ».
- **Act. 5** (p.89) : f définie sur IR par « f(x) = x +1 » (voir Écarts), (C) sa courbe, repère orthogonal. 1) Vérifier que
  M₀(2, 3) ∈ (C). 2) M(x, f(x)) ∈ (C) distinct de M₀ : coefficient directeur m de Δ_M = (M₀M) ; vérifier que m tend vers f'(2)
  quand x tend vers 2. 3) En déduire que les droites Δ_M ont pour position limite une droite Δ ; équation. 4) Tracer (C) et Δ.
  Bilan imprimé : « Δ est une droite passant par le point M₀(2,3) de la courbe (C) et de coefficient directeur f '(2); Δ
  s'appelle la tangente à (C) au point M₀ ».
- **Act. 6** (p.90) : (H) hyperbole de f : x ↦ 1/x. 1) Vérifier que la tangente T en M(1, 1) est y = −x + 2. 2) A(x) = −x + 2 sur
  IR : montrer que pour tout réel h, f(1+h) = A(1+h) + h ζ(h) où ζ tend vers zéro quand h tend vers zéro. 3) En négligeant
  h ζ(h), valeurs approchées de f(1,032) et f(0,913). Bilan : « A(1+h) = f(1) + f '(1)h s'appelle approximation affine de f(1+h)
  pour tout réel h proche de zéro. Cela revient à remplacer autour du point M(1, f(1)) la courbe (H) par sa tangente T en M. »
- **Act. 7** (p.90) : montrer la dérivabilité en x₀ et calculer le nombre dérivé : 1) f : x ↦ 1/x (x₀ ∈ IR*) ; 2) h : x ↦ √x
  (x₀ ∈ IR*₊) ; 3) h : x ↦ ax² + bx + c (x₀ ∈ IR ; a, b, c réels donnés).
- **Act. 8** (p.90) : f définie sur un intervalle ouvert I, dérivable en x₀ de I, de nombre dérivé a ; g définie sur I \ {x₀} par
  g(x) = (f(x) − f(x₀))/(x − x₀). 1) Vérifier f(x) = f(x₀) + (x − x₀)g(x). 2) En déduire que f est continue en x₀. 3) u(x) = |x|
  sur IR : a. continue en 0 ? b. dérivable en 0 ?

**L'essentiel du cours (p.90–92) — VERBATIM**

> **Dérivabilité en un point — Définition** (p.90) — « Une fonction f définie sur un intervalle ouvert contenant un réel x₀ est
> dite dérivable en x₀ si la fonction x ↦ (f(x) − f(x₀))/(x − x₀) admet une limite finie en x₀, cette limite s'appelle nombre
> dérivé de f en x₀ et on la note f '(x₀) »
>
> **Autre expression du nombre dérivé** — « f '(x₀) = lim h→0 (f(x₀ + h) − f(x₀))/h »
>
> **Tangente en point d'une courbe** [sic] (p.91) — « Le plan P est muni d'un repère orthogonal (O, i⃗, j⃗) • Définition : Soit f
> une fonction définie sur un intervalle ouvert contenant un réel x₀ et dérivable en x₀ , la droite Δ de coefficient directeur
> f '(x₀) et passant par le point M₀(x₀, f(x₀)) s'appelle tangente à la courbe (C) de f au point M₀. Une équation de Δ :
> y = f '(x₀)(x–x₀) + f(x₀) (La pente de la tangente Δ au point d'abscisse x₀ est égale au nombre dérivé de f en x₀) »
>
> **Tangente horizontale** — « Si f est dérivable en x₀ et telle que f'(x₀) = 0, alors sa courbe admet une tangente parallèle à
> l'axe des abscisses, au point d'abscisse x₀. »
>
> **Tangente verticale** — « Si lim x→x₀ (f(x) − f(x₀))/(x − x₀) = +∞ (ou −∞) alors f n'est pas dérivable en x₀ mais sa courbe
> (C) admet une tangente verticale au point M₀(x₀, f(x₀)). »
>
> **Approximation affine locale d'une fonction** — « Si la fonction f est dérivable en un point x₀ et de nombre dérivé a en ce
> point, alors on peut écrire : f(x₀+h) = f(x₀) + ah + h ζ(h) où ζ est une fonction de limite zéro en zéro. f(x₀) + ah est une
> approximation affine de f(x₀+h) lorsque h est proche de zéro. »
>
> **Dérivabilité et continuité — Théorème** (p.92) — « Si f est une fonction dérivable en x₀ , alors f est continue en x₀ • La
> réciproque de la propriété précédente est fausse, c'est-à-dire une fonction peut être continue en un point mais non dérivable
> en ce point. »
>
> **Nombre dérivé en x₀ de quelques fonctions usuelles** — « a , b et c sont trois réels donnés, • f : x ↦ ax² + bx + c est
> dérivable en tout réel x₀ , et on a f '(x₀) = 2ax₀+b En particulier : - f : x ↦ c ( fonction constante) est dérivable en tout
> réel x₀ , et on a f '(x₀) = 0 - f : x ↦ x ( fonction identique) est dérivable en tout réel x₀ , et on a f '(x₀) = 1 - f : x ↦ ax + b est dérivable en tout réel x₀ , et on a f '(x₀) = a • f : x ↦ √x est dérivable en tout réel strictement
> positif x₀ , et on a f '(x₀) = 1/(2√x₀) • f : x ↦ 1/x est dérivable en tout réel x₀ ≠ 0 , et on a f '(x₀) = −1/x₀² »

Trois illustrations p.91 : tangente oblique, tangente horizontale (au maximum d'une courbe), tangente verticale.

**Auto évaluation (p.92–93)**

- **1.** Dérivabilité de f en x₀ : 2x − x³, x₀ = −1 ; −3/(x − 2), x₀ = −7 ; √(1 + 2x), x₀ = 4 ; x|x|, x₀ = 0.
- **2.** Nombre dérivé par les résultats du cours : 1) −3x + 2, x₀ = √5 ; 2) 11, x₀ = −3 ; 3) 5x² − x + 2, x₀ = 1/2 ; 4) √x, x₀ = 9 ;
  5) 1/x, x₀ = −√6.
- **3.** (p.93) Limites, « en s'apercevant qu'il s'agit du calcul du nombre dérivé en x₀ d'une fonction qu'on déterminera » :
  1) lim x→−3 (4x² − 36)/(x + 3) ; 2) lim x→4 (−(1/2)x² + 8)/(x − 4) ; 3) lim x→−1/2 (1/x + 2)/(x + 1/2) ;
  4) lim x→12 (2√3 − √x)/(12 − x).
- **4.** f : IR → IR, x ↦ −(1/4)x² + x + 3. 1) a. Prouver que (C) admet des tangentes Δ₁, Δ₂, Δ₃ en A(−2, 0), B(4, 3), S(2, 4) ;
  équations ; b. les construire. 2) Tracer (C).
- **5.** f(x) = x² + ax + b sur IR ; (C) admet au point A d'abscisse 3 la tangente T : y = 2x − 5. 1) Expliquer f(3) = 1 et f'(3) = 2.
  2) Calculer f(3) et f'(3) en fonction de a et b. 3) Déduire f(x) = (x − 2)².

Réponses recalculées (complément du lecteur) : 1. −1 ; 1/27 ; 1/3 ; 0 · 2. −3 ; 0 ; 4 ; 1/6 ; −1/6 · 3. −24 ; −4 ; −4 ; √3/12 ·
4. y = 2x + 4 ; y = −x + 7 ; y = 4 · 5. a = −4, b = 4.

### II. Dérivabilité à droite, dérivabilité à gauche

**Activités préliminaires (p.93)**

- **Act. 1** : 1) a. lim x→−2⁺ |x² + 2x|/(x + 2) ; b. lim x→−2⁻ |x² + 2x|/(x + 2). 2) f(x) = |x² + 2x| est-elle dérivable en −2 ?
- **Act. 2** : 1) a. lim x→0⁺ √|x|/x ; b. lim x→0⁻ √|x|/x. 2) f(x) = √|x| est-elle dérivable en zéro ?

**Activités de découverte (p.94)**

- **Act. 3** : f : IR → IR, x ↦ 3x − 2 si x ≤ 2, (1/2)x + 3 si x > 2. 1) Montrer que f est continue en x₀ = 2. 2) Calculer
  lim x→2⁺ (f(x) − f(2))/(x − 2) et lim x→2⁻ (f(x) − f(2))/(x − 2) ; f dérivable en 2 ? Bilan imprimé : « f est dérivable à droite
  en 2 , f est dérivable à gauche en 2 mais f n'est pas dérivable en 2 et on a : f '_d(2) = 1/2 est le nombre dérivé de f à droite
  en 2 ; f '_g(2) = 3 est le nombre dérivé de f à gauche en 2 ».
- **Act. 4** : 1) f(x) = |x|√|x| sur IR : a. dérivable à droite et à gauche en zéro ; b. dérivable en zéro ? 2) f(x) = x|x − 9| sur
  IR : a. dérivable à droite et à gauche au point 9 ; b. dérivable au point 9 ?

**L'essentiel du cours (p.94–95) — VERBATIM**

> **Dérivabilité à droite, dérivabilité à gauche — Définition** (p.94) — « - Une fonction f définie sur un intervalle de la forme
> [x₀, b[ (b > x₀) est dite dérivable à droite en x₀ si la fonction x ↦ (f(x) − f(x₀))/(x − x₀) admet une limite finie à droite en
> x₀ , cette limite s'appelle nombre dérivé de f à droite en x₀ et on la note par f'_d(x₀) - Une fonction f définie sur un
> intervalle de la forme] a, x₀] (a<x₀) est dite dérivable à gauche en x₀ si la fonction x ↦ (f(x) − f(x₀))/(x − x₀) admet une
> limite finie à gauche en x₀ , cette limite s'appelle nombre dérivé de f à gauche en x₀ et on la note par f'_g(x₀). »
>
> **Théorème** — « f est une fonction dérivable en un point x₀ si et seulement si f est dérivable à droite en x₀ , f est dérivable
> à gauche en x₀ et f'_d (x₀) = f'_g(x₀) »
>
> **Remarque** — « Si f est une fonction dérivable en x₀ alors f'(x₀) = f'_d(x₀) = f'_g(x₀) »
>
> **Demi tangente en point d'une courbe** [sic] (p.95) — « • Soit f une fonction définie sur un intervalle de la forme [ x₀, b[
> (b >x₀) et dérivable à droite en x₀, la demi-droite δ passant par le point M₀(x₀, f(x₀)) de la courbe (C), de coefficient
> directeur f '_d(x₀) et incluse dans le demi-plan P₁: x ≥ x₀ s'appelle demi-tangente à (C) à droite au point M₀ • Soit f une
> fonction définie sur un intervalle de la forme ]a, x₀] (a< x₀) et dérivable à gauche en x₀, la demi-droite δ' passant par le
> point M₀(x₀, f(x₀)) de la courbe (C), de coefficient directeur f '_g(x₀) et incluse dans le demi-plan P₂: x ≤ x₀ s'appelle
> demi-tangente à (C) à gauche au point M₀ »
>
> **Demi tangentes verticales** — « • Si lim x→x₀⁺ (f(x) − f(x₀))/(x − x₀) = +∞ (ou – ∞) (C) admet une demi-tangente verticale à
> droite au point M₀(x₀, f(x₀)) • Si lim x→x₀⁻ (f(x) − f(x₀))/(x − x₀) = +∞(ou – ∞) (C) admet une demi-tangente verticale à gauche
> au point M₀(x₀, f(x₀)) »

**Auto évaluation (p.96–98)**

- **1.** Dérivabilité à droite en x₀ : 1) √x, 0 ; 2) x√x, 0 ; 3) √(1 + 2x), −1/2.
- **2.** Dérivabilité à gauche en x₀ : 1) √(5 − x), 5 ; 2) √(x² + x), −1 ; 3) x − |x − 3x²|, 1/3.
- **3.** Dérivabilité en x₀ : 1) −3 + |x² − 5|, √5 ; 2) x|4 − 3x|, 4/3 ; « 2) » [sic, 3)] |x + 2|√|x + 2|, −2 ; 4) |x|/(1 + |x|), 0.
- **4.** f : IR → IR, x ↦ |x² − 1|. 1) Prouver que (C) admet deux demi-tangentes en chacun des points M(1, 0) et N(−1, 0) ; construire
  ces quatre demi-tangentes (sans équations). 2) Tracer (C).
- **5.** (p.96–97) Six graphiques : f dérivable en a ? (C) admet-elle une tangente, une demi-tangente ou deux demi-tangentes de
  directions différentes en A(a, f(a)) ? Lecture (complément du lecteur) : 1 dérivable, tangente oblique ; 2 non dérivable, deux
  demi-tangentes (horizontale à gauche, oblique à droite) ; 3 dérivable, tangente ; 4 non dérivable, tangente verticale ; 5 courbe
  arrêtée en a, demi-tangente verticale à gauche ; 6 non dérivable, demi-tangente horizontale à gauche et verticale à droite.
- **6.** (p.98) Six graphiques d'une fonction définie sur un intervalle contenant un réel α ; pour x ≠ α,
  φ(x) = (f(x) − f(α))/(x − α). Limites de φ en α⁺, α⁻, α lorsqu'elles existent ; « déduire une règle concernant le sens d'une demi
  tangente verticale ». Lecture (complément du lecteur) : 1 droite +∞, flèche vers le haut ; 2 droite −∞, vers le bas ; 3 +∞ des
  deux côtés ; 4 gauche −∞, vers le haut ; 5 gauche +∞, vers le bas ; 6 −∞ des deux côtés.

Réponses recalculées (complément du lecteur) : 1. +∞ (non) ; 0 ; +∞ (non) · 2. −∞ (non) ; −∞ (non) ; 2 · 3. droite/gauche 2√5 et −2√5 ;
4 et −4 ; 0 (dérivable) ; 1 et −1.

### III. Dérivabilité sur un intervalle

**Activités préliminaires (p.98–99)**

- **Act. 1** : f : IR → IR, x ↦ 1 + 3x − x². 1) Nombres dérivés en −1, 1/2 et −√5. 2) Exprimer f'(x) en fonction de x. 3) f' : IR → IR,
  x ↦ f'(x) : domaine de définition de f' ?
- **Act. 2** : g : IR⁺ → IR, x ↦ √x. 1) g'(x₀) en fonction de x₀ quand il existe. 2) Domaine de définition de g'.

**Activités de découverte (p.99)**

- **Act. 3** : f : IR → IR, x ↦ √(2x − 1). 1) Dérivabilité à droite au point 1/2. 2) x₀ > 1/2 : f dérivable en x₀, f'(x₀). 3) Calculer
  f'(1), f'(5), f'(5/2), f'(2/3), f'(√2). Bilan : « On dit que f est dérivable sur l'intervalle ]1/2, +∞[ et puisqu'elle n'est
  dérivable en aucun point en dehors de cet intervalle, on dit que ]1/2, +∞[ est le domaine de dérivabilité de f. »
- **Act. 4** : f(x) = x² − 3|x − 1| sur IR. 1) x₀ ≠ 1 : f dérivable en x₀, f'(x₀) (cas x₀ > 1 et x₀ < 1). 2) Calculer f'(−1), f'(2),
  f'(−1/2), f'(3/2), f'(0), f'(√2) et f'(π/3). 3) a. dérivable à droite en 1, f'_d(1) ; b. à gauche en 1, f'_g(1). Commentaire
  imprimé : « • f est dérivable à droite en 1 et dérivable en tout point x₀ ∈ ]1 , + ∞ [. On dit que f est dérivable sur l'intervalle
  [1 , + ∞ [ • De même f est dérivable sur ] – ∞ , 1] • f n'est pas dérivable en 1 donc f n'est pas dérivable sur IR, on peut dire
  seulement que f est dérivable sur chacun des intervalles [1 , + ∞ [ et ] – ∞ , 1] ».
- **Act. 5** : domaine de dérivabilité D : 1) ax² + bx + c ; 2) √x ; 3) |x| ; 4) 1/x.

**L'essentiel du cours (p.100) — VERBATIM**

> **Dérivabilité sur un intervalle — Définition** — « • On dit que f est dérivable sur un intervalle ouvert I, si f est dérivable en
> tout point de l'intervalle I. • On dit que f est dérivable sur un intervalle semi ouvert [a , b[, si f est dérivable sur
> l'intervalle ouvert ]a , b[ et f est dérivable à droite en a . • On dit que f est dérivable sur un intervalle semi ouvert ]a , b],
> si f est dérivable sur l'intervalle ouvert ]a , b[ , et f est dérivable à gauche en b. • On dit que f est dérivable sur un
> intervalle fermé [a , b], si f est dérivable sur l'intervalle ouvert ]a , b[, f est dérivable à droite en a et f est dérivable à
> gauche en b. »
>
> **Remarque** — « - Soit E une réunion d'intervalles, on dit qu'une fonction f est dérivable sur E , si f est dérivable sur chacun
> de ces intervalles, E s'appelle domaine de dérivabilité de f. - Si D_f , D_c et D_d sont respectivement le domaine de définition de
> f, le domaine de continuité de f et le domaine de dérivabilité de f, alors on a : D_d ⊂ D_c ⊂ D_f (les inclusions ne sont pas
> nécessairement strictes) »

**Auto évaluation (p.100–101)**

- **1.** Domaine de dérivabilité de trois fonctions représentées : 1 demi-cercle sur [−2, 2], demi-tangentes verticales en −2 et 2 ;
  2 courbe sur [−1, 5], point anguleux en 3, demi-tangente verticale en 5 ; 3 courbe à partir de −1,5, tangente verticale en 2, point
  marqué en 4.
- **2.** (p.101) Domaine de dérivabilité : a. f : x ↦ −√5 ; b. g : x ↦ (1/3)x ; c. h : x ↦ 7x − x² ; d. k : x ↦ (x − 3)² ;
  e. l : x ↦ x|x − 1|.

### Travaux pratiques (p.102–103)

- **TP1 — Approximation affine de f : x ↦ (1+x)²** : 1) justifier la dérivabilité sur IR, montrer f(x) = f(0) + f'(0)x + x·r(x) avec
  lim x→0 r(x) = 0. 2) Nature de A : x ↦ f(0) + f'(0)x. 3) Tableau f(x), A(x), |f(x) − A(x)| pour x = −0,1 ; 0,1 ; −0,01 ; 0,01 ;
  −0,001 ; 0,001 ; −0,0001 ; 0,0001. 4) Montrer que si |x| < 10⁻², alors 0 < f(x) − [f(0) + f'(0)x] < 10⁻⁴. 5) Valeurs approchées de
  1,001², 1,0004², 0,99999². Encadré : « Pour x proche de zéro (1+x)² ≃ 1+2x ».
- **TP2 — Approximation affine de f : x ↦ √(1+x)** : 1) f dérivable sur ]−1, +∞[, f'(x). 2) f(x) = 1 + (1/2)x + x·r(x) avec
  lim x→0 r(x) = 0. 3) f(x) − (1 + (1/2)x) = −x²/(4[√(1+x) + (1 + x/2)]). 4) Pour x ≥ 0, |f(x) − (1 + (1/2)x)| ≤ x²/8. 5) Déduire
  1,0198 ≤ √1,04 ≤ 1,02. Encadré : « Pour x proche de zéro √(1+x) ≃ 1 + (1/2)x ». « On montre aussi que pour x proche de 0 :
  (1+x)³ ≃ 1 + 3x ; 1/(1+x) ≃ 1 − x ; 1/√(1+x) ≃ 1 − (1/2)x ».
- **TP3 — Utilisation de la dérivation en économie : Coût moyen, coût marginal** (p.103) : C(x) coût de fabrication d'une quantité x ;
  coût moyen C(x)/x ; coût supplémentaire de x₀ à x₀ + 1 : C(x₀+1) − C(x₀) ; « le coût marginal vaut , en pratique C'(x₀) ». Exemple
  C(x) = x² + 2x : 1) coût moyen pour x = 1000 ; 2) coût marginal pour x = 1000 ; 3) C'(1000) ; 4) erreur commise en identifiant le coût
  marginal à C'(1000). (1002 ; 2003 ; 2002 ; 1 — complément du lecteur.)

### Avec l'outil informatique (p.104)

- **« Illustration graphique de la définition d'une tangente en un point d'une courbe »**, logiciel de géométrie : 1) courbe (C) de
  f(x) = x² − 3x − 1 ; 2) A(4, 3) (vérifier A ∈ (C)) ; 3) a. M sur (C) autre que A, b. D = (AM) ; 4) afficher la pente de D ; 5) faire
  varier M ; 6) rapprocher M de A puis positionner M sur A, vérifier que la pente de D est le nombre dérivé de f au point 4 (soit 5 —
  complément du lecteur).

### Exercices et problèmes (p.105–110)

- **Ex. 1** (p.105) : nombre dérivé en x₀ par la définition : 1) 3x² − x, 1 ; 2) 2x − x³, −2 ; 3) x − √(x² + 4), 0 ;
  4) (2x − 5)/(x + 3), −1/2.
- **Ex. 2** (p.105) : f dérivable en −2, f(−2) = 1, f'(−2) = 4. Limites en −2 de : 1) (1 − f(x))/(x + 2) ; 2) (3x + 6)/(f(x) − 1) ;
  3) (f(x) − 1)/(x² − 4) ; 4) (f(x) − 1)/(x + 2)³.
- **Ex. 3** (p.105) : f(x) = (ax + b)/(x − 1) sur IR \ {1}. 1) f dérivable en 2 et f'(2) = −(a + b). 2) a et b sachant f(2) = 1,
  f'(2) = 3.
- **Ex. 4** (p.105) : bille abandonnée sans vitesse initiale d'une hauteur de 122,5 m, x(t) = 4,9t² (mètres, secondes). 1) Instant
  d'arrivée au sol. 2) Vitesse d'arrivée.
- **Ex. 5** (p.105) : f : x ↦ x² + 4x − 7. 1) f dérivable en 1, f'(1). 2) Tracer la tangente T au point A d'abscisse 1. 3) Tracer (C_f).
- **Ex. 6** (p.105) : f(x) = √(x + 2). 1) f dérivable en −1, nombre dérivé. 2) Équation de la tangente T au point d'abscisse −1.
- **Ex. 7** (p.105–106) : f : IR → IR, x ↦ (−x + 4)/(x − 3), (D) : y = −4x. 1) f dérivable en tout x₀ ≠ 3, f'(x₀). 2) Deux tangentes Δ et
  Δ' à (C) parallèles à (D). 3) Tracer Δ, Δ', (C).
- **Ex. 8** (p.106) : trois figures ; f dérivable en x₀ ? signe de f'(x₀). Fig 1 : parabole, zéros −3 et 1, minimum −4 en −1, x₀ = 1 ;
  Fig 2 : courbe décroissante par (−1 ; 2), (0 ; 1), (1 ; 0), x₀ = −1 ; Fig 3 : hyperbole d'asymptote verticale x = −1, passant par
  (0 ; −1), x₀ = −1.
- **Ex. 9** (p.107) : a réel (a ≠ 4, a ≠ 0), f : IR → IR, x ↦ −4/(x − a). 1) a. f dérivable en tout x₀ de IR\{a}, f'(x₀) = 4/(x₀ − a)² ;
  b. f'(0) et f'(4) en fonction de a. 2) (C) admet deux tangentes parallèles à Δ : y = x aux points d'abscisses 0 et 4 : a. expliquer
  f'(0) = f'(4) = 1 ; b. déduire a = 2.
- **Ex. 10** (p.107) : f(x) = −3x² sur IR. 1) A, B ∈ (C_f) d'abscisses a et b : équations des tangentes T_A et T_B. 2) I milieu de [AB],
  J intersection de T_A et T_B : I et J sur la droite x = (a + b)/2. 3) K milieu de [IJ] : K ∈ (C_f), tangente en K parallèle à (AB).
- **Ex. 11** (p.107) : 1) f, g dérivables en 0, f(0) = g(0) = 0, g'(0) ≠ 0 : montrer lim h→0 f(h)/g(h) = f'(0)/g'(0). 2) a. h ↦ √(h + 5) − √5
  dérivable en 0, nombre dérivé ; b. appliquer 1) à lim h→0 (h − 2h³)/(√(h + 5) − √5).
- **Ex. 12** (p.107–108) : 1) courbe (C) de f : x ↦ 1/x. 2) Nombre dérivé en x₀ non nul. 3) Points de (C) où la tangente est parallèle à
  D : y = −x + 1 ; construire. 4) A(−4, 2) : a. A ∉ (C) ; b. tangentes à (C) menées par A ? les construire.
- **Ex. 13** (p.108) : dérivabilité en 0 : 1) x|x| ; 2) x√x ; 3) (1 + x)√x ; « 3) » [sic, 4)] √|x|.
- **Ex. 14** (p.108) : f : x ↦ √(1 − 2x) sur ]−∞, 1/2]. 1) f dérivable en −4, f'(−4). 2) Dérivabilité à gauche en 1/2, interprétation
  graphique. 3) x₀ < 1/2 : f'(x₀). 4) Un réel a tel que f'(a) = −1/5.
- **Ex. 15** (p.108) : f : IR → IR, x ↦ x² + 1 si x ≥ 1, (1/2)(x² − 4x + 7) si x < 1. 1) f'_d(1) = 2, f'_g(1) = −1. 2) A ∈ (C) d'abscisse
  1 : deux demi-tangentes δ et δ' à préciser. 3) Tracer δ, δ' et (C).
- **Ex. 16** (p.109) : courbe d'une fonction définie sur IR (point anguleux (−2 ; 2)). 1) Dérivabilité au point −2 ? 2) f(x) = (1/8)x² + 3/2
  si x ≥ −2, −x² − 2x + 2 si x < −2 : deux demi-tangentes δ₁ (à droite) et δ₂ (à gauche) au point −2 ; les tracer.
- **Ex. 17** (p.109) : courbe d'une fonction définie sur [−3, 7], repère orthonormé : tangentes tracées en −2 (pente −2), 1/2
  (horizontale), 3 (pente 2), en 4 demi-tangente horizontale à gauche et de pente −1/2 à droite, tangente verticale en 5. 1) Intervalles où f
  est dérivable. 2) a. Justifier f'(−2) = −2 ; b. équation de la tangente en A(−2, 0) ; c. f'(1/2) et f'(3) ; d. f dérivable en 4 ?
  3) a. Domaine de continuité ; b. domaine de dérivabilité.
- **Ex. 18** (p.110) : f : x ↦ 3 − 4x² si x ≤ 1/2, 1/x si x > 1/2. 1) f dérivable au point 1/2. 2) Domaine de dérivabilité.
- **Ex. 19** (p.110) : f : x ↦ |x² + 3x| − 1. 1) Dérivabilité en x₀ = 0 et x₁ = −3. 2) Intervalles de IR où f est dérivable.
- **Ex. 20** (p.110) : f : x ↦ x|x| + |x − 1|. 1) Domaines de définition et de continuité. 2) Expression sur ]−∞, 0], [0, 1], [1, +∞[.
  3) a. Dérivabilité en 0 et 1 ; b. domaine de dérivabilité.

Réponses recalculées (complément du lecteur) : Ex. 1 : 5 ; −10 ; 1 ; 44/25 · Ex. 2 : −4 ; 3/4 ; −1 ; +∞ · Ex. 3 : a = 4, b = −7 · Ex. 4 : 5 s ;
49 m/s · Ex. 5 : 6, T : y = 6x − 8 · Ex. 6 : 1/2, y = (1/2)x + 3/2 · Ex. 7 : −1/(x₀ − 3)², y = −4x + 7 et y = −4x + 15 · Ex. 8 : positif ;
négatif ; non définie donc non dérivable · Ex. 10 : T_A : y = −6ax + 3a² · Ex. 11 : 1/(2√5) ; 2√5 · Ex. 12 : (1 ; 1) et (−1 ; −1) ; oui, en
(2 ; 1/2) et (−1 ; −1) · Ex. 13 : 0 ; 0 à droite seulement ; non ; non · Ex. 14 : −1/3 ; −∞ ; −1/√(1 − 2x₀) ; a = −12 · Ex. 15 : y = 2x (x ≥ 1),
y = −x + 3 (x ≤ 1) · Ex. 16 : pentes −1/2 et 2 · Ex. 17 : y = −2x − 4 ; 0 et 2 ; non · Ex. 18 : −4 ; IR · Ex. 19 : non, non (3 et −3) · Ex. 20 :
dérivable en 0 (−1), non en 1 (1 et 3).

### Mathématiques et culture (p.111)

L'astroïde : segments de même longueur ayant leurs extrémités sur (Ox) et (Oy) perpendiculaires ; courbe tangente à tous ces segments,
étudiée par Jean Bernoulli (1667–1748) et D'Alembert en 1748, nommée par Littrow en 1838 (« en forme d'astre »). Enveloppe d'une famille de
droites, génération tangentielle ; exemple de la parabole de foyer F et de directrice d (M intersection de la médiatrice de [FH] et de la
perpendiculaire à d en H ; la médiatrice est tangente en M).

### Vocabulaire et notations officiels

- « taux d'accroissement », « dérivable en x₀ », « nombre dérivé de f en x₀ » ou « au point x₀ », « vitesse moyenne / instantanée »,
  « tangente à la courbe (C) au point M₀ », « pente », « coefficient directeur », « tangente horizontale / verticale », « approximation
  affine », « dérivable à droite / à gauche », « demi-tangente à droite / à gauche », « demi-tangente verticale », « dérivable sur un
  intervalle », « intervalle semi ouvert », « domaine de dérivabilité », « domaine de continuité », « fonction identique » (x ↦ x),
  « coût moyen », « coût marginal ».
- Notations : f'(x₀) ; f'_d(x₀) et f'_g(x₀) (d et g en indice) ; Δ, T pour une tangente, δ et δ' pour les demi-tangentes ; ζ(h) (reste) ;
  D_f, D_c, D_d ; (C_f) ; IR\{a} et IR − {a} coexistent.

### Bornes de scope

- ✅ INCLUS : nombre dérivé par limite du taux d'accroissement (deux formes, x → x₀ et h → 0) ; tangente et équation ; tangentes
  horizontale et verticale ; approximation affine ; dérivable ⇒ continue, réciproque fausse ; nombres dérivés de ax² + bx + c, √x, 1/x ;
  dérivabilité à droite et à gauche, demi-tangentes, sens d'une demi-tangente verticale (exercice) ; dérivabilité sur un intervalle.
- ⛔ ABSENT DU CHAPITRE : fonction dérivée et règles de calcul (somme, produit, quotient, puissance), signe de f' et variations, extremums :
  chapitre 5. La fonction f' est seulement approchée p.98–99.
- ⛔ ABSENT de tout le manuel (grep) : théorème et inégalité des accroissements finis, primitive. « Point anguleux » n'est pas nommé dans
  ce chapitre (le manuel dit « deux demi tangentes de directions différentes »).

### Écarts constatés

- **p.89, Act. 5** : « f(x) = x +1 », avec un blanc suspect avant x. L'énoncé est juste (f(2) = 3) mais dégénéré : (C) est une droite,
  toutes les droites Δ_M et la tangente sont confondues avec elle, et « position limite » perd son sens. Un coefficient ou un exposant a
  sans doute disparu à l'impression ; valeur d'origine [?], non restituée.
- **p.90, Act. 6 2)** : « pour tout réel h » → h ≠ −1 (f(1 + h) = 1/(1 + h)). Recalcul : ζ(h) = h/(1 + h).
- **p.90, Act. 7 2) et 3)** : deux fonctions différentes notées h.
- **p.100, remarque** : « dérivable sur chacun de ces intervalles » ne suffit pas pour appeler E domaine de dérivabilité : ]−∞, 1] ∪ [1, +∞[
  donnerait IR pour x² − 3|x − 1|, que le manuel dit p.99 non dérivable sur IR. Lire « ensemble des réels où f est dérivable ».
- **p.100, Auto-éval. 1, fig. 3** : la courbe dépasse le point marqué en 4 ; borne droite du domaine non dite ([−1,5 ; 4] ou au-delà) [?].
- **p.102, TP1 4)** : inégalité stricte 0 < f(x) − A(x) fausse en x = 0 (différence x²) ; juste pour 0 < |x| < 10⁻².
- **p.98, Auto-éval. 6** : « contenant un réel a » → α ; « x ↦ α⁺ » imprimé pour x → α⁺ ; figures 1, 2, 4, 5 : f n'est définie que d'un côté.
- **p.96, 3.** et **p.108, Ex. 13** : numérotation 1), 2), 2), 4) et 1), 2), 3), 3).
- **p.99, Act. 3 ; p.105, Ex. 7 ; p.107, Ex. 9** : « f : IR → IR » pour une fonction non définie sur tout IR (usage du ch. 2, domaine à trouver).
- **p.107, Ex. 10** : a ≠ b n'est pas dit (nécessaire pour J). **p.109, Ex. 16** : « f admet deux demi tangentes » → la courbe de f.
- **p.91, 95** « en point d'une courbe » [sic, en un point] ; **p.105** « Monter que » [sic], « tel que » [sic, telle] ; **p.111** « tanentielle » [sic].

### Notions du chapitre

1. Nombre dérivé en un point : taux d'accroissement et vitesse instantanée (p.88–90, 92).
2. Tangente à une courbe, équation, tangentes horizontale et verticale (p.89, 91, 93).
3. Approximation affine (p.90–91, 102).
4. Dérivabilité et continuité (p.90, 92).
5. Dérivabilité à droite et à gauche (p.93–94, 96).
6. Demi-tangentes, demi-tangentes verticales (p.95–98).
7. Dérivabilité sur un intervalle, domaine de dérivabilité (p.98–101).

---

## 2.5 Chapitre 5 — Fonctions dérivées, applications (manuel 222371, p.112–135)

**Page de garde (p.112)** — « Fonctions Dérivées-Applications », numéro 5. Plan imprimé : « I) Fonction dérivée · II) Opérations
sur les fonctions dérivées · III) Variations d'une fonction · IV) Extrémum d'une fonction · Travaux pratiques : Problèmes
d'optimisation · Avec l'outil informatique · Exercices et problèmes · Mathématiques et culture ».

**Plan du chapitre**

- **I. Fonction dérivée** (p.113–114) : Activités de découverte 1–3 (p.113) · L'essentiel du cours (p.114) · Auto évaluation 1–2
  (p.114).
- **II. Opération sur les fonctions dérivées** (p.115–118) : Activités de découverte 1–5 (p.115–116) · L'essentiel du cours (p.117) ·
  Auto évaluation 1–5 (p.118).
- **III. Variations d'une fonction** (p.119–122) : Activités de découverte 1–6 (p.119–120) · L'essentiel du cours (p.120) · Auto
  évaluation 1–5 (p.120–122).
- **IV. Extrémums d'une fonction** (p.122–125) : Activités préliminaires 1–2 (p.122–123) · Activités de découverte 3–5 (p.123–124) ·
  L'essentiel du cours (p.124) · Auto évaluation 1–4 (p.124–125).
- **Travaux pratiques** TP1–TP4 (p.126–127) · **Avec l'outil informatique** 1–3 (p.128–129) · **Exercices et problèmes** 1–16
  (p.130–134) · **Mathématiques et culture** (p.135).

### Prérequis et activités préliminaires

Pas de rubrique « Prérequis ». Seule la partie IV a des « Activités préliminaires » (extremums locaux par la définition, lecture
graphique). Supposés connus : ch. 4 (nombre dérivé, dérivabilité, tangente), ch. 2 (sens de variation, extremums, parité), ch. 3 (limites).

### I. Fonction dérivée

**Activités de découverte (p.113)**

- **Act. 1** : point mobile sur un axe (O, i⃗), X(t) = −3t² + 60t ; « la vitesse instantanée V(t) du mobile à l'instant t est égale au
  nombre dérivé de X en t : V(t) = X'(t) ». 1) V(t) ; vitesse initiale. 2) Instant t₀ où la vitesse s'annule, position. 3) Instant t₁ de
  retour à la position initiale, vitesse. Bilan imprimé : « La fonction V : t ↦ X'(t) s'appelle fonction dérivée de la fonction
  X : t ↦ X(t). V se note par X' ». (V(t) = −6t + 60 ; 60 ; t₀ = 10, X = 300 ; t₁ = 20, V = −60 — complément du lecteur.)
- **Act. 2** : fonction dérivée de 1) f : x ↦ −3x + 14 ; 2) f : x ↦ 5x² − 4x + 7 ; 3) g : x ↦ 1/x ; 4) h : x ↦ √x.
- **Act. 3** : 1) g(x) = √(2x − 10) sur [5, +∞[ : a. dérivable sur ]5, +∞[, nombre dérivé en x₀ ; b. fonction dérivée de g. 2) a > 0,
  f(x) = √(ax + b) sur [−b/a, +∞[ : dérivable sur ]−b/a, +∞[, fonction dérivée.

**L'essentiel du cours (p.114) — VERBATIM**

> **Fonction dérivée — Définition** — « Soit f une fonction dérivable sur un intervalle ouvert I (ou une réunion d'intervalles
> ouverts). La fonction dérivée (ou dérivée première ou tout simplement dérivée) de f, notée f ' est la fonction de I dans IR qui à tout
> réel x de I , associe le nombre dérivé de f en x : f ' : I → IR, x ↦ f '(x) »
>
> **Dérivée de fonctions usuelles** (tableau ci-dessous)

| Fonction | Ensemble de définition | Domaine de dérivabilité | Fonction dérivée |
|---|---|---|---|
| f : x ↦ ax² + bx + c (a, b et c sont des réels donnés) | IR | IR | f' : x ↦ 2ax + b |
| En particulier : f : x ↦ c | IR | IR | f' : x ↦ 0 |
| f : x ↦ x | IR | IR | f' : x ↦ 1 |
| f : x ↦ ax + b | IR | IR | f' : x ↦ a |
| f : x ↦ 1/x | IR* | IR* | f' : x ↦ −1/x² |
| f(x) = √(ax + b) | [−b/a, +∞[ si a > 0 ; ]−∞, −b/a] si a < 0 | ]−b/a, +∞[ si a > 0 ; ]−∞, −b/a[ si a < 0 | f' : x ↦ a/(2√(ax + b)) |
| En particulier h : x ↦ √x | [0, +∞[ | ]0, +∞[ | f' : x ↦ 1/(2√x) |

**Auto évaluation (p.114)** — « Préciser l'ensemble de dérivabilité de la fonction f puis déterminer sa fonction dérivée » :

- **1.** a. −3x + 10 ; b. 5x² − 2x + 1 ; c. x√3 ; d. 2 − x²/4.
- **2.** a. √(2x − 1) ; b. √(14 − 7x) ; c. √10 ; d. √(−5x).

Réponses recalculées (complément du lecteur) : 2. a. 1/√(2x − 1) sur ]1/2, +∞[ ; b. −7/(2√(14 − 7x)) sur ]−∞, 2[ ; c. 0 ;
d. −5/(2√(−5x)) sur ]−∞, 0[.

### II. Opération sur les fonctions dérivées

**Activités de découverte (p.115–116)**

- **Act. 1** (p.115) : f et g dérivables sur un intervalle ouvert I, h = f + g, k = λf. 1) x₀ ∈ I : a. par la définition, h dérivable en
  x₀, h'(x₀) ; b. k dérivable en x₀, k'(x₀) ; c. en déduire h' et k' sur I. 2) a. H : IR → IR, x ↦ −7x² + (3/4)x + √x − 5 dérivable sur
  ]0, +∞[, dérivée ; b. K : IR → IR, x ↦ −2/(9x) dérivable sur IR*, dérivée. Bilan : « si f₁, f₂ … fₙ sont des fonctions dérivables sur un
  intervalle I, alors la fonction f₁+f₂ +… +fₙ est dérivable sur I et on a : (f₁+f₂ +… +fₙ)' = f'₁+ f'₂ +… +f'ₙ ».
- **Act. 2** (p.115) : f et g dérivables sur I ouvert, h = f × g. 1) a. Vérifier h(x) − h(x₀) = (f(x) − f(x₀))g(x) + (g(x) − g(x₀))f(x₀),
  puis h dérivable en x₀ et h'(x₀) ; b. en déduire h'. 2) Dérivée de h : IR → IR, x ↦ (7x² + 1)((2/7)x − 5).
- **Act. 3** (p.116) : f dérivable sur I, f² = f × f. 1) f² dérivable, (f²)'. 2) Dérivée de g : IR → IR, x ↦ (5x − 11)². 3) Montrer
  (f³)' = 3f'f² et (f⁴)' = 4f'f³. Bilan : « si n ∈ IN*\{1} alors la fonction fⁿ = f x f x…x f (n facteurs) est dérivable sur I et on a :
  (fⁿ)' = n f'.fⁿ⁻¹ ». « Conséquence » : avec f(x) = x, « (xⁿ)' = n xⁿ⁻¹ ».
- **Act. 4** (p.116) : P(x) = 7x⁴ − x³ − 10x² + x − √5 : dérivable sur IR, dérivée. Bilan : dérivée d'un polynôme
  Pₙ(x) = aₙxⁿ + aₙ₋₁xⁿ⁻¹ + … + a₁x + a₀ : « P'ₙ(x) = n aₙ xⁿ⁻¹ + (n–1) aₙ₋₁ xⁿ⁻² +… + 2a₂ x + a₁ ».
- **Act. 5** (p.116) : P(x) = 4x³ − x² + (2/3)x − 13. 1) P', nature de P'. 2) P'' = (P')' (« P" s'appelle fonction dérivée seconde de P »).
  3) (P'')' est une fonction constante (« notée P⁽³⁾ et s'appelle dérivée d'ordre 3 de P »).

**L'essentiel du cours (p.117) — VERBATIM**

> **Opérations sur les fonctions dérivables — Dérivée de la somme de deux fonctions** — « Théorème : Si f et g sont deux fonctions
> dérivables sur un intervalle I, alors f + g est dérivable sur I et on a : (f+g)' = f ' + g' »
>
> **Dérivée du produit de deux fonctions** — « Théorème : Si f et g sont deux fonctions dérivables sur un intervalle I, alors f.g est
> dérivable sur I et on a : (f.g)' = f '.g + f.g' En particulier si α est une constante, alors (αf)' = α f ' »
>
> **Dérivée du quotient de deux fonctions** — « Théorème: Si f et g sont deux fonctions dérivables sur un intervalle I telles que pour
> tout réel x de I, g(x) ≠ 0, alors 1/g et f/g sont dérivables sur I et on a (1/g)' = −g'/g² et (f/g)' = (f'.g − f.g')/g² »
>
> **Dérivée de la puissance d'une fonction** — « Théorème : Soient f une fonction dérivable sur un intervalle I et n un entier relatif.
> 1) Si n ∈ IN* alors fⁿ est dérivable sur I. 2) Si n < 0 et si f ne s'annule pas sur I, alors fⁿ est dérivable sur I et on a dans les
> deux cas : (fⁿ)' = n f' fⁿ⁻¹ »
>
> **Dérivée d'une fonction polynôme** — « Si P est la fonction polynôme définie sur IR par : P(x) = aₙ xⁿ + aₙ₋₁ xⁿ⁻¹ +…+ a₁ x + a₀ ,
> alors P est dérivable sur IR. Sa fonction dérivée P' est définie par : P'(x) = n aₙ xⁿ⁻¹ + (n–1) aₙ₋₁ xⁿ⁻² +…+ 2a₂ x + a₁ »
>
> **Dérivabilité d'une fonction rationnelle** — « Une fonction rationnelle est dérivable sur son ensemble de définition. Sa dérivée
> s'obtient à l'aide des règles précédentes (dérivée du quotient de deux fonctions et dérivée d'une fonction polynôme) »

**Auto évaluation (p.118)** — ensemble de dérivabilité puis fonction dérivée :

- **1.** a. x² − (5/2)x + 1 ; b. x³/3 − x² + √5 ; c. 2 + x/2 − 2/x ; d. x√3 + 8/x − 1/4.
- **2.** a. (x² − 2)(x + 1) ; b. √2(x − x²)³ ; c. (x²/2 − 1/x)√x ; d. (x + 1/2)²(x − 4).
- **3.** a. (3x − 1)/(x + 2) ; b. x√6 − 6/√x ; c. 1/(1 − √x) ; d. x/(2x − 3)².
- **4.** a. ((x − 1)/(x + 2))² ; b. √x/(1 − x) ; c. (x² − 1)² + (x² − 1)⁻² ; d. x(1 − 1/x)¹⁰.
- **5.** a. |x|(7 − x) ; b. |x − 4||2x + 1| ; c. |1/2 − √x| ; d. 2x³ − |1 − x³|.

Réponses recalculées (complément du lecteur) : 2. a. 3x² + 2x − 2 ; b. 3√2(1 − 2x)(x − x²)² ; d. (x + 1/2)(3x − 15/2) · 3. a. 7/(x + 2)² ;
b. √6 + 3/(x√x) ; c. 1/(2√x(1 − √x)²) sur ]0, 1[ et ]1, +∞[ ; d. −(2x + 3)/(2x − 3)³ · 4. a. 6(x − 1)/(x + 2)³ ;
b. (1 + x)/(2√x(1 − x)²) ; d. (1 − 1/x)⁹(1 + 9/x) · 5. points de non-dérivabilité : a. 0 ; b. −1/2 et 4 ; c. 0 et 1/4 ; d. 1.

### III. Variations d'une fonction

**Activités de découverte (p.119–120)**

- **Act. 1** (p.119) : courbe de f : IR → IR, x ↦ (x − 1)². Tableau à compléter sur ]−∞, 1] et [1, +∞[ : signe de f(x), sens de variation
  de f, signe de f'(x).
- **Act. 2** (p.119) : f dérivable sur [0, 3], courbe donnée (croît de (0 ; 0) à un maximum ≈ 5,4 en 2, décroît jusqu'à ≈ 1,3 en 3).
  1) Sens de variation. 2) Abscisses des points où le coefficient directeur de la tangente est a. positif ; b. négatif. 3) Signe de f' sur
  ]0, 2[ et ]2, 3[. 4) Conjecture sur le lien entre sens de variation et signe de f'(x).
- **Act. 3** (p.119) : [1)] sens de variation (définition ou taux d'accroissement) et tableau : a. 4x − 1 ; b. −(3/4)x + 5 ; c. x² − 1 ;
  d. −(x + 7)² ; e. 1/x. 2) Dérivée et signe de f'(x). 3) Lien entre les deux.
- **Act. 4** (p.120) : f : x ↦ 1/(1 − x). 1) Dérivable sur IR\{1}, dérivée positive sur IR\{1}. 2) f est-elle croissante sur IR\{1} ?
- **Act. 5** (p.120) : 1) f(x) = ax² + bx + c, f' nulle sur IR : montrer que f est constante. 2) a ≠ 0, f(x) = (ax + b)/(x + c) sur
  I = ]−c, +∞[ : a. f' sur I ; b. f' nulle sur I : montrer que f est constante sur I (vérifier f(x) = a).
- **Act. 6** (p.120) : f : x ↦ x/|x|. 1) Dérivable sur IR*, dérivée nulle sur IR*. 2) f est-elle constante sur IR* ?

**L'essentiel du cours (p.120) — VERBATIM**

> **Dérivée et sens de variations d'une fonction — Théorème (admis)** — « Soit f une fonction dérivable sur un intervalle I et de fonction
> dérivée f '. • f ' est nulle sur I, si et seulement si, f est constante sur I. • f ' est positive sur I, si et seulement si, f est
> croissante sur I. • f ' est négative sur I, si et seulement si, f est décroissante sur I. »
>
> **Remarque** — « L'hypothèse I est un intervalle est essentielle (voir activités 4 et 6) »

**Auto évaluation (p.120–122)**

- **1.** (Q.C.M., « la ( ou les ) réponse(s) exacte(s) ») 1) f(x) = x³ − 3x² + 3x sur IR, f'(x) = 3(x − 1)² : a. croissante sur IR ;
  b. décroissante sur IR ; c. on ne peut pas conclure. 2) f(x) = 1 − x² sur IR : a. croissante sur [−1, 1] ; b. décroissante sur [−1, 1] ;
  c. on ne peut pas conclure. 3) f(x) = 1/x − x sur IR* décroissante sur : a. IR* ; b. ]0, +∞[ ; c. ]−∞, 0[. 4) f(x) = 1 + x⁵ sur IR croissante
  sur : a. IR* ; b. IR₊ ; c. IR. (1 a ; 2 aucune de a ni b ; 3 b et c ; 4 a, b et c — complément du lecteur.)
- **2.** (p.121) Domaine de définition et sens de variation : 1) 1 − x − (1/4)x² ; 2) 3x − x³ ; 3) 2x³ + x − 7 ; 4) −3/(x − 2).
- **3.** (p.121) Courbe de f' (f dérivable sur IR) : nulle jusqu'à a (entre −2 et −1), positive entre a et b (b entre 3 et 4), négative
  après b. 1) Que dire de f sur ]−∞, a] ? 2) Sens de variation sur [a, b], [b, +∞[. 3) Comparer a. f(−3) et f(−2) ; b. f(0) et f(1) ; c. f(2) et
  f(3) ; d. f(4) et f(5). 4) Peut-on comparer f(3) et f(5) ?
- **4.** (p.121) f, f' et f'' représentées par (C₁) (pointillés), (C₂), (C₃), α = 1,8. 1) Akram affirme : (C₁) courbe de f', (C₂) de f'', (C₃) de
  f ; a-t-il raison ? 2) Tableaux de variation de f et f'. (Oui — complément du lecteur : (C₃) a ses extremums en −1 et α, zéros de
  (C₁) ; (C₁) a son minimum en 1, zéro de (C₂).)
- **5.** (p.122) Trois fonctions f, g, h et trois dérivées p, q, r à associer. (f–r, g–p, h–q — complément du lecteur.)

### IV. Extrémums d'une fonction

**Activités préliminaires (p.122–123)**

- **Act. 1** (p.122) : f : IR → IR, x ↦ x³ − 3x. 1) a. Vérifier f(x) − 2 = (x + 1)²(x − 2) ; déduire que pour x ∈ ]−∞, 2], f(x) ≤ 2 ;
  b. maximum local au point −1. 2) a. f impaire ; b. minimum local au point 1.
- **Act. 2** (p.123) : courbe (maximum ≈ 4 en −3, minimum 0 en 0, maximum ≈ 1,3 en 2, plonge des deux côtés). a. Extremums locaux, nature ;
  b. extremum global, nature.

**Activités de découverte (p.123–124)**

- **Act. 3** (p.123) : f(x) = x + 1/x sur IR*. 1) a. « Montrer que pour tout x < 0, f(x) – f(1) ≤ 0 » ; b. « pour tout x > 0,
  f(x) – f(–1) ≥ 0 » (voir Écarts) ; c. en déduire deux extremums locaux en a et b. 2) a. f dérivable sur IR*, f' ; b. f'(a) et f'(b).
- **Act. 4** (p.123) : f : IR → IR, x ↦ x(x − 1)². 1) Dérivable sur IR, dérivée. 2) a. Vérifier f'(x) = (x − 1)(3x − 1) ; f' s'annule et change
  de signe en 1 et en 1/3 ; b. sens de variation. 3) Prouver : a. pour x ∈ ]−∞, 1], « f(x) < f(1/3) » ; b. pour x ∈ ]1/3, +∞[, « f(x) > f(1) » ;
  c. en déduire deux extremums locaux.
- **Act. 5** (p.123–124) : f(x) = (x − 1)³ sur IR. 1) Dérivée. 2) f' s'annule en un point α. 3) Sens de variation. 4) Extremum local en α ?

**L'essentiel du cours (p.124) — VERBATIM**

> **Dérivée et extrema d'une fonction — Théorème 1 (admis)** — « Soit f une fonction dérivable sur un intervalle I et x₀ un élément de I.
> Si f admet en x₀ un extremum local, alors f '(x₀) = 0 »
>
> **Théorème 2 (admis)** — « Soit f une fonction dérivable sur un intervalle ouvert I et x₀ un élément de I. Si f ' s'annule en x₀ en
> changeant de signe, alors f admet en x₀ un extremum local »
>
> (deux tableaux de variation) — « f ' (x) : + 0 – ; f(x₀) est un maximum local de f » · « f ' (x) : – 0 + ; f(x₀) est un minimum local
> de f »
>
> « 1- Si la dérivée f ' s'annule et ne change pas de signe en x₀, alors f n'admet pas d'extremum local en x₀. (Exemple : f : x ↦ x³ )
> 2- Une fonction non dérivable en un point peut avoir un extremum en ce point. (Exemple : la fonction f : x ↦ |x| n'est pas dérivable en
> 0, mais admet un minimum en ce point) »

**Auto évaluation (p.124–125)**

- **1.** Vrai ou Faux : 1) « Tout maximum global est aussi un maximum local. » 2) « Tout maximum local est aussi un maximum global. »
  3) « Une fonction peut avoir deux maximums globaux distincts. » 4) « Une fonction peut avoir deux maximums locaux distincts. »
- **2.** (p.125) Courbe de f' (zéro simple en −1, maximum 4 en 0, tangente à l'axe en 2). 1) Signe de f'. 2) f admet-elle un extremum en a. 0 ;
  b. 1 ; c. 2 ; d. −1 ? nature, justification.
- **3.** (p.125) f(x) = 3x⁴ − 2x³ + 1/8 sur IR. 1) Dérivabilité, tableau de variation. 2) Extremum global. 3) Signe de f.
- **4.** (p.125) f : IR → IR, x ↦ x³ − 3x + 2. 1) Tableau de variation. 2) Extremums. 3) f(−2), signe de f(x).

Réponses recalculées (complément du lecteur) : 1. V, F, F (la valeur du maximum global est unique), V · 2. seulement en −1, minimum ·
3. minimum global 1/16 en 1/2, f > 0 · 4. maximum local 4 en −1, minimum local 0 en 1 ; f(−2) = 0 ; négatif avant −2, positif ou nul après.

### Travaux pratiques (p.126–127)

« PROBLEMES D'OPTIMISATION »

- **TP1** (p.126) : caisse cubique d'arête r = 80 cm contre un mur, échelle de longueur L = 2,5 m en contact avec une arête horizontale
  supérieure ; hauteur maximale h atteinte le long du mur. Modèle : O arête de la caisse, repère (O, i⃗, j⃗), A(r, −r), Δ = (BC) : y = ax,
  h = AC, L = BC. 1) Coordonnées de B en fonction de a et r. 2) Montrer que « h² = L² − r² − 2r²/a + r²/a² » [sic, signe faux, voir
  Écarts]. 3) f : a ↦ même expression (a > 0) : variations. 4) Valeur maximale de h (arrondir à 1 cm près).
- **TP2** (p.127) : terrain en triangle équilatéral ABC de 100 m de côté ; maison rectangulaire EFHG, E et F sur [AB], G sur [AC], H sur
  [BC]. 1) x = AE : a. AE = BF ; b. S(x) = √3(100 − 2x)x. 2) Variations de S. 3) Dimensions pour une surface maximale. (x = 25 m ;
  50 m sur 25√3 ≈ 43,3 m ; 1250√3 ≈ 2165 m² — complément du lecteur.)
- **TP3 — Polynôme nul** (p.127) : si P(x) = ax³ + bx² + cx + d est nul pour tout x alors a = b = c = d = 0 : 1) d = 0 ; 2) P', c = 0 ;
  3) P'', b = 0 ; 4) a = 0. Bilan : un polynôme est nul si et seulement si tous ses coefficients sont nuls ; « Deux polynômes sont égaux si et
  seulement si leurs coefficients son [sic] identiques ».
- **TP4** (p.127) : f(x) = 1 + x + x² + … + x⁵⁰ (1). 1) f(1). 2) a. Deuxième expression (2) pour x ≠ 1 ; b. S = 2⁰ + 2¹ + 2² + … + 2⁵⁰.
  3) a. f'(x) à partir de (1) ; b. à partir de (2) ; en déduire T = 1 + 2 × 2 + 3 × 2² + 4 × 2³ + … + 50 × 2⁴⁹. (51 ; S = 2⁵¹ − 1 ;
  T = 49 × 2⁵⁰ + 1 — complément du lecteur.)

### Avec l'outil informatique (p.128–129)

- **1** (p.128) : TP2 au logiciel de géométrie (Cabri Géomètre II plus). 1) Échelle 1/1000, construction affichant x = AE et S(x) (la figure
  montre x = 1,98 cm et S(x) = 20,71 cm²). 2) Faire varier E, valeur approchée de x où S est maximale. 3) Comparer avec TP2.
- **2 — Signe d'une expression** (p.128) : g(x) = (1/3)x³ − x − 1 sur IR ; f(x) = (1/12)x⁴ − (1/2)x² − x. 1) Vérifier g = f'. 2) Tracer (C_f).
  3) « vérifier que f possède trois extremums » x₁ < x₂ < x₃ [faux, voir Écarts], encadrement d'amplitude 0,5. 4) Excel : valeurs
  approchées à 2 décimales. 5) Tableau de signes de g.
- **3 — Dérivée p-ème d'une fonction polynôme** (p.129) : programme Turbo Pascal « Derivee_peme » : lit n (degré), p (ordre), les
  coefficients coef[1..n+1] (coef[i] = coefficient de xⁱ⁻¹) ; si p > n affiche 0 ; sinon, p fois, coef[i] := coef[i]*(i−w) ; affiche
  coef[p+1] + coef[i]*x^(i−p−1). Application : dérivée 3ᵉ de h(x) = 2x⁵ − 3x⁴ − 5x² + 2x − 8. (120x² − 72x — complément du lecteur.)

### Exercices et problèmes (p.130–134)

- **Ex. 1** (p.130) : ensemble de dérivabilité et dérivée : f(x) = 2x(x³ − x² + 2) ; g(x) = x²√x ; h(x) = (2x + 1)/(2 − x) ;
  l(x) = (x² − 1)/(1 − √x) ; k(x) = (1 − 2x)⁵ ; m(x) = (3x + 1)³/(1 − x).
- **Ex. 2** (p.130) : a. domaine de définition, b. dérivabilité et dérivée, c. sens de variation : 1) 1 − x² + (1/3)x³ ; 2) 1/(x² − 1) ;
  3) (x² + 1)/(x − 1) ; 4) x − √x.
- **Ex. 3** (p.130) : f dérivable sur IR. 1) f paire : montrer f'(−x₀) = −f'(x₀) (partir de f'(−x₀) = lim x→−x₀ (f(x) − f(−x₀))/(x − (−x₀)),
  poser t = −x) ; f' impaire. 2) f impaire ⇒ f' paire. 3) Vérifier sur des exemples.
- **Ex. 4** (p.130) : courbe (C) de f' (zéros −2, 1, 3 ; f'(0) = 3 ; maximum ≈ 4 vers −1 ; minimum ≈ −2 vers 2). 1) Sens de variation de
  f. 2) Allure de la courbe de f passant par A(2 ; 6), B(−1 ; 1), C(−3 ; −1).
- **Ex. 5** (p.131) : fig. 1 (C_f), parabole de sommet (2 ; 1), zéros 1 et 3, f(0) = −3 ; fig. 2 (C_g), minimum −3 en 1, maximum −2 en 2.
  1) Tableau de signe de f. 2) Tableau de variations de g. 3) f peut-elle être la dérivée de g ? (« le maximum possible d'arguments »).
- **Ex. 6** (p.131) : f : x ↦ ax³ + ax² + bx + c. 1) a, b, c sachant : a. tangente T : y = −5x + 1 au point d'abscisse 0 ; b. extremum en 1.
  2) Variations.
- **Ex. 7** (p.131) : f(x) = (ax² + bx + c)/(x + 1). 1) f'(x). 2) a, b, c sachant : a. extremum égal à 1 en 0 ; b. (C) passe par A(−2, −3).
  « Pour la suite, on prendra a = b = c =1. » 3) a. Tableau de variations ; b. comparer (1 + 2005 × 2006)/2006 et (1 + 2006 × 2007)/2007.
- **Ex. 8** (p.132) : f : IR → IR, x ↦ x² − 2|x| + 3. 1) Dérivabilité en 0. 2) Fonction dérivée. 3) a. Tableau de variations ; b. f(x) ≥ 2.
- **Ex. 9** (p.132) : (C_f') de f' (zéros −2, −1, 1, 2 ; maximum 4 en 0 ; deux minimums ≈ −2,25 vers ±1,6). 1) a. Nombre d'extremums de f ;
  b. nature. 2) Tableau de variation. 3) (C_f) passe par A(0, 1) : tangente T en A. 4) Nombre de tangentes à (C_f) de coefficient directeur m,
  suivant m.
- **Ex. 10** (p.132) : courbe de f dérivable sur ]0, +∞[ (zéros 1 et 3, minimum −1/2 en 2, asymptote tracée y = 2, tangente en 3 passant par
  (1 ; −2) et (5 ; 2)). 1) a. lim x→+∞ f(x), lim x→0⁺ f(x) ; b. f'(2), f'(3) ; c. f(x) < 0 et f'(x) < 0. 2) f = F' : a. sens de variation de F ;
  b. allure de (C_F) par A(1/2, 1), B(2, 0), C(3, −1/2).
- **Ex. 11** (p.133) : f(x) = ax + b + c/(x + 2) sur IR\{−2}, tableau : −∞ ↗ −6 en −3 ↘ −∞ en −2⁻ ; +∞ en −2⁺ ↘ −2 en −1 ↗ +∞ ; f' nulle
  en −3 et −1. [1)] Compléter le tableau. 2) a. f'(x) en fonction de a, b, c ; b. calculer a, b, c. 3) Nombre de solutions de f(x) = m suivant m.
- **Ex. 12** (p.133) : ballon, h(t) = −t² + 6t + 2 (m, s). 1) a. Instants où h(t) = 7 (−t² + 6t − 5 = (1 − t)(t − 5)) ; b. période où la hauteur
  dépasse 7 m. 2) Hauteur maximale et instant.
- **Ex. 13** (p.133) : P : y = 1 − x², tangente T en M₀(x₀, y₀), x₀ > 0, coupe les axes en A et B. 1) Figure. 2) A((x₀² + 1)/(2x₀), 0) et
  B(0, x₀² + 1). 3) Aire de OAB : g(x₀) = (x₀² + 1)²/(4x₀). « 5) » [sic, 4)] x₀ pour que l'aire soit minimale.
- **Ex. 14** (p.133) : ζ : y = x², repère orthonormé. 1) M ∈ ζ d'abscisse x, A(0, 1) : AM² en fonction de x. 2) Points de ζ les plus proches de A.
- **Ex. 15** (p.133–134) : producteur de pommes, cueillette en une seule journée ; fin octobre, prix 800 D la tonne, qui diminue de 10 D par
  jour ; production initiale 60 t, qui augmente d'une tonne par jour. Quel jour vendre ?
- **Ex. 16** (p.134) : quatre maisons aux sommets d'un carré ABCD de côté 2 km. Projet 1 : les deux diagonales ; projet 2 : segment [MN] relié aux
  sommets, à la distance x des côtés (DH = x). 1) L₁. 2) L₂ = 2 − 2x + 4√(1 + x²). 3) a. u : x ↦ √(1 + x²) dérivable sur IR,
  u'(x) = x/√(1 + x²) ; b. dérivée de f : x ↦ 2 − 2x + 4√(1 + x²) ; c. signe de f' sur I = [0, 1], x₀ tel que f(x₀) soit « un minimum absolu »
  de f sur I. 4) L₂ pour x = x₀, comparer à L₁. 5) x = x₀ : a. α = angle DMH (α ∈ ]0, π/2[), tgα, α ; b. angles DMN, AMN, AMD. Commentaire :
  angles de 120° en M et N, règle des alvéoles d'abeilles.

Réponses recalculées (complément du lecteur) : Ex. 1 : 8x³ − 6x² + 4 ; (5/2)x√x ; 5/(2 − x)² ; k' = −10(1 − 2x)⁴ ;
m' = (3x + 1)²(10 − 6x)/(1 − x)² · Ex. 2 : x² − 2x ; −2x/(x² − 1)² ; (x² − 2x − 1)/(x − 1)² ; 1 − 1/(2√x), minimum en 1/4 · Ex. 5 : non
(g'(2) = 0 mais f(2) = 1) · Ex. 6 : a = 1, b = −5, c = 1 · Ex. 7 : f'(x) = (ax² + 2ax + b − c)/(x + 1)², a = b = c = 1 ; f(2005) < f(2006) ·
Ex. 8 : non (−2 et 2) ; minimum 2 en ±1 · Ex. 9 : 4 extremums, maximums en −2 et 1, minimums en −1 et 2 ; y = 4x + 1 · Ex. 10 : 2, +∞ ; 0, 1 ;
]1, 3[, ]0, 2[ · Ex. 11 : a = 1, b = −2, c = 1 ; m < −6 ou m > −2 : 2 solutions, m = −6 ou −2 : 1, entre : 0 · Ex. 12 : 1 s et 5 s ; 4 s ; 11 m à
3 s · Ex. 13 : x₀ = √3/3 · Ex. 14 : AM² = x⁴ − x² + 1 ; (±√2/2 ; 1/2) · Ex. 15 : 10 jours après (49 000 D contre 48 000 D) · Ex. 16 : L₁ = 4√2 ≈
5,66 km ; x₀ = √3/3 ; L₂ = 2 + 2√3 ≈ 5,46 km ; α = 30° ; 120° partout.

### Mathématiques et culture (p.135)

« Aperçu historique » : Newton (1642–1727) et Leibniz (1646–1716), « deux grands noms attachés au calcul différentiel: calcul sur les
dérivées » ; Newton appelle les dérivées « fluxions » ; Leibniz utilise la notation dy/dx ; Cauchy (1789–1857), « fondateur de la notion de
limite », donne une construction mathématique satisfaisante du calcul différentiel et intégral. Portrait d'Augustin Cauchy.

### Vocabulaire et notations officiels

- « fonction dérivée », « dérivée première », « dérivée », « dérivée seconde », « dérivée d'ordre 3 », « dérivée p-ème », « ensemble de
  dérivabilité » et « domaine de dérivabilité » (synonymes), « sens de variation(s) », « tableau de variation », « extremum local / global »,
  « maximum local », « minimum absolu » (p.134, pour global), « s'annule en x₀ en changeant de signe », « problèmes d'optimisation ».
- Pluriels employés : « extremums », « extrema », « extrémums », « maximums ».
- Notations : f', P'', P⁽³⁾, (f.g)', fⁿ ; (C_f), (C_f') ; « positive » veut dire ≥ 0 ; tgα (et non tan α) ; dy/dx seulement en culture.

### Bornes de scope

- ✅ INCLUS : dérivées de ax² + bx + c, 1/x, √(ax + b), xⁿ ; somme, produit, quotient, inverse, puissance entière relative ; polynômes et
  fonctions rationnelles ; fonctions avec valeur absolue par morceaux ; signe de f' et variations sur un intervalle ; extremums locaux ; lecture
  de la courbe de f' ; dérivée seconde et d'ordre p d'un polynôme ; optimisation.
- ⛔ ABSENT de tout le manuel (grep) : théorème des accroissements finis, primitive (l'Ex. 10 2) dit « f est la fonction dérivée d'une fonction
  F », sans le mot).
- ⛔ ABSENT DU CHAPITRE : règle générale de dérivation d'une composée (seuls √(ax + b) et fⁿ ; la dérivée de √(1 + x²), Ex. 16, est à
  démontrer) ; dérivées des fonctions trigonométriques ; point d'inflexion (chapitre 6, p.145 et suivantes) ; stricte monotonie déduite
  de f' > 0 (le théorème ne parle que de croissante et décroissante).

### Écarts constatés

- **p.126, TP1 — GRAVE** : la formule imprimée h² = L² − r² − 2r²/a + r²/a² est fausse. AB = r + r/a, donc
  h² = L² − (r + r/a)² = L² − r² − 2r²/a − r²/a². De plus la démarche ne donne pas de maximum : f juste est croissante sur ]0, +∞[, et a n'est pas
  libre puisque L et r sont fixés. Recalcul direct : h = r(1 + a) et r²(1 + a)²(1 + a²)/a² = L² donnent a ≈ 1,69 (ou 0,59), donc h ≈ 2,15 m.
  Ne pas reprendre ce TP tel quel.
- **p.128, Outil 2 — GRAVE** : « f possède trois extremums » est faux. g(x) = x³/3 − x − 1 a pour maximum local g(−1) = −1/3 < 0 : une seule
  racine, x ≈ 2,10 ; f a un seul extremum (minimum). En outre x₁, x₂, x₃ désignent les abscisses et non les extremums.
- **p.123, Act. 3 1)** : f(1) et f(−1) sont intervertis. Les inégalités imprimées sont vraies mais n'aident pas ; pour conclure il faut
  f(x) − f(−1) ≤ 0 si x < 0 (maximum local −2 en −1) et f(x) − f(1) ≥ 0 si x > 0 (minimum local 2 en 1).
- **p.123, Act. 4 3)** : inégalités strictes fausses en x = 1/3 (a.) et en x = 1 (b.) ; lire ≤ et ≥. « ]1/3 , +∞] » [sic, +∞[].
- **p.124, Remarque 1** : « f' s'annule sans changer de signe » donnée comme suffisante pour conclure à l'absence d'extremum local ; faux si f' est nulle sur tout un intervalle autour de x₀ (fonction constante). Ne pas en faire une règle générale (relevé par la R-7).
- **p.124, Théorème 1** : énoncé sur « un intervalle I » quelconque ; faux si x₀ est une borne de I (x ↦ x sur [0, 1], maximum en 1,
  dérivée 1). Il faut I ouvert, comme dans le théorème 2.
- **p.130, Ex. 4 2)** : points incompatibles avec la courbe de f' : l'aire négative sur [−3, −2] dépasse l'aire positive sur [−2, −1], donc
  f(−1) < f(−3), alors que B et C donnent 1 > −1. Seule l'allure (sens de variation) est exploitable.
- **p.132, Ex. 10 2) b.** : même défaut : F croît de 1/2 à 1 puis f ≥ −1/2 sur [1, 2], donc F(2) > 1/2, alors que B donne F(2) = 0.
- **p.115, Act. 2 1) a.** : « pour tout réel x₀ de I » → pour tout réel x de I. **p.120, Act. 5 2)** : la fonction est nommée g puis f.
- **p.127–128, TP2** : rectangle nommé EFHG puis EFGH ; sur la figure, l'ordre des sommets est E, F, H, G.
- **p.134, Ex. 16** : M et N ne sont pas marqués sur la figure (extrémités du segment central, M au-dessus de H).
- **Numérotations** : p.119 Act. 3 et p.133 Ex. 11 sans « 1) » ; p.133 Ex. 13 passe de 3) à 5) ; p.130 Ex. 1, seules trois lignes numérotées pour
  six fonctions ; p.130 Ex. 2 3) flèche → au lieu de ↦ ; p.121 l'indice de (C₁) manque sur la figure.
- **Titres** : « Opérations » (plan) et « Opération » (p.115) « sur les fonctions dérivées », mais « dérivables » dans l'essentiel (p.117, juste) ;
  « Extrémum(s) » [sic].
- Coquilles : p.120 « trois réel donnés », p.126 « à 1cm prés », p.127 « son identiques », p.130 « précèdents », p.129 « dégré ».

### Notions du chapitre

1. Fonction dérivée et dérivées usuelles (p.113–114).
2. Dérivée d'une somme, d'un produit, d'un quotient, d'une puissance (p.115–118).
3. Dérivée d'un polynôme et d'une fonction rationnelle, dérivées successives (p.116–118, 129).
4. Signe de la dérivée et sens de variation (p.119–121).
5. Lire la courbe de f' : lien entre f, f' et f'' (p.121–122, 125, 130–132).
6. Extremums locaux et dérivée (p.122–125).
7. Problèmes d'optimisation (p.126–128, 133–134).

---

## 2.6 Chapitre 6 — Étude de fonctions 1 : exemples de fonctions polynômes (manuel 222371, p.136–161)

**Page de garde (p.136)** — bandeau « Etude de Fonctions 1 / Exemples de Fonctions Polynômes », numéro 6 ; encadré
« PLAN DU CHAPITRE » : « I) Fonctions affines, fonctions affines par intervalles · II) Fonctions trinômes du second
degré · III) Fonctions polynômes du troisième degré · IV) Fonctions polynômes du quatrième degré bicarrées · Travaux
pratiques · Avec l'outil informatique · Exercices et problèmes · Mathématiques et culture ». Bandeau courant (p.137) :
« Etude de fonctions 1 : exemples de fonctions polynômes ».

**Plan du chapitre**

- **I. Fonctions affines, fonctions affines par intervalles** (p.137–139) : Activités préliminaires 1–3 (p.137) ·
  Exemple (les trois voyageurs, p.137) et « Eléments de solution » (p.138) · Auto évaluation 1–3 (p.139). **Pas
  d'« Essentiel du cours »** dans cette partie.
- **II. Fonctions trinômes du second degré** (p.140–143) : Activités préliminaires 1–3 (p.140) · L'essentiel du cours
  (p.140) · Exemple (p.140–141) et Eléments de solution (p.141–142) · Auto évaluation 1–4 (p.142–143).
- **III. Fonctions polynômes du troisième degré** (p.144–148) : 1) Equations du troisième degré : Activités
  préliminaires 1, Activités de découverte 2, Application, Point de méthode, Auto évaluation 1–2 (p.144–145) ·
  2) Etude d'exemples de fonctions polynômes du troisième degré : Activités de découverte (p.145), L'essentiel du cours
  (point d'inflexion, p.145), Exemple et Solution (p.145–147), Auto évaluation 1–3 (p.147–148).
- **IV. Fonctions polynômes du quatrième degré bicarrées** (p.148–152) : 1) Equations du quatrième degré bicarrées :
  Activités de découverte 1–2, Point de méthode, Auto évaluation 1–2 (p.148–149) · 2) Etude de fonctions polynômes du
  quatrième degré bicarrées : Exemple et Solution (p.149–151), Auto évaluation 1–3 (p.151–152).
- **Travaux pratiques** TP1–TP2 (p.153) · **Avec l'outil informatique** 1–3 (p.154) · **Exercices et problèmes** 1–25
  (p.155–160) · **Mathématiques et culture** (p.161).

### Prérequis et activités préliminaires

Prérequis mobilisés (non listés comme tels par le manuel) : droites parallèles et orthogonales en repère orthonormé,
changement d'origine du repère, équations et inéquations du second degré, translation, continuité, dérivabilité (à
gauche, à droite), limites de polynômes, branches paraboliques (chapitres 3 à 5 du manuel). Les activités
préliminaires sont transcrites dans chaque partie.

### I. Fonctions affines, fonctions affines par intervalles (p.137–139)

**Activités préliminaires (p.137)**

- **Act. 1** (p.137) : dans un repère orthonormé (O, i⃗, j⃗), droites D : y = ax + b et D′ : y = a′x + b′ (a, b, a′,
  b′ réels donnés). a. Condition de parallélisme de D et D′. b. Condition d'orthogonalité de D et D′.
- **Act. 2** (p.137) : a et b deux réels. 1) Dans un repère orthogonal (O, i⃗, j⃗) du plan, droite D : y = ax + b et un
  point A(α, β) de D. a. Montrer qu'une équation de D dans le repère (A, i⃗, j⃗) est Y = aX. b. Vérifier que D est la
  droite passant par A et le point B(1, a) dans le repère (A, i⃗, j⃗). 2) Application : (C) (figure) est la courbe
  d'une fonction f dérivable sur IR ; f′(1) = 3 et f′(−1) = −9. Construire les tangentes à (C) aux points A et B.
  Figure : A(1 ; 5), B(−1 ; 7), minimum local (0 ; 3), maximum local (2 ; 7).
- **Act. 3** (p.137) : a et b réels. Donner, suivant le signe de a, les variations de la fonction affine f définie sur
  IR par f(x) = ax + b.

**Exemple (p.137) et « Eléments de solution » (p.138)**

- Trois voyageurs partent d'une même ville et suivent la même route : un piéton part à 8 h (heure zéro du
  chronomètre) à 6 km/h ; un cycliste part après une demi-heure à 18 km/h ; un automobiliste part 5 mn après le départ
  du cycliste à 90 km/h. « A 10h du matin, chacun d'eux atteint sa destination. » De combien de kilomètres
  l'automobiliste sera-t-il devancé par le piéton et en avance sur le cycliste ?
- Solution imprimée : fonctions du temps (en heures) définies sur [0,2] : p(t) = 6t ; c(t) = { 0 si t < 1/2 ;
  18(t − 1/2) si t ≥ 1/2 } ; a(t) = { 0 si t < 7/12 ; 90(t − 7/12) si t ≥ 7/12 }. « p est une fonction affine, c et a
  sont des fonctions affines par intervalles, elles modélisent les parcours effectués respectivement par le piéton, le
  cycliste et l'automobiliste. Elles sont toutes croissantes sur [0,2] ». Graphique (P), (C), (A) en km et mn.
  Condition : 18(t − 1/2) ≤ 90(t − 7/12) ≤ 6t d'où 29/48 ≤ t ≤ 30/48 ; donc pour (1/48) × 90 km, « c'est-à-dire pour
  1,875 km ».

**Auto évaluation (p.139)**

- **1.** f(x) = { 2x si x < 1 ; |x − 3| + 1 si x ≥ 1 } ; (C) sa courbe dans un repère orthogonal (O, i⃗, j⃗). 1) a.
  Continuité de f sur IR. b. Tracer (C). c. Dérivabilité de f sur IR. 2) a. Écrire f(x) sans valeur absolue. b.
  Résoudre dans IR, graphiquement puis par le calcul, 3f(x) − x > 0. 3) Résoudre graphiquement dans IR × IR le
  système { 3y ≤ x ; y ≥ f(x) }.
- **2.** f(x) = { −x − 4 si x ≤ 0 ; 2x − 4 si 0 < x ≤ 3 ; 2 si x > 3 } ; (C) en repère orthonormé. 1) a. Continuité
  et dérivabilité de f sur IR. b. Tracer (C). 2) Résoudre dans IR, graphiquement puis par le calcul,
  2f(x) − x + 5 > 0. 3) Hachurer la partie E du plan, ensemble des points M(x, y) vérifiant y ≤ 0, 2y ≥ −x et
  y ≥ f(x), puis calculer son aire.
- **3.** f(x) = { |x + 3| si x ≤ 0 ; |2x − 3| si x > 0 } ; (C) en repère orthonormé. 1) a. Continuité et dérivabilité
  de f sur IR. b. Tracer (C). 2) a. Écrire f(x) sans valeur absolue. b. Résoudre dans IR, graphiquement puis par le
  calcul, f(x) ≤ x. 3) Résoudre graphiquement dans IR² le système { y ≥ f(x) ; y ≤ x }.

### II. Fonctions trinômes du second degré (p.140–143)

**Activités préliminaires (p.140)**

- **Act. 1** : résoudre dans IR : (E₁) x² − 3x − 4 = 0 ; (E₂) 2x² + 2√3 x + 1 = 0 ; (E₃) x² + 4x + 5 = 0 ;
  (E₄) x² − 4x + π = 0 ; (E₅) 2x² − 4x + 5 = 0 ; (E₆) x² − 2√2 x + 3 = 0.
- **Act. 2** : résoudre dans IR : (E₁) x² + 2x + 7 < 0 ; (E₂) x² − 2√2 x + 1 > 0 ; (E₃) −3x² + 18x − 27 < 0 ;
  (E₄) 2x² − 4x − 3 ≥ 0 ; (E₅) x² − 2√2 x − 3 ≤ 0 ; (E₆) 2x² − √2 x + 3 > 0.
- **Act. 3** : dans un repère orthogonal, paraboles P : y = x² et P′ : y = x² − 3x + 1. 1) Tracer P. 2) a. Axe et
  sommet de P′. b. Montrer que P′ est l'image de P par une translation dont on déterminera le vecteur. c. Tracer P′.

**L'essentiel du cours (p.140)**

> « Soient a, b et c trois réels tels que a ≠ 0. On considère la fonction f définie sur IR par f(x) = ax² + bx + c et
> (C) sa courbe représentative dans un repère orthogonal du plan. On a :
>
> f est une fonction dérivable sur IR et pour tout x ∈ IR, f′(x) = 2ax + b.
>
> (C) est la parabole d'équation y = ax² + bx + c, de sommet le point S( −b/(2a) , (4ac − b²)/(4a) ) et d'axe de
> symétrie la droite (Δ) : x = −b/(2a). »

**Exemple (p.140–141)**

- 1) u(x) = −x² + 4x + 5 ; (C) sa courbe en repère orthogonal. a. Branches infinies de (C). b. Équation de la
  tangente T à (C) au point A d'abscisse 3. c. Tracer T et (C). 2) f(x) = { −x + 5 si x < 0 ; u(x) si x ≥ 0 }. a.
  Tracer d'une autre couleur la courbe (C′) de f. b. Tableau de variations de f. 3) Continuité et dérivabilité de f en
  0, interprétation géométrique. 4) Position relative de (C′) et de la droite (d) : y = 8. 5) (Δ) : y = α (α ∈ IR) :
  graphiquement, suivant α, nombre de points d'intersection de (C′) et (Δ). 6) Résoudre graphiquement f(x) > x + 5.
- **Eléments de solution (p.141–142)** : 1) a. lim x→−∞ u(x) = lim x→+∞ u(x) = −∞ ; lim x→−∞ u(x)/x = +∞ et
  lim x→+∞ (−x²/x) = −∞. « Les branches infinies de la courbe (C) sont des branches paraboliques de direction celle de
  l'axe (O, j⃗). » b. T : y = −2x + 14, A(3, 8). (C) est la parabole d'axe D : x = 2 et de sommet S(2, 9). 2) b.
  f décroît de +∞ à 5 sur ]−∞, 0], croît de 5 à 9 sur [0, 2], décroît de 9 à −∞ sur [2, +∞[. 3) Limites à gauche et à
  droite égales à 5 = f(0) : continue ; f′_g(0) = −1 et f′_d(0) = 4 ; deux demi-tangentes en I(0, 5), de coefficients
  directeurs −1 à gauche et 4 à droite. 4) et 5) tableaux ci-dessous. 6) S_IR = ]−∞, 3[ − {0}.

| x | ]−∞, −3[ | ]−3, 1[ | ]1, 3[ | ]3, +∞[ |
|---|---|---|---|---|
| Position | (C′) au dessus de (d) | (C′) au dessous de (d) | (C′) au dessus de (d) | (C′) au dessous de (d) |

| a [sic, lire α] | ]−∞, 5[ | 5 | ]5, 9[ | 9 | ]5, +∞[ [sic, lire ]9, +∞[] |
|---|---|---|---|---|---|
| Nombre d'éléments de (Δ) ∩ (C′) | 1 | 2 | 3 | 2 | 1 |

**Auto évaluation (p.142–143)**

- **1.** f(x) = x² − 2x − 3 ; (C) en repère orthogonal, S son sommet. 1) a. Montrer que la translation de vecteur OS⃗
  transforme la parabole P : y = x² en (C). b. Équation de (C) dans (S, i⃗, j⃗). c. Tracer (C). 2) Déterminer
  graphiquement les points d'intersection de (C) avec l'axe des abscisses ; retrouver par le calcul. 3) Tracer dans
  (O, i⃗, j⃗) les courbes de −f et de |f|. 4) Résoudre graphiquement dans IR × IR (x² − 2x − 3)² − y² ≥ 0.
- **2.** f : x ↦ 2x² + 3x − 2. 1) Tracer la parabole (C) (donner axe et sommet). 2) Intersections de (C) avec les axes.
  3) g(x) = −f(x) ; construire dans le même repère les courbes de g(x) = −f(x), h(x) = |f(x)| et k(x) = f(x) + 3 (en
  expliquant à chaque fois la construction).
- **3.** 1) f(x) = −x² + x + 2, g(x) = x² + 2x − 1 ; courbes (C) et (C′). a. Intersections de (C) et (C′) avec l'axe
  des abscisses. b. Points d'intersection de (C) et (C′). c. Tracer. 2) Hachurer la région des points M(x, y) :
  x ∈ [−3/2, 1] et y ∈ [f(x), g(x)] [sic, voir Écarts].
- **4.** (C) (figure) est une parabole représentant f(x) = ax² + bx + c. Figure : sommet (1 ; 4), points (−1 ; 0),
  (3 ; 0), (0 ; 3). 1) Par le graphique : a. tableau de variations, axe de symétrie et sommet ; b. retrouver a, b, c.
  2) Équation de la tangente à (C) au point d'abscisse −1.

### III. Fonctions polynômes du troisième degré (p.144–148)

#### 1) Equations du troisième degré (p.144–145)

- **Activités préliminaires — Act. 1** (p.144) : résoudre dans IR : (E1) x³ − 1 = 0 ; (E2) 8x³ + 12x² + 6x + 1 = 0 ;
  (E3) x³ − 4x² + x < 0 ; (E4) (x − 2)(x − 3) − 2x + 6 + (x − 3)³ ≤ 0.
- **Activités de découverte — Act. 2** (p.144) : f(x) = ax³ + bx² + cx + d (a, b, c, d réels donnés). 1) Si
  a + b + c + d = 0, vérifier que 1 est un zéro de f. 2) Si a − b + c − d = 0, vérifier que −1 est
  un zéro de f. 3) x₀ est un zéro de f. a. Écrire f(x) = (ax³ + bx² + cx + d) − (ax₀³ + bx₀² + cx₀ + d) ; en déduire
  que pour tout x ∈ IR, f(x) = a(x³ − x₀³) + b(x² − x₀²) + c(x − x₀). b. Factoriser alors f(x).
- **Application** (p.144) : (E) : x³ − 2x² − 4x + 3 = 0. Vérifier que 3 est une solution puis déterminer les deux
  autres.

**Point de méthode (p.144)**

> « Pour résoudre, dans IR, une équation du troisième degré (E) : ax³ + bx² + cx + d = 0, on pourra factoriser
> l'expression ax³ + bx² + cx + d soit directement soit en déterminant une solution apparente x₀ de (E), écrire
> ax³ + bx² + cx + d = a(x³ − x₀³) + b(x² − x₀²) + c(x − x₀) puis factoriser cette expression. En particulier : si
> a + b + c + d = 0 alors 1 est une solution de (E) et si a − b + c − d = 0 alors −1 est une solution de (E). »

**Auto évaluation (p.144–145)**

- **1.** Résoudre dans IR : (E₁) x⁶ − 1 = 0 ; (E₂) (x² + 3x − 3)/(x + 1) − 1/(2x) = 0 ; (E₃) x³ − 4x² + x + 6 > 0 ;
  (E₄) −2x³ − x² + 5x − 2 ≤ 0 (vérifier que −2 est une solution).
- **2.** Déterminer une fonction polynôme de degré 3 dont on connaît trois zéros distincts α, β et γ. Existe-t-il
  d'autres fonctions polynômes de degré 3 ayant les mêmes zéros ?

#### 2) Etude d'exemples de fonctions polynômes du troisième degré (p.145–148)

- **Activités de découverte** (p.145, non numérotée) : f(x) = x³, (C) en repère orthogonal. 1) a. Variations. b. f
  impaire ; que dire de (C) ? c. Branches infinies. 2) a. Tangente T₀ à (C) en O. b. Vérifier que (C) traverse T₀ en
  O. « On dit que O est un point d'inflexion de (C). » 3) a. Tangente T₁ au point I d'abscisse 1. b. (C)
  traverse-t-elle T₁ en I ? 4) Tracer T₀, T₁ et (C). 5) Signe de la dérivée seconde de f sur IR. Que remarquez-vous ?

**L'essentiel du cours (p.145)**

> « Soient x₀ un réel et f une fonction dérivable sur un intervalle ouvert I contenant x₀. (C) est sa courbe dans un
> repère orthogonal (O, i⃗, j⃗).
>
> **Point d'inflexion — Définition** : Le point M₀(x₀, f(x₀)) est dit point d'inflexion de la courbe (C) si cette courbe
> traverse sa tangente en ce point.
>
> **Théorème (admis)** : Si f est deux fois dérivable sur I alors le point M₀(x₀, f(x₀)) est point d'inflexion de la
> courbe (C) si et seulement si la dérivée seconde de f s'annule en changeant de signe en x₀. »

(Figure : cubique, max (−1 ; 5), min (1 ; 1), M₀(0 ; 3) avec sa tangente.)

**Exemple (p.145–146)** : f(x) = (1/3)x³ − (3/2)x² + 5/2. 1) a. Variations. b. Extremums. c. Branches infinies de (C).
2) a. Point d'inflexion I de (C) et coordonnées. b. Tangente T en I. c. I centre de symétrie de (C). 3) Tracer T et (C).
4) Vérifier par le graphique que (E) : 2x³ − 9x² + 15 = 0 admet trois solutions ; encadrer chacune à 0,5 près.

**Solution (p.146–147)** : lim x→−∞ f(x) = lim x→−∞ (1/3)x³ = −∞ ; lim x→+∞ f(x) = +∞ ; f′(x) = x² − 3x = x(x − 3).

| x | −∞ | | 0 | | 3 | | +∞ |
|---|---|---|---|---|---|---|---|
| f′(x) | | + | 0 | − | 0 | + | |
| f(x) | −∞ | ↗ | 5/2 | ↘ | −2 | ↗ | +∞ |

- Maximum local en 0 qui est 5/2 ; minimum local en 3 qui est −2. f(x)/x tend vers +∞ en −∞ et en +∞ : « branches
  paraboliques de direction celle de l'axe (O, i⃗) » [sic, lire (O, j⃗)].
- f″(x) = 2x − 3, négatif puis positif, nul en 3/2 : I(3/2, 1/4) point d'inflexion. T : y = −(9/4)x + 29/8.
- Centre de symétrie : pour tout x ∈ IR, (3 − x) ∈ IR et f(3 − x) = 1/2 − f(x) ; « d'où I(3/2, 1/4) est un centre de
  symétrie de la courbe (C) ou encore (C) est la transformée d'elle-même par la symétrie centrale de centre I. »
- « Remarquons qu'il suffit de représenter la restriction de f sur ]−∞, 3/2] puis tracer son symétrique par rapport à
  I. » Tableau de valeurs : f(−1) = 2/3 ; f(0) = 5/2 ; f(1) = 4/3 ; f(3/2) = 1/4.
- (E) équivaut à f(x) = 0 ; (C) coupe (O, i⃗) en trois points : −1,5 < x₁ < −1 ; 1,5 < x₂ < 2 ; 3,75 < x₃ < 4,25.

**Auto évaluation (p.147–148)**

- **1.** f(x) = (1/3)x³ − x ; (C) en repère orthogonal. 1) a. Variations et extremums éventuels. b. f impaire, centre de
  symétrie de sa courbe. c. Branches infinies. 2) a. O point d'inflexion. b. Tangente T en O. 3) Tracer T et (C). 4) a.
  Tracer la droite (D) : y = x. b. Position relative de (C) et (D). 5) Résoudre graphiquement dans IR × IR
  { y − x ≥ 0 ; 3y − x³ + 3x ≥ 0 }.
- **2.** f(x) = −x³ − 2x + 1. 1) a. Variations. b. Extremums. c. Branches infinies. 2) a. Point d'inflexion I. b.
  Tangente T en I. c. I centre de symétrie. 3) Tracer T et (C). 4) a. Vérifier graphiquement que f admet un seul zéro α.
  b. Encadrement de α à 10⁻² près. 5) Résoudre graphiquement (y + 2x)(y + x³ + 2x − 1) ≥ 0.
- **3.** (C) (figure p.148) : f(x) = ax³ + bx² + cx + d. Figure : maximum (−1 ; 4), minimum (1 ; 0), point (0 ; 2) avec
  tangente tracée, (−2 ; 0). 1) a. Tableau de variations, centre de symétrie, point d'inflexion. b. Intersections avec
  les axes. 2) Retrouver a, b, c, d. (Complément du lecteur : f(x) = x³ − 3x + 2.)

### IV. Fonctions polynômes du quatrième degré bicarrées (p.148–152)

#### 1) Equations du quatrième degré bicarrées (p.148–149)

- **Activités de découverte — 1** (p.148) : factoriser puis résoudre dans IR : (E₁) x⁴ − 2x² + 1 = 0 ;
  (E₂) x⁴ + 4x² + 4 = 0 ; (F₁) 2x⁴ − 3x² < 0 ; (F₂) x⁴ − 4 ≥ 0.
- **2** (p.148–149) : 1) a. Résoudre dans IR (E) : 2X² + 5X + 2 = 0. b. (F) : 2x⁴ + 5x² + 2 = 0 : vérifier que sa
  résolution revient à celle, dans IR × IR, du système { 2X² + 5X + 2 = 0 ; x² = X }. 2) Résoudre dans IR
  (G) : y⁴ + √2 y² + 1 = 0. 3) Résoudre dans IR (H) : −2t⁴ + 4t² + 1/2 ≤ 0.

**Point de méthode (p.149)**

> « Pour résoudre, dans IR, une équation du quatrième degré bicarrée ax⁴ + bx² + c = 0 (où a, b et c sont des réels
> tels que a ≠ 0), on peut :
>
> décider du signe de l'expression ax⁴ + bx² + c
>
> ou factoriser directement cette expression
>
> ou bien poser x² = X et résoudre, dans IR × IR, le système : { aX² + bX + c = 0 ; x² = X }. »

**Auto évaluation (p.149)**

- **1.** Résoudre dans IR : (E₁) −x⁴ − 2√3 x² − 1 = 0 ; (E₂) x³ + x + 1/x = 0 ; (E₃) x² + 1/x² − 4 = 0 ;
  (E₄) 8x³ − 4x² + 2x − 1 = 0.
- **2.** Résoudre dans IR : (E₁) x⁴ − 2x² − 5 > 0 ; (E₂) −2x⁴ + x² − 2 < 0 ; (E₃) 1/x³ + 1/x² + 1/x + 1 ≥ 0.

#### 2) Etude de fonctions polynômes du quatrième degré bicarrées (p.149–152)

**Exemple (p.149)** : f(x) = x⁴ − 2x² − 3 ; (C) en repère orthogonal. 1) a. f paire. b. Variations, extremums. c. (C)
admet deux points d'inflexion à déterminer. d. Tangentes en ces points. e. Branches infinies et tracé. 2) Graphiquement,
approximation des coordonnées des points d'intersection de (C) avec les axes ; retrouver par le calcul.

**Solution (p.149–151)** : f(−x) = f(x), « f est paire et par suite (y'Oy) est un axe de symétrie de (C) » ; étude sur
IR₊ (imprimé « IR+ »). lim x→+∞ f(x) = +∞ ; f′(x) = 4x³ − 4x = 4x(x − 1)(x + 1).

| x | 0 [imprimé −∞, sic] | | 1 | | +∞ |
|---|---|---|---|---|---|
| f′(x) | 0 | − | 0 | + | |
| f(x) | −3 | ↘ | −4 | ↗ | +∞ |

- « La fonction f présente trois extremums locaux, un maximum local en 0 qui est –3 et un minimum global en 1 et en –1
  ( par raison de symétrie par rapport à (y'Oy)) qui est –4. »
- f″(x) = 12x² − 4 = 12(x² − 1/3), s'annule en changeant de signe en √3/3 et −√3/3 : I(√3/3, −32/9) et J(−√3/3, −32/9).
  T₁ : y = −(8√3/9)x − 8/3 ; T₂, droite symétrique : y = (8√3/9)x − 8/3.
- f(x)/x → −∞ en −∞ et +∞ en +∞ : « branches paraboliques de direction celle de l'axe (y'Oy) ». « Remarque : On
  représente la restriction de f sur IR+ et par considération de symétrie par rapport à (y'Oy) on en déduit la courbe
  (C). »
- 2) (x'Ox) ∩ (C) : graphiquement A(1,7 ; 0) et son symétrique ; par le calcul (x² + 1)(x² − 3) = 0 d'où
  {A(√3, 0), A′(−√3, 0)}. (y'Oy) ∩ (C) = {G(0, −3)}.

**Auto évaluation (p.151–152)**

- **1.** f(x) = x⁴ + x² + 1. 1) a. Variations. b. f paire, extremums. c. (C) admet-elle des points d'inflexion ? d.
  Tangente au point d'abscisse 1. e. Branches infinies, tracé. 2) Graphiquement, intersection de (C) avec la droite
  y = 3 ; retrouver par le calcul.
- **2.** f(x) = −(1/4)x⁴ + (1/2)x² − 1/4. 1) a. Variations. b. f paire, extremums. 2) g restriction de f sur IR₊, (C′)
  sa courbe. a. (C′) admet un point d'inflexion I à déterminer. b. Tangente à (C′) en I. c. Branche infinie de (C′),
  tracé. d. Tracer alors (C).
- **3.** (p.152) (C) (figure) : fonction polynôme bicarrée f(x) = ax⁴ + bx² + c. Figure : minimum local (0 ; 0), maximums
  (−1 ; 1) et (1 ; 1), zéros non nuls ±√2 marqués par un cercle pointillé de centre O passant par le point (1 ; −1).
  1) a. Tableau de variations, axe de symétrie, points d'inflexion de (C). b. Intersections avec les axes. 2) Retrouver
  a, b, c. (Complément du lecteur : f(x) = −x⁴ + 2x².)

### Travaux pratiques (p.153)

- **TP1** : deux boutiques vendant les mêmes articles offrent des remises. Boutique 1 : 10 % si l'achat est au plus égal
  à 50 d ; 15 % si l'achat dépasse 50 d. Boutique 2 : 10 % si l'achat est au plus égal à 50 d ; si l'achat dépasse 50
  dinars, 10 % sur les premiers 50 d ajoutée à 20 % de ce qui reste. 1) Modéliser chaque situation par une fonction
  donnant la somme à payer en fonction du prix avant remise (au plus 120 dinars). 2) Tracer les deux courbes. 3) a. Que
  paye un client de la première boutique pour un article de 50 d ? de 52 d ? b. Même question à la deuxième boutique. 4)
  « L'une des deux remises n'est pas raisonnable, laquelle ? » (Complément du lecteur : boutique 1 : 45 d puis 44,2 d ;
  boutique 2 : 45 d puis 46,6 d.)
- **TP2** : feuille de carton rectangulaire de 80 cm sur 50 cm ; boîte sans couvercle (parallélépipède rectangle) en
  découpant quatre carrés isométriques aux coins et en pliant suivant [AB], [BC], [CD], [DA] ; x : côté (cm) de chaque
  carré. 1) Valeurs possibles de x. 2) Montrer que V(x) = 4x³ − 260x² + 4000x (cm³). 3) a. Tableau de variation de V.
  b. Courbe en repère orthogonal. 4) Valeur de x qui rend le volume maximal. (Complément du lecteur : 0 < x < 25,
  maximum en x = 10, V = 18 000 cm³.)

### Avec l'outil informatique (p.154)

- **1** : f_a(x) = ax² − 2ax + 1, (C_a) sa courbe. 1) a. Tracer (C₁), (C₂), (C₃) à l'aide d'un logiciel. b. Conjecture
  sur les points communs aux courbes (C_a). 2) Montrer que (C₀) ∩ (C₁) est formée de deux points A et B à préciser. 3)
  Vérifier que A et B appartiennent à toutes les courbes (C_a).
- **2** : f(x) = x³ − x² + 2x + 5. 1) a. Tracer (C) au logiciel. b. Vérifier graphiquement que (C) coupe l'axe des
  abscisses en un seul point. c. Coordonnées de ce point au logiciel. d. Encadrement à 10⁻² près de l'unique zéro. 2) a.
  f strictement croissante sur IR. b. Image de IR par f. c. En déduire que f admet un seul zéro a et que a ∈ ]−2, −1[.
  d. Au tableur, remplir f(x) pour x = −2 ; −1,9 ; −1,8 ; … ; −1,1 ; 1 [sic, lire −1] ; en déduire un encadrement de a
  à 10⁻¹ près. 3) Au même tableur, encadrement à 10⁻² près.
- **3** : ensemble des points équidistants d'une droite et d'un point extérieur à cette droite. 1) Avec un logiciel de
  construction géométrique : repère orthonormé, F(0, 1), droite Δ : y = −3, point variable H sur Δ, médiatrice (D) de
  [FH], perpendiculaire (D′) à Δ en H, M = (D) ∩ (D′), vérifier MH = MF, faire varier H, observer le lieu (C) de M. 2)
  Conjecturer la nature de (C). 3) Admettre la conjecture et trouver, en s'appuyant sur le graphique, l'équation de (C).

### Exercices et problèmes (p.155–160)

- **Ex. 1** (p.155) : 1) f : x ↦ 2x − √3. a. Tracer (D). b. Tracer la courbe (γ) de u : x ↦ |f(x)| (décrire l'obtention
  à partir de (D)). 2) g : x ↦ −3x + 4√3, tracer (D′). 3) h(x) = { f(x) si x < √3 ; g(x) si x ≥ √3 }. a. Tracer (C).
  b. En déduire ses variations. c. Continuité et dérivabilité de h en √3. 4) Hachurer la région y ≥ Sup(2x − √3, −3x + 4√3).
- **Ex. 2** (p.155) : f(x) = x + E(x), E(x) partie entière de x. 1) k entier relatif : continuité de f en k. 2) Expliciter
  f(x) sur [−2, −1[, [−1, 0[, [0, 1[, [1, 2[. 3) Construire (C). 4) a. M(x, f(x)) ∈ (C), u⃗ = i⃗ + 2j⃗ : coordonnées de M′
  image de M par la translation de vecteur u⃗. b. En déduire que (C) est invariante par cette translation.
- **Ex. 3** (p.155) : villes A et B distantes de 15 km. Un piéton part de A à 10 heures vers B à 6 km/h, il se repose
  10 mn tous les 3 km. f(t) : distance parcourue après un temps t. 1) Valeurs entre lesquelles varie t. 2) Expliciter
  f(t). 3) Construire (C). 4) À quelle distance de A est-il à 10 h 45 mn ? 5) Temps nécessaire pour parcourir 11 km ?
- **Ex. 4** (p.156) : résoudre dans IR : a. x² + x + 1/4 = 0 ; b. x² − 9 = 0 ; c. x² + 2x − 3 = 0 ; d. (x − 2)² = 3 − 2x ;
  e. x² + x − 6 = 0 ; f. 2x² − x − 3 = 0 ; g. (2x + 2)/(5 − x) = x ; h. x² − x − 12 = 0 ; i. (x − 1)(x − 5) + 2x − 10 = 0.
- **Ex. 5** (p.156) : résoudre dans IR : a. (2x + 1)² − 3(2x + 1) + 2 = 0 ; b. 4/x² − 3/x − 1 = 0 ;
  c. −2/(x + 1)² + 1/(x + 1) − 5 = 0.
- **Ex. 6** (p.156) : 1) Résoudre t² + t − 2 = 0. 2) a. Développer (x + 1/x)². b. Résoudre x² + 1/x² + x + 1/x = 0 (on
  pourra poser t = x + 1/x).
- **Ex. 7** (p.156) : 1) Résoudre x² − 4x + 3 = 0. 2) En déduire la résolution de 1/(x + 1)² − 4/(x + 1) + 3 = 0.
- **Ex. 8** (p.156) : x² − 2x − √2 = 0, solutions x₁ et x₂. Sans les calculer, donner A = x₁² + x₂² ;
  B = x₁/x₂ + x₂/x₁ ; C = (x₁ + 1)/(x₂ + 1) + (x₂ + 1)/(x₁ + 1).
- **Ex. 9** (p.156) : factoriser a. A(x) = x² − 7x − 8 ; b. B(x) = 5x² + x − 4 ; c. C(x) = 4x² − 17x + 4.
- **Ex. 10** (p.156) : résoudre dans IR : a. x² − 1 ≥ 0 ; b. x² − 4x + 4 < 0 ; c. x² − 6x + 5 > 0 ; d. x² − x + 1 ≤ 0 ;
  e. 2x² + x − 6 < 0 ; f. 2(x − 2)² > 5 − 3x ; g. 1 − 1/(x − 1)² ≤ 0.
- **Ex. 11** (p.157) : f(x) = x² − 3x − 3 et g(x) = |2x − 3|, courbes (C) et (C′). 1) Tracer. 2) Intersections
  graphiquement. 3) Par le calcul. 4) Hachurer x² − 3x − 3 ≤ y ≤ |2x − 3|.
- **Ex. 12** (p.157) : f(x) = (1/2)x² − 2x + 1. 1) Axe Δ et sommet S de (C), tracé. 2) Courbe (C′) de
  g(x) = |(1/2)x² − 2x + 1|, tableau de variations de g. 3) Δ axe de symétrie de (C′). 4) Extremums de g graphiquement.
  5) Colorier { y ≤ 0 ; 2y − x² + 4x − 2 ≥ 0 }.
- **Ex. 13** (p.157) : f : x ↦ x² − 4|x| + 2. 1) Résoudre f(x) = 0. 2) Dérivabilité en x₀ = 0. 3) a. Tableau de variation.
  b. Construire (C). 4) a ∈ ]0, +∞[ − {2}, A et B points de (C) d'abscisses a et −a. a. Tangente T₁ en A. b. Tangente T₂
  en B. c. T₁ et T₂ se coupent en un point de l'axe (O, j⃗).
- **Ex. 14** (p.157) : f(x) = x² + 3x. 1) Construire la parabole (C), S son sommet. 2) a réel différent de −3/2 ; M point
  de (C) d'abscisse a, M′ projeté orthogonal de M sur Δ : y = −9/4, N milieu de [M′S]. a. Coordonnées de M, M′, N en
  fonction de a. b. Montrer que (MN) est la tangente à (C) en M. 3) Déduire de (C) la courbe de g : x ↦ x² + 3x + 2.
- **Ex. 15** (p.158) : champ rectangulaire, longueur = largeur + 15 m, largeur x > 0. 1) Aire A(x). 2) Courbe de A. 3) Aire
  700 m² : longueur et largeur.
- **Ex. 16** (p.158) : population d'une ville « dans x années » : P sur [1990, 2020],
  P(x) = (x − 1990)² − 40(x − 1990) + 25000. 1) Construire (C). 2) Population actuelle ? 3) En 2020 ? 4) En quelle année
  la population sera-t-elle minimale ? 5) En quelle année comptera-t-elle plus de 25500 habitants ? [voir Écarts]
- **Ex. 17** (p.158) : résoudre dans IR : a. x³ − 4x² + 4x = 0 ; b. x³ − 6x² + 12x − 8 = 0 ; c. 3x + (x − 3)/(x + 1) = x² ;
  d. x³ − x² − x + 1 = 0 ; e. x(x² − 1) + 2 − 2x² = 0 ; f. x³ + 64 = 0.
- **Ex. 18** (p.158) : f(x) = x³ − 3x². 1) a. Tableau de variation. b. Point d'inflexion I. c. I centre de symétrie. 2)
  Construire (C). 3) g(x) = |x − 1|(x² − 2x − 2) − 2. a. Δ : x = 1 axe de symétrie de (C′). b. Si x ∈ [1, +∞[,
  g(x) = f(x). c. Déduire (C′) de (C). d. Graphiquement, nombre de solutions de |3/(x − 1)| = x² − 2x − 2. 4) Résoudre
  graphiquement { y ≤ x² ; y − x³ + 3x² ≥ 0 }.
- **Ex. 19** (p.159) : f(x) = −2x³ + 9x² − 12x − 2. 1) a. Tableau de variations. b. Point d'inflexion I, centre de
  symétrie ; construire (C). 2) g(x) = −2|x|³ + 9x² − 12|x| − 2. a. g paire. b. Déduire (C′) de (C). c.
  (E) : 2|x|³ − 9x² + 12|x| + 1 + a = 0 (a ∈ IR) : graphiquement, valeurs de a pour lesquelles (E) admet exactement
  quatre solutions distinctes.
- **Ex. 20** (p.159) : 1) Tracer (C) de f sur [0, 5], f(x) = 2x³ − 6x. 2) Revenu mensuel (million de dinars) d'un produit
  pour les 5 années à venir : R(t) = 2(t³ − 3t), t en années. a. Que dire du revenu dans la première année ? Explication ?
  b. Taux de croissance du revenu entre 0 et 3 ans ? c. À partir de quelle année l'entreprise ne sera plus déficitaire ?
- **Ex. 21** (p.159) : (C) (figure) : f(x) = ax³ + bx² + cx + d. Figure : zéros −2, 1 et 4 ; f(0) = −2 ; minimum local ≈
  −2,6 vers x ≈ −0,7 et maximum local ≈ 2,6 vers x ≈ 2,7. 1) Tableau de variations, centre de symétrie, point d'inflexion.
  2) Intersections avec les axes. 3) Déterminer a, b, c, d. 4) Retrouver les résultats de la 1ʳᵉ question. (Complément du
  lecteur : f(x) = −(1/4)(x + 2)(x − 1)(x − 4), centre (1 ; 0).)
- **Ex. 22** (p.160) : résoudre dans IR : a. x⁴ − 6x² + 9 = 0 ; b. x⁴ − 2x² − 8 = 0 ; c. x⁴ − 12x² = 0 ;
  d. (x² − 1)² + 1 − x² = 0 ; e. (x² + 3)² = 4x⁴.
- **Ex. 23** (p.160) : résoudre dans IR : a. x³ − x ≤ 0 ; b. x³ − 2x² + x − 2 < 0 ; c. 2x³ − 3x² − 5x ≤ 0 ;
  d. x⁴ − 16 > 0 ; e. x⁴ + x² − 2 < 0 ; f. x⁴ − 2x² + 1 ≥ 0.
- **Ex. 24** (p.160) : 1) Repère orthonormé, parabole (P) : y = −x² + 1. 2) I(0, 3), M point de (P) d'abscisse x,
  f(x) = IM². a. Montrer f(x) = x⁴ + 5x² + 4. b. Courbe de f. c. Position de M pour que IM soit minimale.
- **Ex. 25** (p.160) : f(x) = x⁴ − x² et g(x) = 2x³ − 2x, courbes (C) et (C′). 1) Variations. 2) Courbes. 3) Points
  d'intersection. 4) Résoudre f(x) ≥ g(x). 5) Résoudre graphiquement (y − f(x))(y − g(x)) ≤ 0.

### Mathématiques et culture (p.161)

Tableau historique des équations algébriques. **2ᵉ degré** : Babyloniens (1800–1500 av. J.-C.), Diophante (4ᵉ siècle),
Al-Khwarizmi (vers 820–830, calife al Mamoun), racines négatives ignorées jusqu'au 16ᵉ siècle (Stevin 1585, Girard
1629). **3ᵉ degré** : Ménechme (coniques), Archimède (sphère coupée par un plan), Omar Khayyâm (traité d'algèbre, 1074),
Sharaf ad Din at Tusi, Scipio del Ferro (x³ + px = q, x³ = px + q, x³ + q = px), Tartaglia (1535), Cardan, Euler (1732).
**4ᵉ degré** : Ferrari (Ars Magna de Cardan, chapitre 39), Viète (1615), Descartes :
x⁴ + px² + qx + r = (x² + ax + b)(x² + cx + d).

### Vocabulaire et notations officiels

- « fonction affine », « fonction affine par intervalles » (et non « par morceaux »), « fonction trinôme du second
  degré », « fonction polynôme du troisième degré », « fonction polynôme du quatrième degré bicarrée », « équation
  bicarrée », « zéro de f », « solution apparente », « point d'inflexion », « (C) traverse sa tangente », « centre de
  symétrie », « axe de symétrie », « branche parabolique de direction celle de l'axe (O, j⃗) », « extremums » (pluriel
  imprimé), « restriction de f sur … ».
- Notations : IR, IR₊ (imprimé IR+), IR × IR ou IR² ; intervalles ]−∞, 3[ ; ensemble privé d'un point « ]−∞,3[–{0} » ;
  S_IR pour l'ensemble des solutions ; f′_g(0), f′_d(0) nombres dérivés à gauche et à droite ; f″ dérivée seconde ; axes
  (O, i⃗), (O, j⃗) ou (x'Ox), (y'Oy) ; E(x) partie entière ; Sup(a, b) (Ex. 1).
- Ordre de l'étude : limites, dérivée et signe, tableau de variations, extremums, branches infinies, point d'inflexion et
  tangente, élément de symétrie, tracé, lecture graphique (équations, inéquations, systèmes dans IR × IR).

### Bornes de scope

- ✅ INCLUS : fonctions affines par intervalles (modélisation, valeur absolue) ; parabole y = ax² + bx + c (sommet, axe,
  translation de y = x²) ; courbes de −f, |f|, f + k déduites de celle de f ; équations de degré 3 par solution apparente
  et factorisation ; point d'inflexion (définition, théorème admis avec la dérivée seconde) ; étude complète de degré 3 et
  de degré 4 bicarré ; équations bicarrées par x² = X ; résolution graphique d'équations, d'inéquations et de systèmes à
  deux inconnues ; optimisation (TP2).
- ⛔ ABSENT du manuel (couche texte du manuel entier et images p.136–161) : les mots « concavité », « forme canonique »,
  « Horner » ; aucune division euclidienne de polynômes (« division » n'apparaît qu'en arithmétique, p.286 et suivantes) ;
  le théorème des valeurs intermédiaires n'est pas nommé.
- ⛔ Formules de résolution de degré 3 (Cardan) : évoquées seulement en culture, p.161.
- « convexe » n'apparaît pas dans ce chapitre. Le mot « discriminant » n'y apparaît pas non plus (seule occurrence du
  manuel : p.223) ; la résolution du second degré est supposée connue.
- Équations de degré 4 : seulement les bicarrées et celles qui se factorisent (Ex. 25 : f(x) = g(x)).

### Écarts constatés

- p.142, tableau 5) : première ligne « a » [sic] au lieu de α ; dernière colonne « ]5,+∞[ » [sic] : lire ]9, +∞[.
- p.142, 3) : « La courbe (C) admet deux demi tangentes en I(0,5) » [sic] : il s'agit de (C′), courbe de f. p.142, 6) :
  « au dessous de (C) » [sic] : lire (C′).
- p.141 : le corrigé numérote « 1) -d. » la question 1) c.
- p.143, Auto évaluation 3, 2) : « y ∈ [f(x),g(x)] » [sic] : sur [−3/2, 1] on a f(x) ≥ g(x) (en 0 : 2 et −1) ; lire
  y ∈ [g(x), f(x)].
- p.144, Act. 2, 2) et Point de méthode : la condition « a − b + c − d = 0 » est juste, puisque
  f(−1) = −a + b − c + d = −(a − b + c − d).
- p.146, branches infinies : direction « celle de l'axe (O, i⃗) » [sic] : f(x)/x tend vers +∞, lire (O, j⃗). **Erreur de
  fond** à ne pas recopier. En-tête du tableau de f″ : « a » [sic] au lieu de x.
- p.147 : dans f(3 − x), le terme intermédiaire est imprimé « (1/3)x³ + (3/2)x² − 2 » [sic] : lire
  −(1/3)x³ + (3/2)x² − 2 (signe moins perdu, vérifié à 250 dpi) ; la suite 1/2 − f(x) est juste.
- p.148, Auto évaluation 2, 1) b : « Préciser les extremums de f » alors que f(x) = −x³ − 2x + 1 est strictement
  décroissante : aucun extremum.
- p.150, tableau de variations sur IR₊ : la première borne est imprimée « −∞ » [sic] : lire 0. « f'x) » : parenthèse
  manquante. Seconde limite de f(x)/x imprimée « x → −∞ » [sic] : lire x → +∞.
- p.151 : « et ⇔ » mots parasites dans l'équivalence.
- p.154, act. 2 : dernière valeur du tableau « 1 » [sic] : lire −1.
- p.158, Ex. 16 : « dans x années » alors que x est une année calendaire de [1990, 2020]. Question 5) : P(x) > 25500 exige
  x − 1990 > 20 + 30 = 50, donc x > 2040, hors de l'ensemble de définition : question sans réponse dans le modèle.
- p.161 : « Balyloniens », « témoigne », « en 1939 » [sic, lire 1539], « Descartes (1596-1650 » (parenthèse), « x3 » non
  mis en exposant.
- Aucun passage illisible.

### Notions du chapitre

1. Fonctions affines par intervalles, valeur absolue et modélisation (p.137–139, TP1 p.153).
2. Fonction trinôme : parabole, sommet, axe, translation, tracé, lecture graphique (p.140–143).
3. Courbes déduites : −f, |f|, f + k ; résolution graphique d'équations, d'inéquations et de systèmes (p.139–143).
4. Équations et inéquations du troisième degré : solution apparente et factorisation (p.144–145).
5. Point d'inflexion : définition et théorème de la dérivée seconde (p.145).
6. Étude complète d'une fonction polynôme de degré 3 : variations, branches, centre de symétrie, tracé (p.145–148).
7. Équations et inéquations bicarrées : signe, factorisation, x² = X (p.148–149).
8. Étude d'une fonction polynôme bicarrée : parité, deux points d'inflexion, tracé (p.149–152).

---

## 2.7 Chapitre 7 — Étude de fonctions 2 : exemples de fonctions rationnelles, irrationnelles et trigonométriques (manuel 222371, p.162–192)

**Page de garde (p.162)** — « Etude de Fonctions 2 : Exemples de Fonctions Rationnelles, Irrationelles [sic] et
Trigonométriques », numéro 7 ; « PLAN DU CHAPITRE » : « I) Fonctions du type x ↦ (ax + b)/(cx + d), c ≠ 0 · II) Fonctions
du type x ↦ (ax² + bx + c)/(dx + e), ad ≠ 0 · III) Fonctions du type x ↦ √(ax + b), a ≠ 0 · IV) Fonctions du type
x ↦ sin(ax + b) ou x ↦ cos(ax + b) · Travaux pratiques · Avec l'outil informatique · Exercices et problèmes ·
Mathématiques et culture ».

**Plan du chapitre**

- **I. Fonctions du type x ↦ (ax + b)/(cx + d)** (p.163–165) : Activités préliminaires 1–2 · L'essentiel du cours
  (p.163) · Exemple et Solution (p.163–164) · Auto évaluation 1–3 (p.164–165).
- **II. Fonctions du type x ↦ (ax² + bx + c)/(dx + e)** (p.165–170) : Exemple 1 et Solution (p.165–167) · Exemple 2 et
  Solution (p.167–169) · Auto évaluation 1–2 (p.169–170). **Ni activité, ni « Essentiel du cours »** dans cette partie.
- **III. Fonctions du type x ↦ √(ax + b)** (p.170–173) : Activités préliminaires 1 · Activités de découverte (la 2ᵉ, sans
  numéro imprimé, puis 3) · Exemple et Solution (p.171–172) · Auto évaluation 1–3 (p.172–173). Pas d'« Essentiel du cours ».
- **IV. Fonctions du type x ↦ sin(ax + b) ou x ↦ cos(ax + b)** (p.174–180) : 1) Fonctions périodiques (p.174–176) :
  Activités de découverte 1–4, L'essentiel du cours, Auto évaluation 1–3 · 2) Dérivabilité des fonctions trigonométriques
  (p.176–177) : Activités de découverte 1–3, L'essentiel du cours, Auto évaluation 1–3 · 3) Exemples de fonctions du type
  sin(ax + b) ou cos(ax + b) (p.178–180) : Activités préliminaires 1–2, Activités de découverte 3–4, Exemple et Solution,
  Auto évaluation 1–2.
- **Travaux pratiques** TP1–TP3 (p.181) · **Avec l'outil informatique** 1–4 (p.182–183) · **Exercices et problèmes** 1–32
  (p.183–191) · **Mathématiques et culture** (p.192).

### Prérequis et activités préliminaires

Prérequis mobilisés (non listés par le manuel) : hyperbole y = k/x et translation, changement d'origine du repère, limites
et asymptotes (verticale, horizontale, oblique), dérivabilité et demi-tangentes, extremums, équations trigonométriques
(les formules de transformation comme cos x + √3 sin x sont demandées en Ex. 27 et Auto évaluation 2 p.180, alors que les
formules d'addition ne sont données qu'au chapitre 8). Les activités préliminaires sont transcrites dans chaque partie.

### I. Fonctions du type x ↦ (ax + b)/(cx + d) (p.163–165)

**Activités préliminaires (p.163)**

- **Act. 1** : repère orthogonal, hyperboles H : y = 2/x et H′ : y = (x − 1)/(x − 3). 1) a. Asymptotes et centre de symétrie
  de H et de H′. b. Tracer H et H′. 2) Déterminer une translation qui transforme H en H′.
- **Act. 2** : ABC triangle équilatéral de côté 2 cm, M point variable du segment [AB], N le point de [AC) tel que
  (MC)//(BN) ; AM = x et AN = f(x). Expliciter f(x) et tracer la courbe de f dans un repère orthonormé.

**L'essentiel du cours (p.163)**

> « a, b, c et d étant quatre réels donnés avec ad − bc ≠ 0 et c ≠ 0, on considère la fonction f définie sur IR − {−d/c}
> par f(x) = (ax + b)/(cx + d) et (C) sa courbe représentative dans un repère orthogonal du plan. On a :
>
> La fonction f est dérivable sur IR − {−d/c} et pour tout x ∈ IR − {−d/c}, f′(x) = (ad − bc)/(cx + d)².
>
> (C) est une hyperbole d'équation y = (ax + b)/(cx + d), d'asymptotes les droites d'équations respectives x = −d/c et
> y = a/c et de centre de symétrie le point I(−d/c, a/c). »

**Exemple (p.163)** : f définie sur IR − {−3}, f(x) = (2x + 1)/(x + 3), (C) en repère orthogonal. 1) a. Centre de symétrie I
et asymptotes. b. Tangente T au point A d'abscisse 2. 2) Équation de (C) dans (I, i⃗, j⃗). 3) Tracer T et (C).

**Solution (p.164)** : asymptotes x = −3 et y = 2 ; I(−3, 2), « intersection des deux asymptotes » ; vérification : pour tout
x ∈ IR − {−3}, (−6 − x) ∈ IR − {−3} et f(−6 − x) = 4 − f(x). T en A(2, 1) : y = (1/5)x + 3/5. Dans (I, i⃗, j⃗) :
IM⃗ = IO⃗ + OM⃗, X = x + 3, Y = y − 2, d'où Y = −5/X (X ∈ IR*).

**Auto évaluation (p.164–165)**

- **1.** 1) Tracer dans un repère orthogonal P : y = x² − 4x + 2 et H : y = 3/x. 2) Utiliser le graphique pour donner une
  valeur approchée de la solution de x³ − 4x² + 2x − 3 = 0.
- **2.** f(x) = 1/(x − 2) sur IR − {2}. 1) a. Centre I et asymptotes. b. Tangente T au point d'abscisse 3. 2) Équation de (C)
  dans (I, i⃗, j⃗). 3) Tracer T et (C). 4) a. Tracer la courbe (C′) de |f|. b. Vérifier graphiquement que (C′) admet un axe
  de symétrie ; justifier.
- **3.** 1) f(x) = (−2√2 x + 6)/(x + 2) sur IR − {−2}. Tangente T au point d'abscisse 0. 2) I centre de (C) : équation de
  l'image (C′) de (C) par la translation de vecteur IO⃗. 3) Tracer T, (C′) puis (C). 4) a. Résoudre f(x) > 0. b. Vérifier
  graphiquement. 5) Intersections de (C) avec les axes.

### II. Fonctions du type x ↦ (ax² + bx + c)/(dx + e) (p.165–170)

**Exemple 1 (p.165)** : f(x) = (x² − x + 1)/(x − 2) sur IR − {2}. 1) Variations, extremums éventuels. 2) a. Vérifier que
f(x) = x + 1 + 3/(x − 2). b. Deux asymptotes à préciser. 3) a. Leur intersection I est centre de symétrie de (C). b.
Tangente T au point A d'abscisse 1. c. Tracer T et (C). 4) a. Équation de (C) dans (I, i⃗, j⃗). b. Retrouver le centre de
symétrie.

**Solution (p.166–167)** : lim x→−∞ f(x) = −∞ ; lim x→+∞ f(x) = +∞ ; lim x→2⁻ f(x) = −∞ ; lim x→2⁺ f(x) = +∞ ;
f′(x) = (x² − 4x + 1)/(x − 2)² = (x − 2 − √3)(x − 2 + √3)/(x − 2)².

| x | −∞ | | 2 − √3 | | 2 | | 2 + √3 | | +∞ |
|---|---|---|---|---|---|---|---|---|---|
| f′(x) | | + | 0 | − | ‖ | − | 0 | + | |
| f(x) | −∞ | ↗ | 3 − 2√3 | ↘ −∞ | ‖ | +∞ ↘ | 3 + 2√3 | ↗ | +∞ |

- Maximum local 3 − 2√3 en 2 − √3, minimum local 3 + 2√3 en 2 + √3.
- (D) : x = 2 asymptote verticale ; lim (f(x) − (x + 1)) = lim 3/(x − 2) = 0 en −∞ et en +∞, « donc (Δ) : y = x + 1 est une
  asymptote oblique de (C) ». I(2, 3) ; (4 − x) ∈ IR − {2} et f(4 − x) = 6 − f(x).
- T en A(1, −1) : y = −2x + 1. Dans (I, i⃗, j⃗) : X = x − 2, Y = y − 3, Y = X + 3/X ; « La fonction F : X ↦ X + 3/X est
  impaire. I est alors un centre de symétrie de la courbe (C). »

**Exemple 2 (p.167)** : f(x) = (2x² − 6x − 1)/(3 − x) sur IR − {3}. 1) a. Écrire f(x) = ax + b + c/(3 − x). b. Variations ;
vérifier qu'elle n'a pas d'extremums. 2) Deux asymptotes dont une oblique. 3) a. I centre de symétrie. b. Tangente T au point
d'abscisse 2. c. Tracer T et (C). 4) a. Résoudre graphiquement f(x) + 2x < 0. b. Vérifier par un calcul numérique.

**Solution (p.168–169)** : f(x) = −2x − 1/(3 − x) ; limites +∞ en −∞, −∞ en +∞, −∞ en 3⁻, +∞ en 3⁺ ;
f′(x) = −2 − 1/(3 − x)² < 0 : f décroissante sur ]−∞, 3[ et sur ]3, +∞[, « f ne présente aucun extremum ». (D) : x = 3,
(Δ) : y = −2x, I(3, −6), f(6 − x) = −12 − f(x). T en A(2, −5) : y = −3x + 1. Inéquation : solutions ]−∞, 3[.

**Auto évaluation (p.169–170)**

- **1.** f(x) = (−x² − 1)/x sur IR*. 1) a. Écrire f(x) = ax + b + c/x. b. Variations, extremums. 2) a. f impaire ; que dire de
  (C) ? b. Deux asymptotes dont une oblique. 3) a. Tangente T au point d'abscisse 1. b. Tracer T et (C). 4) a. Résoudre
  graphiquement f(x) = 2. b. Vérifier par le calcul.
- **2.** f(x) = 2x − 5 + 1/(3 − x) sur IR − {3}. 1) Variations ; pas d'extremums. 2) a. D : x = 3 asymptote verticale. b.
  (Δ) : y = 2x − 5 asymptote. 3) a. f ni paire ni impaire. b. I centre de symétrie. c. Tangente T au point d'abscisse 0. d.
  Tracer T et (C). 4) a. (Δ′) perpendiculaire à (Δ) en I : représenter sur (x'Ox) les abscisses des points où (C) est au
  dessus de (Δ′). b. Les déterminer par le calcul.

### III. Fonctions du type x ↦ √(ax + b) (p.170–173)

- **Activités préliminaires — 1** (p.170) : résoudre dans IR : √(−x + 1) = √(2x − 3) ; √(2x + 3) = √(x − 2) ; √(3x − 2) = x ;
  √(x + 2) = 1.
- **Activités de découverte — [2, numéro non imprimé]** (p.170) : 1) f(x) = √x sur IR₊, (C) en repère orthonormé. a.
  Dérivabilité en 0, interprétation géométrique. b. Variations, branche infinie. c. Tangente T au point A d'abscisse 1. 2)
  Tracer T et (C).
- **3** (p.171) : 1) Variations de f de IR vers IR telle que f(x) = √(−x − 3). 2) a. Branche infinie de (C). b. (C) admet une
  demi-tangente verticale en A(−3, 0). c. Construire (C).

**Exemple (p.171)** : f(x) = √(x − 2) sur [2, +∞[, repère orthonormé. 1) a. Dérivabilité en 2, interprétation. b. Variations.
2) a. lim x→+∞ f(x)/x, interprétation. b. Tangente T au point A d'abscisse 3. c. Tracer T et (C). 3) a. Tracer (P) :
y = x² + 2 et x ≥ 0. b. Conjecturer la relation entre (P) et (C). c. La prouver.

**Solution (p.171–172)** : f définie et continue sur [2, +∞[, dérivable sur ]2, +∞[ ; lim x→2⁺ (f(x) − f(2))/(x − 2) =
lim 1/√(x − 2) = +∞ : f n'est pas dérivable à droite en 2 et (C) admet une demi-tangente verticale en A(2, 0).
f′(x) = 1/(2√(x − 2)) > 0 ; f croît de 0 à +∞. lim x→+∞ f(x)/x = lim √(1/x − 2/x²) = 0 : « la courbe (C) admet une branche
parabolique de direction celle de l'axe des abscisses au voisinage de +∞ ». T en A(3, 1) : y = (1/2)x − 1/2. « L'image de (C)
par la symétrie S_Δ d'axe Δ : y = x est incluse dans P » : preuve par M(x, y) ↦ M′(y, x).

**Auto évaluation (p.172–173)**

- **1.** f(x) = √(3 − 3x), « définie sur ]−∞, 1[ » [sic, lire ]−∞, 1]]. 1) a. Dérivabilité en 1, interprétation. b.
  Variations. 2) a. lim x→−∞ f(x)/x, interprétation. b. Tangente T au point A d'abscisse 0. c. Tracer T et (C). 3) a. Tracer
  (D) : y = −√3 x + √3. b. Résoudre graphiquement puis par le calcul √(1 − x) > 1 − x.
- **2.** f(x) = √(3 + 2x). 1) a. Ensemble de définition D ; dérivabilité sur D ; interprétation. b. Variations. 2) a. Branche
  infinie. b. Tangente T au point A d'abscisse 1/2. c. Tracer. 3) a. Montrer que M(x, y) ∈ (C) si et seulement si
  (x = (1/2)y² − 3/2 et y ≥ 0). b. Conclure.
- **3.** f(x) = √(x + 2) sur [−2, +∞[ et g(x) = √(2x) sur IR₊, courbes (C) et (C′). 1) a. Dérivabilité de f en −2, de g en 0,
  interprétation. b. Variations. 2) a. Branches infinies. b. Tracer. 3) Résoudre graphiquement puis par le calcul f(x) > g(x).

### IV. Fonctions du type x ↦ sin(ax + b) ou x ↦ cos(ax + b) (p.174–180)

#### 1) Fonctions périodiques (p.174–176)

- **Act. découverte 1** (p.174) : 1) Expliquer la périodicité : aiguille d'une montre ; pendule ; solide suspendu à un ressort
  écarté de sa position d'équilibre puis relâché ; terre autour du soleil. 2) Muscle cardiaque : l'électrocardiogramme
  représente une restriction de la différence de potentiel en fonction du temps. « De quoi dénote un électrocardiogramme non
  parfaitement périodique ? » 3) Citer d'autres phénomènes périodiques.
- **Act. 2** (p.174) : 1) a. Pour tout x ∈ IR, sin(x + 2π) = sin x (« On dit qu'elle est périodique sur IR et que 2π est une
  période »). b. Cosinus périodique ; une période. 2) f : x ↦ x − E(x). a. Vérifier que la courbe (C) donnée (dents de scie,
  points pleins en y = 0 aux entiers, points vides en y = 1) est la sienne. b. Prouver que f est périodique, 1 une période.
- **Act. 3** (p.174) : montrer que sont périodiques (deux périodes chacune) : a. f : x ↦ sin(2x) ; b. g : x ↦ cos((1/2)x) ;
  c. h : IR − {π/2 + kπ, k ∈ Z} → IR, x ↦ tg x.
- **Act. 4** (p.175) : si T est une période de f, alors pour tout entier relatif non nul k, kT est aussi une période de f.

**L'essentiel du cours (p.175)**

> **Fonction périodique** — « Une fonction f définie sur un ensemble D est dite périodique sur D s'il existe un réel non nul T
> tel que pour tout x ∈ D, x + T ∈ D et f(x + T) = f(x). Le réel T est dit période de f.
>
> Si T est une période de f sur D alors pour tout n ∈ ℤ*, nT est une période de f sur D.
>
> La plus petite période strictement positive T₀ de f sur D, si elle existe, est appelée **la période** de f sur D. »

(Figure : sinusoïde avec T₀ et T = 3T₀.)

**Auto évaluation (p.175–176)**

- **1.** Une courbe (C) (figure : branches croissantes de type tangente, zéros aux entiers pairs, asymptotes aux entiers
  impairs) représente une fonction « définie sur IR » [sic]. Vérifier qu'elle est périodique et en donner une période.
- **2.** Montrer que les fonctions sont périodiques et associer à chacune une période parmi 2π/3, π/2, π, 2π, 5π et 10π :
  a. x ↦ sin(2x + 3) ; b. x ↦ cos(−3x + π/2) ; c. x ↦ sin((1/2)x) [voir Écarts] ; d. x ↦ cos((2/5)x + 1).
- **3.** (p.176) Construire une courbe (C) représentant une fonction périodique sur IR, de période 3.

#### 2) Dérivabilité des fonctions trigonométriques (p.176–177)

- **Act. 1** (p.176) : 1) f : x ↦ sin x. a. Compléter le tableau de (f(x) − f(0))/x pour x = π/2, π/2², π/2⁵, π/2⁸, π/2¹².
  Conjecture sur lim x→0 (sin x)/x ? c. L'admettre et montrer que f est dérivable en 0. 2) g : x ↦ sin(2x − π/3). a. Tableau de
  (g(x + π/2) − g(π/2))/x pour les mêmes x. b. Conjecture sur la limite en 0. « On admet, plus généralement, que la fonction
  h : x ↦ sin(ax + b) où a et b sont des réels donnés est dérivable sur IR, et que pour tout x ∈ IR, f′(x) [sic, h′(x)] =
  a cos(ax + b). » c. Vérifier la conjecture.
- **Act. 2** (p.176) : f : x ↦ cos(ax + b). 1) Vérifier f(x) = sin(ax + b + π/2). 2) f dérivable sur IR et
  f′(x) = −a sin(ax + b). 3) Dérivabilité de sin, cos et tg sur leur ensemble de définition.
- **Act. 3** (p.177) : calculer lim x→0 de (sin x)/x ; (sin ax)/x (a ∈ IR) ; (1 − cos x)/x ; (1 − cos x)/x² ; (tg x)/x ;
  (tg ax)/x (a ∈ IR).

**L'essentiel du cours (p.177)**

> **Théorème (admis)** : « La fonction f : x ↦ sin(ax + b) où a et b sont des réels donnés est dérivable sur IR et pour tout
> x ∈ IR, f′(x) = a cos(ax + b).
>
> En particulier : La fonction sinus est dérivable sur IR et pour tout x ∈ IR, sin′x = cos x.
>
> **Conséquences** : La fonction g : x ↦ cos(ax + b) où a et b sont des réels donnés est dérivable sur IR et pour tout x ∈ IR,
> g′(x) = −a sin(ax + b).
>
> En particulier : La fonction cosinus est dérivable sur IR et pour tout x ∈ IR, cos′x = −sin x.
>
> La fonction h : x ↦ tg x est dérivable sur IR − {π/2 + kπ, k ∈ Z} et pour tout x ∈ IR − {π/2 + kπ, k ∈ Z},
> tg′x = 1 + tg²x = 1/cos²x.
>
> **Limites particulières** : lim x→0 (sin x)/x = 1 ; lim x→0 (sin ax)/x = a ; lim x→0 (1 − cos x)/x = 0 ;
> lim x→0 (1 − cos x)/x² = 1/2 ; lim x→0 (tg x)/x = 1 ; lim x→0 (tg ax)/x = a. »

**Auto évaluation (p.177)**

- **1.** Dérivées de f : x ↦ sin 5x ; g : x ↦ sin(3x + 4) ; h : x ↦ cos(−2x + 2) ; k : x ↦ x − sin²x + cos²x.
- **2.** Même question : F : x ↦ 1/cos x ; G : x ↦ 1/sin x ; H : x ↦ cos x/(1 − sin x) ; K : x ↦ sin 2x/(1 − 2cos x).
- **3.** Limite éventuelle en 0 : u : x ↦ tg x/sin x ; v : x ↦ (1 − cos x)/(x sin x) ; p : x ↦ sin 7x/tg 5x ; q : x ↦ cos x/x.

#### 3) Exemples de fonctions du type x ↦ sin(ax + b) ou x ↦ cos(ax + b) (p.178–180)

- **Act. préliminaire 1** (p.178) : 1) Résoudre dans ]−π, π] puis dans IR : sin x = 0 ; cos x = 0 ; sin x = −√3/2 ;
  cos x = −1/2. 2) Résoudre dans IR puis dans ]−π/2, π/2] : sin 2x = √2/2 ; cos(−2x − π/2) = 1/2.
- **Act. préliminaire 2** (p.178) : 1) Résoudre dans ]−π, π] puis dans IR : sin x > 0 ; cos x > 0 ; sin x < −√2/2 ;
  cos x ≥ √3/2. 2) Dans ]−π/2, π/2] : sin(2x + π/3) > 0 ; cos(−2x + 3π/4) ≤ 0. 3) Dans [0, 6π[ : sin(−(1/3)x − π/2) > 0 ;
  cos((1/3)x + π) ≥ 0.
- **Act. découverte 3** (p.178) : f(x) = sin(ax + b), a ∈ IR*, b ∈ IR ; démontrer que f est périodique et que **la période** de f
  est 2π/|a|. 1) T une période. a. En calculant f(0), f(T), f(π/(2a)) et f(π/(2a) + T), montrer sin(aT + b) = sin b et
  cos(aT + b) = cos b. b. Montrer T = 2kπ/(2a) [sic, lire 2kπ/a], k ∈ Z*. c. En déduire que 2π/|a| est la période de f. 2) De
  façon analogue, 2π/|a| est la période de g(x) = cos(ax + b).
- **Act. découverte 4** (p.178–179) : tracer (C) de f(x) = sin x et (C′) de g(x) = cos x. 1) a. Il suffit d'étudier f sur
  [0, π/2]. b. Variations. c. Tangente T en O. d. Tracer (C) en expliquant les étapes. 2) Idem pour g : [0, π/2], variations,
  tangente T′ au point I d'abscisse π/2, tracé dans un autre repère orthogonal.

**Exemple (p.179)** : f(x) = sin(2x − 3π/4). 1) a. f périodique, π une période. b. f′ s'annule sur [0, π] en π/8 et 5π/8. c.
Variations sur [0, π]. 2) Tracer (C). 3) Graphiquement, nombre de solutions de f(x) = −1/2 dans [−π, 2π].

**Solution (p.179–180)** : f(x + π) = f(x) ; f′(x) = 2cos(2x − 3π/4).

| x | 0 | | π/8 | | 5π/8 | | π |
|---|---|---|---|---|---|---|---|
| f′(x) | (−√2) | − | 0 | + | 0 | − | (−√2) |
| f(x) | (−√2/2) | ↘ | −1 | ↗ | 1 | ↘ | (−√2/2) |

3) six solutions dans [−π, 2π].

**Auto évaluation (p.180)**

- **1.** f(x) = cos(−(1/2)x + π). 1) a. f périodique, 4π une période. b. Résoudre dans IR puis dans [0, 4π]
  (E) : sin(x/2) = 0. c. Variations sur [0, 4π]. 2) Tracer (C). 3) Signe de f sur [0, 4π] par le graphique.
- **2.** g(x) = cos(3x + π) + sin(3x). 1) a. Montrer g(x) = √2 sin(3x − π/4). b. g périodique, 2π/3 une période. c. Variations
  sur [−π/3, π/3]. 2) Tracer (C′). 3) Intersections de (C′) avec les axes.

### Travaux pratiques (p.181)

- **TP1** : A. 1) Variations de f : t ↦ t + 1 + 1/(t − 2). 2) a. Asymptotes de (C). b. Tracer. B. Un mobile sur un axe (Δ)
  d'origine I a pour abscisse x(t) = t + 1 + 1/(t − 2), t ∈ [0 ; 1,9]. 1) Décrire la trajectoire à l'aide de (C). 2) A point
  d'abscisse a où le mobile passe deux fois, aux instants t₁ et t₂. a. Montrer t₁t₂ − 2(t₁ + t₂) + 3 = 0 (somme et produit des
  solutions d'une équation du second degré). b. Retrouver le point où le mobile rebrousse chemin.
- **TP2** : repère orthonormé, E ensemble des points M(x, y) tels que x² − y² = 1. 1) a. E non vide. b. M ∈ E ⇒ |x| ≥ 1. c. Les
  axes de coordonnées sont axes de symétrie. d. O centre de symétrie. 2) u⃗ = i⃗ + j⃗ et v⃗ = i⃗ − j⃗. a. (O, u⃗, v⃗) repère
  orthogonal. b. M(x, y) dans (O, i⃗, j⃗), M(X, Y) dans (O, u⃗, v⃗) : x et y en fonction de X et Y. 3) a. Équation de E dans
  (O, u⃗, v⃗). b. Nature de E.
- **TP3** : mouvement rectiligne sinusoïdal autour de x = 0 ; à t = 0 le mobile est à l'origine avec une vitesse de 0,4 m.s⁻¹ dans
  le sens négatif ; fréquence f = 5 Hz. 1) Équation horaire. 2) Position et vitesse à t = 2 s. 3) Représentation graphique
  pendant les trois premières secondes.

### Avec l'outil informatique (p.182–183)

- **1** (p.182) : famille f(x) = ax + b + c/(x + d) sur IR − {−d}, a ≠ 0, c ≠ 0. 1) Construire au logiciel quatre courbes :
  a > 0 et c > 0 ; a > 0 et c < 0 ; a < 0 et c > 0 ; a < 0 et c < 0. 2) Par quoi est caractérisé chaque cas de figure ? 3) a.
  Dérivée de f. b. Justifier la réponse à 2).
- **2** (p.182) : repère orthonormé, (ζ) = {M(x, y) tels que (x⁴ − y²)(y⁴ − x²) = 0, x ∈ [−1, 1] et y ∈ [−1, 1]}. 1) a. Construire
  au logiciel. b. Axes de symétrie. c. (ζ) réunion de courbes de fonctions à déterminer. 2) a. Courbe de f(x) = √x sur [0, 1].
  b. Retrouver (ζ) au logiciel.
- **3** (p.182) : ensemble des points dont la valeur absolue de la différence des distances à deux points donnés est constante. a.
  Logiciel : repère orthonormé, F(−1, −1), F′(3, 3), droites x = 1 et y = 1, droite (FF′), cercle (ζ) de centre F et de rayon 4,
  N variable sur (ζ), médiatrice (Δ) de [F′N], M = (Δ) ∩ (NF), vérifier |MF′ − MF| = 4, lieu (H) de M. b. Conjecturer la
  nature de (H). c. L'admettre et trouver l'équation de (H) à l'aide du graphique.
- **4** (p.183) : pendules P₁ et P₂, écarts angulaires a₁(t) = 6cos(0,3t + π/4) et a₂(t) = 3sin(0,3t) (degrés, secondes). 1) Tracer
  au logiciel sur [0, 15]. 2) Dates des 15 premières secondes où les écarts sont égaux.

### Exercices et problèmes (p.183–191)

- **Ex. 1** (p.183) : 1) Construire (P) : y = (1/2)x² + 1 et (H) : y = 1/x. 2) En déduire que (1/2)x³ + x − 1 = 0 admet une seule
  solution α, dans ]0, 1[. 3) Résoudre f(x) > g(x) [f et g non définies, voir Écarts].
- **Ex. 2** (p.183) : 1) (H) : y = (x + 3)/(2x − 1). 2) M(x, y) ∈ (H) : coordonnées de M′ image par la symétrie centrale de
  centre Ω(1/2, 1/2). 3) Équation de (H′) symétrique de (H) par rapport à Ω. Conclure.
- **Ex. 3** (p.183) : f(x) = (x + 1)² et g(x) = 1/(x + 1), repère orthonormé. 1) Tracer (C) et (C′). 2) Résoudre graphiquement
  f(x) ≥ g(x). 3) h(x) = (x + 1)|x + 1| : courbe à partir de (C). 4) k(x) = { sup(g(x), h(x)) si x ∈ ]−∞, −1[ ; inf(g(x), h(x)) si
  x ∈ ]−1, +∞[ }. a. Tracer (C″). b. Tableau de variation de k.
- **Ex. 4** (p.183–184) : (H⁺) branche de y = 1/x (x > 0), α > 0, M point d'abscisse α. 1) Tangente T en M. 2) a. T coupe [Ox) en
  un point A : abscisse. b. Comment construire la tangente en un point M donné.
- **Ex. 5** (p.184) : Δ variable pivote autour de A(3, 2), coupe (H) : y = 2/x en P et Q ; I milieu de [PQ]. 1) Si Δ : y = ax + b,
  coordonnées de P, Q et I. 2) Ensemble des points I ?
- **Ex. 6** (p.184) : f(x) = (2x + 4)/(x + 1) sur IR\{−1}. 1) Tracer (H). 2) (P) : y = −x² + 4. a. Tracer. b. (H) et (P) ont trois
  points communs, à préciser. 3) g(x) = sup(f(x), −x² + 4). a. Tableau de variation. b. Suivant a, nombre de solutions de g(x) = a.
- **Ex. 7** (p.184) : f(x) = { (2x − 1)/(x − 1) si x ∈ ]−∞, 0[ ∪ [3, +∞[ ; (1/2)x² − x + 1 si x ∈ [0, 3[ }. 1) a. f dérivable en 0. b.
  Tangente au point d'abscisse 0. 2) Dérivabilité en 3. 3) Tableau de variation. 4) a. Asymptote. b. Construire (C).
- **Ex. 8** (p.185) : courbe (C) donnée (figure : asymptotes x = 0 et y = x − 1, minimum local (1 ; 1), maximum local (−1 ; −3)). 1)
  a. Limites en 0⁺, 0⁻, −∞, +∞. b. Asymptotes. c. Tableau de variation. d. Nombre de solutions de f(x) = x. 2) f(x) = ax + b + c/x :
  déterminer a, b, c. 3) g(x) = f(|x|). a. Courbe (C′). b. Nombre de solutions de x² + 1 = 3|x|. (Complément du lecteur :
  f(x) = x − 1 + 1/x.)
- **Ex. 9** (p.185) : 1) Courbe (C) de f(x) = (3 − x)/x. 2) A et B points d'abscisses 1 et 3 : équation cartésienne de (AB). 3) Une
  parallèle à (y'Oy) coupe (C) en M et (AB) en N ; P milieu de [MN] : montrer y = (−x² + 2x + 3)/(2x). 4)
  g(x) = (−x² + 2x + 3)/(2x) sur IR*. a. Δ : y = −(1/2)x + 1 asymptote de (C′) ; l'autre ? b. Variations. c. Construire (C′). 5)
  Points P de (C′) distincts de A tels que AMN soit isocèle de sommet principal A.
- **Ex. 10** (p.186) : f(x) = (x² − 2x + 4)/(x − 2). 1) a. f(x) = x + 4/(x − 2). b. Asymptotes. c. I(2, 2) centre de symétrie. 2) a.
  Tableau de variation. b. Construire (C). 3) g(x) = x²/(|x| − 2). a. g paire. b. Pour x ∈ IR₊ − {2}, g(x) = f(x) + 2. c. Déduire
  (C′).
- **Ex. 11** (p.186) : f(x) = { −2x² + 5x si x < 2 ; (x² − 5x + 8)/(x − 1) si x ≥ 2 }. 1) f dérivable en 2. 2) Tableau de variation. 3)
  Δ : y = x − 4 asymptote au voisinage de +∞. 4) a. Tangente T au point d'abscisse 2. b. Construire T et (C).
- **Ex. 12** (p.186) : f(x) = (x² − 4x + 4)/(x − 1). 1) a. D : y = x − 3 asymptote. b. L'autre asymptote. 2) a. Tableau de variation.
  b. Construire (C). 3) g(x) = 4 + x²/(1 − |x|). a. g paire. b. Pour x ∈ IR₊ − {1}, g(x) = −f(x). c. Courbe de g.
- **Ex. 13** (p.187) : f(x) = (x² + 3)/(x − 1), g(x) = x² − 3x − 3. 1) a. f(x) = ax + b + c/(x − 1). b. Variations. c. Construire (C). 2)
  a. Points d'intersection de (C) et (C′). b. Même tangente T au point d'abscisse 0. c. Tracer T et (C′). d. Résoudre
  graphiquement 1/(x − 1) ≥ (x² − 3x − 3)/(x² + 3).
- **Ex. 14** (p.187) : f(x) = { (x² + 2x − 7)/(x − 3) si x < −1 ; x³ + x² + 2 si x ≥ −1 }. 1) Continuité et dérivabilité en −1. 2)
  D : y = x + 5 asymptote au voisinage de −∞. 3) Tableau de variation. 4) Construire (C). 5) A(1, 4) : existe-t-il des tangentes à (C)
  passant par A ?
- **Ex. 15** (p.187) : page de livre, marges de 2 cm à gauche et à droite, 3 cm en haut et en bas ; largeur x (x < 20), hauteur y, aire
  totale 600 cm². 1) y en fonction de x. 2) Aire imprimable A(x) = 624 − 6x − 2400/x. 3) Dimensions pour A(x) = 352 cm². (Complément
  du lecteur : 12 cm sur 50 cm.)
- **Ex. 16** (p.187–188) : f(x) = (x² − 3x + 1)/(x − 1) sur IR − {1}. 1) Forme ax + b + c/(x − 1). 2) a. Deux asymptotes dont une
  oblique. b. I centre de symétrie. 3) a. Variations, extremums [aucun, voir Écarts]. b. Tracer (C). 4) a. u⃗ = i⃗ + j⃗ : u⃗ et j⃗
  directeurs respectifs des asymptotes oblique et verticale. b. (I, u⃗, j⃗) repère du plan. c. x et y en fonction de X et Y. d.
  Équation de (C) dans (I, u⃗, j⃗).
- **Ex. 17** (p.188) : f(x) = (2x² + 3x)/(x + 1) [ensemble imprimé IR − {1}, sic]. 1) Forme ax + b + c/(x + 1). 2) a. Asymptotes. b. I
  centre de symétrie. 3) a. Variations, extremums. b. Tracer. 4) Obtenir à partir de (C) les courbes de g(x) = |f(x)|, h(x) = f(|x|)
  et k(x) = −1 + f(x − 1) ; les tracer.
- **Ex. 18** (p.188) : f(x) = √(9 − 2x), repère orthonormé. 1) a. Ensemble de définition E. b. Construire (C). 2) A(4, 0), M point de (C)
  d'abscisse x ∈ E, g(x) = AM. a. Ensemble de définition de g. b. g(x) en fonction de x. 3) (D) courbe de g. a. (C) et (D) se
  rencontrent en un seul point B. b. (D) est la tangente à (C) en B. (Complément du lecteur : g(x) = 5 − x sur ]−∞, 9/2], B(4, 1).)
- **Ex. 19** (p.189) : f(x) = { −x² + 1 si x ∈ ]−∞, 1] ; √(x − 1) si x ∈ [1, +∞[ }. 1) a. Dérivabilité en 1. b. Tableau de variation. 2)
  Construire (C). 3) g(x) = |f(x)|. a. Courbe (C′). b. Tableau de variation. 4) Résoudre graphiquement g(x) = −x − 1.
- **Ex. 20** (p.189) : f(x) = 2√x, A(1, 2) ; pour x > 0, x ≠ 1, M point d'abscisse x, m(x) coefficient directeur de (AM). 1) Expliciter
  m(x). 2) lim x→+∞ m(x), interpréter.
- **Ex. 21** (p.189) : f(x) = sin(6x), g(x) = 2x − E(2x + 1), h(x) = cos(−2πx + 1), k(x) = 2sin((1/3)x + π) : chacune a au moins une
  période dans E = {2, 6π, 1, π/3, −π}. Faire la correspondance.
- **Ex. 22** (p.189) : montrer la périodicité et donner la période : f : x ↦ sin(−2x + π) ; g : x ↦ sin((2/5)x − 1) ; h : x ↦ cos(πx) ;
  k : x ↦ cos(−√2 x).
- **Ex. 23** (p.189) : signe de f(x) sur [−π, π] : a. cos(x − π/3) ; b. sin(x + π/4) ; c. sin(x + 2π/3).
- **Ex. 24** (p.189) : résoudre dans [0, π] : a. 2sin x − √3 ≤ 0 ; b. cos(x/2 + π/3) < 0 ; c. 2sin(2x + π/6) − 1 > 0 ; d. 2cos 2x ≥ 1.
- **Ex. 25** (p.190) : A(x) = 2sin²x + cos x − 1. 1) Montrer A(x) = (cos x − 1)(−2cos x − 1). 2) Signe de A(x) sur [0, 2π].
- **Ex. 26** (p.190) : ensemble de dérivabilité et f′ : a. cos 2x ; b. sin(π/6 − 3x) ; c. sin²x ; d. cos³x ; e. sin x.cos(5x − π/3) ;
  f. tg²(2x + π/4).
- **Ex. 27** (p.190) : 1) a. cos x + √3 sin x = 2cos(x − π/3). b. Signe sur [0, 2π]. 2) f(x) = sin x − √3 cos x sur [0, 2π]. a. f′(x). b.
  Tableau de variation.
- **Ex. 28** (p.190) : limite éventuelle en 0 : a. (1 − cos 2x)/x ; b. (1 − cos 2x)/x² ; c. (1 − cos x)/(x sin x) ; d. (1 − cos²x)/x² ;
  e. (sin²x − sin 2x)/x ; f. (cos 2x − 2cos x + 1)/sin 2x ; g. sin x/(cos 2x − 1) ; h. (cos x − 1)/sin⁵x.
- **Ex. 29** (p.190) : f(x) = −2cos(2x − π/6), repère orthonormé. 1) a. Il suffit d'étudier f sur [0, π]. b. Pour tout entier k,
  I_k(π/3 + kπ, 0) centre de symétrie de (C). c. D_k : x = π/12 + kπ axes de symétrie. 2) a. Tableau de variation sur [0, π]. b. Tracer
  sur [−π, π].
- **Ex. 30** (p.190–191) : f(t) = sin(ωt + φ), ω ∈ IR*₊, φ ∈ [0, π/2]. 1) Déterminer ω et φ pour que la période soit π et f(0) = 1/2. 2)
  Étudier f et tracer sa courbe (repère orthonormé).
- **Ex. 31** (p.191) : ABC isocèle de sommet A inscrit dans un cercle de centre O et de rayon 1, H projeté orthogonal de A sur [BC], x mesure
  de l'angle HOC, 0 ≤ x ≤ π/2 (figure). 1) a. BC et AH en fonction de x. b. Aire = sin x.(1 + cos x). 2) f(x) = sin x.(1 + cos x). a.
  f′(x). b. f′(x) = 2cos²x + cos x − 1. c. Tableau de variation. 3) a. Valeur x₀ rendant l'aire maximale. b. Nature de ABC pour x₀.
  (Complément du lecteur : x₀ = π/3, triangle équilatéral.)
- **Ex. 32** (p.191) : oscillateur x(t) = 3cos(2t + π/4), x en cm, t en s. 1) Période et fréquence. 2) Vitesse et accélération. 3) Vitesse et
  élongation à t = 0 s et t = 4 s. 4) Courbe sur [0, 10].

### Mathématiques et culture (p.192)

« Savoir plus sur les tangentes » : Evangelista Torricelli (1608–1647), construction de la tangente à y = x⁴ en B (ED égale à DO multipliée
par l'exposant) ; à vérifier pour p = 4, p entier naturel, puis p entier négatif. « Savoir plus sur les équations » : Omar Khayyâm
(1048–1123), x³ = 3x + 1 devient x² − 3 = 1/x, intersection d'une parabole et d'une hyperbole. « Savoir plus sur la trigonométrie » :
Égypte et Mésopotamie, Hipparque, Ptolémée (Almageste), Indiens, mathématiciens arabes (six lignes trigonométriques, Nasir al-Din al-Tusi),
Regiomontanus, Rheticus, Viète, Euler.

### Vocabulaire et notations officiels

- « fonction du type x ↦ … », « hyperbole », « centre de symétrie », « asymptote verticale / horizontale / oblique », « branche parabolique de
  direction celle de l'axe des abscisses », « demi tangente verticale », « tableau de variation(s) », « périodique sur D », « **une** période »
  (tout réel T non nul qui convient) et « **la** période » (la plus petite strictement positive, T₀).
- Notations : IR − {2}, IR\{−1}, IR₊ (« IR+ »), IR*, ℤ (« Z ») ; **tg x** (jamais tan) ; sin′x, cos′x, tg′x ; 2⁻, 2⁺ sous la limite ;
  E(x) partie entière ; sup(a, b), inf(a, b) ; S_Δ symétrie axiale ; repère (I, i⃗, j⃗), coordonnées (X, Y).
- Méthode du centre de symétrie : (2a − x) dans l'ensemble de définition et f(2a − x) = 2b − f(x), ou fonction impaire dans (I, i⃗, j⃗).

### Bornes de scope

- ✅ INCLUS : fonctions homographiques (dérivée, asymptotes, centre) ; (ax² + bx + c)/(dx + e) avec asymptote oblique donnée par la
  décomposition ax + b + c/(dx + e) ; √(ax + b) avec demi-tangente verticale et branche parabolique ; périodicité, dérivées de sin(ax + b),
  cos(ax + b), tg ; limites en 0 ; étude et tracé de sin(ax + b), cos(ax + b) ; fonctions associées (|f|, f(|x|), f(x − 1) − 1).
- ✅ Théorème de dérivation de sin(ax + b) et limite de (sin x)/x : **admis**.
- ⛔ ABSENT : le terme « homographique » dans l'énoncé du cours (le manuel dit « du type x ↦ (ax + b)/(cx + d) ») ; dérivée générale d'une
  composée (seuls des cas particuliers) ; fonctions réciproques (arcsin…) ; étude de la fonction tangente (dérivée seulement) ; fonction
  exponentielle (mot présent seulement en culture, p.192) et logarithme (absent du manuel).
- ⛔ √(ax² + bx + c) n'est pas étudiée : seule √(ax + b).

### Écarts constatés

- **p.175, Auto évaluation 2, c** : x ↦ sin((1/2)x) a pour période 4π, et aucun réel de la liste (2π/3, π/2, π, 2π, 5π, 10π) n'est multiple
  de 4π : **énoncé sans réponse**, 4π manque à la liste. Les autres : a → π (ou 2π, 5π, 10π), b → 2π/3 (ou 2π, 10π), d → 5π (ou 10π).
- p.175, Auto évaluation 1 : la courbe a des asymptotes verticales aux entiers impairs, la fonction n'est donc pas « définie sur IR » [sic].
- p.175, définition : elle ne demande que x + T ∈ D ; la propriété « nT période pour tout n ∈ ℤ* » suppose aussi x − T ∈ D (vrai pour tous
  les ensembles du chapitre).
- p.178, Act. 3, 1) b : « T = 2kπ/(2a) » [sic] : lire 2kπ/a, comme l'impose la conclusion 2π/|a|.
- p.176 : question « b. » manquante dans l'activité 1, 1) ; « f'(x) = a cos(ax+b) » pour la fonction h [sic].
- p.164 : « x ∈ IR–{3} » [sic, lire IR − {−3}] ; « (C) a donc pour équation Y= » sans second membre : lire Y = −5/X.
- p.168 : « Pour tout x ∈ IR–{2} » [sic, lire IR − {3}]. p.169 : « au dessous de l'asymptote (D) » [sic] : lire (Δ), l'asymptote oblique.
- p.172, Auto évaluation 1 : f « définie sur ]–∞, 1[ » alors que 1) a étudie f en 1 : lire ]−∞, 1].
- p.170 : activité de découverte 2 sans numéro (la suivante est numérotée 3).
- p.183, Ex. 1, 3) : f et g ne sont pas définies ; vraisemblablement f(x) = (1/2)x² + 1 et g(x) = 1/x.
- p.186, Ex. 11 : signe « = » absent après f(x). p.187, Ex. 13, 1) a : « deux réels a et b » alors qu'il en faut trois (c).
- p.187, Ex. 14 : « définie sur IR–{1} » [sic] : f est définie sur IR (la première expression ne sert que pour x < −1).
- p.187–188, Ex. 16 et Ex. 17 : « Déterminer ses extremums » alors que f′(x) = 1 + 1/(x − 1)² > 0 et f′(x) = 2 + 1/(x + 1)² > 0 : aucun
  extremum. Ex. 17 : « IR–{1} » [sic, lire IR − {−1}].
- p.189, Ex. 22 : flèche ↦ manquante pour g.
- p.162–163 : « Irrationelles » [sic]. p.192 : Khayyâm « 1048-1123 » contre « 1048-1131 » p.161.
- La couche texte perd les racines, limites et fractions ; toutes les formules ci-dessus viennent de l'image. Aucun passage illisible.

### Notions du chapitre

1. Fonction x ↦ (ax + b)/(cx + d) : dérivée, asymptotes, centre de symétrie, hyperbole (p.163–165).
2. Changement de repère d'origine I et centre de symétrie (p.164, 166–167).
3. Fonction x ↦ (ax² + bx + c)/(dx + e) : décomposition, asymptote oblique, variations, tracé (p.165–170).
4. Fonction x ↦ √(ax + b) : demi-tangente verticale, branche parabolique, parabole symétrique (p.170–173).
5. Fonctions périodiques : une période, la période, 2π/|a| (p.174–176, 178).
6. Dérivées de sin(ax + b), cos(ax + b), tg ; limites particulières en 0 (p.176–177).
7. Étude et tracé de x ↦ sin(ax + b) et x ↦ cos(ax + b) ; équations et inéquations associées (p.178–180).

---

## 2.8 Chapitre 8 — Trigonométrie (manuel 222371, p.193–216)

**Page de garde (p.193)** — « Deuxième partie » du manuel ; « Trigonométrie », numéro 8 ; « PLAN DU CHAPITRE » : « I. Angles
géométriques. · II. Arcs orientés. · III. Cosinus et sinus d'un réel · IV. Tangente d'un réel · Travaux pratiques · Avec l'outil
informatique · Exercices et problèmes · Mathématiques et culture ». (La partie « Tangente d'un réel », IV au plan, est imprimée
« V. » p.204.)

**Plan du chapitre**

- **I. Angles géométriques** (p.194–195) : Activités préliminaires 1–2 · L'essentiel du cours · Auto évaluation 1–2.
- **II. Arcs orientés** (p.195–197) : Activités de découverte 1–4 · L'essentiel du cours (p.196–197) · Auto évaluation 1–2 (p.197).
- **III. Cosinus et sinus d'un réel** (p.198–204) : 1) Repère orthonormé direct du plan (p.198 : L'essentiel du cours, Auto
  évaluation) · 2) Définitions et propriétés (p.198–200 : Activités de découverte 1–3, L'essentiel du cours, Auto évaluation 1–2) ·
  3) Formules (p.200–201 : Activités de découverte 1–2, L'essentiel du cours, Auto évaluation 1–3) · 4) Equations et inéquations
  (p.202–204 : Activités de découverte 1–3, L'essentiel du cours avec points de méthode, Auto évaluation 1–3).
- **V [sic, IV au plan]. Tangente d'un réel** (p.204–206) : Activités de découverte 1–4 · L'essentiel du cours (p.205) · Auto
  évaluation 1–2 (p.206).
- **Travaux pratiques** TP1–TP3 (p.207) · **Avec l'outil informatique** 1–2 (p.208) · **Exercices et problèmes** 1–24 (p.209–214) ·
  **Formulaire** (p.215, non annoncé au plan) · **Mathématiques et culture** (p.216).

### Prérequis et activités préliminaires

Prérequis mobilisés (non listés par le manuel) : radian, degré, grade ; angles au centre et angles inscrits ; projeté orthogonal ;
cosinus et sinus dans un triangle rectangle ; théorème de Thalès ; équations du second degré. Les deux activités préliminaires sont
celles de la partie I.

### I. Angles géométriques (p.194–195)

- **Act. préliminaire 1** (p.194) : 1) Un angle est de mesure a en radians, b en degrés, c en grades : relations entre a, b, c. 2)
  Application : mesure en radians puis en grades d'un angle de 40 degrés.
- **Act. préliminaire 2** (p.194) : 𝒞 cercle de centre O, de rayon R ; A, B, E trois points distincts de 𝒞, α l'angle au centre
  interceptant l'arc géométrique d'extrémités A et B qui contient E, L sa longueur. a. L pour α = π et α = 2π. b. Montrer L = αR.

**L'essentiel du cours (p.194)**

> **Formules de conversion** — « Si a, b et c sont les mesures respectives en radians, en degrés et en grades d'un angle donné alors
> on a : a/π = b/180 = c/200. »
>
> **Longueur d'un arc** — « Soit 𝒞 un cercle de centre O et de rayon R. A et B deux points du cercle 𝒞 tels que AÔB = α radians
> comme l'indique la figure ci-contre. La longueur L de l'arc géométrique intercepté par l'angle α est L = Rα.
>
> Cas particulier : pour R = 1, L = α. »

**Auto évaluation (p.194–195)**

- **1.** Vrai ou faux : 1) la longueur d'un arc de cercle triple lorsque le rayon triple ; 2) la somme des mesures des angles d'un
  quadrilatère convexe est 360° ; 3) un triangle rectangle peut avoir un angle mesurant 92 grades.
- **2.** Cercle de centre O, de rayon 2, ABCDEF hexagone régulier inscrit : longueur des arcs géométriques d'extrémités a. A et C
  contenant B ; b. A et C ne contenant pas B ; c. E et C contenant F ; d. E et C contenant D.

### II. Arcs orientés (p.195–197)

- **Act. 1** (p.195) : 𝒞 cercle de rayon 1, A ∈ 𝒞, L ∈ ]0, 2π[. a. Placer les points M tels que l'arc géométrique d'extrémités A et M
  soit de longueur L ; il y en a deux. b. Si l'on fixe un sens de parcours à partir de A, un point M et un seul convient. « Le sens
  contraire de celui dans lequel tournent les aiguilles d'une montre est appelé sens direct. Orienter le plan c'est choisir un même
  sens de parcours pour tous les cercles. Un cercle trigonométrique est un cercle de rayon 1 dont le sens de parcours choisi est le
  sens direct. »
- **Act. 2** (p.195–196) : 𝒞 cercle trigonométrique, A, B, E trois points distincts, L longueur de l'arc d'extrémités A et B contenant E ;
  parcouru dans le sens direct, il est dit arc orienté, noté AB⌢. 1) Longueur de l'arc d'extrémités A et B ne contenant pas E. 2) Un
  mobile M va de A vers B toujours dans le même sens ; la mesure l du trajet est sa longueur (sens direct) ou l'opposé (sens
  contraire). Déterminer l quand M atteint B pour la première, la deuxième, la kᵉ fois (k ∈ IN*) : a. dans le sens direct ; b. dans le
  sens indirect. « Tout réel L + 2kπ où k ∈ ℤ est appelé mesure de l'arc orienté AB⌢ et on le note mes(AB⌢). »
- **Act. 3** (p.196) : 1) Si x = a + 2kπ et y = a + 2k′π (k, k′ ∈ ℤ), alors x − y = 2k″π, k″ ∈ ℤ. « Si x − y = 2kπ, k ∈ ℤ, on dit que
  "x est congru à y modulo 2π" et on note x ≡ y [2π]. » 2) Si x ≡ a [2π] et y ≡ b [2π], alors x + y ≡ a + b [2π]. 3) α réel : il existe
  un seul entier relatif k tel que α + 2kπ ∈ ]−π, π].
- **Act. 4** (p.196) : A, B, C trois points de 𝒞. 1) B dans l'arc orienté d'origine A et d'extrémité C : a. la longueur associée à AC⌢ est
  la somme de celles de AB⌢ et BC⌢ ; en déduire mes(AB⌢) + mes(BC⌢) ≡ mes(AC⌢) [2π]. b. Les longueurs associées à AB⌢ et BA⌢ ont pour
  somme 2π ; en déduire mes(BA⌢) ≡ −mes(AB⌢) [2π]. 2) B hors de cet arc : a. mes(AC⌢) + mes(CB⌢) ≡ mes(AB⌢) [2π] ; b. en déduire
  mes(AB⌢) + mes(BC⌢) ≡ mes(AC⌢) [2π].

**L'essentiel du cours (p.196–197)**

> **Orientation du plan** — « Il est visible que sur un cercle donné, il existe deux sens de parcours : L'un de ces sens est dit direct
> ou positif c'est le sens contraire de celui dans lequel tournent les aiguilles d'une montre. L'autre sens est dit indirect ou négatif.
> Un cercle est dit **orienté** si on a choisi un sens de parcours sur ce cercle. Le plan est dit **orienté**, si la convention des sens
> précédente est adoptée pour tous les cercles du plan. »
>
> **Cercle trigonométrique** — « On appelle cercle trigonométrique tout cercle de rayon 1, orienté dans le sens direct. »
>
> **Arcs orientés** — « Soit 𝒞 un cercle trigonométrique. A et B deux points distincts de 𝒞. Il y a deux arcs géométriques d'origine A
> et d'extrémité B dont un seul est parcouru suivant l'orientation du cercle 𝒞. Cet arc est appelé arc orienté d'origine A et
> d'extrémité B et on note AB⌢. On convient que le couple (A,A) définit un arc orienté dont l'origine et l'extrémité sont confondues. »
>
> **Mesures d'un arc orienté** — « Soit 𝒞 un cercle trigonométrique, AB⌢ un arc orienté, L la longueur de l'arc géométrique associé. On
> appelle **mesure** de l'arc orienté AB⌢ tout réel L + 2kπ où k est un entier relatif et on note **mes**(AB⌢). Si x et y sont deux
> mesures de l'arc AB⌢, alors il existe un entier relatif k tel que x − y = 2kπ. On note x ≡ y [2π] et on lit "x est congru à y modulo
> 2π". »
>
> **Mesure principale d'un arc orienté** — « On appelle mesure principale d'un arc orienté AB⌢ l'unique mesure de cet arc, appartenant à
> ]−π, π]. »
>
> **Propriétés** — « Soit 𝒞 un cercle trigonométrique. A, B et C trois points quelconques de 𝒞. On a : mes(AB⌢) + mes(BC⌢) ≡ mes(AC⌢)
> [2π] (Relation de Chasles) ; mes(BA⌢) ≡ −mes(AB⌢) [2π]. »

**Auto évaluation (p.197)**

- **1.** AB⌢ a une mesure égale à 2π/3. 1) Parmi π/3 ; 14π/3 ; −18π/3 ; −2π/3, lesquels sont des mesures de AB⌢ ? 2) Entiers relatifs k
  pour lesquels 2π/3 + k(π/3) est une mesure de AB⌢.
- **2.** AB⌢ et CD⌢ ont pour mesures 125π/3 et −151π/4. 1) Mesures principales. 2) Ensemble des mesures. 3) Une mesure de chacun dans
  [21π, 23π[.

### III. Cosinus et sinus d'un réel (p.198–204)

« On suppose dans toute la suite du chapitre que le plan est orienté dans le sens direct. »

#### 1) Repère orthonormé direct du plan (p.198)

> « Soient O un point du plan et u⃗ et v⃗ deux vecteurs de normes égales à 1. On désigne par 𝒞 le cercle trigonométrique de centre O et A
> et B les points de 𝒞 tels que : u⃗ = OA⃗ et v⃗ = OB⃗. Le triplet (O, u⃗, v⃗) est dit repère orthonormé direct du plan si,
> mes(AB⌢) ≡ π/2 [2π]. »

**Auto évaluation (p.198)** : (O, i⃗, j⃗) repère orthonormé direct. 1) Lesquels sont orthonormés directs : (O, i⃗, −j⃗) ; (O, −i⃗, −j⃗) ;
(O, j⃗, −i⃗) ; (O, −j⃗, −i⃗) ; (O, i⃗ + j⃗, i⃗ − j⃗) ? 2) Vérifier que (O, (√2/2)(i⃗ − j⃗), (√2/2)(i⃗ + j⃗)) est orthonormé direct.

#### 2) Définitions et propriétés (p.198–200)

- **Act. 1** (p.198) : α réel ; 𝒞 et 𝒞′ cercles trigonométriques de centres O et O′, I et I′ points fixes. 1) OI⃗ = i⃗, repère direct
  (O, i⃗, j⃗) ; M ∈ 𝒞 avec α ≡ mes(IM⌢) [2π], coordonnées (x, y). Figure. 2) De même sur 𝒞′ : M′, (x′, y′). a. Figure. b. Conjecture sur x et
  x′, y et y′ ? « On admet cette conjecture et on appelle x et y respectivement cosinus de α et sinus de α et on note x = cos α et
  y = sin α. »
- **Act. 2** (p.199) : M ∈ 𝒞, M₁ symétrique par rapport à (O, i⃗), M₂ par rapport à O, M₃ par rapport à la droite y = x. 1) a. M₁, M₂, M₃
  ∈ 𝒞. b. Figure. 2) M(a, b) : a² + b² = 1. 3) Coordonnées de M₁, M₂, M₃.
- **Act. 3** (p.199) : α ≡ mes(IM⌢) [2π]. a. k ∈ ℤ : cos(α + 2kπ) = cos α et sin(α + 2kα) [sic, 2kπ] = sin α. b. (cos α)² + (sin α)² = 1. c.
  Écrire en fonction de cos α ou sin α : cos(−α), sin(−α), cos(α + π), sin(α + π), cos(π − α), sin(π − α), cos(π/2 − α), sin(π/2 − α),
  cos(π/2 + α), sin(π/2 + α).

**L'essentiel du cours (p.199–200)**

> « Dans toute la suite du chapitre on désigne par O un point du plan, par 𝒞 le cercle trigonométrique de centre O, par I un point fixe de
> 𝒞, par i⃗ = OI⃗ et par j⃗ le vecteur tel que (O, i⃗, j⃗) est un repère orthonormé direct du plan. »
>
> **Cosinus et sinus d'un réel** — « Soient α un réel donné, M le point du cercle 𝒞 tel que α ≡ mes(IM⌢) [2π] et (x,y) son couple de
> coordonnées dans le repère orthonormé direct (O, i⃗, j⃗). Le réel x est appelé **cosinus** de α et on note x = cos α. Le réel y est appelé
> **sinus** de α et on note y = sin α. On a alors OM⃗ = (cos α) i⃗ + (sin α) j⃗. »
>
> **Premières propriétés** — « Pour tout a ∈ IR, on a : −1 ≤ cos a ≤ 1 et −1 ≤ sin a ≤ 1 ; Pour tout k ∈ ℤ, cos(a + 2kπ) = cos a et
> sin(a + 2kπ) = sin a ; (cos a)² + (sin a)² = 1 ; cos(−a) = cos a et sin(−a) = −sin a ; cos(a + π) = −cos a et sin(a + π) = −sin a ;
> cos(π − a) = −cos a et sin(π − a) = sin a ; cos(π/2 − a) = sin a et sin(π/2 − a) = cos a ; cos(a + π/2) = −sin a et
> sin(a + π/2) = cos a. »

**Auto évaluation (p.200)**

- **1.** (Figure : cercle avec A, B, C, J, D, E, F, I′ aux mesures π/6, π/4, π/3, π/2, 2π/3, 3π/4, 5π/6, π.) 1) OIC équilatéral ; en
  déduire cos π/3 puis sin π/3. 2) B sur la droite y = x ; en déduire cos π/4 et sin π/4. 3) π/6 = π/2 − π/3 ; en déduire cos π/6 et
  sin π/6. 4) Compléter le tableau de cos a et sin a pour a = 0, π/6, π/4, π/3, π/2, 2π/3, 3π/4, 5π/6, π.
- **2.** Une seule réponse correcte : 1) cos(51π − x) = a. cos x ; b. sin x ; c. −cos x. 2) cos(13π/2 − x) = a. cos x ; b. sin x ;
  c. −cos x. 3) cos²(3x) + sin²(3x) = a. 3 ; b. 9 ; c. 1.

#### 3) Formules (p.200–201)

- **Act. 1** (p.200–201) : écrire cos(a + b) et sin(a + b). M ∈ 𝒞, a ≡ mes(IM⌢), N ∈ 𝒞, b ≡ mes(MN⌢) [2π]. 1) a + b ≡ mes(IN⌢) [2π] et
  ON⃗ = cos(a + b) i⃗ + sin(a + b) j⃗. 2) M′ ∈ 𝒞, mes(MM′⌢) ≡ π/2 [2π]. a. (O, OM⃗, OM′⃗) repère orthonormé direct. b.
  ON⃗ = (cos b) OM⃗ + (sin b) OM′⃗. c. OM⃗ = (cos a) i⃗ + (sin a) j⃗. d. OM′⃗ = cos(a + π/2) i⃗ + sin(a + π/2) j⃗. e. En déduire ON⃗. 3) En
  déduire les deux formules.
- **Act. 2** (p.201) : 1) cos(a − b), sin(a − b), cos 2a, sin 2a en fonction de cos a, sin a, cos b, sin b. 2) cos²a et sin²a en fonction
  de cos 2a.

**L'essentiel du cours (p.201)**

> **Formules d'addition** — « Pour tous réels a et b, on a : cos(a + b) = cos a cos b − sin a sin b ; sin(a + b) = sin a cos b + cos a sin b ;
> cos(a − b) = cos a cos b + sin a sin b ; sin(a − b) = sin a cos b − cos a sin b. »
>
> **Formules de multiplication par deux** — « cos 2a = cos²a − sin²a = 2cos²a − 1 = 1 − 2sin²a ; sin 2a = 2 sin a cos a. »
>
> **Conséquences** — « cos²a = (1 + cos 2a)/2 ; sin²a = (1 − cos 2a)/2. »

**Auto évaluation (p.201)**

- **1.** Une seule égalité correcte : 1) a. (1/2)cos(2x) = cos x ; b. 2cos(3x)sin(3x) = sin(6x) ; c. cos(x + y) = cos x + cos y. 2) a.
  cos²(x) = cos(x²) ; b. sin x sin y = sin(xy) ; c. cos x sin x = (1/2)sin 2x. 3) a. cos π/8 = √2/4 ; b. cos π/8 = (1/2)√(2 + √2) ;
  c. cos π/8 = −(1/2)√(2 + √2).
- **2.** Montrer sin²(π/12) + sin²(3π/12) + sin²(5π/12) = 3/2.
- **3.** x, y ∈ [0, π/2], cos x = 2/3, sin y = 3/5. Calculer sin x et cos y ; en déduire cos(2x + y) et sin(2x − 4y).

#### 4) Equations et inéquations (p.202–204)

- **Act. 1** (p.202) : 1) (E₁) : cos x = −1/2. a. Deux solutions opposées dans ]−π, π]. b. Solutions dans IR. c. Représentation sur 𝒞. 2)
  (E₂) : sin x = √2/2. a. π/4 et 3π/4 seules solutions dans ]−π, π]. b. Dans IR. c. Sur 𝒞.
- **Act. 2** (p.202) : 1) α, β ∈ ]−π, π] : (cos α = cos β et sin α = sin β) ⇔ α = β. 2) α, β quelconques : ⇔ α ≡ β [2π].
- **Act. 3** (p.202) : 1) (I₁) : cos x ≤ 1/2. a. L'arc bleu de la figure (de π/3 à −π/3 par π) représente les solutions. b. Solutions dans
  ]−π, π]. c. Dans [0, 2π[. d. Dans IR : réunion des [−π + 2kπ, −π/3 + 2kπ] ∪ [π/3 + 2kπ, π + 2kπ], « ou simplement la réunion des
  intervalles : [π/3 + 2kπ, 5π/3 + 2kπ] où k ∈ ℤ ». 2) (I₂) : sin x ≤ −√3/2. Mêmes questions ; solutions dans IR : réunion des
  [−2π/3 + 2kπ, −π/3 + 2kπ], k ∈ ℤ.

**L'essentiel du cours (p.203)**

> **Equations de la forme cos x = c ou sin x = c. Point de méthode** — « Soit c un réel donné. 1) Pour résoudre, dans IR, une équation
> (E₁) : **cos x = c**, on procède comme suit : Si c ∈ ]−∞, −1[ ∪ ]1, +∞[ alors (E₁) n'a pas de solutions. Si c ∈ [−1, 1], on détermine un
> réel α tel que cos α = c, on aura (E₁) : cos x = cos α. L'ensemble des solutions de (E₁) est {α + 2kπ, k ∈ ℤ} ∪ {−α + 2kπ, k ∈ ℤ}.
>
> 2) Pour résoudre, dans IR, une équation (E₂) : **sin x = c**, on procède comme suit : Si c ∈ ]−∞, −1[ ∪ ]1, +∞[ alors (E₂) n'a pas de
> solutions. Si c ∈ [−1, 1], on détermine un réel β tel que sin β = c, on aura (E₂) : sin x = sin β. L'ensemble des solutions de (E₂) est
> {β + 2kπ, k ∈ ℤ} ∪ {π − β + 2kπ, k ∈ ℤ}. »
>
> **Remarque** — « Soit a [sic, α] un réel donné. Pour tout x ∈ IR, on a : { cos x = cos α ; sin x = sin α } ⇔ (x ≡ α [2π]). »
>
> **Inéquations de la forme cos x ≤ c ou sin x ≤ c. Point de méthode** — « Soit c un réel donné. 1) Pour résoudre, dans IR, une inéquation
> (I₁) : **cos x ≤ c**, on procède comme suit : Si c ∈ ]−∞, −1[ alors (I₁) n'a pas de solutions. Si c ∈ [1, +∞[ alors tous les réels sont
> solutions de l'inéquation (I₁). Si c ∈ [−1, 1[, * on résout, dans ]−π, π], l'équation cos x = c, * on représente, sur le cercle 𝒞, les
> solutions de (I₁), (voir figure 1) * on détermine l'ensemble E des solutions de (I₁) dans un intervalle de longueur 2π, * les solutions de
> (I₁) dans IR, sont les éléments de E auxquels on ajoute 2kπ, k ∈ ℤ.
>
> 2) Pour résoudre, dans IR, une inéquation (I₂) : **sin x ≤ c**, on procède comme suit : Si c ∈ ]−∞, −1[ alors (I₂) n'a pas de solutions.
> Si c ∈ [1, +∞[ alors tous les réels sont solutions de l'inéquation (I₂). Si c ∈ [−1, 1[, * on résout, dans ]−π, π], l'équation sin x = c,
> * on représente, sur le cercle 𝒞, les solutions de (I₂), (voir figure 2) * on détermine l'ensemble F des solutions de (I₂) dans un
> intervalle de longueur 2π, * les solutions de (I₂) dans IR, sont les éléments de F auxquels on ajoute 2kπ, k ∈ ℤ. »

(Figure 1 : arc bleu de α à −α passant par π, à gauche de x = c. Figure 2 : arc bleu sous la droite y = c, de π − β à β par le bas.)

**Auto évaluation (p.204)**

- **1.** Résoudre dans IR : (E) (sin x + 2)(cos x − 1) = 0 ; (F) (sin x)(2cos x − 3) = 0 ; (G) (sin x − sin π/5)(cos²x) = 0.
- **2.** Résoudre dans ]−π, π] : (E₁) sin(2x) + cos x = 0 ; (E₂) cos²x = sin²x ; (E₃) cos²x − cos²(121π/7) = 0 ;
  (E₄) cos²x + 2cos x − 3 = 0.
- **3.** Résoudre dans ]−π, π] puis dans IR : (I₁) sin x ≤ 0 ; (I₂) cos x ≥ 0 ; (I₃) « cos2 x − 1/2 ≤ 0 » [exposant douteux, voir Écarts] ;
  (I₄) (sin x − 2)(sin 2x − √3 cos x) ≥ 0.

### V [sic]. Tangente d'un réel (p.204–206)

- **Act. 1** (p.204) : 1) Solutions de cos x = 0 : {π/2 + kπ, k ∈ ℤ}. 2) Solutions de sin x = 0 : {kπ, k ∈ ℤ}.
- **Act. 2** (p.204) : α ∈ IR − {π/2 + kπ, k ∈ ℤ}, M ∈ 𝒞, α ≡ mes(IM⌢) [2π], M₁ et M₂ projetés orthogonaux de M sur (O, i⃗) et (O, j⃗). « On
  définit la tangente de α par tg α = sin α/cos α. » 1) Δ tangente à 𝒞 en I : Δ et (OM) sécantes en N. 2) Démontrer par le théorème de
  Thalès que tg α = IN (mesure algébrique).
- **Act. 3** (p.205) : a ∈ IR − {π/2 + kπ, k ∈ ℤ}. a. tg(−a) = −tg a. b. tg(a + 2kπ) = tg a et tg(a + (2k + 1)π) = tg a, k ∈ ℤ. c. En
  déduire tg(a + kπ) = tg a.
- **Act. 4** (p.205) : 1) 1 + tg²a = 1/cos²a. 2) a. tg(a + b) en fonction de tg a et tg b (a + b ∈ IR − {π/2 + kπ}). b. En déduire
  tg(a − b). c. tg(2a) = 2tg a/(1 − tg²a) si 2a ∈ IR − {π/2 + kπ, k ∈ ℤ}.

**L'essentiel du cours (p.205)**

> **Tangente d'un réel** — « Pour tout α ∈ IR − {π/2 + kπ, k ∈ ℤ}, on appelle tangente de α, le réel noté tg α ou tan(α) défini par
> tg α = sin α/cos α. »
>
> **Interprétation géométrique** — « Soit M le point du cercle 𝒞 tel que α ≡ mes(IM⌢) [2π] et N le point d'intersection de la droite
> tangente à 𝒞 en I et de la droite (OM). On a : tg α = IN » (mesure algébrique, IN surligné).
>
> **Propriétés** — « Soit a un réel donné. Si a ∈ IR − {π/2 + kπ, k ∈ ℤ}, pour tout k ∈ ℤ, tg(a + kπ) = tg a ; Si a ∈ IR − {π/2 + kπ,
> k ∈ ℤ}, tg(−a) = −tg a ; Si a ∈ IR − {π/2 + kπ, k ∈ ℤ}, 1 + tg²a = 1/cos²a.
>
> Si a, b et a + b appartiennent à IR − {π/2 + kπ, k ∈ ℤ}, on a : tg(a + b) = (tg a + tg b)/(1 − tg a tg b).
>
> Si a, b et a − b appartiennent à IR − {π/2 + kπ, k ∈ ℤ}, on a : tg(a − b) = (tg a − tg b)/(1 + tg a tg b).
>
> Si a et 2a appartiennent à IR − {π/2 + kπ, k ∈ ℤ}, on a : tg(2a) = 2tg a/(1 − tg²a). »

**Auto évaluation (p.206)**

- **1.** Compléter tg a pour a = 0, π/6, π/4, π/3, π/2, 2π/3, 3π/4, 5π/6, π.
- **2.** Vrai ou faux : 1) a. tg(x − π) = tg(x + π) ; b. tg x = tg(x + π) ; c. tg(π/2 − x) = tg x. 2) a. tg(π/4 + a) = 1 + tg a ;
  b. tg(π/4 + a) = (1 + tg a)/(1 − tg a) ; c. tg(π/4 + a) = tg(π/4 − a).

### Travaux pratiques (p.207)

- **TP1** : ABCD carré de côté a ; aire de la partie fermée limitée par [AB] et deux quarts de cercle de centres A et B (figure 1). 1) P
  intersection des deux quarts de cercle, H intersection de l'arc d'extrémités B et P avec la perpendiculaire à (BP) issue de A. a. ABP
  équilatéral. b. α = π/3. 2) M et N projetés orthogonaux de P sur (AD) et (BC). a. L'aire cherchée est celle du domaine bleu (figure 2). b.
  Aire(MNCD) = a²(1 − √3/2). c. Aire du secteur circulaire de centre B, d'extrémités A et P : (π/6)a². 3) Aire cherchée :
  a²(π/6 + 1 − √3/2).
- **TP2** : deux îlets I₁ et I₂ (figure) : A et B sur le rivage, AB = 3 km, I₁ sur la perpendiculaire en A avec angle ABI₁ = 44°, I₂ sur la
  perpendiculaire en B avec angle BAI₂ = 35°. Distance entre les îlets ? (Complément du lecteur : 3√(1 + (tg 44° − tg 35°)²) ≈ 3,10 km.)
- **TP3** : un observateur dans un ballon à la hauteur h voit l'horizon de la Terre sous un angle α avec la verticale. Calculer le diamètre de
  la Terre (α = 89,65° et h = 120 m). (Complément du lecteur : sin α = R/(R + h), diamètre ≈ 12 860 km.)

### Avec l'outil informatique (p.208)

- **1** : A et B distincts, α ∈ [0, π], ensemble E des points M tels que l'angle AMB = α. 1) E si α = 0, α = π, α = π/2 ? 2) α = π/3 : a.
  deux points M₀ et M₁ de la médiatrice de [AB] appartiennent à E. b. Conjecture au logiciel. 3) Même travail avec α ∈ ]0, π[ arbitraire.
- **2** : 1) C₁ et C₂ cercles de centres O₁, O₂, de rayons R₁, R₂ (0 < R₁ < R₂), tangents extérieurement ; D tangente commune en A₁ et A₂,
  P = (A₁A₂) ∩ (O₁O₂). Calculer sin(O₁PA₁) en fonction de R₁ et R₂. 2) P point, δ demi-droite d'origine P. a. Construire deux cercles de
  rayons 1 et 2, tangents extérieurement et tangents à δ. b. Refaire au logiciel avec R₁, R₂ arbitraires.

### Exercices et problèmes (p.209–214)

- **Ex. 1** (p.209) : ABC isocèle en A, le cercle de diamètre [BC] coupe [AB] en E et [AC] en F. 1) Angles ECB = CBF. 2) En déduire
  EFB = CBF. 3) (EF) // (BC).
- **Ex. 2** (p.209) : ABC isocèle en A, P ∈ [AC]. 1) Q ∈ [AC) tel que [BC) soit la bissectrice du secteur [BP, BQ]. 2) Angles ABQ = APB. 3)
  ABQ et ABP semblables. 4) AB² = AP × AQ.
- **Ex. 3** (p.209) : 1) 120 grades en degrés et radians. 2) π/6 radians en degrés et grades. 3) 47 degrés en grades et radians.
- **Ex. 4** (p.209) : cycliste sur un trajet circulaire de rayon 1 km à 15,7 km/h, départ en A. 1) Longueur du trajet. 2) Temps pour revenir en
  A. 3) Position après 10 minutes, après 30 minutes. 4) Au temps t₁ il est en B avec AOB = 5π/8 : t₁ ?
- **Ex. 5** (p.209–210) : cercle trigonométrique de centre O, (AB) ⊥ (CD), [OE) bissectrice du secteur [OA, OC] (figure : A à droite, C en haut,
  B à gauche, D en bas). 1) Mesures principales de AB⌢, AC⌢, EA⌢, DE⌢. 2) Parmi −5π/4, 15π/4, 75π/4, −13π/4, −17π/4, lesquelles sont des
  mesures de DE⌢ ?
- **Ex. 6** (p.210) : x = 1261π/3 et y = −41π/6 mesures de AB⌢ et AC⌢. 1) Mesures principales. 2) Placer B et C.
- **Ex. 7** (p.210) : une seule réponse correcte : 1) cos(11π/3) : a. 1/2 ; b. −1/2 ; c. 11/2. 2) cos(x) + cos(−x) : a. 0 ; b. 2cos x ; c. 1.
  3) sin(x − 3π/2) : a. −sin x ; b. 1 + sin x ; c. cos x. 4) sin(−a) : a. cos(−a + π/2) ; b. cos(−a − π/2) ; c. sin(5π/2 + a). 5) 1 + sin x :
  a. sin(π/2 + x) ; b. (1 + sin(x/2))² ; c. (cos(x/2) + sin(x/2))².
- **Ex. 8** (p.210) : simplifier 1) cos³x + sin³x + (cos x + sin x)(cos x.sin x − 1) ; 2) cos⁴x(3 − 2cos²x) + sin⁴x(3 − 2sin²x) ;
  3) sin⁶x + cos⁶x + sin⁴x + cos⁴x + 5cos²x.sin²x.
- **Ex. 9** (p.210) : calculer A = sin(19π/6) + cos(−7π/3) + cos(27π/2) + cos(9π/4) ;
  B = cos²(−23π/12) + cos²(29π/12) + cos²(31π/12) + cos²(−37π/12) ; C = cos²(π/10) + cos²(2π/5) + cos²(3π/5) + cos²(9π/10).
- **Ex. 10** (p.211) : montrer a. cos⁶x + sin⁶x = 1 − (3/4)sin²2x ; b. cos 3x = 4cos³x − 3cos x ; c. cos 4x = 8cos⁴x − 8cos²x + 1 ;
  d. cos⁴x = (1/8)cos 4x + (1/2)cos 2x + 3/8.
- **Ex. 11** (p.211) : montrer a. sin²x + sin x − 6 < 0 pour tout x ; b. cos(π/7) + cos(3π/7) + cos(4π/7) + cos(6π/7) = 0 ;
  c. sin²(π/8) + sin²(3π/8) + sin²(5π/8) + sin²(7π/8) = 2.
- **Ex. 12** (p.211) : simplifier A = cos(17π + x) + cos(3π − x) + sin(9π + x) + sin(21π − x) ;
  B = cos(3π + x) + cos(x − π/2) + cos(15π/2 − x) + sin(21π/2 + x) + sin(x − π/2).
- **Ex. 13** (p.211) : 1) cos(a + 4π/3) + cos(a − 4π/3) = −cos a. 2) A = cos²x + cos²(x + 2π/3) + cos²(x − 2π/3),
  B = sin²x + sin²(x + 2π/3) + sin²(x − 2π/3). a. A + B. b. A − B. c. En déduire A = B = 3/2.
- **Ex. 14** (p.211) : x ∈ [π/2, π], cos x = −2/3 ; y ∈ [0, π/2], cos 2y = 3/4. 1) cos 2x, sin 2x. 2) cos y, sin y. 3) cos(2x − y), sin(2x + y).
- **Ex. 15** (p.212) : 1) sin 4x = sin x(8cos³x − 4cos x). 2) En déduire 8cos³(π/5) − 4cos(π/5) − 1 = 0. 3) a. Vérifier
  8x³ − 4x − 1 = (2x + 1)(4x² − 2x − 1), résoudre 8x³ − 4x − 1 = 0. b. En déduire cos(π/5) = (1 + √5)/4.
- **Ex. 16** (p.212) : 1) Résoudre dans ]−π, π] puis dans IR : 2sin²x + sin x = 0 ; 4cos²x − 4cos x − 3 = 0 ; (√2 cos x − 1)(2sin x + 1) = 0 ;
  sin 2x = sin x. 2) Solutions dans [0, 2π[.
- **Ex. 17** (p.212) : résoudre dans ]−π, π] puis dans IR : cos²x + 3cos x < 0 ; 2sin²x − 1 ≤ 0 ; (2sin x − √3)cos x ≥ 0 ; cos²x < −2 ;
  4sin²x − 2(1 + √3)sin x + √3 > 0.
- **Ex. 18** (p.212) : 1) sin x = −1/2, x ∈ [π, 3π/2] : cos x, tg x. 2) tg x = −1/2, x ∈ [3π/2, 2π] : cos x, sin x.
- **Ex. 19** (p.213) : 1) sin(x + π/3) = −cos(x + 5π/6). 2) sin²(x + π/6) + sin²(x + 2π/3) = 1.
- **Ex. 20** (p.213) : 1) A = tg(π/10) + tg(2π/5) + tg(3π/5) + tg(9π/10). 2) B = tg(7π + x) + tg(x − 35π).
- **Ex. 21** (p.213) : triangle ABC, médiane AM égale au côté AB. a. tg B̂ = 3 tg Ĉ. b. sin Â = 2 sin(B̂ − Ĉ).
- **Ex. 22** (p.213) : distance CD d'après la figure : AB = 10 m, angles BAC = 30°, CAD = 30°, ABC = 60°, ABD = 45°. (Complément du lecteur :
  CD ≈ 4,33 m.)
- **Ex. 23** (p.213–214) : repère orthonormé direct, I(1, 0), A(√3/2, 1/2), B(−1/2, √3/2). 1) A, B sur (𝒞). 2) Une mesure de IA⌢. 3) OAMB
  parallélogramme. a. Coordonnées de M. b. OAMB carré. c. Une mesure de l'arc IM⌢ [voir Écarts]. 4) H projeté orthogonal de M sur (O, i⃗). a. OM
  et HM. b. cos(5π/12) et sin(5π/12).
- **Ex. 24** (p.214) : cercle trigonométrique de centre O, diamètre [AC]. 1) a. B tel que mes(AB⌢) ≡ 5π/6 [2π]. b. mes(BC⌢) ≡ π/6 [2π]. 2) H
  projeté orthogonal de B sur [AC]. a. OH, BH. b. AH = (2 + √3)/2 et AB = √(2 + √3). 3) cos(π/12) et sin(π/12).

### Formulaire (p.215)

Reprend sans condition nouvelle toutes les propriétés des p.199–201 et 205 (cosinus, sinus, addition, multiplication par deux, tangente), puis
le tableau :

| a | 0 | π/6 | π/4 | π/3 | π/2 | π |
|---|---|---|---|---|---|---|
| cos a | 1 | √3/2 | √2/2 | 1/2 | 0 | −1 |
| sin a | 0 | 1/2 | √2/2 | √3/2 | 1 | 0 |
| tg a | 0 | √3/2 **[sic, lire √3/3]** | 1 | √3 | (case rouge : non définie) | 0 |

### Mathématiques et culture (p.216)

Étymologie de « trigonométrie » ; tables babyloniennes, base 60 et cercle en 360° ; Ératosthène, Aristarque de Samos ; Hipparque de Nicée
(premières tables, angle au centre et corde) ; Ptolémée (Almageste, géocentrisme) ; Aryabhata (demi-corde, tables de sinus) ; Al Khawarizmi, al
Battani (tables de tangentes), Abu'l-Wafa, al Tusi (la trigonométrie se sépare de l'astronomie) ; Regiomontanus, Viète.

### Vocabulaire et notations officiels

- « angle géométrique », « arc géométrique » (longueur), « arc orienté d'origine A et d'extrémité B », noté AB surmonté d'une flèche courbe
  (transcrit AB⌢) ; « sens direct ou positif », « sens indirect ou négatif », « plan orienté », « cercle trigonométrique » (rayon 1, sens direct),
  noté 𝒞 ; « mesure », « mesure principale » dans ]−π, π] ; mes(AB⌢) ; x ≡ y [2π], « x est congru à y modulo 2π ».
- « repère orthonormé direct (O, i⃗, j⃗) » ; « cosinus / sinus d'un réel » ; **tg α** (ou tan(α), mentionné une seule fois p.205 ; tous les
  énoncés utilisent tg) ; « formules d'addition », « formules de multiplication par deux » (et non « duplication »).
- Solutions écrites {α + 2kπ, k ∈ ℤ} ∪ {−α + 2kπ, k ∈ ℤ}.

### Bornes de scope

- ✅ INCLUS : conversion radian-degré-grade, longueur d'arc ; arcs orientés, mesure principale, relation de Chasles ; cos et sin d'un réel, angles
  associés, addition, multiplication par deux, cos²a et sin²a ; équations cos x = c, sin x = c et inéquations sur le cercle ; tangente.
- ⛔ ABSENT du manuel (couche texte entière et images p.193–216) : « angle orienté » de vecteurs (le cours s'arrête à l'arc orienté) ; formules de
  transformation de produit en somme et de somme en produit ; méthode générale pour a cos x + b sin x (deux transformations particulières à montrer,
  ch. 7 p.180 et 190) ; cotangente ; loi des sinus ; coordonnées polaires (mot cité en culture, p.192).
- ⛔ Pas de point de méthode pour l'équation tg x = c, ni d'exercice qui la demande. Le cercle trigonométrique sert aussi pour ≥, > et < (exercices),
  mais la méthode n'est écrite que pour ≤.

### Écarts constatés

- **p.215, Formulaire : tg(π/6) = √3/2 [sic] : FAUX, lire √3/3** (= (1/2)/(√3/2)). Vérifié sur l'image. À ne pas recopier.
- p.204 : partie numérotée « V. » au lieu de « IV. » (plan p.193). La couche texte de la p.193 porte aussi « Les Suites Réelles », invisible sur
  l'image.
- p.204, Auto évaluation 3, (I₃) : « cos2 x − 1/2 ≤ 0 » imprimé sans exposant (vérifié à 250 dpi) : cos²x ou cos 2x [?]. La graphie « cos2 x » avec
  espace, comme « cos² x » dans la même page, suggère cos²x.
- p.202, Act. 3, 2) : « l'équation (I₂) » pour une inéquation ; questions b, c, d écrites avec (I₁) au lieu de (I₂) [sic]. « où k ℤ » sans ∈ (1) d).
- p.199, Act. 3 a : « sin(α + 2kα) » [sic, lire 2kπ] ; Act. 2 : « par rapport par rapport ». p.203, Remarque : « Soit a un réel » [sic, lire α].
- p.198 : « OI⃗′ = i⃗′ » [sic] : lire O′I′⃗ = i⃗′.
- p.210, Ex. 5 : « mesures da l'arc » [sic]. Ex. 8 : « x et y étant deux réels » alors que y n'apparaît pas.
- p.213, Ex. 23, 3) c : IM⌢ alors que OM = √2 : M n'est pas sur le cercle ; comprendre l'arc IM₀⌢ où M₀ est l'intersection de [OM) et du cercle
  (mesure 5π/12).
- p.216 : « Dès le XIIIe siècle, les arabes, tel que le perse Mohammed Al Khawarizmi (780 - 850) » [sic, IXᵉ siècle] ; « le terre » [sic] ; Viète
  « 1540 - 1607 » contre « 1540-1603 » p.161 (1603 est exact).
- Aucun passage illisible.

### Notions du chapitre

1. Radian, degré, grade et longueur d'un arc (p.194–195).
2. Arcs orientés, mesures modulo 2π, mesure principale, relation de Chasles (p.195–197).
3. Cosinus et sinus d'un réel : définition, valeurs remarquables, angles associés (p.198–200).
4. Formules d'addition et de multiplication par deux (p.200–201).
5. Équations cos x = c et sin x = c (p.202–204).
6. Inéquations trigonométriques sur le cercle (p.202–204).
7. Tangente d'un réel : définition, interprétation, formules (p.204–206).

---

## 2.9 Chapitre 9 — Produit scalaire dans le plan (manuel 222371, p.217–240)

**Page de garde (p.217)** — « Produit Scalaire Dans Le Plan », numéro 9 ; « PLAN DU CHAPITRE » : « I. Définition. · II. Propriétés. ·
III. Produit scalaire en géométrie analytique. · IV. Applications du produit scalaire dans le triangle. · Travaux pratiques. · Avec
l'outil informatique. · Exercices et problèmes. · Mathématiques et culture. »

**Plan du chapitre**

- **I. Définition** (p.218–221) : Activités préliminaires 1–3 (p.218–219) · Activités de découverte 4–5 (p.219) · L'essentiel du cours
  (p.220) · Auto évaluation 1–4 (p.221).
- **II. Propriétés** (p.221–223) : Activités de découverte 1–4 (p.221–222) · L'essentiel du cours P1–P7 (p.222) · Auto évaluation 1–6
  (p.223).
- **III. Produit scalaire en géométrie analytique** (p.223–227) : Activités de découverte 1–4 (p.224) · L'essentiel du cours
  (p.225–226) · Auto évaluation 1–10 (p.226–227).
- **IV. Application du produit scalaire dans le triangle** (p.227–230) : Activités de découverte 1–4 (p.227–228) · L'essentiel du cours
  (p.228–229) · Auto évaluation 1–5 (p.229–230).
- **Travaux pratiques** TP1–TP4 (p.231–232) · **Avec l'outil informatique** 1–2 (p.233) · **Exercices et problèmes** 1–23
  (p.234–239) · **Mathématiques et culture** (p.240).

### Prérequis et activités préliminaires (p.218–219)

- **Act. préliminaire 1** (p.218) : u⃗, v⃗ deux vecteurs, A, B deux points, a un réel [l'image écrit ensuite α]. Relier les quantités
  égales. Colonne 1 : ‖u⃗‖ ; ‖AB⃗‖ ; ‖−AB⃗‖ ; 0⃗ ; ‖αu⃗‖ ; ‖u⃗ + v⃗‖ ; ‖AB⃗‖ + ‖BA⃗‖. Colonne 2 : 2AB ; ‖u⃗‖ + ‖v⃗‖ ; ‖−u⃗‖ ; AB ; α‖u⃗‖ ; |α| ‖u⃗‖ ;
  0.
- **Act. préliminaire 2** (p.218) : ABC isocèle de sommet principal A, G centre de gravité, H pied de la hauteur issue de A. Vrai ou faux :
  ‖AB⃗‖ = ‖BC⃗‖ ; ‖AB⃗‖ = ‖AC⃗‖ ; ‖AB⃗‖ + ‖AC⃗‖ = ‖BC⃗‖ ; ‖AB⃗‖² + ‖AC⃗‖² = ‖BC⃗‖² ; AB⃗ et AC⃗ colinéaires et de sens contraires ; AG⃗ et AH⃗
  colinéaires et de même sens ; BH⃗ et CH⃗ colinéaires et de sens contraires.
- **Act. préliminaire 3** (p.219) : repère orthonormé (O, i⃗, j⃗), u⃗ = 2i⃗ − j⃗, v⃗ = −√3 i⃗ + j⃗, A(2, −1), B(−√3, 1). 1) Calculer ‖u⃗‖, ‖v⃗‖,
  ‖u⃗‖ + ‖v⃗‖, ‖u⃗ + v⃗‖, ‖v⃗ − u⃗‖. 2) En déduire OA, OB, AB.

### I. Définition (p.219–221)

- **Act. 4** (p.219) : u⃗, v⃗ colinéaires, A un point, AC⃗ = v⃗ et AB⃗ = u⃗. 1) A, B, C alignés. 2) p = AB × AC si B ∈ [AC), p = −AB × AC sinon :
  écrire p en fonction de ‖u⃗‖ et ‖v⃗‖. 3) p si l'un des vecteurs est nul. 4) p en fonction de ‖u⃗‖ si v⃗ = u⃗ ; v⃗ = −u⃗ ; v⃗ = 2u⃗ ; v⃗ = −3u⃗.
- **Act. 5** (p.219) : u⃗, v⃗ non colinéaires. 1) AB⃗ = u⃗, AC⃗ = v⃗, H projeté orthogonal de B sur (AC) : trois cas de figure. 2) E ≠ A,
  EF⃗ = u⃗, EG⃗ = v⃗, K projeté orthogonal de F sur (EG) : montrer AH⃗ = EK⃗.

**L'essentiel du cours (p.220)**

> **Produit scalaire de deux vecteurs** — « Soient u⃗ et v⃗ deux vecteurs quelconques du plan. On appelle **produit scalaire** des deux
> vecteurs u⃗ et v⃗ le réel, qu'on note u⃗.v⃗ et qu'on lit "u⃗ scalaire v⃗" défini par :
>
> • Si u⃗ et v⃗ sont colinéaires u⃗.v⃗ = { ‖u⃗‖ ‖v⃗‖ si u⃗ et v⃗ sont de même sens ; −‖u⃗‖ ‖v⃗‖ si u⃗ et v⃗ sont de sens contraires }.
>
> • Si u⃗ et v⃗ ne sont pas colinéaires, on choisit un point A et on désigne par B et C les deux points du plan tels que AB⃗ = u⃗ et AC⃗ = v⃗
> et on note H le projeté orthogonal de B sur la droite (AC). u⃗.v⃗ = AH⃗.AC⃗ »
>
> **Illustration graphique** — « a. Si u⃗ et v⃗ sont colinéaires : • Si l'un des vecteurs u⃗ ou v⃗ est nul, alors u⃗.v⃗ = 0 • Si u⃗ et v⃗ sont de
> même sens : u⃗.v⃗ = AB x AC • Si u⃗ et v⃗ sont de sens contraires : u⃗.v⃗ = – AB x AC. b. Si u⃗ et v⃗ ne sont pas colinéaires : • Si u⃗ et v⃗ sont
> orthogonaux : u⃗.v⃗ = 0 • Si u⃗ et v⃗ ne sont pas orthogonaux : u⃗.v⃗ = AH⃗.AC⃗ »

(Figures : points alignés de même sens et de sens contraires ; angle droit en A ; H sur [AC) ; H de l'autre côté de A.)

**Auto évaluation (p.221)**

- **1.** Axe D de repère (O, i⃗), Δ perpendiculaire à D au point A d'abscisse −2, B ∈ Δ, B ≠ A, AOBC parallélogramme. 1) Déterminer AB⃗.OA⃗,
  OA⃗.i⃗, OB⃗.i⃗, OB⃗.BC⃗. 2) Vrai ou faux : a. OB⃗.OA⃗ = −4 ; b. OB⃗.AC⃗ = 4 ; c. OB⃗.AC⃗ = OB² ; d. AB⃗.AC⃗ = 2AB ; e. AB⃗.AC⃗ = 0.
- **2.** Axe D de repère (O, i⃗), A ∈ D, B un point du plan, H projeté orthogonal de B sur D : montrer OA⃗.OB⃗ = OA × OH (mesures algébriques,
  surlignées).
- **3.** ABCD rectangle de centre O, AB = a, AD = b : calculer AB⃗.AC⃗, AD⃗.AC⃗, OA⃗.AB⃗, OB⃗.AB⃗.
- **4.** ABCD trapèze, (AC) ⊥ (BC). 1) Figure. 2) Calculer AB⃗.AC⃗.

### II. Propriétés (p.221–223)

- **Act. 1** (p.221) : u⃗, v⃗ non nuls, AB⃗ = u⃗, AC⃗ = v⃗ ; démontrer u⃗.v⃗ = ‖v⃗‖ ‖u⃗‖ cos(BÂC) (P). 1) Cas colinéaire. 2) Cas non colinéaire, H
  projeté orthogonal de B sur (AC) : a. trois cas de figure ; b. AH⃗ en fonction de ‖u⃗‖, ‖v⃗‖, v⃗ et cos(BÂC) ; c. montrer (P).
- **Act. 2** (p.221–222) : 1) Comparer u⃗.v⃗ et v⃗.u⃗. 2) u⃗ et v⃗ orthogonaux si et seulement si u⃗.v⃗ = 0. 3) (αu⃗).v⃗ = u⃗.(αv⃗) = α × (u⃗.v⃗). 4)
  u⃗.u⃗ ≥ 0 (« u⃗.u⃗ est noté u⃗² est appelé carré scalaire de u⃗ »).
- **Act. 3** (p.222) : montrer u⃗² = ‖u⃗‖² et en déduire u⃗² = 0 ⇔ u⃗ = 0⃗.
- **Act. 4** (p.222) : montrer u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗ (Q). 1) u⃗ nul. 2) u⃗ non nul, vecteurs colinéaires : v⃗ = αu⃗, w⃗ = βu⃗. 3) Cas général :
  OA⃗ = u⃗, OB⃗ = v⃗, BC⃗ = w⃗, E et F projetés orthogonaux de B et C sur (OA) : a. u⃗.v⃗ + u⃗.w⃗ = OA⃗.OE⃗ + OA⃗.EF⃗ ; b. = u⃗.OF⃗ ; c. conclure.

**L'essentiel du cours (p.222)**

> **Propriétés du produit scalaire**
>
> « P1 : Pour tous vecteurs non nuls u⃗ et v⃗, si u⃗ = AB⃗ et v⃗ = AC⃗ on a : u⃗.v⃗ = ‖u⃗‖ ‖v⃗‖ cos(BÂC)
>
> P2 : Pour tous vecteurs u⃗ et v⃗, on a : u⃗.v⃗ = v⃗.u⃗
>
> P3 : Inégalité de **Cauchy-Schwarz** : Pour tous vecteurs u⃗ et v⃗, |u⃗.v⃗| ≤ ‖u⃗‖ ‖v⃗‖
>
> P4 : Pour tous vecteurs u⃗ et v⃗, u⃗ et v⃗ sont orthogonaux équivaut à u⃗.v⃗ = 0.
>
> P5 : Pour tous vecteurs u⃗ et v⃗ et tout réel α, on a : (αu⃗).v⃗ = u⃗.(αv⃗) = α × (u⃗.v⃗).
>
> P6 : Pour tout vecteur u⃗, on a : u⃗² = ‖u⃗‖² et u⃗² = 0 ⇔ u⃗ = 0⃗ (u⃗² = u⃗.u⃗)
>
> P7 : Pour tous vecteurs u⃗, v⃗ et w⃗, on a : u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗ »

**Auto évaluation (p.223)**

- **1.** Développer (u⃗ + v⃗)², (u⃗ − v⃗)², (u⃗ + v⃗).(u⃗ − v⃗).
- **2.** ‖u⃗‖ = 2, ‖v⃗‖ = 3, u⃗.v⃗ = −2/3. 1) Calculer (u⃗ + v⃗)², (u⃗ − v⃗)², (u⃗ + v⃗).(u⃗ − v⃗). 2) Calculer (2u⃗ + v⃗).(−2v⃗), (−u⃗ + 4v⃗).(3u⃗ + 2v⃗),
  (u⃗ + √2 v⃗).(u⃗ − √3 v⃗).
- **3.** u⃗ + v⃗ et u⃗ − v⃗ orthogonaux si et seulement si ‖u⃗‖ = ‖v⃗‖.
- **4.** Une seule réponse correcte : u⃗.v⃗ = u⃗.w⃗ signifie que a. v⃗ = w⃗ ou u⃗ = 0⃗ ; b. u⃗ et v⃗ orthogonaux et u⃗ et w⃗ orthogonaux ; c. u⃗ et v⃗ − w⃗
  orthogonaux.
- **5.** P(x) = (x u⃗ + v⃗)² : discriminant du trinôme ; retrouver l'inégalité de Cauchy-Schwarz.
- **6.** ABC triangle. 1) Pour tout point M, MA⃗.BC⃗ + MB⃗.CA⃗ + MC⃗.AB⃗ = 0. 2) En déduire que les hauteurs sont concourantes.

### III. Produit scalaire en géométrie analytique (p.223–227)

> « Dans tout ce paragraphe, le plan est rapporté à un repère orthonormé (O, i⃗, j⃗). (C'est-à-dire : ‖i⃗‖ = 1, ‖j⃗‖ = 1 et i⃗ ⊥ j⃗ ou encore
> i⃗.j⃗ = 0). La base (i⃗, j⃗) est alors orthonormée. »

- **Act. 1** (p.224) : u⃗(x ; y), v⃗(x′ ; y′) dans (i⃗, j⃗). 1) Les écrire en fonction de i⃗ et j⃗. 2) u⃗.v⃗ en fonction de x, y, x′, y′. 3) ‖u⃗‖.
- **Act. 2** (p.224) : [1)] D : ax + by + c = 0, (a, b) ≠ (0, 0). a. Un vecteur directeur u⃗. b. n⃗(a ; b) : n⃗ ≠ 0⃗ et n⃗ ⊥ u⃗ ; « n⃗ est dit vecteur
  normal à la droite D ». 2) A(α, β), N⃗(a ; b) non nul. a. Équation cartésienne de l'ensemble E des M(x, y) tels que AM⃗ ⊥ N⃗. b. E est une
  droite de vecteur normal N⃗.
- **Act. 3** (p.224) : D : ax + by + c = 0, A(x₀, y₀), distance de A à D. 1) H projeté orthogonal de A sur D, n⃗(a ; b). a. Figure. b.
  |AH⃗.n⃗| = AH √(a² + b²). 2) H(x_H, y_H) ∈ D : |AH⃗.n⃗| = |ax₀ + by₀ + c|. 3) En déduire la distance.
- **Act. 4** (p.224) : (𝒞) cercle de diamètre [AB]. 1) a. Figure. b. Condition nécessaire et suffisante pour que M soit sur (𝒞). 2) A(a, b),
  B(a′, b′) : équation cartésienne de (𝒞). Application : A(−1, 2), B(0, −3).

**L'essentiel du cours (p.225–226)** (coordonnées de vecteurs en colonne, notées ici (x ; y))

> **Expression analytique du produit scalaire dans une base orthonormée** — « Si u⃗ et v⃗ sont deux vecteurs définis par u⃗(x ; y) et
> v⃗(x′ ; y′) dans la base (i⃗, j⃗) on a : u⃗.v⃗ = xx′ + yy′ et ‖u⃗‖ = √(x² + y²). »
>
> **Equation cartésienne d'une droite définie par un point et un vecteur normal** — « 1) Si D est une droite du plan définie par son
> équation cartésienne ax+by+c = 0 où a, b et c sont des réels tels que (a, b) ≠ (0,0), on a : • Le vecteur u⃗(−b ; a) est un vecteur
> directeur de D. • Tout vecteur non nul et orthogonal à u⃗ est dit **vecteur normal** à D. • Le vecteur n⃗(a ; b) est un vecteur normal à la
> droite D. 2) Si A est un point du plan et N⃗ est un vecteur non nul alors l'ensemble E des points M du plan vérifiant AM⃗.N⃗ = 0 est une
> droite dont N⃗ est un vecteur normal. »
>
> **Théorème** — « * Deux droites du plan sont parallèles si et seulement si un vecteur normal de l'une est colinéaire à un vecteur normal
> de l'autre. * Deux droites du plan sont perpendiculaires si et seulement si un vecteur normal de l'une est orthogonal à un vecteur normal
> de l'autre. »
>
> **Distance d'un point à une droite** — « Soit D une droite du plan définie par son équation cartésienne ax+by+c = 0 où a, b et c sont des
> réels tels que (a, b) ≠ (0,0) et A(x₀, y₀) un point du plan. La distance du point A à la droite D est
> d = |ax₀ + by₀ + c|/√(a² + b²). »
>
> **Cercle défini par deux points diamétralement opposés** — « Soient A et B deux points distincts du plan. Le cercle de diamètre [AB] est
> égal à l'ensemble des points M du plan tels que : AM⃗.BM⃗ = 0. »

**Auto évaluation (p.226–227)**

- **1.** A(2, 1), B(1, 0), C(1, 2) : valeur approchée en degrés à 10⁻² près des angles BAC, ABC, ACB.
- **2.** A(1, −1), N⃗(2 ; 3). 1) Équation de D passant par A, de vecteur normal N⃗. 2) Équation de D′ perpendiculaire à D en A.
- **3.** Réels a tels que D et D′ soient perpendiculaires : 1) D : ax + 2y − 5 = 0, D′ : x − 2ay + a = 0 ; 2) D : √2 x + ay + 3 = 0, D′ : y = a ;
  3) D : y = ax + 1, D′ : y = 2x − 3.
- **4.** D : y = −2x + 3 a pour vecteur normal : a. u⃗(−2 ; 1) ; b. v⃗(2 ; 1) ; c. w⃗(1 ; −2).
- **5.** D : 3x − 4y + 2 = 0. Équation de la droite passant par O : 1) parallèle à D ; 2) perpendiculaire à D.
- **6.** Distance de A à D : a. A(1, 1), D : √2 x − √2 y + 1 = 0 ; b. A(2, −2), D : 2x − y + 1 = 0 ; c. A(1, √2), D : x − √2 y + 1 = 0.
- **7.** 1) D : −(1/2)x + (√3/2)y + 1/2 = 0, D′ : (√3/2)x + (1/2)y − √3/2 = 0. Vrai ou faux : a. D // D′ ; b. D ⊥ D′ ; c. ni parallèles ni
  perpendiculaires. 2) D : x + y − 3 = 0, A(−1, 2). Vrai ou faux : a. distance de A à D égale √2 ; b. projeté orthogonal I(1, 2) ;
  c. projeté orthogonal I′(0, 3) ; d. AI = √2 ; e. AI′ = √2.
- **8.** 1) A(−1, 3), B(3, −1) : équation du cercle de diamètre [AB]. 2) (𝒞) : (x + 2)² + (y − 3)² − 4 = 0 : déterminer un diamètre [AB].
- **9.** D : (1/2)x + (√3/2)y − 4 = 0, (𝒞) de centre A(1, √3), de rayon 2. Vrai ou faux : a. (𝒞) coupe D ; b. disjoints ; c. D tangente à (𝒞).
- **10.** (𝒞) cercle de diamètre [AB], de centre I, C extérieur à (𝒞). 1) Le cercle de diamètre [IC] rencontre (𝒞) en deux points E, F. 2)
  (CE), (CF) tangentes à (𝒞). 3) AB = 2, IC = 3 : calculer CE⃗.CI⃗. 4) H projeté orthogonal de E sur (IC) : calculer IH.

### IV. Application du produit scalaire dans le triangle (p.227–230)

- **Act. 1** (p.227) : 1) Vérifier BA⃗ = CA⃗ − CB⃗, AC⃗ = BC⃗ − BA⃗, BC⃗ = AC⃗ − AB⃗. 2) Retrouver les formules d'Alkashi.
- **Act. 2** (p.227–228) : ABC quelconque, H et K projetés orthogonaux de A sur (BC) et de C sur (AB). 1) BA⃗.BC⃗ = BH⃗.BC⃗ = BA⃗.BK⃗. 2) a. ABC
  rectangle en A ⇔ A = K. b. ⇔ BA² = BH⃗.BC⃗. 3) ⇔ HA² = −HB⃗.HC⃗.
- **Act. 3** (p.228) : 1) ABC rectangle en A, H projeté orthogonal de A sur (BC) : par l'aire, 1/AH² = 1/AB² + 1/AC². 2) ABC rectangle en A non
  isocèle, C′ symétrique de C par rapport à H. a. ABC′ n'est pas rectangle en A et 1/AH² = 1/AB² + 1/AC′². b. Conclure.
- **Act. 4** (p.228) : ABC quelconque, I milieu de [AB], H projeté orthogonal de C sur (AB). 1) CA⃗.CB⃗ = CI² − (1/4)AB². 2) a.
  CA² = IA² + IC² − 2IA⃗.IC⃗ et CB² = IB² + IC² − 2IB⃗.IC⃗. b. AC² − BC² = 2AB⃗.IH⃗ et CA² + CB² = 2CI² + (1/2)AB².

**L'essentiel du cours (p.228–229)**

> « Soit ABC un triangle quelconque, on a : • Les formules d'Alkashi : BC² = AB² + AC² – 2 AB AC cos(BÂC) ;
> AC² = BA² + BC² – 2 BA BC cos(AB̂C) ; AB² = CA² + CB² – 2 CA CB cos(AĈB)
>
> Si H le projeté orthogonal de A sur la droite (BC), on a : • (Le triangle ABC est rectangle en A) ⇔ (BH⃗.BC⃗ = BA²) ⇔ (−HB⃗.HC⃗ = HA²)
>
> • (Le triangle ABC est rectangle en A) ⇒ (1/AH² = 1/AB² + 1/AC²) (La réciproque est fausse)
>
> Soit ABC un triangle quelconque, I le milieu du segment [AB] et H le projeté orthogonal de C sur la droite (AB), on a :
> • CA⃗.CB⃗ = CI² − (1/4)AB² • CA² + CB² = 2CI² + (1/2)AB². (Théorème de la médiane) • AC² − BC² = 2 AB⃗.IH⃗ »

**Auto évaluation (p.229–230)**

- **1.** AB = 3 cm, BC = 4 cm, angle ABC = 60° : aire de ABC en cm², à 10⁻² près (calculatrice).
- **2.** Deux forces de 2 N et 3 N appliquées au même point, angle 30° : intensité de la résultante.
- **3.** 1) ABC rectangle [sommet non précisé], H projeté orthogonal de A sur (BC). Vrai ou faux : a. BH × BC = BA² ; b. BH × CH = AH² ;
  c. 1/AH² = 1/AB² + 1/AC². 2) ABC quelconque. Vrai ou faux (BH, BC, HC, AH surlignés = mesures algébriques) : a. (BH × BC = BA²) ⇒ ABC
  rectangle ; b. (BH × HC = AH²) ⇒ ABC rectangle ; c. 1/AH² = 1/AB² + 1/AC² ⇒ ABC rectangle.
- **4.** (𝒞) cercle, (AB) droite disjointe de (𝒞). 1) Construire M ∈ (𝒞) qui rend MA² + MB² minimale. 2) N ∈ (𝒞) qui rend |NA² − NB²| maximale.
- **5.** B′, C′ milieux de [AC], [AB], G = (BB′) ∩ (CC′). 1) On suppose BB′⃗.CC′⃗ = 0. a. AB² en fonction de GC′ et GB. b. AC² en fonction de GB′ et
  GC. c. AB² + AC² = 5BC². 2) On suppose AB² + AC² = 5BC². a. AB⃗.AC⃗ = 2BC². b. BB′⃗.CC′⃗ = 0. 3) Conclure.

### Travaux pratiques (p.231–232)

- **TP1** : ABCD carré de côté a, I, J milieux de [AB], [AD], K milieu de [AI], H projeté orthogonal de A sur (ID) ; montrer (HJ) ⊥ (HK). 1)
  Méthode classique : HK, HJ, KJ en fonction de a. 2) Méthode analytique : repère orthonormé, coordonnées de J, H, K, HK⃗.HJ⃗. 3) Produit
  scalaire : (HA⃗ + HD⃗).(HA⃗ + HI⃗) = 0.
- **TP2** : puits de pétrole dans un champ rectangulaire, à 630 m d'un coin, 560 m d'un autre, 160 m d'un troisième ; distance au quatrième ? 1)
  Rectangle ABCD, P le puits, O le centre. 2) PA² + PC² = PB² + PD² (AC = BD). 3) Conclure. (Complément du lecteur : 330 m si les coins à
  630 m et 160 m sont opposés ; voir Écarts.)
- **TP3** : AB = 3, I milieu de [AB], ensemble E des M tels que AM⃗.BM⃗ = 4. 1) a. Repère orthonormé, équation de E. b. Nature, construction. 2) a.
  M ∈ E ⇔ MI² − (1/4)AB² = 4. b. Retrouver la nature de E. (Complément du lecteur : cercle de centre I, de rayon 5/2.)
- **TP4** (p.232) : AB = 3, ensemble F des M tels que AM/BM = 2. 1) a. Repère, équation. b. Nature, construction. 2) a.
  M ∈ F ⇔ (AM⃗ + 2BM⃗).(AM⃗ − 2BM⃗) = 0. b. Retrouver la nature de F. (Complément du lecteur : cercle de rayon 2.)

### Avec l'outil informatique (p.233)

- **1** : feuille Excel calculant, à partir des coordonnées de A, B, C, les carrés des côtés, les longueurs, les trois produits scalaires, les
  cosinus et les angles en degrés. 1) a. Reproduire le tableau 1. b. Faire varier les coordonnées. 2) Commenter le tableau 2. 3) Concevoir une
  feuille ou un programme pour les angles et l'aire d'un quadrilatère convexe.

| Ligne | Tableau 1 : A | B | C | Tableau 2 : A | B | C |
|---|---|---|---|---|---|---|
| 2 (X) | 0 | 0 | 0 | −2 | 1 | 2 |
| 4 (Y) | 0 | 0 | 0 | 2 | 3 | 1 |
| 6 (XB−XA, XC−XA, XC−XB) | =B2-A2 | =C2-A2 | =C2-B2 | 3 | 4 | 1 |
| 8 (YB−YA, YC−YA, YC−YB) | =B4-A4 | =C4-A4 | =C4-B4 | 3 [sic, 1] | 4 [sic, −1] | 1 [sic, −2] |
| 10 (AB², AC², BC²) | =A6\*A6+A8\*A8 | =B6\*B6+B8\*B8 | =C6\*C6+C8\*C8 | 10 | 17 | 5 |
| 12 (AB, AC, BC) | =Racine(A10) | =Racine(B10) | =Racine(C10) | 3.16 | 4.12 | 2.24 |
| 14 (AB⃗.AC⃗, BA⃗.BC⃗, CA⃗.CB⃗) | =A6\*B6+A8\*B8 | =-A6\*C6-A8\*C8 | =B6\*C6+B8\*C8 | 11 | −1 | 6 |
| 16 (cos Â, cos B̂, cos Ĉ) | =A14/(A12\*B12) | =B14/(A12\*C12) | =C14/(B12\*C12) | 0.84 | −0.14 | 0.65 |
| 18 (Â, B̂, Ĉ en degrés) | Acos(A16)\*180/π | Acos(B16)\*180/π | Acos(C16)\*180/π | 32.47 | 98.13 | 49.40 |

- **2** : programme de détermination des angles d'un triangle : saisie des côtés ; cosinus des angles (formules AB⃗.AC⃗ = AB.AC cos(BÂC) ;
  CA⃗.CB⃗ = CI² − (1/4)AB² et CA² + CB² = 2CI² + (1/2)AB²) ; angles en degrés ; affichage des solutions éventuelles.

### Exercices et problèmes (p.234–239)

- **Ex. 1** (p.234) : A(2, −2), B(3, 1), C(−2, 1), u⃗ = (1/2)AC⃗, v⃗ = AC⃗ − 2AB⃗. 1) ‖u⃗‖, ‖v⃗‖. 2) Existe-t-il D tel que CADB soit un losange ?
- **Ex. 2** (p.234) : figure : rectangle ABCD, AB = 5, BC = 3 ; ABF équilatéral (à l'extérieur) ; BCE rectangle isocèle en C (E sur le prolongement
  de [DC]) ; H milieu de [AB]. Calculer AH⃗.AB⃗ ; BC⃗.BE⃗ ; AB⃗.AF⃗ ; BD⃗.CE⃗ ; BE⃗.BA⃗ ; AD⃗.CE⃗.
- **Ex. 3** (p.234) : AB = 9, AH⃗ = (1/3)AB⃗, I milieu de [AB], Δ perpendiculaire à (AB) en H, E ∈ Δ. 1) AH⃗.AE⃗ ; BA⃗.BE⃗ ; AI⃗.HE⃗ ; HA⃗.HB⃗. 2) Points N de Δ
  tels que NA⃗.NB⃗ = 0.
- **Ex. 4** (p.234) : ‖u⃗‖ = 2, ‖v⃗‖ = 5, u⃗.v⃗ = −12 **[sic, données impossibles, voir Écarts]**. Calculer a. u⃗.(−2u⃗ + 3v⃗) ; b. (u⃗ − 2v⃗)² ;
  c. (3u⃗ + v⃗).(−v⃗ − 3u⃗).
- **Ex. 5** (p.234) : AB = 5. 1) Construire C tel que AC⃗.AB⃗ = 10 et AC = 4. 2) AD⃗ = −(7/5)AB⃗, AE⃗ = (3/2)AC⃗. 3) a. AB⃗.AD⃗, AC⃗.AE⃗, AD⃗.AE⃗. b. En déduire
  CD⃗.BE⃗. c. Que représente (DC) pour le triangle BED ?
- **Ex. 6** (p.235) : u⃗, v⃗, w⃗ non nuls. 1) a. Si u⃗.v⃗ = v⃗.w⃗ = 0 alors u⃗.w⃗ ≠ 0. b. Trois vecteurs non nuls orthogonaux deux à deux dans le plan ? 2)
  xu⃗ + v⃗ orthogonal à w⃗ ; yv⃗ + w⃗ à u⃗ ; zw⃗ + u⃗ à v⃗ : calculer xyz.
- **Ex. 7** (p.235) : triangle ABC, carrés ABDE et ACFG construits dessus ; â = angle BAC, b = AC, c = AB. 1) AB⃗.AC⃗ et AE⃗.AG⃗ en fonction de b, c, â. 2)
  a. Par Chasles, BG⃗.CE⃗. b. (BG) ⊥ (CE).
- **Ex. 8** (p.235) : u⃗, v⃗ non nuls. 1) a. ‖u⃗ + v⃗‖ = ‖u⃗ − v⃗‖ ⇔ u⃗ ⊥ v⃗. b. Diagonales d'un parallélogramme de même longueur ⇔ un angle droit. 2) a.
  ‖u⃗‖ = ‖v⃗‖ ⇔ (u⃗ + v⃗) ⊥ (u⃗ − v⃗). b. Deux côtés consécutifs de même longueur ⇔ diagonales perpendiculaires.
- **Ex. 9** (p.235–236) : A(2, 0), B(−√2, √2). 1) OAB isocèle en O. 2) a. OA⃗.OB⃗. b. Angle AOB. 3) I milieu de [AB] : angles du triangle OAI.
- **Ex. 10** (p.236) : A(1, 2), B(3, −1). 1) a. n⃗(3 ; 2) orthogonal à AB⃗. b. (AB) : 3x + 2y − 7 = 0. 2) C(−1, 2) ∉ (AB). 3) H projeté orthogonal de C
  sur (AB). a. CH⃗.n⃗ = 6. b. |CH⃗.n⃗| = CH√13. c. Distance de C à (AB).
- **Ex. 11** (p.236) : A(1, 1), B(0, 2), C(1, 4 − √3). 1) a. AB⃗.AC⃗. b. Angle BAC. 2) Angles ABC puis BCA.
- **Ex. 12** (p.236) : parabole (P) : y = −2x² + 1, Δₐ : y = ax. 1) Δₐ coupe (P) en deux points M₁, M₂ ; coordonnées en fonction de a. 2) a. A(1, −1) :
  AM₁⃗.AM₂⃗ = (1/2)(−2a² + a + 3). b. a pour que AM₁M₂ soit rectangle en A. 3) H(0, 7/8), D : y = 9/8 : pour tout M de (P), MH = d(M, D).
- **Ex. 13** (p.237) : AB = 4, AC = 3, angle BAC = π/3. 1) AC⃗.AB⃗ et BC. 2) H projeté orthogonal de C sur (AB) : AH. 3) I milieu de [AB] : CI.
- **Ex. 14** (p.237) : AB = √2, AC = 3 − √3, BC = √6 − √2. 1) a. cos BAC. b. Angle BAC. 2) Angle ABC, puis ACB.
- **Ex. 15** (p.237) : AB = 2, BC = 2√5, AC = 4√2. 1) cos BAC. 2) I milieu de [BC] : AI. 3) a. Existence et unicité de G tel que 2GA⃗ − 3GB⃗ = 0⃗. b. GA,
  GB. 4) f(M) = 2MA² − 3MB². a. f(G). b. f(M) en fonction de f(G). c. Ensemble des M tels que f(M) = k, k ∈ IR (discuter).
- **Ex. 16** (p.237) : ABC rectangle en A, médianes a′, b′, c′ issues de A, B, C : b′² + c′² = 5a′².
- **Ex. 17** (p.237–238) : trapèze ABCD rectangle en A et B, AB = 2a, AD = b, BC = c, O milieu de [AB]. 1) OD⃗ + OC⃗ = AD⃗ + BC⃗. 2) a. OD⃗.OC⃗. b.
  Relations entre a, b, c pour que l'angle COD soit aigu, droit, obtus.
- **Ex. 18** (p.238) : A(3, −5), B(1, 4). 1) Angle AOB. 2) a. Distance de A à Δ : 4x + 3y − 2 = 0. b. Équation du cercle de centre A tangent à Δ.
- **Ex. 19** (p.238) : parallélogramme EFGH, EF = 2EH, I milieu de [EF]. 1) IGH rectangle en I. 2) EH = a. a. IH² et IG² en fonction de a et
  cos(FEH). b. Retrouver 1).
- **Ex. 20** (p.238) : (𝒞) de centre O, de rayon r, M ∉ (𝒞) ; deux droites issues de M coupent (𝒞) en A, B et en C, D. 1) E diamétralement opposé à A.
  a. MA⃗.MB⃗ = MA⃗.ME⃗. b. MA⃗.MB⃗ = OM² − r². 2) MA⃗.MB⃗ = MC⃗.MD⃗.
- **Ex. 21** (p.238–239) : rectangle ABCD, AB = 6 cm, AD = 2 cm, E milieu de [BC], DF⃗ = (1/3)DC⃗, H projeté orthogonal de F sur (AE). 1) AF⃗.AE⃗ avec
  AF⃗ = AD⃗ + DF⃗, AE⃗ = AB⃗ + BE⃗. 2) a. D'une autre manière : AH. b. D'une troisième : cos(EAF). 3) I milieu de [FE], G centre de gravité de AEF. a.
  AG⃗ = (1/3)(AE⃗ + AF⃗). b. AG.
- **Ex. 22** (p.239) : ABC (angle BAC < 90°), O milieu de [BC], BAM et CAN isocèles rectangles en A, extérieurs. 1) AB⃗.AN⃗ = AC⃗.AM⃗. 2) a.
  AO⃗ = (1/2)(AB⃗ + AC⃗), MN⃗ = AN⃗ − AM⃗. b. AO⃗.MN⃗ = 0. c. Rôle de (AO) pour AMN. 3) a. AM⃗.AN⃗ = −AB⃗.AC⃗. b. CM⃗.BN⃗ = 0, (BN) ⊥ (CM). 4) BN = CM.
- **Ex. 23** (p.239) : 1) Par le théorème de la médiane, dans tout parallélogramme AB² + AD² = (1/2)(AC² + BD²). 2) BD = √13, AC = √37, angle
  BAD = π/3. a. AB² + AD² = 25. b. AB² + AD² − AB × AD = 13. c. { AB + AD = 7 ; AB × AD = 12 }. d. Dimensions.

### Mathématiques et culture (p.240)

Origine physique du produit scalaire (Grassmann, Gibbs ; nom donné par Hamilton) ; « scalaire », du latin scalaris ; travail d'une force
W = |f| × |d| × cos(angle) ; usages en physique. Notices : William Rowan Hamilton (1805–1865), Josiah Willard Gibbs (1839–1903, notations modernes
de l'analyse vectorielle, produit vectoriel), Hermann Günther Grassmann (1809–1877, espaces vectoriels abstraits, traité de 1844).

### Vocabulaire et notations officiels

- « produit scalaire », noté **u⃗.v⃗**, lu « u⃗ scalaire v⃗ » ; « carré scalaire » u⃗² ; « norme » notée ‖u⃗‖ ; mesures algébriques : lettres
  surlignées (sans être nommées dans ce chapitre) ; « inégalité de Cauchy-Schwarz ».
- « repère orthonormé », « base orthonormée » ; coordonnées d'un vecteur en colonne ; « vecteur normal à une droite » (n⃗ ou N⃗) ; « équation
  cartésienne ax + by + c = 0 » ; « distance du point A à la droite D », d ou d(M, D).
- « formules d'Alkashi » (graphie du manuel) ; « théorème de la médiane » ; angle géométrique BÂC (jamais d'angle orienté).

### Bornes de scope

- ✅ INCLUS : définition par projection, forme en cosinus, bilinéarité, expression analytique ; vecteur normal, droites parallèles et
  perpendiculaires, distance point-droite, cercle de diamètre [AB] ; Alkashi, relations métriques du triangle rectangle, théorème de la médiane ;
  lignes de niveau en TP et exercices (AM⃗.BM⃗ = k, AM/BM = k, 2MA² − 3MB² = k).
- ⛔ ABSENT du manuel (couche texte entière et images p.217–240) : le mot « barycentre » (le point G de l'Ex. 15 est défini par une égalité
  vectorielle) ; la loi des sinus ; l'angle orienté de vecteurs ; le déterminant de deux vecteurs. Le produit scalaire dans l'espace n'apparaît pas
  ailleurs ; le produit vectoriel n'est que cité en culture (p.240).
- ⛔ Aucun encadré ne donne la forme générale x² + y² + αx + βy + γ = 0 d'un cercle, ni l'expression « puissance d'un point » (Ex. 20 en établit
  pourtant la formule sans la nommer).

### Écarts constatés

- **p.234, Ex. 4 : ‖u⃗‖ = 2, ‖v⃗‖ = 5 et u⃗.v⃗ = −12 : IMPOSSIBLE**, car |u⃗.v⃗| ≤ ‖u⃗‖ ‖v⃗‖ = 10 (Cauchy-Schwarz, P3 p.222). Vérifié sur l'image. À ne pas
  réutiliser tel quel.
- **p.233, tableau 2, ligne 8 : « 3 ; 4 ; 1 » recopie la ligne 6 [sic]** ; avec Y = 2, 3, 1, lire 1 ; −1 ; −2. Les lignes 10 à 18 sont justes
  (calculées avec les bonnes valeurs).
- p.236, Ex. 12, 2) b : l'équation −2a² + a + 3 = 0 donne a = −1 et a = 3/2, mais pour a = −1 la droite passe par A, qui est sur (P) : A est
  confondu avec M₁ ou M₂ et le triangle est dégénéré. Seul a = 3/2 convient (complément du lecteur).
- p.237, Ex. 15, 4) : « f l'application du plan dans lui-même » [sic] : f est à valeurs réelles, lire « du plan dans IR ».
- p.229, Auto évaluation 3, 1) : « triangle rectangle » sans préciser en A ; les trois égalités demandées supposent l'angle droit en A.
- p.231, TP2 : la position relative des trois coins n'est pas donnée ; deux dispositions sont possibles par le calcul (330 m, ou environ 827,6 m si
  630 et 560 sont opposés) ; « puit » [sic, puits].
- p.218 : « a un réel » puis α dans le tableau ; p.224, Act. 2 : le numéro 1) manque ; p.222 : « est noté u⃗² est appelé » ; p.223 : « pont M » [sic,
  point] ; p.227 : « la doite », « 2) On donne les droites D » pour une seule droite ; p.228 : « Si H le projeté » (« est » manquant) ; p.229 :
  « cm2 » ; p.231–232 : « des point M » [sic].
- p.217 : « Applications » au plan, « Application » dans le titre IV (p.227).
- Aucun passage illisible.

### Notions du chapitre

1. Définition du produit scalaire : vecteurs colinéaires, projeté orthogonal (p.218–221).
2. Propriétés : cosinus, symétrie, linéarité, carré scalaire, Cauchy-Schwarz, orthogonalité (p.221–223).
3. Expression analytique et norme dans une base orthonormée (p.223–226).
4. Droites : vecteur normal, parallélisme, perpendicularité, distance d'un point à une droite (p.224–227).
5. Cercle de diamètre [AB] : condition vectorielle et équation (p.224, 226–227).
6. Formules d'Alkashi et relations métriques dans le triangle rectangle (p.227–229).
7. Théorème de la médiane et ensembles de points (p.228–232, 237).

---

## 2.10 Chapitre 10 — Systèmes d'équations linéaires (manuel 222371, p.241–264)

**Page de garde (p.241)** — « Systèmes D'équations Linéaires », numéro 10 ; « PLAN DU CHAPITRE » : « I. Systèmes de deux équations
linéaires à deux inconnues. · II. Systèmes de trois équations linéaires à trois inconnues. · Travaux pratiques · Avec l'outil
informatique. · Exercices et problèmes. · Mathématiques et culture ».

Notation de la fiche : un système s'écrit { équation 1 ; équation 2 } ; une matrice s'écrit ligne par ligne (a b / c d), la barre |
sépare le second membre dans une matrice complète.

**Plan du chapitre**

- **I. Systèmes de deux équations linéaires à deux inconnues** (p.242–249) : 1) Résolution par la méthode de substitution (p.242–243 :
  Activités préliminaires 1–6, L'essentiel du cours, Auto évaluation 1–3) · 2) Résolution par la méthode du pivot de Gauss (p.243–247 :
  Activités de découverte 1–5, L'essentiel du cours, Auto évaluation 1–4) · 3) Résolution par la méthode des déterminants (p.247–249 :
  Activités de découverte 1–3, L'essentiel du cours, Auto évaluation 1–4).
- **II. Systèmes linéaires de trois équations à trois inconnues** (p.250–256) : 1) Résolution par la méthode de substitution (p.250–251 :
  Activités de découverte 1–3, L'essentiel du cours, Auto évaluation) · 2) Résolution par la méthode du pivot de Gauss (p.251–256 :
  Activités de découverte 1–4, L'essentiel du cours, Exercices résolus 1–3, Auto évaluation 1–6).
- **Travaux pratiques** TP1–TP2 (p.257) · **Avec l'outil informatique** 1–2 (p.258) · **Exercices et problèmes** 1–24 (p.258–263) ·
  **Mathématiques et culture** (p.264).

### Prérequis et activités préliminaires (p.242)

- **Act. 1** : (E) : 2x − 7y = 4. a. x en fonction de y, puis y en fonction de x. b. Trois couples solutions. c. Les couples (1, 0) ; (2, −1) ;
  (5, −2) ; (0, 5) sont-ils solutions ?
- **Act. 2** : résoudre mentalement (S₁) { x − y = 5 ; x + y = 25 } ; (S₂) { 4u + 3v = 20 ; 3u − 4v = 15 } ; (S₃) { a − 2b = 2 ; b = 1 } ;
  (S₄) { α = 2 ; 2α + β = 5 }.
- **Act. 3** : D : 2x − 8y + 8 = 0, Δ : 3x − y − 10 = 0. 1) Position relative. 2) (S) { 2x − 8y = −8 ; 3x − y = 10 } admet-il des solutions ?
  3) Résoudre ; coordonnées du point d'intersection éventuel.
- **Act. 4** : (S) { 2x + y = 0 ; x − 3y = −4 } : un couple vérifiant la première équation seulement ; la deuxième seulement ; le système.
- **Act. 5** : (S) { 2x + y = 3 ; 5x + 3y = 4 } par substitution.
- **Act. 6** : dans IR × IR, par substitution : (S₁) { 2x − 3y = 1 ; x + 3y = 2 } ; (S₂) { u + 2v = 3 ; −2u − 4v = 7 } ;
  (S₃) { 2a + 5b = 1 ; 3a + 3b = 3 } ; (S₄) { √2 α + 2β = 2 ; α + √2 β = √2 }.

### I. Systèmes de deux équations linéaires à deux inconnues (p.242–249)

#### 1) Résolution par la méthode de substitution (p.242–243)

**L'essentiel du cours (p.243)**

> « • On rappelle qu'un système de deux équations linéaires à deux inconnues réelles est tout système de la forme
> (S) : { ax + by = α ; cx + dy = β } où a, b, c, d, α et β sont des réels donnés tels que (a,b) ≠ (0,0) et (c,d) ≠ (0,0) et x et y sont les
> inconnues. a, b, c et d sont appelés coefficients des inconnues et α et β sont appelés coefficients du second membre.
>
> • Un couple de réels (x₀,y₀) est une solution du système (S) si a x₀ + b y₀ = α et c x₀ + d y₀ = β.
>
> • Résoudre dans IR x IR le système (S), c'est trouver tous les couples de réels (x,y) solutions de (S). »

**Auto évaluation (p.243)**

- **1.** Écurie : hommes et chevaux, 22 têtes et 72 pieds. Combien de chacun ?
- **2.** Le professeur à l'élève : « J'ai deux fois l'âge que tu avais quand j'avais ton âge et quand tu auras mon âge nous aurons, si nous sommes
  encore de ce monde, soixante-trois ans à nous deux ». Âges ? (Complément du lecteur : élève 21 ans, professeur 28 ans.)
- **3.** Suivant les valeurs du réel m : (S₁) { 2mx − y = 1 ; x + y = 2 } ; (S₂) { x + 2y = 3 ; −2x + (m − 1)y = −6 }.

#### 2) Résolution par la méthode du pivot de Gauss (p.243–247)

- **Act. 1** (p.243–244) : véhicules V₁ (3 tonnes, 7 litres de gasoil par voyage) et V₂ (10 tonnes, 20 litres). 1) Tableau (3 10 / 7 20) : lignes
  L₁, L₂, colonnes C₁, C₂ ; « Le tableau est appelé **matrice** ». a. Capacité de 6 V₁ et 5 V₂. b. Consommation. Disposition :
  (3 10 / 7 20)(6 / 5) = (3×6 + 10×5 / 7×6 + 20×5) = (68 / 142). 2) Même chose pour p véhicules V₁ et q véhicules V₂. 3) x et y pour 82 tonnes et
  168 litres : a. disposition ; b. système ; c. résoudre.
- **Act. 2** (p.244–245) : (S) { 2x − 3y = 1 ; x + y = 3 }. 1) a. Résoudre. b. Écriture (2 −3 / 1 1)(x / y) = (1 / 3) ; « La matrice (2 −3 / 1 1) est
  dite matrice de (S) et (2 −3 | 1 / 1 1 | 3) est sa matrice complète ». 2) Deuxième ligne multipliée par −2 : (S₁) ; a. résoudre ; b. (S) et (S₁)
  équivalents. 3) Deuxième ligne de (S₁) remplacée par la somme des deux lignes : (S₂) ; a. résoudre ; b. équivalence.
- **Act. 3** (p.245) : résoudre et vérifier l'équivalence : (S₁) { x − 3y = 1 ; 2x + 3y = −1 } ; (S₂) { 2x + 3y = −1 ; x − 3y = 1 } ;
  (S₃) { x − 3y = 1 ; 3x = 0 }.
- **Act. 4** (p.245) : 1) (S₁) { 3x + y = 3 ; 2y = 3 } : matrice de la forme (a b / 0 d), dite triangulaire ; solution. 2) (S) { 3x + 2y = 8 ;
  2x − 3y = 1 } : a. matrice complète (3 2 | 8 / 2 −3 | 1) ; b. (3 2 | 8 / 0 −13/3 | −13/3) est celle d'un système équivalent ; c. résoudre. « On dit
  qu'on a résolu le système (S) par la méthode du **pivot de Gauss**. »
- **Act. 5** (p.245) : (S) { 2x + 3y = 8 ; 6x + 10y = 20 }. a. Équivalent à (S₁) { 6x + 9y = 24 ; 6x + 10y = 20 } et (S₂) { 2x + 3y = 8 ; y = −4 }. b.
  Résoudre.

**L'essentiel du cours (p.246)**

> **Matrice d'un système de deux équations à deux inconnues** — « Soit dans IR², le système (S) : { ax + by = α ; cx + dy = β } où a, b, c, d, α
> et β sont des réels donnés tels que (a,b) ≠ (0,0) et (c,d) ≠ (0,0) et x et y sont les inconnues. La matrice (a b / c d) est appelée matrice du
> système (S) (c'est une matrice carrée d'ordre deux). La matrice (a b | α / c d | β) est appelée matrice complète du système (S). »
>
> **Systèmes équivalents** — « Deux systèmes sont équivalents si et seulement si ils ont le même ensemble de solutions. »
>
> **Opérations élémentaires** — « On admet qu'on obtient un système équivalent lorsque : • on échange l'ordre des deux équations (L ↔ L′) ; • on
> multiplie les deux membres d'une équation L par un réel non nul λ (L ← λL) ; • on remplace une équation L par une équation obtenue en
> additionnant membre à membre l'équation L et l'autre multipliée par un réel non nul λ (L ← L + λL′) ; • on supprime une équation lorsqu'elle est
> le produit de l'autre par un réel non nul. »
>
> **Matrice triangulaire** — « On appelle matrice triangulaire toute matrice de la forme (a b / 0 d) ou (a 0 / c d). »
>
> **Méthode du pivot de Gauss** — « Résoudre un système par la méthode du pivot de Gauss, consiste à déterminer un système qui lui est équivalent
> et dont la matrice est triangulaire. »

**Auto évaluation (p.247)**

- **1.** Matrice et matrice complète de : (S₁) { 2x + 3y = 4 ; 5x + 6y = 7 } ; (S₂) { x − y = 2 ; y + x = 1 } ; (S₃) { −3y = 3 ; 2x − 5y = 0 } ;
  (S₄) { x + y = 2 ; y = 3 }.
- **2.** Les résoudre dans IR² par le pivot de Gauss.
- **3.** De même : (S₁) { 2x + 4y = 4 ; x + 2y = 2 } ; (S₂) { x − y = 2 ; y − x = 1 } ; (S₃) { 3x − 9y = 3 ; −2x + 6y = 0 }.
- **4.** f(x) = (2x − 3)/(x − 2) sur IR − {2} : réels a et b tels que f(x) = a + b/(x − 2).

#### 3) Résolution par la méthode des déterminants (p.247–249)

- **Act. 1** (p.247) : (S) { ax + by = α ; cx + dy = β } ; « Le réel ad − bc s'appelle le déterminant du système (S). On le note |a b / c d| ». a.
  Résoudre et calculer les déterminants : (S₁) { x + y = 3 ; x + 3y = 1 } ; (S₂) { 3x − 2y = 2 ; −y + x = 1 } ; (S₃) { x − 3y = 3 ; 2x − 6y = 0 } ;
  (S₄) { x + y = 2 ; x − y = 3 }. b. Que remarque-t-on ?
- **Act. 2** (p.248) : (S) avec (a, b) ≠ (0, 0), (c, d) ≠ (0, 0), a ≠ 0. a. Équivalent à (S′) { ax + by = α ; (ad − bc)y = aβ − cα }. b. Si
  ad − bc ≠ 0, solution unique x₀ = (αd − βd)/(ad − bc) **[sic, lire (αd − βb)/(ad − bc)]** et y₀ = (aβ − cα)/(ad − bc). c. Si ad − bc = 0 :
  aβ − cα = 0 donne une infinité de solutions ; aβ − cα ≠ 0, aucune.
- **Act. 3** (p.248) : on pose Δ = |a b / c d|, Δx = |α b / β d|, Δy = |a α / c β|. 1) Résoudre et calculer Δ, Δx, Δy : (S₁) { 2x + 5y = 3 ;
  x + 3y = 1 } ; (S₂) { x − 2y = 2 ; y = 1 } ; (S₃) { −3y = 3 ; 2x − y = 0 } ; (S₄) { x + y = 2 ; x − y = 3 } ; (S₅) { 2x + 6y = 2 ; x + 3y = 1 } ;
  (S₆) { 0x + 3y = 3 ; 0x + y = 1 } ; (S₇) { x − 3y = 3 ; 2x − 6y = 5 } ; (S₈) { −x + 0y = 2 ; 5x + 0y = 3 }. 2) Vérifier : Δ ≠ 0, une seule
  solution ; Δ = 0 et Δx = Δy = 0, une infinité ; Δ = 0 et (Δx ≠ 0 ou Δy ≠ 0), aucune.

**L'essentiel du cours (p.248–249)**

> **Déterminant d'un système linéaire de deux équations à deux inconnues** — « Soit dans IR² le système (S) : { ax + by = α ; cx + dy = β } où a,
> b, c, d, α et β sont des réels donnés tels que (a,b) ≠ (0,0) et (c,d) ≠ (0,0) et x et y sont les inconnues. Le réel **ad − bc** s'appelle le
> déterminant du système et on le note |a b / c d|. »
>
> **Méthode de résolution par les déterminants** — « On pose Δ = |a b / c d|, Δx = |α b / β d| et Δy = |a α / c β|. Si Δ ≠ 0 alors (S) admet une
> solution unique le couple (x₀,y₀) tel que x₀ = Δx/Δ et y₀ = Δy/Δ. Si Δ = 0, on a : • Si (Δx = Δy = 0) alors (S) a une infinité de solutions. • et
> si (Δx ≠ 0 ou Δy ≠ 0) alors (S) n'a pas de solution. »

**Auto évaluation (p.249)**

- **1.** 1) Déterminants des quatre systèmes de l'Auto évaluation 1 p.247 (repris à l'identique). 2) Les résoudre par les déterminants.
- **2.** Par les déterminants : les trois systèmes de l'Auto évaluation 3 p.247 (repris à l'identique).
- **3.** Trois équations à deux inconnues : choisir deux équations, résoudre, vérifier dans la troisième, conclure. (S₁) { x + y = 1 ;
  2x + 3y = 0 ; x + 2y = −1 } ; (S₂) { x − y = 2 ; x + y = 0 ; x + 2y = 1 } ; (S₃) { x − 2y = 1 ; −2x + 4y = −2 ; 3x − 6y = 3 }.
- **4.** D : y = ax + b, A(1, −1), B(3, 3), C(2, 1). 1) Conditions sur a et b pour que D passe par A, B, C. 2) Existe-t-il une droite passant par les
  trois points ? Équation.

### II. Systèmes linéaires de trois équations à trois inconnues (p.250–256)

#### 1) Résolution par la méthode de substitution (p.250–251)

- **Act. 1** (p.250) : deux fontaines, 3 et 4 litres à la seconde ; la première seule jusqu'à la moitié du bac, puis les deux ; durée totale 8 min
  20 s. 1) x contenance, t₁ et t₂ temps : établir le système. 2) Déterminer x. (Complément du lecteur : 2 100 litres.)
- **Act. 2** (p.250) : (S) { 3x + y + 2z = 2 (1) ; 2x − y − z = 2 (2) ; x + y + z = 1 (3) }. 1) z en fonction de x et y par (3). 2) Remplacer dans (1)
  et (2). 3) Résoudre dans IR². 4) z. 5) Solution de (S).
- **Act. 3** (p.250) : pesées deux à deux : Mohamed et Ali 75 kg, Ali et Ahmed 85 kg, Ahmed et Mohamed 80 kg ; x, y, z leurs poids. a. Système. b. x en
  fonction de y. c. Remplacer. d. Résoudre en y et z. e. Valeur de x.

**L'essentiel du cours (p.250–251)**

> **Définitions** — « • On appelle système de trois équations à trois inconnues réelles x, y et z, tout système de la forme :
> (S) { a₁₁x + a₁₂y + a₁₃z = b₁ ; a₂₁x + a₂₂y + a₂₃z = b₂ ; a₃₁x + a₃₂y + a₃₃z = b₃ } où pour tout i ∈ {1,2,3} et tout j ∈ {1,2,3}, aᵢⱼ et bᵢ sont
> des réels donnés tels que (a₁₁, a₁₂, a₁₃) ≠ (0, 0, 0) ; (a₂₁, a₂₂, a₂₃) ≠ (0, 0, 0) et (a₃₁, a₃₂, a₃₃) ≠ (0, 0, 0). Les réels aᵢⱼ sont appelés
> coefficients des inconnues et les réels bᵢ sont appelés coefficients du second membre.
>
> • Un triplet de réels (x₀,y₀,z₀) est une solution du système (S) s'il vérifie, à la fois, les trois équations du système (S).
>
> • Résoudre dans IR³ le système (S), c'est trouver tous les triplets de réels (x,y,z) solutions de (S). »
>
> **Méthode de résolution par substitution** — « La substitution consiste à : • choisir une équation et exprimer une des trois inconnues en
> fonction des deux autres, • remplacer cette inconnue par son expression ainsi obtenue dans les deux autres équations qui formeront un système de
> deux équations à deux inconnues, • résoudre le système de deux équations à deux inconnues obtenu, • retrouver éventuellement la troisième
> inconnue. »

**Auto évaluation (p.251)** : par substitution, dans IR³ : (S₁) { x + y + z = 3 ; x + y − z = 1 ; x − 2y + 2z = 1 } ; (S₂) { x + y − z = 2 ;
2x + 2y − 2z = 4 ; x + y + z = 4 } ; (S₃) { 2x + y − z = 0 ; 2x + y + z = 1 ; 2x + y − 3z = 2 }.

#### 2) Résolution par la méthode du pivot de Gauss (p.251–256)

- **Act. 1** (p.251) : (S) { 3x + y + 2z = 0 ; 2y − z = −3 ; 2z = 2 } ; matrice (3 1 2 / 0 2 −1 / 0 0 2), dite triangulaire. Résoudre mentalement.
- **Act. 2** (p.252) : 1) Par substitution, puis vérifier l'équivalence : (S₁) { 3x + y + z = 3 ; x + 2y + 2z = 1 ; x + 2y − z = 1 } ;
  (S₂) { 3x + y + z = 3 ; 2x + 4y + 4z = 2 ; x + 2y − z = 1 } ; (S₃) { x + 2y − z = 1 ; x + 2y + 2z = 1 ; 3x + y + z = 3 } ;
  (S₄) { 3x + y + z = 3 ; x + 2y + 2z = 1 ; 4x + 3y = 4 }. 2) Opérations pour passer de (S₁) à (S₂), (S₃), (S₄).
- **Act. 3** (p.252) : (S) { x + y + 2z = 9 ; 3x + 2y − z = 4 ; x − 3y + 2z = 1 }. a. Les matrices (1 1 2 | 9 / 3 2 −1 | 4 / 1 −3 2 | 1),
  (1 1 2 | 9 / 0 −1 −7 | −23 / 0 −4 0 | −8) et (1 1 2 | 9 / 0 −1 −7 | −23 / 0 0 28 | 84) sont les matrices complètes de systèmes équivalents. b.
  Résoudre.
- **Act. 4** (p.252) : même (S). 1) Équivalent à { 3x + 2y − z = 4 ; x + y + 2z = 9 ; x − 3y + 2z = 1 } ; { 3x + 2y − z = 4 ; x + y + 2z = 9 ;
  4y = 8 } ; { 3x + 2y − z = 4 ; 3x + 3y + 6z = 27 ; y = 2 } ; { 3x + 2y − z = 4 ; y + 7z = 23 ; y = 2 }. 2) Retrouver la solution.

**L'essentiel du cours (p.253)**

> **Matrice d'un système de trois équations à trois inconnues** — « Soit dans IR³ le système de trois équations à trois inconnues réelles x, y et z
> suivant (S) { a₁₁x + a₁₂y + a₁₃z = b₁ ; a₂₁x + a₂₂y + a₂₃z = b₂ ; a₃₁x + a₃₂y + a₃₃z = b₃ }. La matrice (a₁₁ a₁₂ a₁₃ / a₂₁ a₂₂ a₂₃ / a₃₁ a₃₂ a₃₃)
> est appelée matrice du système (S). C'est une matrice carrée d'ordre trois. La matrice (a₁₁ a₁₂ a₁₃ | b₁ / a₂₁ a₂₂ a₂₃ | b₂ / a₃₁ a₃₂ a₃₃ | b₃) est
> appelée matrice complète du système (S). »
>
> **Opérations élémentaires** — « Comme pour les systèmes de deux équations à deux inconnues, on admet qu'on obtient un système équivalent lorsque :
> • on échange l'ordre de deux équations (L ↔ L′) ; • on échange l'ordre des inconnues en conservant leurs coefficients respectifs ; • on multiplie
> les deux membres d'une équation L par un réel non nul λ (L ← λL) ; • on remplace une équation L par une équation obtenue en additionnant membre à
> membre l'équation L et une autre multipliée par un réel non nul λ (L ← L + λL′) ; • on supprime une équation lorsqu'elle est le produit d'une autre
> par un réel non nul. »
>
> **Matrice triangulaire** — « On appelle matrice triangulaire toute matrice de la forme (a b c / 0 d e / 0 0 f) ou (a 0 0 / b d 0 / c e f). »
>
> **Méthode du pivot de Gauss** — « Résoudre un système par la méthode du pivot de Gauss consiste à déterminer un système qui lui est équivalent et
> dont la matrice est triangulaire en procédant comme suit : • On dispose le système de façon que le premier coefficient de la première ligne de sa
> matrice complète soit non nul, • On effectue, éventuellement les opérations (L ↔ L′) et (L ← L + λL′) jusqu'à ce que la matrice complète soit
> triangulaire. »
>
> **Remarque** — « La méthode du pivot de Gauss peut s'appliquer à tout système de n équations linéaires du premier degré à m inconnues (n ≥ 2,
> m ≥ 2). »

**Exercices résolus (p.254–256)**

- **Exercice résolu 1** (p.254) : (S) { 2x − y + 3z = 6 ; −3x + 2y + z = 8 ; 2x + 3y − z = −2 }. L′₂ = L₂ + (3/2)L₁ = (0 1/2 11/2 17) ;
  L′₃ = L₃ − L₁ = (0 4 −4 −8) ; L″₃ = L′₃ − 8L′₂ = (0 0 −48 −144) ; deuxième ligne × 2, troisième × (−1/48) :
  (2 −1 3 | 6 / 0 1 11 | 34 / 0 0 1 | 3). « Par suite S = {(−1, 1, 3)} » (ensemble noté S indicé par IR³).
- **Exercice résolu 2** (p.255) : (S) { x − y + 2z = 1 ; 3x + 2y + 3z = 1 ; 2x + 3y + z = 0 }. L′₂ = L₂ − 3L₁ = (0 5 −3 −2) ;
  L′₃ = L₃ − 2L₁ = (0 5 −3 −2) ; L″₃ = L′₃ − L′₂ = (0 0 0 0) ; d'où { x − y + 2z = 1 ; 5y − 3z = −2 } et
  S = {((−7z + 3)/5, (3z − 2)/5, z), z ∈ IR}.
- **Exercice résolu 3** (p.255–256) : (S) { x + y + 2z = 4 ; (1/2)x + (1/2)y + z = 2 ; −x − y − 2z = −4 }. L₂ × 2 et L₃ × (−1) : trois fois la même
  équation ; S = {(x, y, 2 − (x + y)/2), (x, y) ∈ IR²}.

**Auto évaluation (p.256)**

- **1.** Par substitution : les trois systèmes de l'Auto évaluation p.251 (repris à l'identique).
- **2.** Matrice et matrice complète de : (S₁) { x − y + z = 2 ; 2x + y − z = 1 ; 3x − 2y − 2z = −7 } ; (S₂) { x + y − z = −1 ; x + y + 2z = 2 ;
  x + y + z = 1 } ; (S₃) { −x − y + z = −2 ; z = x + y + 2 ; 2x + 2y − 2z = 4 }.
- **3.** Les résoudre par le pivot de Gauss.
- **4.** f(x) = ax³ + bx² + cx + 1, courbe (C) : a, b, c sachant que I(−1, 4) est un point d'inflexion et que la tangente en I est parallèle à
  D : y = −4x.
- **5.** Deux équations à trois inconnues : (S₁) { x − 2y + z = 0 ; x + y − z = 1 } ; (S₂) { x + y + z = 3 ; x + y − 2z = 4 } ; (S₃) { x + y − z = 0 ;
  2x + 2y − 2z = 2 }. Exprimer une inconnue en fonction des deux autres, résoudre dans IR² en ces deux dernières, conclure.
- **6.** 1) Une équation du second degré de solutions −1 et 2. 2) En déduire les solutions dans IR³ de (S) { x − y + z = 0 ; 4x + 2y + z = 0 }.

### Travaux pratiques (p.257)

- **TP1 (Le lapin et le kangourou)** : 77 sauts d'avance ; 13 sauts de lapin pendant 9 sauts de kangourou ; 3 sauts de kangourou valent 8 sauts de
  lapin. 1) x sauts du kangourou, y du lapin : { y/8 = x/3 ; (y − 77)/13 = x/9 }. 2) Résoudre. (Complément du lecteur : x = 63, y = 168.)
- **TP2 (Bassin d'irrigation)** : robinets A et B : 10 min ; B et C : 20 min ; C et A : 12 min. Temps avec chacun seul, avec les trois. 1) a, b, c débits,
  X contenance. a. 10a + 10b = 20b + 20c = 12a + 12c = X. b. x = a/X, y = b/X, z = c/X : résoudre { 10x + 10y = 1 ; 20y + 20z = 1 ;
  12x + 12z = 1 }. c. 1/x, 1/y, 1/z sont les temps cherchés. 2) t temps avec les trois : a. t(a + b + c) = X. b. t(x + y + z) = 1, t = 1/(x + y + z).
  (Complément du lecteur : 15, 30 et 60 min ; ensemble 60/7 min.)

### Avec l'outil informatique (p.258)

- **1** : programme de résolution des systèmes de deux équations à deux inconnues : saisie des coefficients, calcul du déterminant, décision de
  l'existence des solutions, affichage des solutions éventuelles.
- **2** : 1) Faire les exercices 15 et 16. 2) Vérifier avec le logiciel « Menumath ». 3) L'utiliser pour des systèmes de p équations à q inconnues
  (p ≥ 2, q ≥ 2).

### Exercices et problèmes (p.258–263)

- **Ex. 1** (p.258) : par substitution { x − 2y = 3 ; 3x + 2y = 1 } ; { 3x − y = 9 ; 2x − 3y = 11 } ; { 2x + 3y = 4 ; 3x + y = 5 }. Cocher (a. pas de
  solution ; b. un seul couple ; c. une infinité) : 1) { 3x − y = 2 ; x + 5y = 1 } ; 2) { x − (2/3)y = 1 ; 3x − 2y = 3 }.
- **Ex. 2** (p.259) : { 5x − 4y = 45 ; x + y = 18 } ; { 5x − 4y = 45 ; x + y = −18 } ; { 5x − 4y = 45 ; (x + y)² = 324 }.
- **Ex. 3** (p.259) : { x + y = 35 ; 3x − 4y = 112 } ; { x² + y² = 35 ; 3x² − 4y² = 112 }.
- **Ex. 4** (p.259) : a) { x + 2y = 1 ; 3x − y = −4 } ; b) { y = x + 2 ; y = −(1/3)x − 2 } ; c) { 3x − 2y = 1 ; x − (2/3)y = 5 } ;
  d) { x + y = 1 ; 2(x − y) − y = 2(x + y) − 5y } ; e) (x + y)² + (2x − y − 3)² = 0 ; f) { x/(y − 1) = 1 ; 3x − 2y − 1 = 0 }.
- **Ex. 5** (p.259) : { 2x + y = 14 ; 3x + 2y = 19 } ; { 2x² + y² = 14 ; 3x² + 2y² = 19 }.
- **Ex. 6** (p.259) : { x − 2y = −2 ; 3x + 7y = 33 } ; { √x − 2√y = −2 ; 3√x + 7√y = 33 }.
- **Ex. 7** (p.259) : { x − y = 1/4 ; 2x + 3y = 1/2 } ; { 1/x − 1/y = 1/4 ; 2/x + 3/y = 1/2 }.
- **Ex. 8** (p.259) : f(x) = (4x − 5)/(x² − 1) : a et b tels que f(x) = a/(x + 1) + b/(x − 1) sur IR − {−1, 1}.
- **Ex. 9** (p.259) : 2100 M (unité non expliquée, sans doute le millime [?]) en 45 pièces de 100 M et de 20 M : nombre de chaque sorte.
- **Ex. 10** (p.260) : dans IR² : a. { x − y = 5 ; 2x + y = 1 ; x + 3y = −7 } ; b. { x + 2y = 5 ; 2x − 3y = −4 ; −3x + 8y = 2 } ;
  c. { 2x + 3y = −1 ; x + (1 + 3y)/2 = 0 ; (2x + 1)/3 + y = 0 } ; d. { 4x + 5y = −5 ; x + y = −2 ; 3x + 4y = −3 }.
- **Ex. 11** (p.260) : 1. { x − 5y = −3,8 ; 3x + 2y = 12,4 }. 2. En déduire les solutions de (S), avec 5x + y = 17,4 en plus, et de (T), avec
  x + 3y = 7 en plus.
- **Ex. 12** (p.260) : a, b entiers de 1 à 6, (S) { ax + 5y = 2 ; 2x + by = 3 }. 1) a. Déterminant. b. Couples (a, b) qui l'annulent. c. Résoudre (S)
  pour chacun. 2) Dé rouge (a), dé noir (b) : probabilité que (S) ait une solution unique. (Complément du lecteur : 34/36 = 17/18.)
- **Ex. 13** (p.260–261) : (S) { αx + 2y = 3 ; 3x + y = 9 }. a. α = 7 : combien de solutions ? b. α = 6 : des solutions ? c. α pour une solution unique.
- **Ex. 14** (p.261) : { x + 2y − z = 1 ; x + 3y − 2z = 5 ; 3x + 8y − 5z = 11 } : combiner la première ligne avec chacune des suivantes (équations
  équivalentes) ; y puis x en fonction de z ; infinité de triplets dépendant de z.
- **Ex. 15** (p.261) : pivot de Gauss, dans IR³ : a. { 2x − y + 2z = −3 ; 2x + 2y − 3z = 9 ; 4x + 4y − z = 3 } ; b. { x + y + z = 2 ;
  2x − y + 3z = 9 ; −x + y + 2z = 2 } ; c. { 2x − y + 3z = 0 ; x − y − z = 2 ; x + y − 2z = 5 } ; d. { 2x + 3y + 5z = 8 ; x + 4y + 5z = 2 ;
  x + y − 10z = 2 } ; e) { 5x − 4y + z = 1 ; 2x + 3y + z = 5 ; x + 2y − z = 3 } ; f) { 6x − y − z = 6 ; x + 6y + 3z = 4 ; x − y − z = 1 }.
- **Ex. 16** (p.261) : résoudre dans IR³ les systèmes a, b, c, d (identiques à ceux de l'Ex. 15).
- **Ex. 17** (p.262) : f(x) = ax + b + c/(x − 1). 1) a, b, c tels que f(−1) = −3, f(2) = 3, f(3) = 3. 2) Tableau de variation.
- **Ex. 18** (p.262) : 1) (S) { x − y + z = 17 ; 9x + 3y + z = −43 ; 6x + y = −27 }. 2) f(x) = x³ + ax² + bx + c, courbe passant par A(−1, 16) et
  B(3, −16), tangente en B de vecteur directeur i⃗. a. (a, b, c) solution de (S). b. f et son tableau de variation.
- **Ex. 19** (p.262) : dans IR³ : a. { x − y + z = 1 ; x + 2y + 3 = 3y − z + 4 } ; b. { 3x + 2y − z = −2 ; x + 2y + 3z = 4 } ; c. { x − 2y = 0 ;
  x − y + 5t = 9 } ; d. { x + y − 2z = −5 ; x + y + 3z = 0 }.
- **Ex. 20** (p.262) : 1 feutre, 1 stylo à bille, 1 marqueur : 1,550 dinar ; 5, 4, 2 : 5,400 dinars ; 3, 4, 1 : 3,500 dinars. Prix de chaque article.
  (Complément du lecteur : feutre 0,600, stylo 0,250, marqueur 0,700 dinar.)
- **Ex. 21** (p.262) : champ triangulaire ABC, une chèvre attachée à chaque sommet ; longueurs des cordes pour que les secteurs soient tangents deux à
  deux ; AB = 65 m, AC = 68 m, BC = 51 m. (Complément du lecteur : 41 m en A, 24 m en B, 27 m en C.)
- **Ex. 22** (p.263) : 10 élèves augmentés de 1 point : moyenne 9,5 ; de 2 points : moyenne 10. Nombre d'élèves et moyenne initiale. (Complément du
  lecteur : 20 élèves, moyenne 9.)
- **Ex. 23** (p.263) : A et B distantes de 46 km (plat, montée, descente) ; aller 2 h 30 min, retour 2 h 24 min ; vitesses 20, 12 et 30 km/h ; x, y, z
  longueurs. 1) { x + y + z = 46 ; 3x + 5y + 2z = 150 ; 3x + 2y + 5z = 144 }. 2) a. Résoudre. b. Longueurs. (Complément du lecteur : 28, 10 et 8 km.)
- **Ex. 24** (p.263) : désert : chaque matin, chaque serpent mange une souris ; chaque midi, chaque scorpion pique un serpent ; chaque soir, chaque
  souris mange un scorpion ; au bout d'une semaine, il reste une souris. Nombres de départ ? (Complément du lecteur : 1278 serpents, 1873 souris, 872
  scorpions.)

### Mathématiques et culture (p.264)

« Résolution des systèmes d'équations linéaires par les mathématiciens chinois » : baguettes à calculer sur une planche quadrillée (IIᵉ siècle avant
J.-C. au XIIIᵉ siècle) ; méthode du pivot pour les systèmes 3 × 3 dès le Iᵉʳ siècle avant J.-C. ; exemple figuré { 3x + 2y + z = 39 ; 2x + 3y + z = 34 ;
x + 2y + 3z = 26 }, réduit jusqu'à 36z = 99 ; adoption ultérieure du calcul indien avec les chiffres arabes.

### Vocabulaire et notations officiels

- « système de deux équations linéaires à deux inconnues », « couple solution », « triplet solution », « coefficients des inconnues »,
  « coefficients du second membre », « systèmes équivalents » ; résolution « dans IR × IR » ou « dans IR² », « dans IR³ ».
- « méthode de substitution », « méthode du pivot de Gauss », « méthode des déterminants » ; « matrice du système », « matrice complète »,
  « matrice carrée d'ordre deux / trois », « matrice triangulaire » (supérieure ou inférieure, sans ces adjectifs) ; opérations « L ↔ L′ »,
  « L ← λL », « L ← L + λL′ ».
- Déterminants Δ, Δx, Δy ; ensemble des solutions noté S avec IR³ en indice.

### Bornes de scope

- ✅ INCLUS : systèmes 2 × 2 par substitution, pivot, déterminants ; systèmes 3 × 3 par substitution et pivot, avec solution unique, aucune, ou une
  infinité à un ou deux paramètres ; systèmes 3 × 2 et 2 × 3 ; paramètre dans un système 2 × 2 ; changements d'inconnue (x², √x, 1/x) ; mises en équation.
- ⛔ ABSENT du manuel (couche texte entière et images p.241–264) : le nom de « Cramer » (dire « méthode des déterminants ») ; le mot « échelonné » ; le
  déterminant d'ordre trois ; les opérations sur les matrices (somme, inverse), la matrice n'étant qu'un tableau associé au système (un seul produit
  matrice-colonne, comme disposition, p.244).
- ⛔ « Méthode d'addition » (ou de combinaison) n'est pas présentée comme méthode séparée ; elle correspond à L ← L + λL′. Aucun système 3 × 3 à
  paramètre.

### Écarts constatés

- **p.248, Act. 2 b : x₀ = (αd − βd)/(ad − bc) [sic] : FAUX, lire (αd − βb)/(ad − bc)** ; l'encadré p.249 (Δx/Δ) est juste. Vérifié sur l'image.
- p.261 : l'Ex. 16 reprend mot pour mot les systèmes a, b, c, d de l'Ex. 15 ; p.249 et p.256 : auto-évaluations reprises de p.247 et p.251.
- p.262, Ex. 19 c : l'inconnue t apparaît à la place de z ; comprendre les triplets (x, y, t).
- p.250 : le titre II dit « Systèmes linéaires de trois équations à trois inconnues », le plan « Systèmes de trois équations linéaires à trois
  inconnues ». p.247, Auto évaluation 4 : « par f(x) = a + … » (« par » en trop).
- p.246 et 253 : « on supprime une équation lorsqu'elle est le produit de l'autre » ; une ligne nulle (Ex. résolu 2) se supprime aussi, sans que
  l'encadré le dise.
- p.250 : « vielle bascule » ; p.258, Ex. 1 : numérotation « 1) » puis « 2. » ; p.261 : « dépendants » ; p.262 : « deus à deux » ; p.263 : « portion
  plat » ; p.264 : « entousiasme » [sic].
- Exercices résolus 1 à 3 recalculés : justes. Aucun passage illisible.

### Notions du chapitre

1. Système 2 × 2 : définition, solution, résolution par substitution (p.242–243).
2. Matrice, matrice complète, opérations élémentaires, systèmes équivalents (p.244–246).
3. Pivot de Gauss pour un système 2 × 2 (p.245–247).
4. Méthode des déterminants : Δ, Δx, Δy, discussion (p.247–249).
5. Système 3 × 3 : définition et substitution (p.250–251).
6. Pivot de Gauss pour un système 3 × 3 : solution unique, infinité, aucune (p.251–256).
7. Mise en équation et recherche de coefficients d'une fonction (p.256–263).

---

## Pages préliminaires (manuel 222371, p.1–6)

- **Page de titre (p.1)** : « REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION — MATHÉMATIQUES — 3ème année de l'enseignement secondaire — Section : Sciences de l'informatique ». Coordinatrice : Hikma Smida (professeur universitaire). Auteurs : Amor JERIDI (inspecteur), Khalifa TURKI (inspecteur), Mohamed Hédi ABDERRAHIM (professeur hors grade), Farah GUETET (professeur principal). Évaluateurs : Jâafar Ben YAZID (inspecteur général), Sliman HASSAYOUN (inspecteur principal). Centre National Pédagogique. Aucune année d'édition imprimée sur ces pages.
- **Copyright (p.2)** : « © Tous droits réservés au Centre National Pédagogique ».
- **Préface (p.3–4)** : « Conforme aux nouveaux programmes », 15 chapitres. Rubriques des paragraphes : *Activités préliminaires* (point sur les connaissances antérieures), *Activités de découverte* (introduction du nouvel apprentissage), *L'essentiel du cours* (« le contenu disciplinaire du paragraphe, les connaissances exigibles relatives aux savoirs ainsi qu'au savoir-faire essentiels »), *Auto évaluation* (applications immédiates). Rubriques de fin de chapitre : *Travaux pratiques* (exercices ou problèmes à caractère intégratif), *Avec l'outil informatique*, *Exercices et problèmes*, *Mathématiques et culture*. L'ordre des rubriques « n'est pas à suivre de manière linéaire » (progression en spirale).
- **Sommaire (p.5–6)** :

| Partie | N° | Chapitre | Page |
|---|---|---|---|
| Première | 1 | Les suites réelles | 7 |
| Première | 2 | Généralités sur les fonctions numériques à variable réelle | 33 |
| Première | 3 | Limites, continuité, branches infinies | 59 |
| Première | 4 | Dérivabilité d'une fonction | 87 |
| Première | 5 | Fonctions dérivées -Applications- | 112 |
| Première | 6 | Etude de fonctions 1 : Exemples de fonctions polynômes | 136 |
| Première | 7 | Etude de fonctions 2 : Exemples de fonctions rationnelles, irrationnelles et trigonométriques | 162 |
| Deuxième | 8 | Trigonométrie | 193 |
| Deuxième | 9 | Produit scalaire dans le plan | 217 |
| Deuxième | 10 | Systèmes d'équations Linéaires | 241 |
| Deuxième | 11 | La logique mathématique | 265 |
| Deuxième | 12 | Arithmétique | 283 |
| Deuxième | 13 | Systèmes de numération | 305 |
| Deuxième | 14 | Dénombrement | 320 |
| Deuxième | 15 | Probabilité | 339 |

---

## 2.11 Chapitre 11 — La logique mathématique (manuel 222371, p.265–282)

**Plan du chapitre** (p.265 : I. Notion de proposition, table de vérité · II. Négation d'une proposition · III. Les connecteurs logiques)

- **I. Notion de proposition, table de vérité** (p.266–268) : Activités préliminaires (une activité, avec solution, p.266) · L'essentiel du cours (p.267) · Auto évaluation 1–2 (p.268).
- **II. Négation d'une proposition** (p.268–269) : Activités de découverte 1–3 (p.268) · L'essentiel du cours (p.269) · Auto évaluation (non numérotée, p.269).
- **III. Les connecteurs logiques** (p.269–276)
  - **1) Conjonction et disjonction** : Activités de découverte 1–8 (p.269–271) · L'essentiel du cours (p.271–272) · Auto évaluation 1–5 (p.272–273).
  - **2) Implication et équivalence** : Activités de découverte 1–7 (p.273–274) · L'essentiel du cours (p.274–275) · Auto évaluation 1–5 (p.275–276).
- **Travaux pratiques** (p.277) : fonction caractéristique d'un ensemble.
- **Avec l'outil informatique** (p.278) : programme Pascal « Logique ».
- **Exercices et problèmes** (p.279–281) : 1 à 15.
- **Mathématiques et culture** (p.282) : la logique mathématique, Boole, Zadeh.

### Prérequis et activités préliminaires

- **Activité préliminaire 1** (p.266). Énoncés : E₁ : il fait froid. E₂ : 2x + 3 a un signe constant lorsque x varie dans IR. E₃ : une imprimante est un périphérique de sortie. E₄ : si x est un multiple de 4 alors x est pair. E₅ : le ballon est sphérique. E₆ : l'équation 5x + 7 = 0 a une solution. E₇ : la représentation de la fonction x ↦ x² – 2|x| est une parabole. Recopier le tableau (3 colonnes : « Proposition vraie », « Proposition fausse », « n'est pas une propostion » [sic]) et y inscrire les codes E₁ à E₆ [E₇ oublié dans la consigne].
- **Solution imprimée** (p.266) : « L'énoncé E₁ est vrai pour certains et faux pour d'autres (c'est relatif). E₁ n'est pas une proposition. E₂ et E₇ sont deux propositions fausses. E₃ et E₄ sont deux propositions vraies. L'énoncé E₅ n'est pas une proposition car un ballon de football est sphérique et un ballon de rugby ne l'est pas. L'énoncé E₆ n'est pas une proposition car il est vrai dans IR et faux dans IN. »

Prérequis mobilisés sans rappel : ensembles IN, IR, réunion, intersection, inclusion ; nombres premiers, multiples ; suites arithmétiques et géométriques ; équation d'un cercle ; produit scalaire (Auto évaluation 5 p.276).

### I. Notion de proposition, table de vérité (p.266–268)

**L'essentiel du cours** (p.267), verbatim :

> **Définition 1** — « On appelle proposition tout énoncé pouvant être exclusivement vrai ou faux. Une proposition est aussi appelée assertion et elle est généralement désignée par une lettre minuscule: p, q , r ou s . . . »

> **Définition 2** — « Une proposition qui contient une variable est appelée une **fonction propositionnelle**. Certaines fonctions propositionnelles sont vraies quelque soit [sic] la variable. **Exemple** : si x est un irrationnel alors 2x est irrationnel. Cette fonction est appelée une **tautologie**. D'autres sont fausses quelque soit [sic] la variable. Exemple : si x est un réel alors x²+1< 0. Cette fonction est appelée une **antilogie**. »

> **Table de vérité** — « Soit p une proposition. On affecte à p le nombre 1 si elle est vraie et 0 si elle est fausse. On schématise ce fait par : un arbre de choix ou un tableau appelé table de vérité de p »

(Figure : arbre à deux branches 1 et 0 issues de p ; tableau à une colonne p : 1, 0.)

> « Si on considère deux propositions p et q il y aura quatre issues possibles qu'on schématise par : un arbre de choix ou une table de vérité »

(Figure : arbre p → 1/0, puis q → 1/0 sur chaque branche.)

| p | q |
|---|---|
| 1 | 1 |
| 1 | 0 |
| 0 | 1 |
| 0 | 0 |

**Auto évaluation** (p.268)

1. Indiquer la valeur de vérité 1 (vrai) ou 0 (faux) « et faire la discussion lorsque le cas s'impose » : E₁ : le milieu de [AB] est aligné avec A et B. E₂ : deux droites non parallèles sont sécantes. E₃ : (a + b) et (a – b) sont pairs lorsque a et b sont deux entiers de même parité. E₄ : Uₙ = Uₚ . qⁿ⁻ᵖ⁺¹ (où U est une suite géométrique de raison q). E₅ : la courbe d'une fonction affine est la tangente à elle-même en l'un quelconque de ses points. E₆ : a + b ≥ a – b. « (Justifier en particulier le fait que E₂ et E₆ ne sont pas des propositions) »
2. 1) Combien y aura-t-il d'issues possibles si on considère trois propositions p, q et r simultanément ? 2) Dresser la table de vérité qui schématise cette situation.

(complément du lecteur : E₄ est fausse en général, la formule juste étant Uₙ = Uₚ . qⁿ⁻ᵖ ; E₂ dépend du plan ou de l'espace ; E₆ équivaut à b ≥ 0 ; question 2 : 8 issues.)

### II. Négation d'une proposition (p.268–269)

**Activités de découverte** (p.268)

- **Act. 1** : E l'ensemble des multiples de 3 inférieurs à 20 ; fonction propositionnelle p(n) : « n est multiple de 6 ». 1) Définir E en extension (donner la liste des éléments de E). 2) Déterminer l'ensemble A des éléments de E pour lesquels p(n) est vraie. 3) Déterminer l'ensemble B des éléments de E pour lesquels p(n) est fausse.
- **Act. 2** : nier chacune des propositions et donner la valeur de vérité de la proposition et de sa négation. p : Excel est un tableur. q : IN est inclus dans IR. r : Cette séance est une séance d'informatique. s : Le turbo pascal est un langage compilé. t : Une suite arithmétique non nulle dont la raison est comprise entre -1 et 1 a pour limite 0.
- **Act. 3** : 1) Soit p une proposition, dresser la table de vérité de la proposition non (non p). Conclure. 2) En déduire le complémentaire du complémentaire d'une partie A d'un ensemble E.

**L'essentiel du cours** (p.269), verbatim :

> **Négation d'une proposition** — « La négation d'une proposition p est une nouvelle proposition notée non p et définie par la table de vérité ci-contre. **Remarque** : non (non p) et p ont la même valeur de vérité »

| p | non p |
|---|---|
| 1 | 0 |
| 0 | 1 |

> **Définition d'une partie en compréhension** — « Une partie A d'un ensemble E dont les éléments vérifient une fonction propositionnelle p(x) sera définie par : A = {x ∈ E ; p(x) est vraie} ou plus simplement : A = {x ∈ E ; p(x)} c'est une définition de A en compréhension. »

> **Complémentaire d'un ensemble** — « Une partie B d'un ensemble E dont aucun de ses éléments ne vérifie une fonction propositionnelle p(x) sera définie par: B = {x ∈ E ; p(x) est fausse} ou plus simplement : B = {x ∈ E ; non (p(x)} [sic, parenthèse manquante] c'est une définition de B en compréhension. La partie B ainsi obtenue est appelée le complémentaire de A par rapport à E. On note : B = C_E^A ou B = A̅ »

(Notation imprimée : C avec E en indice et A en exposant, ou A surmonté d'une barre.)

**Auto évaluation** (p.269) : définir en compréhension le complémentaire de A = {x ∈ IN ; x < 4} (dans IN) ; B = {x ∈ IR ; x ≥ 4} (dans IR) ; C = l'ensemble des élèves présents le jour du devoir (dans la classe) ; D = l'ensemble des multiples de 2 (dans IN).

### III. Les connecteurs logiques (p.269–276)

#### 1) Conjonction et disjonction

**Activités de découverte** (p.269–271)

- **Act. 1** (p.269–270) : montage électrique avec pile, lampe L et deux interrupteurs I et J **en série**. p indique l'état de I (1 si I est fermé, 0 si I est ouvert) ; de même q pour J et r pour la lampe L. Résumer toutes les situations possibles pour p, q et r dans une même table de vérité. Conclusion imprimée : « La valeur de vérité de la proposition r dépend de celles de p et q, ainsi, aux deux propositions p et q , on vient d'associer une troisième proposition notée (p et q) ou encore (p ∧ q) et appelée **conjonction** de p et q. »
- **Act. 2** (p.270) : même travail avec I et J **en dérivation** (en parallèle). Conclusion imprimée : « … on vient d'associer une troisième proposition notée (p ou q) ou encore (p ∨ q) et appelée **disjonction** de p et q. »
- **Act. 3** (p.270) : A = {x ∈ E ; p(x)} et B = {x ∈ E ; q(x)}, deux parties non vides de E. Définir en compréhension A ∩ B et A ∪ B.
- **Act. 4** (p.270) : p, q, r trois propositions ; vérifier à l'aide d'une table de vérité qu'ont la même valeur de vérité : 1) p ∧ q et q ∧ p ; 2) (p ∧ q) ∧ r et p ∧ (q ∧ r).
- **Act. 5** (p.270) : de même 1) p ∨ q et q ∨ p ; 2) (p ∨ q) ∨ r et p ∨ (q ∨ r).
- **Act. 6** (p.271) : 1) vérifier à l'aide d'une table de vérité que non (p ∧ q) et [(non p) ∨ (non q)] ont la même valeur de vérité ; 2) en déduire que non (p ∨ q) et [(non p) ∧ (non q)] ont la même valeur de vérité.
- **Act. 7** (p.271) : A = {x ∈ E ; p(x)}, B = {x ∈ E ; q(x)}. 1) Rappeler la définition en compréhension de : a. A̅ et B̅ ; b. le complémentaire de (A ∪ B) et A̅ ∩ B̅ ; c. le complémentaire de (A ∩ B) et A̅ ∪ B̅. 2) Utiliser l'activité 6 pour montrer que : a. complémentaire de (A ∪ B) = A̅ ∩ B̅ ; b. complémentaire de (A ∩ B) = A̅ ∪ B̅.
- **Act. 8** (p.271) : 1) vérifier par une table de vérité que p ∨ (q ∧ r) et (p ∨ q) ∧ (p ∨ r) ont la même valeur de vérité ; 2) en déduire que p ∧ (q ∨ r) et (p ∧ q) ∨ (p ∧ r) ont la même valeur de vérité ; 3) déduire que si A, B, C sont trois ensembles, alors A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C) et A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C).

**L'essentiel du cours** (p.271–272), verbatim :

> **Connecteur logique** — « Un connecteur logique est une opération qui à deux propositions associe une troisième. »

> **Conjonction — Définition** — « **La conjonction** est un connecteur logique qui à deux propositions p et q associe la proposition (p ∧ q) qu'on appelle la conjonction de p et q et qu'on lit p et q définie par la table de vérité ci-contre : »

> **Théorème** — « Si deux parties A et B d'un ensemble E sont définies respectivement par les propositions p et q alors l'ensemble A ∩ B est définie [sic] par la conjonction (p ∧ q). »

> **Propriétés** (p.272) — « • Les propositions (p ∧ q) et (q ∧ p) ont la même valeur de vérité : on dit que la conjonction des propositions est commutative. • Les propositions [(p ∧ q) ∧ r)] et [p ∧ (q ∧ r)] ont la même valeur de vérité : on dit que la conjonction des propositions est associative. »

> **Disjonction — Définition** (p.272) — « **La disjonction** est un connecteur logique qui à deux propositions p et q associe la proposition (p ∨ q) qu'on appelle la disjonction de p et q et qu'on lit p ou q définie par la table de vérité ci-contre: »

| p | q | p ∧ q | p ∨ q |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 0 | 0 | 0 | 0 |

(Deux tables distinctes dans le manuel, p.271 et p.272, réunies ici.)

> **Théorème** (p.272) — « Si deux parties A et B d'un ensemble E sont définies respectivement par les propositions p et q alors l'ensemble A ∪ B est défini par la disjonction (p ∨ q). »

> **Propriétés** (p.272) — « • Les propositions (p ∨ q) et (q ∨ p) ont la même valeur de vérité. On dit que la disjonction des propositions est commutative. • Les propositions [(p ∨ q) ∨ r) ] et [p ∨ (q ∨ r)] ont la même valeur de vérité. On dit que la disjonction des propositions est associative. • La négation de la disjonction ( p ∨ q ) est la conjonction [(non (p) ∧ non(q)] • La négation de la conjonction ( p ∧ q) est la disjonction [(non (p) ∨ non(q)] • Les propositions p ∨ ( q ∧ r ) et (p ∨ q) ∧ (p ∨ r) ont la même valeur de vérité. • Les propositions p ∧ ( q ∨ r ) et (p ∧ q) ∨ (p ∧ r) ont la même valeur de vérité. On dit que la conjonction et la disjonction sont distributives l'une par rapport à l'autre. »

> **Théorème (Lois de MORGAN)** (p.272) — « Si A et B sont deux parties d'un ensemble non vide E alors on a : a. complémentaire de (A ∪ B) = A̅ ∩ B̅ b. complémentaire de (A ∩ B) = A̅ ∪ B̅ »

(Dans le manuel, « complémentaire de (…) » est noté par une barre au-dessus de toute l'expression.)

**Auto évaluation** (p.272–273)

1. 1) Proposer deux conjonctions vraies et deux fausses. 2) Proposer deux disjonctions vraies et deux fausses.
2. Valeur de vérité de : p : (3 < 5 et 4 ≠ 1 + 3) ; q : (5 = 3 + 2 et tout carré est un rectangle) ; r : (le 1er mai on n'a pas classe et le 1er janvier on a cours) ; s : (Alger est la capitale du Maroc et Tripoli est la capitale du Liban) ; t : (En pascal chaque instruction doit se terminer par un point-virgule et en basic chaque ligne doit être numérotée).
3. (p.273) Même question avec « ou » : p : (3 < 5 ou 3 = 5) ; q : (tout rectangle est un carré ou tout carré est un rectangle) ; r : (le 1er mai on n'a pas classe ou le 1er janvier on a cours) ; s : (Alger est la capitale du Maroc ou Tripoli est la capitale du Liban) ; t : (En pascal chaque instruction doit se terminer par un point-virgule ou en basic chaque ligne doit être numérotée).
4. Négation de : p : « la voiture de ton père est rouge ou bleue » ; q : « je n'ai qu'un seul ami ou deux » ; r : « les voitures dont la puissance est quatre ou cinq chevaux payent la même taxe ».
5. Compléter : 1) x ∉ (A ∪ B) signifie x ∉ A … x ∉ B ; 2) x ∉ (A ∩ B) signifie …

#### 2) Implication et équivalence

**Activités de découverte** (p.273–274)

- **Act. 1** (p.273) : dresser la table de vérité de la disjonction [non(p) ∨ q]. Encart : « La proposition [non(p) ∨ q] est appelée implication de p et q. on la note : p ⇒ q et on lit : p implique q. »
- **Act. 2** (p.273) : « D'après la table de vérité de l'implication établie dans l'activité précédente, la proposition "p ⇒ q" n'est fausse que dans le seul cas où p est vraie et q est fausse. Donc pour montrer que "p ⇒ q" est vraie il suffit de montrer qu'on n'est pas dans ce cas. » Valeur de vérité de : p : « 20 est un multiple 5 [sic] implique 13 < 15 » ; q : « 20 est un multiple 5 [sic] implique 13 > 15 » ; r : « Aujourd'hui c'est dimanche implique on a cours » ; s : « Aujourd'hui c'est dimanche implique on n'a pas cours ».
- **Act. 3** (p.273) : 1) Montrer à l'aide d'une table de vérité que l'implication n'est pas commutative. Encart : « L'implication "q ⇒ p" est appelée **la réciproque** de "p ⇒ q" ». 2) a. Proposer deux exemples d'implication vraie dont les réciproques sont vraies. b. Proposer deux exemples d'implication vraie dont les réciproques sont fausses.
- **Act. 4** (p.274) : montrer que « p ⇒ q » et « non(q) ⇒ non(p) » ont la même valeur de vérité. Encart : « L'implication " non(q) ⇒ non(p) " est appelée **la contraposée** de " p ⇒ q " ».
- **Act. 5** (p.274) : p et q deux fonctions propositionnelles, A = {x ∈ E ; p(x)}, B = {x ∈ E ; q(x)}. Montrer que « A ⊂ B » et « p ⇒ q » ont la même valeur de vérité.
- **Act. 6** (p.274) : table de vérité de la conjonction ((p ⇒ q) ∧ (q ⇒ p)). Encart : « La proposition (( p ⇒ q ) ∧ ( q ⇒ p )) est appelée équivalence de p et q , on la note : p ⇔ q et on lit : p équivalente à q. »
- **Act. 7** (p.274) : mêmes A et B. Montrer que « A = B » et « p ⇔ q » ont la même valeur de vérité.

**L'essentiel du cours** (p.274–275), verbatim :

> **Implication — Définitions** (p.274) — « • L'implication est un connecteur logique qui à deux propositions p et q associe la proposition notée (p ⇒ q) et dont la valeur de vérité est celle de la proposition [non(p) ∨ q] on lit : p implique q ou si p alors q (p ⇒ q) est alors définie par la table de vérité ci-contre. »

> « • L'implication " q ⇒ p " est appelée la réciproque de l'implication "p ⇒ q " Une implication et sa réciproque peuvent ne pas avoir la même valeur de vérité par suite l'implication n'est pas commutative. »

> « • La contraposée d'une implication ( p ⇒ q) est l'implication [(non(q) ⇒ non(p)] Une implication et sa contraposée ont la même valeur de vérité. »

> **Théorème** (p.275) — « Si A et B sont deux parties d'un ensemble E définies respectivement par : A = { x ∈ E ; p(x) } et B = { x ∈ E ; q(x) } ( où p et q sont deux propositions ) alors l'inclusion ( A ⊂ B) a la même valeur de vérité que l'implication (p ⇒ q ). »

> **Equivalence — Définition** (p.275) — « L'équivalence logique est un connecteur logique qui à deux propositions p et q associe la proposition notée (p ⇔ q) et dont la valeur de vérité est celle de la proposition [(p ⇒ q) ∧ (q ⇒ p)] on lit : p équivalent à q ou p si et seulement si q (p ⇔ q) est alors définie par la table de vérité ci-contre. »

| p | q | p ⇒ q | p ⇔ q |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 1 |

(Deux tables distinctes dans le manuel, p.274 et p.275, réunies ici.)

> **Théorème** (p.275) — « Si A et B sont deux parties d'un ensemble E définies respectivement par : A = { x ∈ E; p(x) } et B = { x ∈ E; q(x) } ( où p et q sont deux propositions ) L'égalité ( A = B) a la même valeur de vérité que l'équivalence (p ⇔ q ). »

**Auto évaluation** (p.275–276)

1. p : je suis en 3ème Sciences informatiques ; q : (Uₙ) est une suite arithmétique ((Uₙ) de terme général Uₙ = 2n - 3) ; r : l'année dernière j'étais en 1ère année secondaire. Valeur de vérité de : a. p ⇒ q ; b. q ⇒ p ; c. r ⇒ p ; d. r ⇒ q ; e. q ⇒ r.
2. p : tout réel admet une racine carrée ; q : le carré d'un entier impair est un entier pair ; r : une équation du second degré peut admettre trois solutions. L'implication [(p ∧ q) ⇒ r] est-elle vraie ou fausse ?
3. (p.276) Pour chacune, donner 1) la valeur de vérité ; 2) la réciproque et sa valeur de vérité. p : (0 × 2 ≠ 0) ⇒ (2 ≠ 0) ; q : (12 est pair) ⇒ (11 est premier) ; r : (Un carré a quatre côtés isométriques) ⇒ (Un losange a quatre angles isométriques) ; s : (Tout triangle isocèle est équilatéral) ⇒ (Tout triangle isocèle est rectangle).
4. Valeur de vérité des mêmes propositions avec ⇔ à la place de ⇒ : p : (0 × 2 ≠ 0) ⇔ (2 ≠ 0) ; q : (12 est pair) ⇔ (11 est premier) ; r : (Un carré a quatre côtés isométriques) ⇔ (Un losange a quatre angles isométriques) ; s : (Tout triangle isocèle est équilatéral) ⇔ (Tout triangle isocèle est rectangle).
5. Dire si A et B sont égaux (P est l'ensemble des points du plan) : 1) A = {M(x,y) ∈ P ; x² + y² + ax + by + c = 0 où a, b et c sont des réels}, B le cercle de centre I(– a/2, – b/2) et de rayon r = √((a² + b² – 4c)/4) ; 2) A = {M ∈ P, vec(ME) . vec(MF) = 0 ; E et F sont deux points distincts donnés}, B le cercle de diamètre [EF].

(complément du lecteur : question 2, vraie car l'hypothèse p ∧ q est fausse ; question 3, p vraie de réciproque fausse, q vraie de réciproque vraie, r fausse de réciproque vraie, s vraie de réciproque vraie ; question 4, p fausse, q vraie, r fausse, s vraie ; question 5, 1) non en général, l'égalité exige a² + b² – 4c > 0, 2) oui.)

### Travaux pratiques (p.277) — Fonction caractéristique d'un ensemble

E un ensemble ; pour toute partie A de E, la fonction caractéristique de A est notée 1_A : E → IR, x ↦ 1 si x ∈ A, 0 si x ∉ A. « On a alors A = {x ∈ E, 1_A(x) = 1} et A̅ = {x ∈ E, 1_A(x) = 0} ». A, B, C trois parties de E.

1. a. Déterminer les fonctions caractéristiques respectives de E et de Ø. b. Montrer que 1_A̅ = 1 – 1_A (c'est-à-dire pour tout x de E, 1_A̅(x) = 1 – 1_A(x)).
2. Montrer que : a. A ⊂ B ⇔ 1_A ≤ 1_B ; b. A = B ⇔ 1_A = 1_B.
3. Montrer que : a. 1_{A∩B} = 1_A . 1_B ; b. 1_{A∪B} = 1_A + 1_B – 1_A . 1_B.
4. Retrouver alors les lois de MORGAN (les deux égalités du cours).
5. Application : montrer que si (A ∩ B = A ∩ C) et (A ∪ B = A ∪ C) alors B = C.

### Avec l'outil informatique (p.278)

Programme Pascal, tel qu'imprimé :

```pascal
Program Logique;
uses wincrt;
var vp,vq:integer;
Begin
Write('Entrer la valeur de vérité de p, vp = ');
Readln(vp);
Write('Entrer la valeur de vérité de q, vq = ');
Readln(vq);
if (vp=1) and (vq=1) then
begin
Write ('la valeur de vérité de la conjonction (p et q) est 1 ') ;
End
Else
Writeln('la valeur de vérité de la conjonction (p et q) est 0 ') ;
End.
```

1) Déterminer la tâche de ce programme. 2) Le compléter pour qu'il affiche en plus la valeur de vérité de la disjonction (p ∨ q).

### Exercices et problèmes (p.279–281)

- **Ex. 1** (p.279) : nier : 1) Cette robe est bleue ou rouge. 2) Tous les tableaux sont noirs. 3) Notre hôte n'a bu ni du thé ni du café. 4) Il n'a raté qu'une seule question.
- **Ex. 2** (p.279) : négation de : p : la classe 3ème SI₁ contient au plus 30 élèves ; q : la classe 3ème SI₂ contient au moins 30 élèves ; r : toutes les classes 3ème SI contiennent au plus 30 élèves ; s : aucune des classes 3ème SI ne contient 30 élèves.
- **Ex. 3** (p.279) : 1) résoudre le système { (x - 1)(y - 2) = 0 ; (x - 2)(y - 3) = 0 } (x et y réels) ; 2) en déduire l'ensemble des couples (x, y) vérifiant (x - 1)(y - 2) ≠ 0 ou (x - 2)(y - 3) ≠ 0. (complément du lecteur : 1) S = {(1, 3), (2, 2)} ; 2) IR² privé de ces deux couples.)
- **Ex. 4** (p.279) : E l'ensemble des entiers naturels n tels que 1 ≤ n ≤ 50 ; F = {n ∈ E, n est premier}, G = {n ∈ E, n ≤ 25} ; p(n) : n est premier ; q(n) : n ≤ 25. 1) A = {n ∈ E, p(n) et q(n)} et B = {n ∈ E, p(n) ou q(n)} : définir chacun des ensembles A, B et C [sic, C non défini] en extension. 2) Exprimer A, B et C à l'aide de F, G.
- **Ex. 5** (p.279) : 1) montrer par une table de vérité que ([(p ⇒ q) ∧ (q ⇒ r)] ⇒ (p ⇒ r)) est une tautologie. « *Remarque* : pour exprimer ce résultat on dit que l'implication est transitive. » 2) Utiliser ce résultat pour déterminer la valeur de vérité de l'implication : Si (2 < 3 ⇒ tout rectangle est un parallélogramme et tout rectangle est un parallélogramme ⇒ 2517 est divisible par 3) alors (2 < 3 ⇒ 2517 est divisible par 3).
- **Ex. 6** (p.279) : 1) que peut-on dire de trois ensembles A, B, C tels que A ⊂ B, B ⊂ C et C ⊂ A ? 2) Justifier par les définitions et propriétés de connecteurs logiques adéquats.
- **Ex. 7** (p.280) : former les négations de : a. (p ∨ q) ∧ r ; b. (p ∧ q) ∨ r ; c. (p ⇒ q) ; d. (p ⇔ q) ; e. (p ⇒ q) ∧ r ; f. (non p ⇒ q) ∨ non r.
- **Ex. 8** (p.280) : contraposée de : 1) |x| ≠ |y| ⇒ x ≠ y ; 2) (x - 4 = 0) ⇒ x² = 16 ; 3) a ≠ 0 ⇒ a⁰ = 1 ; 4) -1 < a < 1 ⇒ a > a².
- **Ex. 9** (p.280) : 1) rappeler la négation de p ⇒ q, q ⇒ p et p ⇔ q (résultats de l'exercice 7) ; 2) formuler la négation de : a. a ≤ b ⇒ ac ≤ bc ; b. a ≤ b ⇔ ac = bc ; trouver dans chaque cas des réels a, b et c tels que les négations soient vraies.
- **Ex. 10** (p.280) : A et B deux parties non vides de E ; démontrer : 1) A ⊂ B ⇔ B̅ ⊂ A̅ ; 2) A = B ⇔ A̅ = B̅.
- **Ex. 11** (p.280) : A = {x ∈ E ; p(x)}, B = {x ∈ E ; q(x)} ; définir en compréhension à l'aide de p et q : 1) A̅ ∩ B ; 2) A ∪ B̅ ; 3) (A ∪ B) ∩ B̅ ; 4) complémentaire de (A ∩ B̅).
- **Ex. 12** (p.280) : formuler à l'aide des connecteurs « ∧ » et « ∨ » les négations de : 1) (p ⇒ q) ∧ r ; 2) (p ∨ q) ⇒ r ; 3) (p ⇒ q) ⇒ r.
- **Ex. 13** (p.281) : démontrer : 1) [non (p ⇒ q)] ⇔ [p ∧ non q] ; 2) [non (non p ∨ q)] ⇔ [p ∧ non q] ; 3) [(p ∧ q) ⇒ r] ⇔ [p ⇒ (q ⇒ r)] ⇔ [p ⇒ (non q ∨ r)].
- **Ex. 14** (p.281, « Conte oriental ») : un roi départage trois candidats A, B, C : sur la tête de chacun, une boule qu'il ne voit pas ; il voit celles des autres. Les boules sont choisies parmi cinq, trois noires et deux blanches. Le premier qui détermine la couleur de sa boule sera ministre ; s'il se trompe, sa tête sera tranchée. A voit une boule noire sur la tête de chacun des deux autres et, remarquant qu'aucun d'eux n'a rien dit, affirme : « j'ai une boule noire ». Expliquer son raisonnement.
- **Ex. 15** (p.281, « D'après Cervantès ») : des cannibales proposent à un missionnaire de décider de son sort par une courte déclaration : vraie, il sera rôti ; fausse, il sera bouilli. Par quelle déclaration peut-il leur imposer une troisième solution ? (Note : Miguel de Cervantès, écrivain espagnol 1547-1616.)

### Mathématiques et culture (p.282)

La logique mathématique naît à la fin du XIXᵉ siècle : besoin de fonder les mathématiques face aux paradoxes, et découverte par George Boole (1815–1864) de structures algébriques permettant un « calcul de vérité ». Nom actuel attribué à Giuseppe Peano ; auparavant « logique symbolique » et « métamathématique » (Hilbert). Branches citées : théorie des ensembles, de la démonstration, des modèles, de la calculabilité. Boole : algèbre binaire (1 et 0), bases de l'électronique numérique et de l'informatique. Askar Lotfi Zadeh (Berkeley) : « logique floue » formulée en 1965, sous-ensembles flous ; applications (automatisation, instrumentation, ordinateurs, traitement d'information).

### Vocabulaire et notations officiels

- Termes : proposition (ou assertion), énoncé, valeur de vérité (1 = vraie, 0 = fausse), fonction propositionnelle, tautologie, antilogie, table de vérité, arbre de choix, issues possibles, négation, définition en extension / en compréhension, complémentaire de A par rapport à E, connecteur logique, conjonction, disjonction, implication, réciproque, contraposée, équivalence (logique), commutative, associative, distributives l'une par rapport à l'autre, transitive (exercice 5), lois de MORGAN, fonction caractéristique.
- Notations : propositions en minuscules p, q, r, s ; « non p » ou « non(p) » (jamais ¬p) ; p ∧ q (« p et q ») ; p ∨ q (« p ou q ») ; p ⇒ q (« p implique q », « si p alors q ») ; p ⇔ q (« p équivalent à q », « p si et seulement si q ») ; A = {x ∈ E ; p(x)} ; complémentaire C_E^A ou A̅ ; inclusion ⊂ ; IN, IR ; Ø ; 1_A.
- Le manuel dit que deux propositions « ont la même valeur de vérité » (il n'écrit pas « sont logiquement équivalentes » dans le cours).
- Ordre des lignes des tables de vérité : (1,1), (1,0), (0,1), (0,0).

### Bornes de scope

- ✅ **INCLUS** : reconnaître une proposition ; fonction propositionnelle, tautologie, antilogie ; tables de vérité à 1, 2 et 3 propositions ; négation ; conjonction, disjonction, commutativité, associativité, distributivité ; négation d'une conjonction et d'une disjonction ; lois de Morgan sur les ensembles ; implication, réciproque, contraposée ; équivalence ; lien ensembles/propositions (∩ et ∧, ∪ et ∨, ⊂ et ⇒, = et ⇔, complémentaire et négation) ; négation de p ⇒ q (exercices 7, 9, 13 seulement, non énoncée dans le cours) ; transitivité de l'implication (exercice 5) ; fonction caractéristique (TP).
- ⛔ **ABSENT du manuel entier** (grep de la couche texte et images du chapitre) : mot « quantificateur », symboles ∀ et ∃ ; « ou exclusif », XOR ; syllogisme. Des négations de « tous » et « aucun » figurent pourtant dans les exercices 1 et 2, sans règle de cours.
- ⛔ **ABSENT de ce chapitre** : raisonnement par l'absurde (le mot n'apparaît qu'au chapitre 12, p.284, 294, 295), récurrence (chapitres 1, 12, 14), « contre exemple » [sic, sans trait d'union] (p.294 seulement), « condition nécessaire / suffisante » (p.224 seulement ; ici « il suffit de » p.273).
- ⛔ L'algèbre booléenne n'est citée que dans la page culture (p.282).

### Écarts constatés

- p.266 : consigne « E₁, E₂, E₃, E₄, E₅ et E₆ » alors que E₇ est aussi donné et corrigé ; « propostion » [sic, proposition].
- p.267 : « quelque soit » [sic, quelle que soit], deux fois. Définition 2 : « une proposition qui contient une variable » ; au sens de la définition 1, une fonction propositionnelle n'est une proposition qu'une fois la variable fixée. La tautologie y est définie par une variable ; l'exercice 5 l'emploie au sens usuel (toujours vraie quelles que soient les valeurs de vérité de p, q, r).
- p.268, auto évaluation E₄ : Uₙ = Uₚ . qⁿ⁻ᵖ⁺¹ est fausse en général (juste : qⁿ⁻ᵖ) ; probablement voulu, puisque l'on demande la valeur de vérité.
- p.269 : « non (p(x)} » [sic, non (p(x))}] ; p.271 « l'ensemble A ∩ B est définie » [sic, défini] ; p.271–274 crochets mal appariés « [(non (p) ∧ non(q)] », « [(p ∧ q) ∧ r)] », « [(non(q) ⇒ non(p)] ».
- p.271 : « connecteur logique » défini comme opération sur **deux** propositions ; la négation n'est donc pas un connecteur pour ce manuel.
- p.273 : « 20 est un multiple 5 » [sic, multiple de 5], deux fois.
- p.276, question 5.1 : aucune condition sur a, b, c ; B n'est un cercle que si a² + b² – 4c > 0.
- p.277 : « 1_A : E ↦ IR » [sic, flèche → attendue].
- p.278 : « Compléter le » [sic, Compléter-le].
- p.279, ex. 2 : « P » majuscule puis q, r, s ; ex. 4 : ensemble C demandé, jamais défini (coquille grave : à compléter ou à retirer).
- p.280, ex. 8.4 : l'implication -1 < a < 1 ⇒ a > a² est fausse (a = -1/2) ; seule la contraposée est demandée.
- p.281, ex. 14 : « parmi cinq parmi les quelles » [sic, parmi lesquelles].
- Doute : p.268 act. 1, le manuel ne dit pas si 0 compte parmi les « multiples de 3 inférieurs à 20 ».
- Aucun passage illisible.

### Notions du chapitre

1. Proposition, fonction propositionnelle, tautologie, antilogie (p.266–268)
2. Table de vérité et arbre de choix (p.267–268)
3. Négation ; partie définie en compréhension, complémentaire (p.268–269)
4. Conjonction et disjonction, tables et propriétés (p.269–273)
5. Négation de « et » / « ou », lois de Morgan, distributivité (p.271–272)
6. Implication, réciproque, contraposée (p.273–276)
7. Équivalence ; inclusion et égalité d'ensembles (p.274–276)
8. Fonction caractéristique d'un ensemble (TP, p.277)

---

## 2.12 Chapitre 12 — Arithmétique (manuel 222371, p.283–304)

**Plan du chapitre** (p.283 : I. Raisonnement par récurrence · II. Divisibilité · III. Plus grand commun diviseur · IV. Nombres premiers entre eux · V. Plus petit commun multiple · VI. Nombres premiers)

- **I. Raisonnement par récurrence** (p.284–285) : Activités préliminaires 1–2 et de découverte 3–5 (p.284) · L'essentiel du cours, Auto évaluation 1–4 (p.285).
- **II. Divisibilité** (p.286–288) : Activités préliminaires 1–3, de découverte 4–6 (p.286) · L'essentiel du cours (p.286–287) · Auto évaluation 1–5 (p.287–288).
- **III. Plus grand commun diviseur** (p.288–290) : Activités préliminaires 1–2, de découverte 3–5 (p.288–289) · L'essentiel du cours (p.289) · Auto évaluation 1–3 (p.289–290).
- **IV. Entiers premiers entre eux, lemme de GAUSS** (p.290–291 ; titre de la page de garde : « Nombres premiers entre eux ») : Activités de découverte 1–6 (p.290–291) · L'essentiel du cours, Auto évaluation 1–6 (p.291).
- **V. Plus petit commun multiple** (p.292–294) : Activités préliminaires 1–3, de découverte 4–6 (p.292) · L'essentiel du cours (p.293) · Auto évaluation 1–5 (p.293–294).
- **VI. Nombres premiers** (p.294–296) : Activités préliminaires 1–3 (p.294), de découverte 4–8 (p.294–295) · L'essentiel du cours (p.295–296) · Auto évaluation 1–3 (p.296).
- **Travaux pratiques** TP1–TP3 (p.297–298) · **Avec l'outil informatique** 1–3 (p.299) · **Exercices et problèmes** 1–25 (p.300–303) · **Mathématiques et culture** (p.304).

### Prérequis et activités préliminaires

Pas de rappel général ; chaque partie a ses activités préliminaires (transcrites ci-dessous). Prérequis supposés : critères de divisibilité par 2, 3, 4, 5, 9 ; division euclidienne ; suites ; PGCD, PPCM et nombres premiers du collège ; implication (chapitre 11).

### I. Raisonnement par récurrence (p.284–285)

**Activités**

- **Act. prél. 1** (p.284) : 1) calculer 1³ ; 1³ + 2³ ; 1³ + 2³ + 3³ ; 1³ + 2³ + 3³ + 4³ ; 1³ + 2³ + 3³ + 4³ + 5³. 2) Que peut-on conjecturer sur S = 1³ + 2³ + … + n³, n entier naturel non nul ?
- **Act. prél. 2** (p.284) : (uₙ) définie sur IN par uₙ = (n³ – n)/3. 1) Vérifier que u₀, u₁, u₂, u₃, u₄ et u₅ sont des entiers naturels. 2) Peut-on affirmer que pour tout entier n, uₙ est un entier ?
- **Act. déc. 3** (p.284) : A un ensemble d'entiers naturels tel que 1 ∈ A et : si n ∈ A, alors n + 2 ∈ A. 1) Expliquer le fait que 7 ∈ A. 2) Citer d'autres éléments de A.
- **Act. déc. 4** (p.284) : E un ensemble d'entiers naturels tel que 0 ∈ E et : si n ∈ E, alors n + 1 ∈ E. Montrer que E = IN. « On a évidemment E ⊂ IN, il suffit alors de montrer que IN ⊂ E , on fait alors un raisonnement par l'absurde : supposons que IN contient au moins un élément qui n'appartient pas à E, soit alors p le plus petit entier qui n'appartient pas à E. » 1) Vérifier que p > 0 et que (p – 1) ∈ E. 2) Trouver alors la contradiction et conclure.
- **Act. déc. 5** (p.284) : on reprend uₙ = (n³ – n)/3 (activité n°2) ; E l'ensemble des entiers n tels que uₙ est un entier. 1) Vérifier que 0 ∈ E. 2) Soit n ∈ E ; montrer que uₙ₊₁ = uₙ + n² + n et déduire que n + 1 ∈ E. Conclure que pour tout n ∈ IN, uₙ est entier (règle de l'activité n°4).
- Encart (p.285) : « E = IN veut dire que la propriété " uₙ est un entier " est vraie pour tout n ∈ IN. Le raisonnement effectué dans l'activité n°5 s'appelle **raisonnement par récurrence.** »

**L'essentiel du cours** (p.285), verbatim :

> **Raisonnement par récurrence — Théorème (admis)** — « Soit Pₙ une propriété qui dépend de l'entier naturel n. Si on a : 1) la propriété P_k est vraie (k ∈ IN), 2) pour tout entier naturel n tel que n ≥ k, (Pₙ est vraie ⇒ Pₙ₊₁ est vraie) Alors pour tout entier naturel n tel que n ≥ k, Pₙ est vraie. »

**Auto évaluation** (p.285)

1. 1) Montrer par récurrence que pour tout n ∈ IN, 2ⁿ ≥ 1 + n. 2) Montrer plus généralement que pour tout n ∈ IN, (1 + a)ⁿ ≥ 1 + na où a est un réel strictement positif.
2. Pour n entier naturel non nul, Sₙ = 1/(1.2) + 1/(2.3) + 1/(3.4) + … + 1/(n(n + 1)). 1) Calculer S₁, S₂, S₃ et S₄. 2) Que peut-on conjecturer sur l'expression de Sₙ ? 3) Démontrer par récurrence le résultat conjecturé.
3. 1) aₙ = 10ⁿ + 1. On **suppose** que aₙ est multiple de 9. a. Vérifier que aₙ₊₁ = 9.10ⁿ + aₙ. b. Déduire que aₙ₊₁ est multiple de 9. 2) Peut-on dire que pour tout n ∈ IN, aₙ est multiple de 9 ?
4. 1) Vérifier que (2¹ – 2)/1, (2³ – 2)/3, (2⁵ – 2)/5 et (2⁷ – 2)/7 sont des entiers naturels. 2) A-t-on pour tout entier n impair, (2ⁿ – 2)/n est un entier naturel ? (traiter le cas où n = 9)

(complément du lecteur : 2) Sₙ = n/(n + 1) ; 3) non, l'initialisation manque : a₀ = 2 ; 4) non, 510/9 n'est pas entier.)

### II. Divisibilité (p.286–288)

**Activités** (p.286)

- **Act. prél. 1** : n = 571a, a chiffre des unités. Valeurs de a pour lesquelles n est divisible 1) par 2 ; 2) par 4 ; 3) par 3.
- **Act. prél. 2** : n = 10a8b, a chiffre des centaines et b chiffre des unités. 1) Couples (a, b) tels que a + b soit divisible par 3. 2) Valeurs de a et b pour n divisible par 2, par 3 et par 5. 3) Pour n divisible par 5 et par 9.
- **Act. prél. 3** : division euclidienne de a par b : 1) a = 238, b = 4 ; 2) a = 238, b = 8 ; 3) a = 2007, b = 10 ; 4) a = 2007, b = 9.
- **Act. déc. 4** : a entier naturel non nul. 1) Vérifier que 1 divise a et que a divise a. 2) m et n deux entiers naturels non nuls tels que m < n ; prouver que aᵐ divise aⁿ.
- **Act. déc. 5** : a, b deux entiers naturels non nuls. 1) Montrer que si a divise b et b divise a, alors a = b. 2) c entier naturel : montrer que si a divise b et b divise c, alors a divise c.
- **Act. déc. 6** : a, b et d trois entiers naturels, d non nul. 1) Montrer que si d divise a alors d divise ab. 2) On suppose que d divise a et d divise b. Montrer que : a. d divise a + b ; b. lorsque a ≥ b, d divise a – b.

**L'essentiel du cours** (p.286–287), verbatim :

> **Divisibilité — Définition** (p.286) — « Soit a et d deux entiers naturels, tels que d soit non nul. On dit que a est divisible par d, s'il existe un entier naturel k tel que a = dk. »

> **Vocabulaire** (p.286) — « Si un entier a est divisible par un entier non nul d, alors on dit que d est un diviseur de a et que a est un multiple de d. »

> **Propriétés** (p.287) — « • Pour tous entiers naturels a, b et c tels que a et b soient non nuls on a : 1 divise a et a divise a. Si a divise b et b divise a, alors a = b. Si a divise b et b divise c alors a divise c. • Soient a, b et d trois entiers naturels, tels que d soit non nul. Si d divise a alors d divise ab. Si d divise a et d divise b alors d divise a + b. Si d divise a et d divise b et a ≥ b alors d divise a – b. »

> **Conséquence** (p.287) — « Si d divise a et d ne divise pas b alors d ne divise pas a + b »

> **Division euclidienne** (p.287) — « Soient a et b deux entiers tels que b≠ 0. Effectuer la division euclidienne de a par b c'est trouver l'unique couple d'entiers (q, r) tel que : a = bq + r avec 0 ≤ r < b. »

> **Vocabulaire** (p.287) — « a est le dividende, b est le diviseur, q est le quotient et r est le reste. »

**Auto évaluation** (p.287–288)

1. Vrai ou faux, sans faire de calcul : 245024 + 9172 est divisible par 4 ; 99993393 + 203 est divisible par 3 ; 32568115 – 30290 est divisible par 5. (complément du lecteur : vrai, faux, vrai.)
2. 1) Montrer que si n est pair alors n² est pair. 2) Montrer que si n est impair alors n² est impair. 3) Montrer que pour tout entier naturel n, n(n² + 3) est pair.
3. 1) Montrer que pour tout entier n, n(n + 1) est pair. 2) Par récurrence, montrer que pour tout entier naturel n ≥ 0, 6 divise 5n³ + n.
4. 1) Ensemble des entiers naturels n tels que n divise n + 8. 2) Ensemble des entiers naturels n tels que n divise 12 – 3n.
5. (p.288) a = bq + r avec 0 ≤ r < b et a' = bq' + r' avec 0 ≤ r' < b. 1) Montrer que le reste de a + a' par b est égal au reste de r + r' par b. 2) Montrer que le reste de a² par b est égal au reste de r² par b. 3) Déduire les restes possibles de la division euclidienne de n² par 5, n entier naturel. (complément du lecteur : 0, 1, 4.)

### III. Plus grand commun diviseur (p.288–290)

**Activités**

- **Act. prél. 1** (p.288) : 1) diviseurs de 135 ; 2) diviseurs communs à 135 et 3465 (sans chercher tous les diviseurs de 3465) ; 3) déduire PGCD(135, 3465) ; 4) vérifier que l'ensemble des diviseurs communs à 135 et 3465 est égal à l'ensemble des diviseurs de leur PGCD. Encart : « PGCD (a , b) est aussi noté a ∧ b. »
- **Act. prél. 2** (p.288) : a et b deux entiers naturels non nuls. 1) Justifier : a. a ∧ a = a, a ∧ 1 = 1 ; b. a ∧ b = b ∧ a ; c. si a divise b alors a ∧ b = a. 2) Trouver : 218 ∧ 218 ; 2105 ∧ 1 ; 48 ∧ 12 ; 2007 ∧ 6021 ; 10⁵ ∧ 100².
- **Act. déc. 3** (p.288) : a et b deux entiers naturels non nuls tels que a = bq + r, 0 ≤ r < q [sic, 0 ≤ r < b]. 1) PGCD de a et b lorsque r est nul ? 2) r non nul, d un entier : montrer que d est un diviseur commun à a et b si et seulement si d est un diviseur commun à b et r ; en déduire que a ∧ b = b ∧ r.
- **Act. déc. 4** (p.288) : trouver 1128 ∧ 508. Étape 1 : diviser 1128 par 508, reste r₁ ; déduire que 1128 ∧ 508 = 508 ∧ r₁. Étape 2 : diviser 508 par r₁, reste r₂ ; justifier que r₂ < r₁ et que 508 ∧ r₁ = r₁ ∧ r₂. Continuer jusqu'à un reste nul en complétant le tableau ; vérifier que 1128 ∧ 508 = 4.

| a | b | reste |
|---|---|---|
| 1128 | 508 | r₁ = 112 |
| 508 | 112 | r₂ = 60 |
| 112 | 60 | r₃ = |
| 60 | | r₄ = |
| | | r₅ = |
| | | r₆ = 0 |

(Les colonnes n'ont pas d'en-tête dans le manuel ; la case r₅, dernier reste non nul, est colorée. Complément du lecteur : r₃ = 52, r₄ = 8, r₅ = 4.)

> Encart (p.289) — « Le procédé utilisé dans l'activité précédente s'appelle algorithme d'Euclide. Il peut être décrit de la manière suivante : Soit a = bq₁ + r₁ la division euclidienne de a par b puis b = r₁q₂ + r₂ la division euclidienne de b par r₁ puis r₁= r₂ q₃ + r₃ la division euclidienne de r₁ par r₂ ... On a : b > r₁ > r₂ > r₃ > ... ≥ 0 , on admet alors qu'il existe un entier n tel que rₙ soit égal à 0. D'où : a ∧ b = b ∧ r₁ = r₁ ∧ r₂ = r₂ ∧ r₃ = … = rₙ₋₂ ∧ rₙ₋₁ = rₙ₋₁ Si b ne divise pas a, le plus grand commun diviseur de a et b est le dernier reste non nul rₙ₋₁ »

- **Act. déc. 5** (p.289) : 1) par l'algorithme d'Euclide, calculer d = 252 ∧ 180. 2) Vérifier que 2520 ∧ 1800 = 10 × (252 ∧ 180). 3) k entier non nul : utiliser le tableau de 1) pour montrer que 252.k ∧ 180.k = k.(252 ∧ 180).

**L'essentiel du cours** (p.289), verbatim :

> **Plus grand commun diviseur — Définition** — « Soient a et b deux entiers naturels non nuls. Le plus grand commun diviseur de a et b est l'entier d, noté a ∧ b , tel que : • d divise a et b, • tout diviseur de a et b est inférieur ou égal à d. »

> **Calcul de a ∧ b** — « Le plus grand commun diviseur de deux entiers naturels est le dernier reste non nul de la suite des divisions euclidiennes dans **l'algorithme d'Euclide** »

> **Propriétés** — « Soient a et b deux entiers naturels non nuls. • Si a divise b alors a ∧ b = a. • Un entier naturel d est un diviseur commun de a et b équivaut à d divise a ∧ b. • Pour tout entier naturel k, ka ∧ kb = k(a ∧ b) »

**Auto évaluation** (p.289–290)

1. Calculer a ∧ b : 1) a = 150, b = 25 ; 2) a = 2007, b = 8028 ; 3) a = 144, b = 12 ; 4) a = 50273, b = 3 ; 5) a = 11, b = 111.
2. Sans l'algorithme d'Euclide : 1) 48000 ∧ 7200 ; 2) 666 ∧ 999 ; 3) (8n) ∧ (12n), n entier naturel non nul.
3. (p.290) Ensemble des diviseurs communs de : 1) 145 et 70 ; 2) 8316 et 630.

### IV. Entiers premiers entre eux, lemme de GAUSS (p.290–291)

**Activités de découverte**

- **Act. 1** (p.290) : a ∧ b pour 1) a = 170 et b = 33 ; 2) b = 1100 [sic, a = 1100] et b = 147. Encart : « Si a ∧ b = 1, alors on dit que a et b sont **premiers entre eux.** »
- **Act. 2** (p.290) : 1) compléter le tableau à double entrée des n ∧ m pour n et m de 1 à 9 (valeurs imprimées : 1 ∧ 1 = 1, 2 ∧ 1 = 1, 1 ∧ 2 = 1, 2 ∧ 2 = 2, 3 ∧ 2 = 1, 6 ∧ 4 = 2, 9 ∧ 6 = 3, 4 ∧ 9 = 1). 2) En déduire tous les couples d'entiers non nuls et inférieurs à 10, premiers entre eux.
- **Act. 3** (p.290) : montrer que si d est le PGCD de a et b, alors il existe un couple d'entiers naturels (a', b') tel que a = da', b = db' et a' ∧ b' = 1.
- **Act. 4** (p.290) : forme irréductible de : a. 25600/880 ; b. 11011/999999.
- **Act. 5** (p.290) : résoudre S : { a + b = 120 ; a ∧ b = 15 }, a et b entiers naturels. 1) En posant a = da' et b = db' où d = a ∧ b, montrer que les solutions de S se déduisent de celles de S' : { a' + b' = 8 ; a' ∧ b' = 1 }. 2) Déterminer tous les couples (a', b') solutions de S'. 3) En déduire tous les couples (a, b) solutions de S. (complément du lecteur : (15,105), (45,75) et leurs symétriques.)
- **Act. 6** (p.291) : a et b premiers entre eux, c entier non nul. 1) Justifier que c est le PGCD de ac et bc. 2) Montrer que si a divise bc alors a divise c.

**L'essentiel du cours** (p.291), verbatim :

> **Entiers premiers entre eux — Définition** — « Deux entiers naturels non nuls a et b sont dits premiers entre eux, si leur plus grand commun diviseur est égal à 1. »

> **Théorème** — « Soient a et b deux entiers naturels et d = a ∧ b leur plus grand commun diviseur. Alors les entiers a' et b' tels que a = da' et b = d b', sont premiers entre eux. »

> **Lemme de Gauss** — « Soient a, b et c trois entiers naturels non nuls. Si (a est premier avec b et a divise bc) alors (a divise c). »

**Auto évaluation** (p.291)

1. 1) Montrer que 144 et 385 sont premiers entre eux. 2) Déterminer 144000 ∧ 385000.
2. 1) a = b + 1 : montrer que a ∧ b = 1. 2) Déterminer 2n² ∧ n(2n + 1), n entier naturel non nul.
3. Tous les couples (a, b) d'entiers naturels solutions de S : { a + b = 208 ; a ∧ b = 13 }. (complément du lecteur : (13,195), (39,169), (65,143), (91,117) et symétriques.)
4. 1) Montrer que si 5 divise 3a alors 5 divise a. 2) Montrer que si 4 divise ab et si a est impair alors 4 divise b.
5. 1) Tous les entiers a et b tels que 4a = 3b. 2) Déduire a et b tels que 4a = 3b et a ∧ b = 18.
6. 1) Montrer qu'un entier est divisible par 6 si et seulement si il est divisible par 2 et par 3. 2) Énoncer la règle de divisibilité par 15.

### V. Plus petit commun multiple (p.292–294)

**Activités** (p.292)

- **Act. prél. 1** : 1) citer dans l'ordre croissant les quatre premiers multiples de 24 et de 32, déduire PPCM(24, 32). 2) Calculer PPCM(15, 8). Encart : « PPCM(a , b) est aussi noté a ∨ b ».
- **Act. prél. 2** : a et b entiers naturels non nuls. 1) Justifier : a. a ∨ a = a, a ∨ 1 = a ; b. a ∨ b = b ∨ a ; c. si a divise b alors a ∨ b = b. 2) Trouver : 223 ∨ 223 ; 1 ∨ 101 ; 582 ∨ 5820 ; 5⁶ ∨ 25².
- **Act. prél. 3** : 1) calculer m = 12 ∨ 8. 2) Vérifier, en citant quelques éléments, que l'ensemble des multiples communs de 12 et 8 est l'ensemble des multiples de m. 3) Vérifier que (5 × 12) ∨ (5 × 8) = 5 × (12 ∨ 8).
- **Act. déc. 4** : 1) d = a ∧ b, a = da', b = db'. a. Montrer que (a ∧ b) × (a ∨ b) = d²a'b'. b. Déduire que (a ∧ b) × (a ∨ b) = ab. 2) En déduire que si a et b sont premiers entre eux alors a ∨ b = ab. 3) Déterminer 138 ∧ 230 et en déduire 138 ∨ 230.
- **Act. déc. 5** : 1) a, b, k non nuls ; utiliser (a ∧ b) × (a ∨ b) = ab et (ka) ∧ (kb) = k(a ∧ b) pour montrer que (ka) ∨ (kb) = k(a ∨ b). 2) Calculer 5000 ∨ 7000.
- **Act. déc. 6** : résoudre S : { a ∨ b = 42 ; ab = 294 }, a et b entiers naturels.

**L'essentiel du cours** (p.293), verbatim :

> **Plus petit commun multiple — Définition** — « Soient a et b deux entiers naturels non nuls. Le plus petit commun multiple de a et b est l'entier m noté a ∨ b tel que • m est un multiple commun de a et b, • tout multiple de a et b est supérieur ou égal à m. »

> **Propriétés** — « Soient a et b deux entiers naturels. • Si a divise b alors a ∨ b = b • Un entier naturel k est un multiple commun de a et b si et seulement si k est un multiple de a ∨ b. • Pour tout entier naturel k, (ka) ∨ (kb) = k(a ∨ b) »

> **Calcul de a ∨ b** — « Pour déterminer a ∨ b on calcule a ∧ b et on utilise l'égalité : (a ∧ b) x (a ∨ b) = ab »

**Auto évaluation** (p.293–294)

1. Calculer a ∨ b : 1) a = 16, b = 84 ; 2) a = 111, b = 33300 ; 3) a = 50724, b = 36 ; 4) a = 2n² + 4n, b = n + 2 (n ∈ IN).
2. Calculer a ∨ b : 1) a = 2008, b = 3012 ; 2) a = 666, b = 999 ; 3) a = 18n – 18, b = 12n – 12 (n entier naturel non nul).
3. Plus petit entier naturel non nul n tel que le reste de n par 42 vaut 18 et le reste de n par 105 vaut 18.
4. Un phare émet entre minuit et six heures un feu rouge toutes les 25 secondes et un feu jaune toutes les 2 minutes ; les deux feux sont émis simultanément à minuit. À quelles heures y aura-t-il simultanément un feu rouge et un feu jaune de minuit à 1 heure ? (complément du lecteur : toutes les 600 s = 10 min.)
5. (p.294) Résoudre S : { a ∨ b = 36 ; a + b = 21 ; a ≤ b }, a et b entiers naturels. (complément du lecteur : (9, 12).)

(complément du lecteur, question 3 : le plus petit n non nul est 18 lui-même, car 18 = 42 × 0 + 18 = 105 × 0 + 18 ; le suivant est 210 + 18 = 228. Voir « Écarts ».)

### VI. Nombres premiers (p.294–296)

**Activités**

- **Act. prél. 1** (p.294) : 1) nombres premiers parmi 23 ; 9 ; 32 ; 97 ; 111 ; 5871 ; 1 ; 2007. 2) Liste des nombres premiers inférieurs à 50. Encart : « Un entier naturel, strictement supérieur à 1, non premier est appelé entier composé. »
- **Act. prél. 2** (p.294) : chaque proposition est incorrecte, le justifier par un contre exemple : 1) Tout nombre impair est premier. 2) Tout nombre premier est impair. 3) Si n est premier alors n + 1 est premier. 4) La somme de deux nombres premiers est un nombre premier. 5) La somme de deux nombres premiers est un nombre composé.
- **Act. prél. 3** (p.294) : 1) factoriser n² + 2n et déterminer n pour que n² + 2n soit premier. 2) Montrer que pour tout entier naturel n, n² + 2n + 1 n'est pas premier.
- **Act. déc. 4** « (Reconnaître si un entier donné est un nombre premier) » (p.294) : n entier naturel composé (n > 1), p le plus petit diviseur de n distinct de 1. 1) n = k.p, k ∈ IN : montrer que p ≤ k. 2) Déduire que p² ≤ n. 3) Montrer par l'absurde que p est premier.

> Encart (p.294) — « Pour examiner si un nombre est premier, il suffit de vérifier qu'il n'est divisible par aucun entier premier inférieur à sa racine carrée. »

  - *Exemple 1* : 247 est-il premier ? r est le reste de la division euclidienne de 247 par p. « On a r = 0 pour p = 13 . 247 est un nombre composé »

| p | 2 | 3 | 5 | 7 | 11 | 13 |
|---|---|---|---|---|---|---|
| r | 1 | 1 | 2 | 2 | 5 | 0 |

  - *Exemple 2* : 151 est-il premier ? « r ≠ 0 pour p = 2 , 3 , 5 , 7 , 11 ; le nombre premier qui suit 11 est 13 et on n a [sic, on a] 13 > √151 (= 12,2 ...) 151 est alors un nombre premier. »

| p | 2 | 3 | 5 | 7 | 11 |
|---|---|---|---|---|---|
| r | 1 | 1 | 1 | 4 | 8 |

- **Act. déc. 5** « (Trouver tous les nombres premiers inférieurs à un entier donné) » (p.295) : méthode du **crible d'Eratosthène** pour les nombres premiers inférieurs à 55 ; tableau des entiers de 2 à 55 (6 lignes de 9). 1) a. Encercler 2, puis barrer tous les multiples de 2 distincts de 2. b. Quel est le plus [sic, plus petit] entier naturel strictement supérieur à 2, non barré ? Pourquoi est-il premier ? c. Encercler cet entier et barrer tous ses multiples. 2) Expliquer pourquoi il suffit de barrer les multiples de 2, 3, 5 et 7. Donner la liste des nombres premiers inférieurs à 55.
- **Act. déc. 6** « (L'ensemble des nombres premiers est infini) » (p.295) : supposons qu'il existe seulement p₁ < p₂ < … < p_k nombres premiers ; n = p₁ × p₂ × … × p_k + 1. 1) Montrer par l'absurde que n n'est divisible par aucun des nombres p₁, …, p_k. Déduire que n est premier (activité 4). 2) Conclure.
- **Act. déc. 7** (p.295) : 1) décomposer 2625 et 4950 en produit de facteurs premiers. 2) En déduire 2625 ∧ 4950 et 2625 ∨ 4950. (complément du lecteur : 2625 = 3 × 5³ × 7, 4950 = 2 × 3² × 5² × 11 ; PGCD 75 ; PPCM 173250.)
- **Act. déc. 8** (p.295) : 1) p premier qui divise ab : montrer que si p ne divise pas a alors p divise b. 2) Tous les entiers naturels a et b tels que 3a = 128b.

**L'essentiel du cours** (p.295–296), verbatim :

> **Nombres premiers — Définition** (p.295) — « • Un entier naturel p supérieur ou égal à 2 est dit premier, si ses seuls diviseurs sont 1 et lui-même. • L'entier 1 n'est pas premier. • Un entier naturel n strictement supérieur à 1 et non premier est dit composé. »

> **Théorème 1** (p.295) — « Tout entier naturel composé n admet un diviseur premier p tel que p² ≤ n. »

> **Conséquence** (p.296) — « Un entier naturel n > 1 est composé si, et seulement si, il admet un diviseur premier inférieur ou égal à sa racine carrée. »

> **Théorème 2 (Théorème d'Euclide)** (p.296) — « L'ensemble des nombres premiers est infini. »

> **Théorème 3 (admis)** (p.296) — « Tout entier naturel n supérieur ou égal à 2 , se décompose en un produit fini de nombres premiers. Cette décomposition est unique à l'ordre des facteurs près. »

> **Théorème 4** (p.296) — « Soient a et b deux entiers naturels . Si un nombre premier p divise le produit ab, alors p divise a ou p divise b. »

**Auto évaluation** (p.296)

1. **QCM** : 1) Un seul est premier : 1700 ; 1091 ; 1953. 2) La décomposition en facteurs premiers de 24 × 36 × 42 est : 2 × 3 × 7 ; 2⁶ × 3⁴ × 7 × 11 ; 2⁶ × 34 × 7 [sic, 2⁶ × 3⁴ × 7]. 3) Un seul est divisible par 60 : 2 × 3² × 5 × 11 ; 2 × 3⁴ × 13 ; 2⁵ × 3² × 5⁴. (complément du lecteur : 1091 ; 2⁶ × 3⁴ × 7 ; 2⁵ × 3² × 5⁴.)
2. Montrer que 1907 est un nombre premier.
3. Tous les entiers naturels a et b tels que 31a – 31 = 13b – 13.

### Travaux pratiques (p.297–298)

- **TP1** (p.297) : 1) montrer que si d divise a et b alors pour tous entiers naturels α et β, d divise αa + βb et αa – βb (pour αa ≥ βb). 2) a = 5n + 7 et b = 3n + 4 : calculer 3a – 5b et en déduire que a et b sont premiers entre eux. 3) Montrer que pour tout n, 9n + 5 et 7n + 4 sont premiers entre eux. 4) Idem pour 9n + 5 et 3n + 2.
- **TP2 — Nombres de Fermat** (p.297) : Fₙ = 2^(2ⁿ) + 1, n ∈ IN. 1) a. Compléter le tableau pour n = 0, 1, 2, 3, 4 (F₀ = 3 donné). b. Prouver que Fₙ est impair. c. Vérifier que pour n ≤ 3, Fₙ est premier. 2) Montrer que Fₙ₊₁ = Fₙ² – 2Fₙ + 2. 3) En déduire par récurrence que Fₙ₊₁ = F₀F₁…Fₙ + 2. 4) En déduire que si n et m sont distincts alors Fₙ et Fₘ sont premiers entre eux. Encart : F₄ est premier ; Fermat pensait que tous les Fₙ étaient premiers, mais Euler a trouvé F₅ = 4 294 967 297 = 641 × 6 700 417.
- **TP3 — Cryptage** (p.297–298) : cryptage affine : chaque lettre a un rang x (de 0 à 25), on lui associe le reste y de la division euclidienne de ax + b par 26 ; crypter = remplacer la lettre de rang x par celle de rang y, décrypter = l'inverse.
  - 1) a = 3 et b = 5. a. Compléter le tableau. b. Crypter VIE, MATHEMATIQUES. c. Décrypter PRE, KNSDHDR. d. Montrer que si 0 ≤ x ≤ 25, 0 ≤ x' ≤ 25 et si 3x + 5 et 3x' + 5 ont le même reste par 26, alors x = x'. e. En déduire que deux lettres distinctes sont cryptées par deux lettres distinctes.

| En clair | A | B | C | … | Z |
|---|---|---|---|---|---|
| Rang x | 0 | 1 | 2 | | 25 |
| Rang y | 5 | 8 | 11 | | 2 |
| En crypté | F | I | L | | C |

  - 3) [sic, pas de 2)] a = 2 et b = 5 : donner un exemple de lettres distinctes qui ont le même cryptage.
  - 4) Montrer que deux lettres distinctes sont cryptées par deux lettres distinctes si et seulement si a et 26 sont premiers entre eux. a. a et 26 premiers entre eux : montrer que si 0 < x < 25 et 0 < x' < 25 [sic, ≤] et si ax + b et ax' + b ont le même reste par 26, alors x = x'. b. a et 26 non premiers entre eux, d = a ∧ 26 et 26 = dk : montrer que b et ak + b ont le même reste par 26 ; en déduire que si φ est la lettre de rang k alors A et φ sont cryptées par la même lettre. c. Conclure.
  - (complément du lecteur : PRE → MER, KNSDHDR → TUNISIE.)

### Avec l'outil informatique (p.299)

**1.** « Programme en Turbo Pascal permettant le calcul du PGCD de deux entiers », tel qu'imprimé :

```pascal
Program PGCD;
uses wincrt;
var a,b,r:integer;
begin
repeat
writeln('Entrez a, a = ');
readln(a);
writeln('Entrez b, b = ');
readln(b);
until (a>b) and (b>0);
r:= a MOD b;
Repeat;
if r<>0 then
begin
a:=b;
b:=r;
r:= a mod b;
end;
until r= 0;
Writeln ('PGCD(a,b)= ',b);
end
```

1) Sur quel résultat mathématique ce programme est-il basé ? 2) Le tester sur des exemples. 3) Le compléter pour qu'il calcule et affiche aussi PPCM(a, b).

**2. Autre méthode de calcul du PGCD** : avec a ∧ b = b ∧ (a – b) pour a > b (voir exercice n° 14), élaborer un programme de calcul du PGCD de deux naturels non nuls a et b.

**3. Polynôme d'Euler** : Pₙ = n² + n + 41, n ∈ IN. 1) Avec EXCEL, calculer Pₙ pour n ≤ 42. 2) Vérifier avec un programme ou un logiciel que Pₙ est premier pour tout n < 40 et pour n = 42, mais que P₄₀ et P₄₁ sont composés (« Vérifier d'ailleurs que P₄₀ = 41² »).

### Exercices et problèmes (p.300–303)

- **Ex. 1** (p.300) : n ∈ IN*, Sₙ = 1 + 3 + 5 + … + (2n – 1) ; montrer par récurrence que Sₙ = n².
- **Ex. 2** (p.300) : Sₙ = 1² + 2² + … + n² (n ∈ IN*) ; démontrer par récurrence que Sₙ = n(n + 1)(2n + 1)/6.
- **Ex. 3** (p.300) : Sₙ = 1 + 2 + … + n et Tₙ = 1³ + 2³ + … + n³ (n ∈ IN*). 1) Montrer par récurrence Sₙ = n(n + 1)/2. 2) Vérifier que T₁ = S₁², T₂ = S₂², T₃ = S₃². 3) Trouver par récurrence une expression simple de Tₙ. 4) Calculer n tel que Tₙ = 3025. (complément du lecteur : n = 10.)
- **Ex. 4** (p.300) : u₀ = 7 et uₙ₊₁ = (3/2)(uₙ – 2). 1) Calculer u₁, u₂, u₃. 2) Montrer que pour tout n ∈ IN, uₙ > 6.
- **Ex. 5** (p.300) : x₀ = 2 et xₙ₊₁ = 2xₙ – 3. 1) Calculer x₁, x₂, x₃. 2) Montrer par récurrence que xₙ = 3 – 2ⁿ.
- **Ex. 6** (p.300) : montrer par récurrence que 4ⁿ + 2 est divisible par 3 (remarquer que 4ⁿ⁺¹ + 2 = 4(4ⁿ + 2) – 6).
- **Ex. 7** (p.300) : dans la division de 82368941 par 253687, la calculatrice donne 324.687276… 1) Quotient entier ? 2) Reste, à l'aide d'une calculatrice ? 3) Écrire la division euclidienne de 9783421 par 17365. (complément du lecteur : 324, reste 174353 ; 9783421 = 17365 × 563 + 6926.)
- **Ex. 8** (p.300) : 1) montrer par récurrence que le reste de 10ⁿ par 9 est égal à 1. 2) En déduire le reste de 10ⁿ par 3.
- **Ex. 9** (p.301) : 1) par un arbre de choix, diviseurs de 36. 2) Couples (m, n) d'entiers naturels tels que mn = 36. 3) Couples (a, b) tels que (a – 3)(b + 5) = 36. 4) Couples (m, n) tels que mn = 180.
- **Ex. 10** (p.301) : entiers naturels n tels que : 1) n divise 2n² + 55 ; 2) 2n divise 2n² + 16 ; 3) n – 1 divise n + 17 (en remarquant que n + 17 = (n – 1) + 18).
- **Ex. 11** (p.301) : 1) vérifier que pour tout entier naturel n > 6, (n + 7)/(n – 6) = 1 + 13/(n – 6). 2) En déduire les entiers naturels n > 6 tels que (n + 7)/(n – 6) est un entier naturel.
- **Ex. 12** (p.301) : 1) a. par l'algorithme d'Euclide, 11088 ∧ 3780 ; b. forme irréductible de 11088/3780. 2) Forme irréductible de 24255/101871. (complément du lecteur : PGCD 252, 44/15 ; PGCD 4851, 5/21.)
- **Ex. 13** (p.301) : « Quel âge as-tu ? » L'an prochain l'âge de Mokhtar sera divisible par 2, dans deux ans par 3, dans trois ans par 4, dans quatre ans par 5. 1) Montrer que son âge l'année dernière était un multiple de 60. 2) Déterminer son âge sachant qu'il est né au 20ème siècle.
- **Ex. 14** (p.302) : a > b. 1) a. Montrer que d est un diviseur commun à a et b si et seulement si d est un diviseur commun à b et a – b. b. Déduire que a ∧ b = b ∧ (a – b). 2) Calculer rapidement : 36 ∧ 20 ; 78 ∧ 42 ; 315 ∧ 270 ; 2205 ∧ 1260 (rappel : si y divise x, alors x ∧ y = y).
- **Ex. 15** (p.302, « Introduction à l'arithmétique – Mahdi ABDELJAOUAD ») : l'algorithme d'Euclide appliqué à (a, b) donne les quotients successifs 14, 7 et 121. Déterminer a et b sachant que leur PGCD est 123. (complément du lecteur : b = 104304, a = 1475139.)
- **Ex. 16** (p.302) : entiers naturels a et b tels que : 1) 3(a – 2) = 2(b – 3) ; 2) 5a = 3(b + 10) ; 3) 22(a – 1) = 26(b – 3).
- **Ex. 17** (p.302) : montrer que : 1) a(a + 1)(a + 2) est divisible par 6 ; 2) a(7a + 1)(2a + 1) est divisible par 6.
- **Ex. 18** (p.302) : résoudre dans les entiers naturels : S : { a ∧ b = 14 ; a.b = 13720 } ; S' : { a ∧ b = 63 ; a ∨ b = 2646 } ; S'' : { a ∨ b = 60 ; a + b = 27 ; a ≥ b }. (complément du lecteur, à l'ordre près : S (14,980), (28,490), (70,196), (98,140) ; S' (63,2646), (126,1323), (189,882), (378,441) ; S'' (15,12).)
- **Ex. 19** (p.302) : 1) expliquer pourquoi tout entier s'écrit 6k, 6k+1, 6k+2, 6k+3, 6k+4 ou 6k+5, k ∈ IN. 2) Montrer que tous les nombres premiers sauf 2 et 3 sont de la forme 6k+1 ou 6k+5. 3) Exemples de nombres premiers de ces formes. 4) Exemples de nombres composés de ces formes.
- **Ex. 20** (p.303) : 1) crible d'Eratosthène, nombres premiers inférieurs à 100. 2) Deux nombres premiers a et b sont dits **jumeaux** si b = a + 2 : nombres premiers jumeaux inférieurs à 100. 3) Calculer 6k + 1 et 6k + 5 pour k ∈ {16, 17, 18, …, 33} (exercice n° 19) et en déduire qu'il existe deux couples de nombres premiers jumeaux compris entre 100 et 200 [sic, il y en a sept] (calculatrice ou Excel).
- **Ex. 21** (p.303) : 1) p = n² – 4n (n ≥ 4) : calculer n pour que p soit premier. 2) Montrer que pour tout n, p + 4 n'est pas premier.
- **Ex. 22** (p.303) : a = 1848, b = 6300. 1) Décomposer en facteurs premiers. 2) Déduire a ∧ b et a ∨ b. 3) Vérifier (a ∧ b) × (a ∨ b) = ab. (complément du lecteur : 1848 = 2³ × 3 × 7 × 11 ; 6300 = 2² × 3² × 5² × 7.)
- **Ex. 23** (p.303) : 1) a. Décomposer 9801 ; 57600 ; 105625. b. En déduire que chacun est un carré parfait (sa racine carrée est un entier). 2) a. Justifier que 151875 n'est pas un carré parfait. b. Plus petit entier naturel par lequel multiplier 151875 pour obtenir un carré parfait ? (complément du lecteur : 151875 = 3⁵ × 5⁴ ; 3.)
- **Ex. 24** (p.303) : p premier, a et b entiers naturels. 1) Si p divise b² alors p divise b. 2) Si p est un diviseur commun de a et de b² alors p divise a ∧ b. 3) En déduire que si a et b sont premiers entre eux alors a et b² aussi.
- **Ex. 25** (p.303) : 1) si a et b sont premiers entre eux, alors ab et a + b aussi. 2) Montrer que PGCD(a, b) = PGCD(a + b, PPCM(a, b)). 3) Trouver deux entiers naturels dont la somme est 168 et le PPCM 640. (complément du lecteur : 40 et 128.)

### Mathématiques et culture (p.304)

Cryptographie à clé publique, système R.S.A. (Rivest, Shamir, Adleman) : n = pq avec p et q premiers distincts très grands (n a plus de 200 chiffres dans la réalité) ; clé publique (n, e), clé privée d ; coder P : reste C de Pᵉ par n ; décoder C : reste de Cᵈ par n, égal à P. Carl Friedrich Gauss (1777–1855), enfant prodige : anecdote de la somme des nombres de 1 à 100, 50 × 101 = 5050.

### Vocabulaire et notations officiels

- Termes : raisonnement par récurrence, propriété Pₙ, conjecturer ; divisible par, diviseur, multiple ; division euclidienne, dividende, diviseur, quotient, reste ; plus grand commun diviseur, algorithme d'Euclide, dernier reste non nul ; entiers premiers entre eux, « a est premier avec b », lemme de Gauss, fraction irréductible ; plus petit commun multiple ; nombre premier, entier composé, crible d'Eratosthène, décomposition en produit de facteurs premiers, nombres premiers jumeaux, carré parfait.
- Notations : PGCD(a, b) = a ∧ b ; PPCM(a, b) = a ∨ b. **Mêmes signes que « et » / « ou » du chapitre 11.** Ensembles IN, IN* ; Pₙ, P_k.
- « d divise a » est toujours écrit en toutes lettres (pas de symbole d | a).
- Le manuel ne nomme pas les étapes « initialisation » et « hérédité ».

### Bornes de scope

- ✅ **INCLUS** : récurrence (théorème admis, départ à un rang k quelconque) ; divisibilité dans **IN** et propriétés ; division euclidienne ; PGCD par l'algorithme d'Euclide ; ka ∧ kb ; entiers premiers entre eux, lemme de Gauss, équations du type 4a = 3b ; systèmes somme/produit/PGCD/PPCM ; PPCM et (a ∧ b)(a ∨ b) = ab ; nombres premiers, test par la racine carrée, crible, infinité, décomposition (admise), « p divise ab ⇒ p divise a ou b ».
- ⛔ **ABSENT du manuel entier** (grep) : congruences arithmétiques et notation « ≡ » (« modulo » n'apparaît que p.196–197, pour les angles), théorème ou identité de Bézout, petit théorème de Fermat, formule du nombre de diviseurs.
- ⛔ **ABSENT du chapitre** : divisibilité dans Z (tout est posé dans les entiers naturels) ; équation ax + by = c avec second membre général ; règle écrite du PGCD/PPCM par exposants (pratiquée en activité 7 p.295 et exercice 22, jamais énoncée).
- Le raisonnement par l'absurde est **utilisé** (p.284, 294, 295) sans être défini.
- La récurrence sert aussi au chapitre 1 (p.22–24) et au chapitre 14 (p.329, 336, 338).

### Écarts constatés

- **p.303, ex. 20.3 — erreur mathématique** : « il existe deux couples de nombres premiers jumeaux compris entre 100 et 200 » ; il y en a **sept** : (101,103), (107,109), (137,139), (149,151), (179,181), (191,193), (197,199).
- **p.304, RSA — erreur mathématique** : « les produits ed et (p-1)(q-1) soient premiers entre eux » ne suffit pas ; il faut que le reste de ed par (p – 1)(q – 1) soit 1.
- **p.296, QCM 1.2** (vérifié au zoom) : « 2⁶ x 34 x 7 » [sic, 2⁶ × 3⁴ × 7] ; telle qu'imprimée, aucune réponse n'est exacte.
- **p.288, act. 3** : « 0 ≤ r < q » [sic, 0 ≤ r < b].
- **p.293, auto évaluation 3** : « le plus petit entier naturel non nul » est 18 (quotients nuls) ; l'intention est sans doute 228 = 42 ∨ 105 + 18, il faudrait « strictement supérieur à 18 » ou « à 105 ».
- p.294, encart : « aucun entier premier inférieur à sa racine carrée » ; il faut « inférieur ou égal » (cas des carrés 25, 49, …), comme l'écrit la conséquence p.296.
- p.293, définition du PPCM : « tout multiple de a et b est supérieur ou égal à m » ; il faut « multiple commun non nul » (0 est multiple de tout entier). Les propriétés ne rappellent pas « non nuls ».
- p.289 et 293 : « pour tout entier naturel k » ; k doit être non nul (dit p.289 act. 5 et p.292 act. 5).
- p.293, auto évaluation 1.4 et 2.3 : cas a = 0 non exclus (n = 0, puis n = 1).
- p.287, auto évaluation 4.2 : « n divise 12 – 3n » ; dans IN il faut n ≤ 4, d'où {1, 2, 3, 4} (complément du lecteur) ; dans les entiers relatifs, on ajouterait 6 et 12.
- p.290, act. 1.2 : « b = 1100 et b = 147 » [sic, a = 1100].
- p.295 : « appelé méthode » [sic, appelée] ; « le plus entier naturel » [sic, le plus petit] ; « barrer tous ses multiples » [distincts de lui] ; « inférieurs à 55 » alors que le tableau contient 55.
- p.295, act. 6 : « Déduire que n est premier » n'est valable que sous l'hypothèse absurde de la liste finie.
- p.297 : « n ∈ N » [IN partout ailleurs]. p.298 : question 2) absente (1, 3, 4) ; « entres eux » [sic] ; « 0 < x < 25 » [sic, 0 ≤ x ≤ 25].
- p.299 : programme terminé par « end » sans point ; « Repeat; » avec un point-virgule superflu.
- p.304 : « cryptogrphie » [sic].
- Aucun passage illisible.

### Notions du chapitre

1. Raisonnement par récurrence (p.284–285)
2. Divisibilité et ses propriétés dans IN (p.286–288)
3. Division euclidienne (p.286–288)
4. PGCD et algorithme d'Euclide (p.288–290)
5. Entiers premiers entre eux, lemme de Gauss, fractions irréductibles, systèmes (p.290–291)
6. PPCM et relation avec le PGCD (p.292–294)
7. Nombres premiers : reconnaissance, crible, infinité (p.294–296)
8. Décomposition en facteurs premiers et applications (p.295–296, 303)

---

## 2.13 Chapitre 13 — Systèmes de numération (manuel 222371, p.305–319)

**Convention de transcription** : le manuel écrit un nombre en base a sous une barre, la base en lettres et en exposant à droite de la barre. Ici, « (2637)^huit » transcrit 2637 surmonté d'une barre avec l'exposant « huit » ; « (1234)‾ » transcrit une barre **sans** indication de base.

**Plan du chapitre** (p.305 : I. Système de numération de base a · II. Conversion d'une base à une autre · III. Addition et multiplication d'entiers écrits dans le même système de numération)

- **I. Système de numération** (p.306–308) : Activités de découverte 1–4 (p.306) · L'essentiel du cours (p.307) · Auto évaluation 1–2 (p.308).
- **II. Conversion d'une base à une autre** (p.308–310) : Activités de découverte 1–8 en six sous-parties : 1) d'une base quelconque à la base décimale ; 2) de la base décimale à une base quelconque ; 3) binaire → octale ; 4) binaire → hexadécimale ; 5) octale → binaire ; 6) hexadécimale → binaire · Auto évaluation 1–5 (p.310). **Pas de rubrique « L'essentiel du cours »** : les méthodes sont dans les activités.
- **III. Addition et multiplication dans un système de numération de base a** (p.311–313) : Activités de découverte 1–2 (p.311) · L'essentiel du cours (tables, p.312–313) · Auto évaluation 1–3 (p.313).
- **Travaux pratiques** TP1–TP2 (p.314–315) · **Avec l'outil informatique** 1–2 (p.316) · **Exercices et problèmes** 1–11 (p.317–318) · **Mathématiques et culture** (p.319).

### Prérequis et activités préliminaires

Aucune activité préliminaire. Prérequis mobilisés : division euclidienne (chapitre 12), puissances, écriture décimale.

### I. Système de numération (p.306–308)

**Activités de découverte** (p.306)

- **Act. 1 — Développement d'un entier naturel suivant les puissances d'un entier a** : 1) x = 1439, vérifier que x = 1×10³ + 4×10² + 3×10 + 9. 2) Écrire x = a₃8³ + a₂8² + a₁8 + a₀ avec a₀, a₁, a₂, a₃ entiers compris entre 0 et 7, par les divisions euclidiennes successives x = 8q₀ + r₀ avec 0 ≤ r₀ < 8 ; q₀ = 8q₁ + r₁ avec 0 ≤ r₁ < 8 ; q₁ = 8q₂ + r₂ avec 0 ≤ r₂ < 8. 3) Remarquer que q₂ < 8 et vérifier x = 2×8³ + 6×8² + 3×8 + 7.
  - Encart : « L'expression x = 2x8³ + 6x8² + 3x8 + 7 s'appelle développement de l'entier x suivant les puissances de 8. De façon analogue à l'écriture décimale de x = 1439 on peut représenter x sous la forme x = (2637)^huit et on l'appelle écriture de l'entier x **en base huit**. »
- **Act. 2** : développement suivant les puissances de 10 : 1) x = 91580 ; 2) x = 60000 ; 3) x = 2007 ; 4) x = 2007².
- **Act. 3** : x = 231. 1) Trouver a, b et c strictement inférieurs à 8 tels que x = a×8² + b×8 + c. 2) Développements de 8, 8², a, b et c suivant les puissances de 2. 3) Déduire celui de x suivant les puissances de 2. 4) Représenter x en base huit puis en base deux. (complément du lecteur : 347 en base huit, 11100111 en base deux.)
- **Act. 4** : 1) division euclidienne de 35 par 16. 2) Déduire le développement de 35² suivant les puissances de 16. (complément du lecteur : 35² = 1225 = 4×16² + 12×16 + 9.)

**L'essentiel du cours** (p.307), verbatim :

> **Développement d'un entier suivant les puissances d'un entier a** — « Soit a un entier naturel supérieur ou égal à 2, on admet que pour tout entier naturel non nul x, il existe un unique entier naturel n et des uniques entiers naturels x₀ , x₁ ,… , xₙ tels que l'on ait : x = xₙaⁿ + xₙ₋₁aⁿ⁻¹ + … + x₁a + x₀ avec 0 ≤ xᵢ < a pour tout i ∈ {0,1,..., n} et xₙ ≠ 0. L'expression xₙaⁿ + xₙ₋₁aⁿ⁻¹ + … + x₁a + x₀ s'appelle développement de l'entier x suivant les puissances de a. »

> **Système de numération** — « Soit x = xₙaⁿ + xₙ₋₁aⁿ⁻¹ + … + x₁a + x₀ le développement de l'entier x suivant les puissances de a . Si l'on prend comme chiffres les a entiers naturels 0, 1, … , a-1, alors on convient de représenter x par l'écriture (xₙxₙ₋₁…x₁x₀)^a . Cette expression s'appelle écriture de x dans le système de numération de base a. (on peut noter x par (xₙxₙ₋₁…x₁x₀)‾ ou tout simplement xₙxₙ₋₁…x₁x₀ si aucune confusion n'est à craindre) »

> « • Pour **a = dix** on obtient le système utilisé couramment qu'on appelle système décimal , les chiffres utilisés sont : 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 • Pour **a = deux** on obtient le système de base deux, appelé système binaire. Les chiffres utilisés sont : 0 et 1 • Pour **a = huit** on obtient le système de base huit appelé aussi système octal. les chiffres utilisés sont : 0 , 1 , 2 , 3 , 4, 5 , 6, 7 • Si la base a est supérieure à dix , il faut introduire d'autre [sic] symboles. Par exemple pour **a = seize** , on obtient le système appelé hexadécimal , les chiffres utilisés sont : 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E , F »

| Chiffres (Système hexadécimal) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ecriture décimale | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |

**Auto évaluation** (p.308)

1. a entier naturel supérieur ou égal à 2. 1) a. Vérifier que a = (10)^a ; a² = (100)^a ; a³ = (1000)^a. b. n entier naturel non nul : écrire aⁿ dans le système de base a. 2) On suppose a > 2. Écrire en base a : 2a ; 2(a + 1) ; a³ + a ; (a² + 1)(a³ + a). (complément du lecteur : 20 ; 22 ; 1010 ; 102010.)
2. 1) Par des divisions euclidiennes successives, développement de 1000 suivant : a. les puissances de 8 ; b. les puissances de 16. 2) Déduire les écritures de 1000 en base huit et en base seize. (complément du lecteur : 1750 ; 3E8.)

### II. Conversion d'une base à une autre (p.308–310)

**Activités de découverte**

*1) D'une base quelconque à la base décimale* (p.308)

- **Act. 1** : x = (1076)^huit. 1) Développement de x suivant les puissances de 8. 2) Déduire l'écriture décimale de x. (complément du lecteur : 574.)
- **Act. 2** : écrire en base décimale : a. x = (101101)^deux ; b. y = (2A7E)^seize. (complément du lecteur : 45 ; 10878.)

*2) De la base décimale à une base quelconque* (p.308–309)

- **Act. 3** : x = 2109 (écriture décimale). 1) Divisions successives x = 8q₀ + r₀ ; q₀ = 8q₁ + r₁ ; q₁ = 8q₂ + r₂ avec q₂ < 8. 2) Développement de x suivant les puissances de 8 et déduire que x = (q₂r₂r₁r₀)^huit. (complément du lecteur : 4075.)
  - Encart « Disposition pratique » (p.309) : divisions par 8 en escalier (2109 | 8, reste r₀, quotient q₀ ; q₀ | 8, reste r₁, quotient q₁ ; q₁ | 8, reste r₂, quotient q₂, avec q₂ < 8), flèche remontant du dernier quotient vers r₀ : « On part ensuite du sens inverse x = (q₂r₂r₁r₀)^huit ».
- **Act. 4** (p.309) : 93 et 6780 sont écrits en base décimale. 1) 93 en base huit. 2) 93 en base deux. 3) 6780 en base seize. (complément du lecteur : 135 ; 1011101 ; 1A7C.)

*3) De la base binaire à la base octale* (p.309)

- **Act. 5** : x = (10011101)^deux. 1) Écrire x en base décimale. 2) Déduire l'écriture de x en base huit.

> Encart (p.309) — « Pour passer de la base binaire à la base huit, on peut procéder directement de la manière suivante : • On découpe les chiffres de x en bloc de trois chiffres à partir de la droite (le dernier bloc à gauche contient 1, 2 ou 3 chiffres) • On convertit en base décimale les nombres formés par ces blocs écrits en base deux, on obtient alors des chiffres entre **0** (bloc **000**) et 7 (bloc **111**) ), qui correspondent aux chiffres utilisés en base huit) »

  (Exemple en marge : 10 | 011 | 101 → 2 | 3 | 5 ; x = (235)^huit.)

*4) De la base binaire à la base hexadécimale* (p.309)

- **Act. 6** : convertir x = (110110101)^deux en base seize : « On procède alors directement, de façon analogue à l'activité 5 mais avec des blocs de quatre chiffres ». Compléter 1 | 1011 | 0101 → … | … | … ; x = (………)^seize. (complément du lecteur : 1B5.)

*5) De la base octale à la base binaire* (p.310)

- **Act. 7** : convertir x = (265)^huit en base binaire : « Chaque chiffre est éclaté en bloc de trois chiffres et écrit en base binaire (l'écriture de zéro à gauche est inutile) ». Compléter 2 | 6 | 5 → … | … | 101. (complément du lecteur : 10110101.)

*6) De la base hexadécimale à la base binaire* (p.310)

- **Act. 8** : convertir x = (3B8)^seize en base binaire : « Chaque chiffre est éclaté, cette fois en bloc de quatre chiffres et écrit en base binaire (l'écriture de zéro à gauche est inutile) ». Compléter 3 | B | 8 → … | … | 1000. (complément du lecteur : 1110111000.)

**Auto évaluation** (p.310)

1. Écrire en base dix : a. x = (175)^huit ; b. y = (111101)^deux ; c. z = (2AE)^seize. (complément du lecteur : 125 ; 61 ; 686.)
2. Écrire en base seize, puis huit, puis deux : a. x = 29 ; b. y = 108 (écritures décimales). (complément du lecteur : 1D, 35, 11101 ; 6C, 154, 1101100.)
3. Écrire en base huit puis en base seize : a. x = (1110101)^deux ; b. y = (1001110100)^deux. (complément du lecteur : 165, 75 ; 1164, 274.)
4. x = (4016)^huit. a. Écriture binaire. b. En déduire l'écriture hexadécimale. (complément du lecteur : 100000001110 ; 80E.)
5. x = (29AF)^seize. a. Écriture binaire. b. En déduire l'écriture en base huit. (complément du lecteur : 10100110101111 ; 24657.)

### III. Addition et multiplication dans un système de numération de base a (p.311–313)

**Activités de découverte** (p.311)

- **Act. 1** : x = (1745)^huit et y = (162)^huit ; écrire x + y en base huit. 1) Compléter la table d'addition en base huit (colonnes 0, 1, 2 données, et 7 + 7 = 16). 2) « L'addition en base a se fait avec les mêmes règles qu'en décimale : on commence à additionner les chiffres de droite, lorsque la somme des chiffres est supérieure ou égale à a on a une retenue qu'on reporte sur le chiffre suivant… » Compléter 1745 + 162 = …27 (retenue 1 imprimée au-dessus du 7). 3) Convertir x et y en base décimale et vérifier. (complément du lecteur : 2127.)
- **Act. 2** : 1) dresser la table de multiplication en base huit. 2) « La multiplication en base a se fait avec les mêmes règles qu'en décimale » ; compléter 5034 × 76 en base huit (première ligne partielle donnée : 36250). 3) Convertir en base décimale et vérifier. (complément du lecteur : 471310.)

**L'essentiel du cours** (p.312–313) — « Tables d'addition et de multiplication dans une base a » (seule la moitié inférieure est remplie dans le manuel, sauf en binaire) :

*Base binaire*

| + | 0 | 1 |
|---|---|---|
| 0 | 0 | 1 |
| 1 | 1 | 10 |

| × | 0 | 1 |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 0 | 1 |

*Base huit — addition*

| + | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | | | | | | | |
| 1 | 1 | 2 | | | | | | |
| 2 | 2 | 3 | 4 | | | | | |
| 3 | 3 | 4 | 5 | 6 | | | | |
| 4 | 4 | 5 | 6 | 7 | 10 | | | |
| 5 | 5 | 6 | 7 | 10 | 11 | 12 | | |
| 6 | 6 | 7 | 10 | 11 | 12 | 13 | 14 | |
| 7 | 7 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |

*Base huit — multiplication*

| × | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | | | | | | | |
| 1 | 0 | 1 | | | | | | |
| 2 | 0 | 2 | 4 | | | | | |
| 3 | 0 | 3 | 6 | 11 | | | | |
| 4 | 0 | 4 | 10 | 14 | 20 | | | |
| 5 | 0 | 5 | 12 | 17 | 24 | 31 | | |
| 6 | 0 | 6 | 14 | 22 | 30 | 36 | 44 | |
| 7 | 0 | 7 | 16 | 25 | 34 | 43 | 52 | 61 |

*Base hexadécimale — addition* (p.312)

| + | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 1 | 1 | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2 | 2 | 3 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 3 | 3 | 4 | 5 | 6 |  |  |  |  |  |  |  |  |  |  |  |  |
| 4 | 4 | 5 | 6 | 7 | 8 |  |  |  |  |  |  |  |  |  |  |  |
| 5 | 5 | 6 | 7 | 8 | 9 | A |  |  |  |  |  |  |  |  |  |  |
| 6 | 6 | 7 | 8 | 9 | A | B | C |  |  |  |  |  |  |  |  |  |
| 7 | 7 | 8 | 9 | A | B | C | D | E |  |  |  |  |  |  |  |  |
| 8 | 8 | 9 | A | B | C | D | E | F | 10 |  |  |  |  |  |  |  |
| 9 | 9 | A | B | C | D | E | F | 10 | 11 | 12 |  |  |  |  |  |  |
| A | A | B | C | D | E | F | 10 | 11 | 12 | 13 | 14 |  |  |  |  |  |
| B | B | C | D | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 |  |  |  |  |
| C | C | D | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |  |  |  |
| D | D | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 1A |  |  |
| E | E | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 1A | 1B | 1C |  |
| F | F | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 1A | 1B | 1C | 1D | 1E |

*Base hexadécimale — multiplication* (p.313)

| × | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 1 | 0 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2 | 0 | 2 | 4 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 3 | 0 | 3 | 6 | 9 |  |  |  |  |  |  |  |  |  |  |  |  |
| 4 | 0 | 4 | 8 | C | 10 |  |  |  |  |  |  |  |  |  |  |  |
| 5 | 0 | 5 | A | F | 14 | 19 |  |  |  |  |  |  |  |  |  |  |
| 6 | 0 | 6 | C | 12 | 18 | 1E | 24 |  |  |  |  |  |  |  |  |  |
| 7 | 0 | 7 | E | 15 | 1C | 23 | 2A | 31 |  |  |  |  |  |  |  |  |
| 8 | 0 | 8 | 10 | 18 | 20 | 28 | 30 | 38 | 40 |  |  |  |  |  |  |  |
| 9 | 0 | 9 | 12 | 1B | 24 | 2D | 36 | 3F | 48 | 51 |  |  |  |  |  |  |
| A | 0 | A | 14 | 1E | 28 | 32 | 3C | 46 | 50 | 5A | 64 |  |  |  |  |  |
| B | 0 | B | 16 | 21 | 2C | 37 | 42 | 4D | 58 | 63 | 6E | 79 |  |  |  |  |
| C | 0 | C | 18 | 24 | 30 | 3C | 48 | 54 | 60 | 6C | 78 | 84 | 90 |  |  |  |
| D | 0 | D | 1A | 27 | 34 | 41 | 4E | 5B | 68 | 75 | 82 | 8F | 9C | A9 |  |  |
| E | 0 | E | 1C | 2A | 38 | 46 | 54 | 62 | 70 | 7E | 8C | 9A | A8 | B6 | C4 |  |
| F | 0 | F | 1E | 2D | 4C [sic, 3C] | 4B | 5A | 69 | 78 | 87 | 96 | A5 | B4 | C3 | D2 | E1 |

> **N.B** (p.313) — « • l'addition et la multiplication sont commutatives il suffit alors de remplir la moitié de chaque table. • Il ne s'agit pas d'apprendre ces tables, on pourrait seulement les utiliser pour faire des opérations de calcul. »

**Auto évaluation** (p.313) — nombres imprimés sous barre, sans exposant de base

1. En base binaire : a. 1101 + 1110 ; b. 110101 × 101. (complément du lecteur : 11011 ; 100001001.)
2. En base huit : a. 10725 + 5463 ; b. 3514 × 63. (complément du lecteur : 16410 ; 272044.)
3. En base seize : a. 18FA5 + 902B ; b. AAA × BB. (complément du lecteur : 21FD0 ; 7CA2E.)

### Travaux pratiques (p.314–315)

- **TP1** (p.314) : 1) prouver qu'un entier n compris entre 1 et 63 s'écrit en base binaire avec six chiffres au plus. 2) Classer ces entiers en six catégories : (1) le premier chiffre à partir de la droite vaut 1 : 1 ; 11 ; 101 ; … ; 1111 ; (2) le deuxième vaut 1 : 10 ; 11 ; 110 ; … ; 1111 ; (3) le troisième vaut 1 : 100 ; 101 ; 110 ; … ; 1111 ; (4) le quatrième ; (5) le cinquième ; (6) le sixième. 3) *(Devinez le nombre)* L'ordinateur a choisi un nombre entre 1 et 63 qui se trouve uniquement sur les cartes en jaune (1, 3, 5 et 6). Quel est ce nombre ? 4) Élaborer un jeu analogue avec n compris entre 1 et 127 (sept cartes).
  - Six cartes de 32 nombres ; la carte k contient les entiers de 1 à 63 dont le k-ième chiffre binaire à partir de la droite vaut 1. Carte 1 : les impairs 1, 3, 5, …, 63. Carte 2 : 2, 3, 6, 7, 10, 11, 14, 15, 18, 19, …, 62, 63. Carte 3 : 4 à 7, 12 à 15, 20 à 23, 28 à 31, 36 à 39, 44 à 47, 52 à 55, 60 à 63. Carte 4 : 8 à 15, 24 à 31, 40 à 47, 56 à 63. Carte 5 : 16 à 31, 48 à 63. Carte 6 : 32 à 63.
  - (complément du lecteur : 1 + 4 + 16 + 32 = 53.)
- **TP2** (p.315) : 1) compléter le tableau « Ecriture hexadécimale » 0 à F / « Ecriture binaire » (donnés : 0 → 0, 1 → 1, 2 → 10, 3 → 101 [sic, 11]). 2) « Les bits sont groupés par paquets de huit (octets). » Le plus petit octet est 00000000 (0), le plus grand 11111111 (255, FF en hexadécimal), soit 256 valeurs. Donner la représentation hexadécimale de : 10101101 ; 01101001 ; 00111100 ; 10111000 ; 00001110 ; 11110000. (complément du lecteur : AD ; 69 ; 3C ; B8 ; 0E ; F0.)

### Avec l'outil informatique (p.316)

- **1.** 1) Programme de conversion de l'écriture décimale d'un nombre d'au plus trois chiffres en écriture binaire. 2) Programme de conversion de l'écriture binaire d'un nombre d'au plus 10 chiffres en écriture décimale.
- **2. Le code ASCII** : rappel : « American Standard Code for Information Interchange » ; chaque caractère a un équivalent numérique ; code de base sur 7 bits (128 caractères, de 0 à 127), sans caractères accentués ; code ASCII étendu à 8 bits (un octet), valeurs 0 à 255. Programme affichant le code ASCII en binaire d'un caractère, tel qu'imprimé :

```pascal
Program Lecture_caractere;
uses wincrt;
Var c: char;
    q,i:integer;
    T:array[1..8]of integer;
Begin
Write('Entrez le caractère: c = ');
Readln(c);
q:=ORD(c);
i:=0;
Repeat
i:=i+1;
T[i]:=q MOD 2;
q:=q DIV 2;
Until q= 0;
Write('Le compilateur transforme le caractère ',c, ' sous la forme: ');
for i:=8 downto 1 do
write(t[i]);
End.
```

### Exercices et problèmes (p.317–318)

- **Ex. 1** (p.317) : a > 2 ; écrire en base a : 1) x = a + 1 ; y = a² + 1 ; z = a² + a ; t = a² + a + 1. 2) m = (a + 1)² ; n = a(a + 1)² ; p = (a² + 1)² ; q = (a² + 1)²(a + 1). (complément du lecteur : 11, 101, 110, 111 ; 121, 1210, 10201, 112211.)
- **Ex. 2** (p.317) : α le chiffre représentant a – 1 ; écrire en base a et en fonction de α : x = a² + a – 1 ; y = a² – a + 1 ; z = a² – a ; t = a² – 1. (complément du lecteur : 10α ; α1 ; α0 ; αα.)
- **Ex. 3** (p.317) : en base b, n s'écrit (1234)‾ et 2n s'écrit (2470)‾. 1) Valeurs de b et n en base dix. 2) Expressions en base b de 3n et 4n. (complément du lecteur : b = 8, n = 668 ; 3724 et 5160.)
- **Ex. 4** (p.317) : x, y, z entiers naturels, x > 3 ; y et z s'écrivent en base x : y = (131)‾ et z = (101)‾. 1) Exprimer en base x le produit x.y.z. 2) x + y + z = 50 dans le système décimal : déterminer en décimal x et xyz. (complément du lecteur : 132310 ; x = 4, y = 29, z = 17, xyz = 1972.)
- **Ex. 5** (p.317) : 1) entiers naturels a et b tels que 3a = 5b. [2) non numéroté] Trouver l'ensemble des nombres de deux chiffres qui s'écrivent (xy)‾ dans le système décimal et (yx)‾ dans le système hexadécimal. (complément du lecteur : 53 seul.)
- **Ex. 6** (p.317) : 1) a > 3 ; montrer que chacun des nombres écrits en base a est une puissance d'un entier, d'exposant supérieur ou égal à 2 : a. (121)‾ ; b. (1331)‾. 2) a > 6 : écrire (a + 1)⁴ en base a. 3) n = (17)⁴ en décimal : dans quel système s'écrit-il (14641)‾ ? (utiliser 2)) (complément du lecteur : base seize.)
- **Ex. 7** (p.318) : n s'écrit 1101010011 en binaire. 1) n en octal puis en hexadécimal. 2) 2n : a. en binaire ; b. en octal ; c. en hexadécimal. (complément du lecteur : 1523, 353 ; 11010100110, 3246, 6A6.)
- **Ex. 8** (p.318) : 1) en quelle base a la multiplication (11)^a × (44)^a = (504)^a est-elle valable ? 2) Avec cette valeur de a, effectuer (712)^a × (53)^a. (complément du lecteur : a = 8 ; 46356.)
- **Ex. 9** (p.318) : a s'écrit (3241)‾ en base huit. 1) Écriture binaire de a. 2) a² de deux manières : a. en base huit puis conversion en binaire ; b. directement en binaire. (complément du lecteur : a = 11010100001 ; a² = 12770501 en base huit.)
- **Ex. 10** (p.318) : en base seize, calculer : 1) (42A3C)‾ + (E14B)‾ ; 2) (F283A)‾ – (17B14)‾ ; 3) (3A5)‾ × (42)‾. (complément du lecteur : 50B87 ; DAD26 ; F08A.)
- **Ex. 11** (p.318) : base a. 1) Montrer que (10101)‾ est divisible par (111)‾ : a. (1ère manière) α = a – 1, effectuer en base a la multiplication 111 × α1, conclure ; b. (2ème manière) calculer (1 + a + a²)(1 – a + a²), déduire le résultat. 2) Montrer que (100010001)‾ est divisible par (10101)‾.

### Mathématiques et culture (p.319)

« L'homme compte sur ses doigts, l'ordinateur compte sur ses bits » : système décimal humain, système binaire de l'ordinateur (deux états). Claude Shannon (mathématicien américain né en 1916) montre à la fin des années 30 que des contacteurs (1 fermé, 0 ouvert) permettent d'effectuer des opérations. Autres bases citées : binaire (2), quinaire (5, Mayas), duodécimale (12, système monétaire anglo-saxon, heures), hexadécimale (16), vicésimale (20, Mayas), sexagésimale (60, Sumériens, minutes et secondes).

### Vocabulaire et notations officiels

- Termes : développement d'un entier suivant les puissances de a ; chiffres ; écriture de x dans le système de numération de base a ; « en base huit » ; système décimal, binaire, octal, hexadécimal ; divisions euclidiennes successives ; « disposition pratique » ; bloc de trois / quatre chiffres, « chaque chiffre est éclaté » ; table d'addition, table de multiplication ; retenue ; bit, octet ; code ASCII.
- Notation : barre au-dessus des chiffres, base **en lettres** et en exposant (deux, huit, seize) ou lettre a ; barre seule, ou rien, si aucune confusion n'est à craindre. Jamais la notation indicée 101₂ ni (101)₂.
- α désigne le chiffre a – 1 (exercices 2 et 11).

### Bornes de scope

- ✅ **INCLUS** : développement et écriture en base a ≥ 2 (existence et unicité admises) ; bases dix, deux, huit, seize et base a littérale ; conversion base quelconque → dix (développement), dix → base quelconque (divisions successives), deux ↔ huit (blocs de 3), deux ↔ seize (blocs de 4), donc huit ↔ seize par le binaire ; addition et multiplication en bases deux, huit, seize ; équations sur la base.
- Soustraction : **un seul calcul**, en base seize (exercice 10.2), sans méthode de cours.
- ⛔ **ABSENT du manuel** (grep et images) : complément à deux et entiers négatifs, nombres à virgule en base a, méthode de Horner, notation indicée ; division posée en base a (absente du chapitre).

### Écarts constatés

- **p.313, table × hexadécimale — erreur** : F × 4 = « 4C » [sic, **3C**]. Toutes les autres cases des tables hexadécimales, p.312 et 313, ont été recalculées par programme : exactes.
- **p.315, TP2 — erreur** : 3 → « 101 » en binaire [sic, **11**].
- p.314, TP1 2) : les listes s'arrêtent à « 1111 » ; pour les entiers jusqu'à 63 le dernier est 111111.
- p.306 : titre de la partie I « Système de numération » (page de garde : « … de base a ») ; partie III titrée autrement que sur la page de garde.
- p.307 : « des uniques entiers naturels », « d'autre symboles » [sic]. p.308 : « r2 » sans indice.
- p.309 : parenthèse fermante en trop dans l'encart ; « On part ensuite du sens inverse » [sic, dans le].
- p.311 : « table d'addition suivant » [sic, suivante] ; « qu'en décimale » [sic, qu'en base décimale].
- p.317, ex. 4 : les données y = (131)‾ et z = (101)‾ sont imprimées au bout de la question 1) au lieu de suivre « sous la forme : ». Ex. 5 : la question 2) n'a pas de numéro.
- p.319 : le système monétaire britannique en base 12 et 20 a duré jusqu'en 1971 et non 1960 (savoir du lecteur) ; « ont et sont toujours utilisées » [sic].
- Aucun passage illisible.

### Notions du chapitre

1. Développement d'un entier suivant les puissances de a (p.306–307)
2. Écriture en base a ; systèmes décimal, binaire, octal, hexadécimal (p.307–308)
3. Conversion d'une base quelconque vers la base décimale (p.308)
4. Conversion de la base décimale vers une base quelconque, divisions successives (p.308–309)
5. Passages binaire ↔ octal et binaire ↔ hexadécimal par blocs (p.309–310)
6. Addition en base a, tables, retenues (p.311–313)
7. Multiplication en base a (p.311–313)
8. Problèmes sur la base inconnue ou littérale (p.308, 317–318)

---

## 2.14 Chapitre 14 — Dénombrement (manuel 222371, p.320–338)

**Convention de transcription** : le manuel écrit A et C avec n en indice et p en exposant (l'un au-dessus de l'autre). Ici : Aₙᵖ, Cₙᵖ, ou A_n^p, C_n^p quand les indices sont des nombres (C_149^1 = « C, 149 en indice, 1 en exposant »).

**Plan du chapitre** (p.320 : I. Principes de dénombrement, nombre d'applications · II. Permutation, arrangement · III. Combinaison · IV. Binôme de Newton)

- **I. Principes de dénombrement, nombre d'applications** (p.321–323) : Activités préliminaires 1–3 (p.321) et de découverte 4–6 (p.322) · L'essentiel du cours (p.322–323) · Auto évaluation 1–4 (p.323).
- **II. Permutations, arrangements** (p.323–325) : trois activités sans bandeau de rubrique, la troisième non numérotée (p.323–324) · L'essentiel du cours (p.324–325) · Auto évaluation 1–4 (p.325).
- **III. Combinaison** (p.325–328) : Activités de découverte 1–4 (p.325–327, triangle de Pascal) · L'essentiel du cours (p.327) · Auto évaluation 1–6 (p.328).
- **IV. Binôme de Newton** (p.329–330) : Activités préliminaires 1–2, de découverte 3–5 (p.329) · L'essentiel du cours, Auto évaluation (p.330).
- **Travaux pratiques** TP1 (« Les sortes de tirages »), TP2 (p.331–332) · **Avec l'outil informatique** (p.333) · **Exercices et problèmes** 1–18 (p.334–337) · **Mathématiques et culture** (p.338).

### Prérequis et activités préliminaires

- **Act. prél. 1** (p.321) : « Soit E un ensemble fini. On rappelle que le nombre d'éléments de E s'appelle cardinal de E et se note par card(E). » A et B deux parties de E ; B\A = ensemble des éléments de B qui n'appartiennent pas à A ; A̅ = ensemble des éléments de E qui n'appartiennent pas à A (A̅ = E\A). 1) Vérifier que card(A̅) = card(E) – card(A). 2) Montrer que card(B\A) = card(B) – card(A ∩ B). 3) Déduire que card(A ∪ B) = card(A) + card(B) – card(A ∩ B). Indication : si E₁ ∩ E₂ = Ø alors card(E₁ ∪ E₂) = card(E₁) + card(E₂) ; E = A̅ ∪ A, A̅ ∩ A = Ø ; B = (B\A) ∪ (A ∩ B), (B\A) ∩ (A ∩ B) = Ø ; A ∪ B = A ∪ (B\A), A ∩ (B\A) = Ø.
- **Act. prél. 2** (p.321) : combien de carrés sur la figure (quadrillage 4 × 4, côté d'une case 1 cm) ? Indication : 1) C l'ensemble des carrés, A₁, A₂, A₃, A₄ les sous-ensembles de côtés 1, 2, 3 et 4 cm ; cardinal de chacun ; 2) cardinal de C. (complément du lecteur : 16 + 9 + 4 + 1 = 30.)
- **Act. prél. 3** (p.321) : 300 candidats, deux épreuves E₁ et E₂ ; 172 ont la moyenne à E₁, 138 à E₂, 80 n'ont la moyenne en aucune. Combien ont la moyenne aux deux ? Indication : A et B ceux qui ont la moyenne à E₁, à E₂ ; C ceux qui ne l'ont en aucune. 1) Justifier card(A ∪ B) = 300 – card(C). 2) Déduire card(A ∩ B). (complément du lecteur : 90.)

### I. Principes de dénombrement, nombre d'applications (p.321–323)

**Activités de découverte** (p.322)

- **Act. 4** : 1) écrire tous les entiers de deux chiffres (distincts ou non) avec les chiffres 1, 2 et 3 ; leur nombre ? 2) Montrer que le nombre d'entiers de deux chiffres (distincts ou non) dont l'écriture ne comporte pas le chiffre 0 est égal à 9² (nombre total d'entiers de deux chiffres moins ceux dont un chiffre est 0).
- **Act. 5** : E = {1,2}, F = {a,b,c}, nombre des applications de E dans F. 1) f₁ : 1 ↦ a, 2 ↦ b est une application de E dans F ; en donner trois autres. 2) En complétant l'arbre de choix (Image de 1 : a, b, c ; puis Image de 2 : a, b, c), trouver toutes les applications et vérifier que leur nombre est 3² = 9.
- **Act. 6** : pièce jetée trois fois de suite, résultat noté par un triplet, par ex. (F, P, P). 1) Trois autres exemples de résultats. 2) Vérifier par un arbre de choix que le nombre de résultats possibles est 2³ = 8.

**L'essentiel du cours** (p.322–323), verbatim :

> **Cardinal d'un ensemble fini — Définition** — « Le nombre d'éléments d'un ensemble fini E s'appelle cardinal de E. Notation card(E) »

> **Partition d'un ensemble — Définition** — « les parties A₁ , A₂ , …, Aₙ de l'ensemble E forment une partition de E si elles sont deux à deux disjointes et leur réunion est égale à E »

> **Principes de dénombrement — Règle 1 (principe de la somme)** — « Si les parties A₁ , A₂ , …, Aₙ de l'ensemble E forment une partition de E alors : Card(E) = card(A₁) + card (A₂) + … + card(Aₙ) »

> **Conséquence** — « Si A et B sont deux parties d'un ensemble E alors : card(A̅) = card(E) - card(A) (A̅ est le complémentaire de A) card(A∪B) = card(A) + card(B) – card(A∩B) en particulier, si A ∩ B = Ø alors card(A∪B) = card(A) + card(B) »

> **Règle 2 (principe du produit)** (p.323) — « Si une situation comporte p étapes offrant respectivement n₁ , n₂ , … nₚ possibilités ; chacun des nombres nᵢ ne dépend que de l'étape i , alors le nombre total de possibilités est n₁ x n₂ x … x nₚ »

> **Nombre d'applications** (p.323) — « Si card(E) = p et card(F) = n alors le nombre d'applications de E dans F est nᵖ »

**Auto évaluation** (p.323)

1. N = nombre de façons de placer quatre objets a, b, c, d dans trois cases d'un meuble (chaque case peut contenir les quatre objets). 1) Donner une possibilité et vérifier qu'elle correspond à une application de E = {a,b,c,d} vers F = {1,2,3}. 2) Calculer N. (complément du lecteur : 3⁴ = 81.)
2. Entiers de quatre chiffres (distincts ou non) écrits avec 7, 8 et 9 seulement. 1) Vérifier qu'un tel choix revient à une application d'un ensemble de quatre éléments vers {7,8,9}. 2) Nombre demandé. (complément du lecteur : 81.)
3. Ahmed oublie les deux derniers chiffres du code de sa valise ; ce sont deux chiffres pairs non nuls. Nombre maximum d'essais ? (complément du lecteur : 4² = 16.)
4. Fatma remarque qu'il est très rare de voir une voiture dont la plaque porte un numéro de moins de quatre chiffres. Comment lui expliquer ce fait ?

### II. Permutations, arrangements (p.323–325)

**Activités** (sans bandeau)

- **Act. 1** (p.323) : trois jetons 1, 2 et 3 ; citer les nombres de trois chiffres qu'on peut former (123, 213, …). Combien ?
- **Act. 2** (p.323–324) : quatre coureurs A, B, C et D ; nombre N de classements possibles sans ex æquo. Compléter l'arbre de choix (1er, 2ème, 3ème, 4ème) et vérifier que N = 4 × 3 × 2 × 1 = 24.
- **[Act. 3, non numérotée]** (p.324) : comité de cinq membres ; choisir un président, un secrétaire général et un trésorier. Vérifier par un arbre de choix que le nombre de choix est 5 × 4 × 3 = 60.

**L'essentiel du cours** (p.324–325), verbatim :

> **Permutation — Définition** — « Soit E un ensemble fini non vide de n éléments. On appelle permutation des éléments de E tout n-uplet d'éléments distincts de E. »

> **Théorème** — « Le nombre de permutations d'un ensemble non vide de n éléments est égal à : n(n –1)(n –2) …2.1 »

> **Notation** — « • Pour n ∈ IN* , on note l'entier n(n –1)(n –2) …x 2 x 1 par n! (lire factorielle n) **n! = n(n –1)(n –2) …x 2 x 1** • Par convention on pose **0! = 1** »

> **Arrangement — Définition** — « Soit E un ensemble fini non vide de n éléments et p un entier vérifiant : 1 ≤ p ≤ n. On appelle arrangement de p éléments de E tout p-uplet d'éléments distincts de E »

> **Théorème** — « Le nombre d'arrangements de p éléments d'un ensemble non vide de n éléments (1 ≤ p ≤ n) est égal à : n(n –1)(n –2) …(n – p +1) »

> **Notation** — « Pour n ∈ IN* , on note l'entier n(n –1)(n –2) … (n – p +1) par Aₙᵖ (lire A,n,p) **Aₙᵖ = n(n –1)(n –2) …(n – p +1)** »

> (p.325) — « (**Retenez que** Aₙᵖ est le produit de p entiers consécutifs dont le plus grand est n) *Autre expression de Aₙᵖ* : Aₙᵖ = n!/(n - p)! »

> **Remarque** (p.325) — « si card(E) = n alors une permutation des éléments de E est aussi un arrangement des n éléments de E. »

**Auto évaluation** (p.325)

1. Calculer : 5! ; 4! ; 5! + 4! ; (5 + 4)! ; 3!/3 ; 6!/6 ; (3! × 6!)/(3 × 6) ; (3 × 6)!/(3 × 6).
2. 1) Vérifier pour n ∈ IN* : n! = n × (n – 1)! ; (n + 1)! = (n + 1) × n × (n – 1)!. 2) Simplifier : a. 7!/4! et (10! × 9!)/(8! × 6! × 3!) ; b. (n + 1)!/(n – 1)! et (n! × (p + 2)!)/(p! × (n + 1)!). (complément du lecteur : 210 ; 7560 ; n(n + 1) ; (p + 1)(p + 2)/(n + 1).)
3. 1) Calculer A_5^3 ; A_7^4 ; A_10^2 ; A_225^1. 2) n ∈ IN* : écrire plus simplement A_n^1 ; A_n^n ; A_n^(n-1). (complément du lecteur : 60 ; 840 ; 90 ; 225 ; n ; n! ; n!.)
4. Un anagramme [sic] du mot « SERA » est un mot de quatre lettres ayant un sens ou non formé par les mêmes lettres (RASE, ESRA, …). 1) Nombre d'anagrammes de « SERA ». 2) Nombre de ceux commençant par une voyelle. (complément du lecteur : 24 ; 12.)

### III. Combinaison (p.325–328)

**Activités de découverte**

- **Act. 1** (p.325) : E = {a,b,c,d}. 1) Citer les parties de E à trois éléments. 2) Vérifier que leur nombre est A_4^3/3!. 3) Citer les parties à deux éléments et trouver leur nombre.
  - Encart (p.326) : « On montre d'une façon générale que le nombre de parties de p éléments d'un ensemble de n éléments noté Cₙᵖ (on lit "c, n, p") est égal à Aₙᵖ/p! (p ≤ n) ».
- **Act. 2** (p.326) : vérifier par le calcul que C_n^0 = 1 ; C_n^n = 1 ; C_n^1 = n ; C_n^(n–1) = n (n > 0) ; C_n^p = C_n^(n–p) (0 ≤ p ≤ n).
- **Act. 3** (p.326) : 1) série de cinq exercices, en résoudre trois au choix : combien de choix ? 2) Et si on doit en résoudre deux ? Que remarque-t-on ? 3) Justifier, sans faire des calculs, C_n^p = C_n^(n–p) (0 ≤ p ≤ n).
- **Act. 4** (p.326–327) : 1) vérifier C_6^4 = C_5^3 + C_5^4. 2) (1 ≤ p ≤ n – 1) prouver C_n^p = C_(n–1)^(p–1) + C_(n–1)^p : E non vide de cardinal n, a un élément de E. a. Dénombrer les parties à p éléments qui contiennent a. b. Celles qui ne contiennent pas a. c. En déduire l'égalité.
  - Encart : « La formule […] permet de calculer de proche en proche les nombres Cₙᵖ. On place dans un tableau à la n-ème ligne et p-ème colonne le nombre Cₙᵖ de sorte que Cₙᵖ soit la somme du nombre C_(n–1)^p situé au dessus et du nombre C_(n–1)^(p–1) situé à gauche du nombre C_(n–1)^p. On obtient alors un tableau appelé **triangle de Pascal** » (p.327) :

| n \ p | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | | | | | | | | |
| 1 | 1 | 1 | | | | | | | |
| 2 | 1 | 2 | 1 | | | | | | |
| 3 | 1 | 3 | 3 | 1 | | | | | |
| 4 | 1 | 4 | 6 | 4 | 1 | | | | |
| 5 | 1 | 5 | 10 | 10 | 5 | 1 | | | |
| 6 | 1 | 6 | 15 | 20 | 15 | 6 | 1 | | |
| 7 | 1 | 7 | 21 | 35 | 35 | 21 | 7 | 1 | |
| 8 | 1 | 8 | 28 | 56 | 70 | 56 | 28 | 8 | 1 |

(Cases colorées : 20 et 15 de la ligne 6, 35 de la ligne 7, soit 20 + 15 = 35.)

**L'essentiel du cours** (p.327), verbatim :

> **Combinaison — Définition** — « Soit E un ensemble fini non vide de n éléments et p un entier naturel tel que p ≤ n. On appelle combinaison de p éléments de E toute partie de E formée par p éléments . »

> **Notation** — « Le nombre de combinaisons de p éléments d'un ensemble de n éléments est noté par Cₙᵖ (on lit " c, n, p") ou (n sur p, entre grandes parenthèses) »

> **Théorème** — « Le nombre de combinaisons de p éléments d'un ensemble de n éléments est : Cₙᵖ = Aₙᵖ/p! = n!/((n – p)!p!) (0 ≤ p ≤ n) »

> **Propriétés** — « C_n^p = C_n^(n–p) (0 ≤ p ≤ n) ; C_n^p = C_(n–1)^(p–1) + C_(n–1)^p (1 ≤ p ≤ n –1) »

**Auto évaluation** (p.328)

1. 1) Déterminer C_149^1 ; C_208^0 ; C_65^65 ; C_331^330. 2) Calculer C_5^3 ; C_7^2 ; C_10^3 ; C_331^1. 3) Calculer C_14^10 ; C_38^35 ; C_2007^2005. (complément du lecteur : 149, 1, 1, 331 ; 10, 21, 120, 331 ; 1001, 8436, 2013021.)
2. Utiliser C_n^p = n!/((n – p)!p!) pour montrer : 1) C_n^p = C_n^(n–p) (0 ≤ p ≤ n) ; 2) C_n^p = C_(n–1)^(p–1) + C_(n–1)^p (1 ≤ p ≤ n – 1).
3. n > 2 : prouver C_n^2 + C_n^(n–3) = C_(n+1)^3 de deux manières : 1) en exprimant chaque coefficient en fonction de n ; 2) par les propriétés des nombres C_n^p.
4. Déterminer n : 1) C_n^5 = C_n^4 ; 2) 5C_n^5 = 4C_n^4 ; 3) C_2n^1 + C_2n^2 + C_2n^3 = 387n. (complément du lecteur : 9 ; 8 ; 17.)
5. Équipe de onze joueurs ; l'entraîneur peut remplacer trois joueurs sur le terrain au plus et veut en remplacer au moins un. Combien de choix possibles ? (complément du lecteur, choix des joueurs sortants : 11 + 55 + 165 = 231.)
6. (P) polygone convexe de n sommets (n > 3). 1) Nombre des droites joignant deux à deux les sommets. 2) Déduire que le nombre des diagonales est n(n – 3)/2.

### IV. Binôme de Newton (p.329–330)

**Activités** (p.329)

- **Act. prél. 1** : a et b réels. 1) Développement de (a + b)² et (a + b)³. 2) Déduire celui de (a + b)⁴ et (a + b)⁵.
- **Act. prél. 2** : par le triangle de Pascal, calculer : 1) C_4^p pour p ∈ {0,1,2,3,4} ; 2) C_5^p pour p ∈ {0,…,5} ; 3) C_6^p pour p ∈ {0,…,6}.
- **Act. déc. 3** : 1) vérifier (a + b)² = C_2^0 a² + C_2^1 a¹b¹ + C_2^2 b² et (a + b)³ = C_3^0 a³ + C_3^1 a²b¹ + C_3^2 a¹b² + C_3^3 b³. 2) Écrire de façon analogue (a + b)⁴ et (a + b)⁵.
- **Act. déc. 4** : montrer par récurrence que pour tout entier naturel non nul n, (a + b)ⁿ = C_n^0 aⁿ + C_n^1 aⁿ⁻¹b¹ + C_n^2 aⁿ⁻²b² + … + C_n^(n–1) a¹bⁿ⁻¹ + C_n^n bⁿ (1). Indication : (a + b)ⁿ⁺¹ = (a + b)(a + b)ⁿ = a(a + b)ⁿ + b(a + b)ⁿ ; C_n^0 = C_(n+1)^0 = 1 ; C_n^n = C_(n+1)^(n+1) = 1 ; C_n^(p–1) + C_n^p = C_(n+1)^p. Encart : « L'égalité (1) s'appelle **formule du binôme**, les nombres Cₙᵖ s'appellent coefficients binomiaux. »
- **Act. déc. 5** : E non vide de cardinal n. 1) Montrer que le nombre de toutes les parties de E est C_n^0 + C_n^1 + C_n^2 + … + C_n^(n–1) + C_n^n. 2) En déduire qu'il est égal à 2ⁿ (formule du binôme pour a = b = 1).

**L'essentiel du cours** (p.330), verbatim :

> **Formule du binôme — Théorème** — « Pour tous nombres réels a et b, et tout entier naturel non nul n on a, (a +b)ⁿ = C_n^0 aⁿ + C_n^1 aⁿ⁻¹b¹ + C_n^2 aⁿ⁻²b² + ... + C_n^(n–1) a¹bⁿ⁻¹ + C_n^n bⁿ »

> **Remarque** — « Les coefficients Cₙᵖ s'obtiennent à l'aide du triangle de Pascal. »

> **Nombre de parties d'un ensemble fini — Théorème** — « Le nombre de parties d'un ensemble fini de cardinal n est égal à 2ⁿ . »

**Auto évaluation** (p.330)

1. Développer par la formule du binôme : a. (x + 2)⁵ ; b. (1 – x)⁶ ; c. (3x – 2a)⁴ ; d. (2x + 1/2)⁴.
2. [numéro 2 non imprimé] 1) Développement de (1 + 2)ⁿ par la formule du binôme. 2) Calculer alors C_n^0 + 2C_n^1 + 2²C_n^2 + … + 2ⁿC_n^n. (complément du lecteur : 3ⁿ.)
3. Calculer : S₁ = C_5^0 + 3C_5^1 + 9C_5^2 + 27C_5^3 + 243C_5^4 + 729C_5^5 [sic, 81C_5^4 + 243C_5^5] ; S₂ = C_5^0 – 3C_5^1 + 9C_5^2 – 27C_5^3 + 243C_5^4 – 729C_5^5 [sic, 81 et 243] ; S = C_n^0 – C_n^1 + C_n^2 – C_n^3 + … + (1)ⁿC_n^n [sic, (–1)ⁿ] (n entier naturel non nul). (complément du lecteur, version corrigée : S₁ = 4⁵ = 1024 ; S₂ = (–2)⁵ = –32 ; S = 0.)
4. Siwar possède 10 poupées différentes. Combien de possibilités de les placer dans deux cases, chaque case devant contenir au moins une poupée ? (complément du lecteur, cases distinguées : 2¹⁰ – 2 = 1022.)

### Travaux pratiques (p.331–332)

**TP1 — Les sortes de tirages**, règles verbatim :

> **A. Tirages simultanés** — « Tirer **simultanément** p objets parmi n, c'est choisir une partie de p élément [sic] d'un ensemble de n éléments. Dans ce cas on ne tient pas compte de l'ordre, il y a donc Cₙᵖ tirages possibles. »

> **B. Tirages successifs sans remise** — « Tirer **successivement sans remise** p objets parmi n, c'est choisir un arrangement de p élément [sic] d'un ensemble de n éléments. Dans ce cas, il faut tenir compte de l'ordre, il y a donc Aₙᵖ tirages possibles. »

> **C. Tirages successifs avec remise** — « Tirer **successivement avec remise** p objets parmi n, c'est choisir un p-uplet c'est donc une application d'un ensemble de p éléments vers un ensemble de n éléments. Dans ce cas, il faut tenir compte de l'ordre, de plus le même objet peut être tiré plus qu'une fois, il y a donc nᵖ tirages possibles. »

- **Exemple A** (p.331) : sac de 2 boules blanches, 3 noires, 4 rouges ; trois boules simultanément. 1) Nombre de tirages. 2) Tirages : a. de trois boules rouges ; b. sans aucune rouge ; c. avec exactement deux rouges ; d. avec au moins une rouge (complémentaire) ; e. avec trois boules de même couleur ; f. avec une boule de chaque couleur. (complément du lecteur : 84 ; 4 ; 10 ; 30 ; 74 ; 5 ; 24.)
- **Exemple B** (p.331) : 3 blanches, 4 noires ; deux boules successivement sans remise. 1) Nombre de tirages. 2) a. deux noires ; b. blanche au premier et noire au deuxième tirage ; c. couleurs différentes ; d. même couleur. (complément du lecteur : 42 ; 12 ; 12 ; 24 ; 18.)
- **Exemple C** (p.332) : même sac, deux boules successivement avec remise. 1) Nombre de tirages. 2) a. deux noires ; b. même couleur ; c. une blanche au premier tirage. (complément du lecteur : 49 ; 16 ; 25 ; 21.)

**TP2** (p.332) : f : IR → IR, x ↦ x(1 + x)ⁿ, n ∈ IN*. 1) Montrer que f(x) = C_n^0 x + C_n^1 x² + C_n^2 x³ + … + C_n^n xⁿ⁺¹. 2) Calculer f '(x) de deux façons : a. par la définition de f ; b. par le résultat de 1). 3) En déduire S = C_n^0 + 2C_n^1 + 3C_n^2 + … + (n + 1)C_n^n. (complément du lecteur : (n + 2)2ⁿ⁻¹.)

### Avec l'outil informatique (p.333)

Élaborer un programme de calcul des coefficients Cₙᵖ pour n et p donnés : 1) en calculant n!, p!, (n – p)! et par C_n^p = n!/((n – p)!p!) ; 2) en calculant n(n – 1)(n – 2)…(n – p + 1), p! et par C_n^p = n(n – 1)(n – 2)…(n – p + 1)/p! ; 3) en calculant successivement pour 0 ≤ k ≤ p par C_n^k = C_(n–1)^(k–1) + C_(n–1)^k. Exécuter pour quelques valeurs. (Aucun programme imprimé.)

### Exercices et problèmes (p.334–337)

- **Ex. 1** (p.334) : 25 personnes, deux questions oui/non ; 15 « oui » à Q₁, 8 « oui » à Q₂, 5 « oui » aux deux. Combien ont répondu : 1) « oui » à l'une au moins ; 2) « non » aux deux ; 3) « oui » à Q₁ et « non » à Q₂ ? (complément du lecteur : 18 ; 7 ; 10.)
- **Ex. 2** (p.334) : cent clients, produits A, B, C : 12 aiment les trois ; 28 A et B ; 32 B et C ; 22 A et C ; 45 A ; 53 B ; 46 C. Faire un diagramme et déduire le nombre de clients qui préfèrent : a. deux et deux seulement des produits ; b. au moins un ; c. aucun. (complément du lecteur : 46 ; 74 ; 26.)
- **Ex. 3** (p.334) : damier de 3 lignes et 4 colonnes ; A en bas à gauche, B en haut à droite, C ligne du milieu, troisième colonne ; déplacements vers la droite ou vers le haut. 1) Nombre de chemins de A vers B. 2) De A vers B en passant par C. Indication : trois déplacements D et deux H dans un ordre quelconque, arbre de choix. (complément du lecteur : 10 ; 6.)
- **Ex. 4** (p.334) : un bit vaut 0 ou 1, un octet est formé de huit bits ; expliquer l'existence de 256 octets possibles.
- **Ex. 5** (p.335) : réseau téléphonique de huit chiffres. 1) Capacité théorique (00000000 compris). 2) Numéros se terminant par un chiffre pair. 3) Commençant par 95. 4) Commençant par 95 et se terminant par 2007. [5) non numéroté] Commençant par 95 et formés ensuite de deux nombres identiques de trois chiffres (95051051, 95224224, …). (complément du lecteur : 10⁸ ; 5×10⁷ ; 10⁶ ; 100 ; 1000.)
- **Ex. 6** (p.335) : QCM de 10 questions et 10 réponses ; associer à chaque question une seule réponse. De combien de façons répondre au hasard ?
- **Ex. 7** (p.335) : quatre jetons et quatre cases numérotés de 1 à 4, un jeton et un seul dans chaque case. 1) Nombre de dispositions. 2) Par un arbre de choix, celles où aucun jeton n'est dans la case de même numéro. (complément du lecteur : 24 ; 9.)
- **Ex. 8** (p.335) : une pièce passe par cinq machines M₁ à M₅. Trajets possibles : 1) ordre quelconque ; 2) d'abord par M₁ ; 3) par M₃ avant M₄ et M₅. (complément du lecteur : 120 ; 24 ; 40.)
- **Ex. 9** (p.335) : main de huit cartes d'un jeu de 32. 1) Toutes les mains. 2) Mains comportant : a. les quatre as ; b. deux couleurs seulement ; c. au moins deux valets. (complément du lecteur : 10518300 ; 20475 ; 6 × (C_16^8 – 2) = 77208 ; 2674035.)
- **Ex. 10** (p.335) : CAN 2006, 23 joueurs : 3 gardiens, 8 défenseurs, 8 milieux, 4 attaquants. 1) Choix des 11 titulaires sans tenir compte du poste (à part le gardien). 2) Équipe d'un gardien, quatre défenseurs, quatre milieux et deux attaquants. (complément du lecteur : 3 × C_20^10 = 554268 ; 88200.)
- **Ex. 11** (p.336) : urne de sept boules numérotées de 1 à 7, 3 boules simultanément. Nombre de tirages : 1) au total ; 2) contenant la boule 7 ; 3) avec exactement deux numéros impairs ; 4) trois numéros de même parité ; 5) au moins une boule de numéro ≥ 5. (complément du lecteur : 35 ; 15 ; 18 ; 5 ; 31.)
- **Ex. 12** (p.336) : serrure à touches 1 à 9 et A, B, C, D ; code de trois chiffres distincts suivis de deux lettres, distinctes ou non (825CA, 213BB). 1) Nombre de codes. 2) L'alarme se déclenche lorsque aucun des trois chiffres frappés n'est correct : nombre de codes la déclenchant, puis ne la déclenchant pas. (complément du lecteur : 8064 ; si « correct » signifie « figurant dans le code », 120 × 16 = 1920 et 6144.)
- **Ex. 13** (p.336) : n ≥ 2 et p ≤ n – 2 ; montrer que C_n^p = C_(n–2)^p + 2C_(n–2)^(p–1) + C_(n–2)^(p–2).
- **Ex. 14** (p.336) : P : n! ≥ n², n entier naturel. 1) Vérifier que P est vraie pour n = 0 mais fausse pour n = 1, n = 2 et n = 3 [sic, vraie pour n = 1]. 2) Montrer par récurrence que P est vraie pour tout n ≥ 4.
- **Ex. 15** (p.336) : montrer C_1^1 + C_2^1 + C_3^1 + … + C_n^1 = C_(n+1)^2 (n ∈ IN*) : 1) par récurrence ; 2) par C_(p+1)^2 = C_p^2 + C_p^1.
- **Ex. 16** (p.336) : 1) 1 ≤ p ≤ n, montrer que pC_n^p = nC_(n–1)^(p–1). 2) Déduire que pour n > 1 : C_n^1 + 2C_n^2 + 3C_n^3 + … + nC_n^n = n2ⁿ⁻¹.
- **Ex. 17** (p.336) : n non nul. 1) Développer (2 + 1)ⁿ. 2) En déduire C_n^0 + 2C_n^1 + 2²C_n^2 + … + 2ⁿC_n^n. 3) Calculer C_n^0 – 2C_n^1 + 2²C_n^2 + … + (–2)ⁿC_n^n. (complément du lecteur : 3ⁿ ; (–1)ⁿ.)
- **Ex. 18** (p.337) : n pair, n > 2. 1) Développer (1 + 1)ⁿ et (1 – 1)ⁿ. 2) En déduire que C_n^0 + C_n^2 + C_n^4 + … + C_n^n et C_n^1 + C_n^3 + C_n^5 + … + C_n^(n–1) sont égaux et donner leur valeur commune. 3) Calculer A = C_100^0 + C_100^2 + C_100^4 + … + C_100^100 et B = C_100^1 + C_100^3 + C_100^5 + … + C_100^99. (complément du lecteur : 2ⁿ⁻¹ ; 2⁹⁹.)

### Mathématiques et culture (p.338)

Ahmed Ibn Al Banna (1256–1321, Marrakech), auteur de recueils d'algèbre et d'analyse combinatoire ; son livre « رفع الحجاب » contient des propositions de dénombrement et le triangle des coefficients du binôme, attribué plus tard à Pascal. Blaise Pascal (1623–1662) : étude systématique du triangle (mathématiciens chinois et arabes avant lui), *Traité sur le triangle arithmétique* où il énonce le principe du raisonnement par récurrence ; la « Pascaline » (1642, à 19 ans), machine à calculer à six roues de dix dents ; machine similaire de Schickard en 1623.

### Vocabulaire et notations officiels

- Termes : cardinal, parties deux à deux disjointes, partition, principe de la somme, principe du produit, arbre de choix, nombre d'applications de E dans F, n-uplet / p-uplet, triplet, permutation, factorielle n, arrangement, combinaison, triangle de Pascal, formule du binôme, coefficients binomiaux ; tirages simultanés, successifs sans remise, successifs avec remise.
- Notations : card(E) ; B\A ; A̅ ; n! ; 0! = 1 ; **Aₙᵖ** (« A, n, p ») ; **Cₙᵖ** (« c, n, p »), n en indice et p en exposant ; la notation (n sur p entre parenthèses) n'est citée qu'une fois, p.327, puis plus employée dans le chapitre.

### Bornes de scope

- ✅ **INCLUS** : cardinal, réunion, complémentaire, partition, principes de la somme et du produit, nᵖ applications ; permutations, n!, arrangements, combinaisons ; symétrie et relation de Pascal ; triangle de Pascal ; formule du binôme (démontrée par récurrence en activité) ; 2ⁿ parties ; les trois types de tirages (TP1, p.331–332, et **non** dans « L'essentiel du cours »).
- ⛔ **ABSENT du manuel** (grep) : les mots injection, surjection, bijection ; « combinaison / arrangement avec répétition » (le manuel dit « application » ou « tirage avec remise ») ; symbole ∑ (sommes écrites avec des points de suspension) ; le mot « dérangement » (cas traité par arbre, exercice 7).
- ⛔ La formule du cardinal de la réunion de **trois** ensembles n'est pas énoncée (exercice 2 par diagramme). Pas de formule pour les anagrammes à lettres répétées (« SERA » a quatre lettres distinctes).

### Écarts constatés

- **p.330, auto évaluation 3 — erreur** (vérifiée au zoom) : S₁ et S₂ portent 243C_5^4 et 729C_5^5 ; il faut **81**C_5^4 et **243**C_5^5 pour appliquer le binôme. Pris à la lettre, S₁ = 2320. Et « (1)ⁿ » dans S [sic, (–1)ⁿ].
- **p.336, ex. 14 — erreur mathématique** : « fausse pour n = 1 » ; or 1! = 1 ≥ 1² = 1, donc P est **vraie** pour n = 1. Fausse pour n = 2 et n = 3 seulement.
- p.336, ex. 13 : p ≥ 2 n'est pas précisé (sinon C_(n–2)^(p–2) n'est pas défini).
- p.327 : théorème Cₙᵖ = Aₙᵖ/p! donné pour 0 ≤ p, alors que Aₙᵖ n'est défini que pour 1 ≤ p ; pour p = 0, lire C_n^0 = 1.
- p.324, notation Aₙᵖ : la condition 1 ≤ p ≤ n n'est pas rappelée ; p.330, 2ⁿ vaut aussi pour l'ensemble vide (E supposé non vide p.329).
- p.324 : troisième activité sans numéro ; coureurs A, B, C, D notés a, b, c, d dans l'arbre. p.325 : « Un anagramme » [sic, une anagramme]. p.330 : numéro 2 absent. p.335, ex. 5 : dernière question sans numéro ; « cases numérotés » [sic]. p.336 : « déclanche » [sic, déclenche]. p.338 : « a établit » [sic, a établi].
- p.334, ex. 2 : « aiment » dans les données, « préfèrent » dans les questions.
- Doutes : ex. 12.2 (sens de « correct » : figurer dans le code ou être à la bonne place) ; auto évaluation 4 p.330 (cases distinguées ou non : 1022 ou 511).
- Aucun passage illisible.

### Notions du chapitre

1. Cardinal, réunion, complémentaire, partition, principe de la somme (p.321–322)
2. Principe du produit, nombre d'applications, arbre de choix (p.322–323)
3. Permutations et factorielle (p.323–325)
4. Arrangements (p.324–325)
5. Combinaisons et propriétés (p.325–328)
6. Triangle de Pascal, formule du binôme (p.326–330)
7. Nombre de parties d'un ensemble, sommes de coefficients (p.329–330, 336–337)
8. Tirages simultanés, successifs sans remise, avec remise (p.331–332)

---

## 2.15 Chapitre 15 — Probabilité (manuel 222371, p.339–355)

**Plan du chapitre** (p.339)

- **I. Probabilité** (p.340–343) : Activités préliminaires 1–4 (p.340–341) · Activités de découverte 1–3 (p.341–342) · L'essentiel du cours (p.342) · Auto évaluation 1–3 (p.343).
- **II. Equiprobabilité** (p.343–345) : Activités de découverte 1–3 (p.343–344) · L'essentiel du cours (p.344) · Auto évaluation 1–5 (p.344–345).
- **III. Expériences indépendantes** (p.345–346) : une activité de découverte non numérotée (p.345) · L'essentiel du cours, Auto évaluation 1–4 (p.346).
- **IV. Expériences dépendantes** (p.347–348) : une activité de découverte non numérotée, L'essentiel du cours (p.347) · Auto évaluation 1–6 (p.347–348).
- **Travaux pratiques** TP1, TP2 (p.349) · **Avec l'outil informatique** (p.350) · **Exercices et problèmes** 1–20 (p.350–354) · **Mathématiques et culture** (p.355).

### Prérequis et activités préliminaires

- **Act. prél. 1** (p.340) : touche Random de la calculatrice : elle affiche un nombre de [0, 1[, le plus souvent avec trois décimales ; chacun a la même chance d'apparaître, d'où trois chiffres au hasard. Exemples : Random = 0.268 donne 2, 6, 8 ; Random = 0.420 donne 4, 2, 0. Obtenir 50 chiffres au hasard.
- **Act. prél. 2** (p.340) : « Lorsque l'on tire au sort un sujet d'examen, ou que l'on lance une pièce de monnaie bien équilibrée ou un dé non pipé, il est impossible de prévoir le résultat, car ce résultat est soumis au hasard. On dit alors que le résultat est aléatoire. De telles expériences sont dites expériences aléatoires. » Donner trois autres exemples de phénomènes aléatoires.
- **Act. prél. 3** (p.340) : 1) simuler 500 lancers d'une pièce : 500 chiffres aléatoires à la calculatrice, P pour chaque chiffre pair, F pour chaque chiffre impair, résultats dans un tableau (Issue P / F ; Fréquence, à remplir). 2) A-t-on autant de chances de voir apparaître P que F ?
- **Act. prél. 4** (p.340–341) : 10000 lancers simulés :

| Nombre de lancers | 100 | 500 | 1000 | 2000 | 3000 | 4000 | 5000 | 6000 | 7000 | 8000 | 9000 | 10000 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nombre d'apparitions de pile | 52 | 242 | 502 | 1002 | 1513 | 2034 | 2513 | 3035 | 3544 | 4020 | 4518 | 5008 |

  1. Calculer la fréquence de l'issue « pile ». 2. Tracer dans un même repère la courbe de fréquence de « pile » et la droite d'équation y = 1/2. Vers quelle valeur la fréquence tend-elle à se stabiliser ? (complément du lecteur : 0,52 ; 0,484 ; 0,502 ; 0,501 ; 0,504 ; 0,509 ; 0,503 ; 0,506 ; 0,506 ; 0,503 ; 0,502 ; 0,501 ; vers 0,5.)

### I. Probabilité (p.340–343)

**Activités de découverte**

- **Act. 1** (p.341) : sac de 100 jetons numérotés de 1 à 100, on en tire un au hasard. 1) Combien d'issues possibles ? a. Dénombrer : A « Obtenir un jeton portant un numéro qui commence par 1 » ; B « … un numéro qui finit par 2 » ; C « … un numéro impair qui commence par 2 ». b. Vérifier que A et C sont incompatibles. 2) Chaque issue ayant la même fréquence 1/100, déterminer la fréquence de A, A̅, B, C, A ∩ B, A̅ ∪ B, A ∪ B, A ∪ B ∪ C. (complément du lecteur : cardinaux 12, 88, 10, 5, 1, 89, 21, 26.)
  - Encart : « Lorsqu'on répète plusieurs fois une expérience aléatoire, on constate que la fréquence de réalisation d'un évènement tend à se stabiliser autour d'un nombre. On parle alors de fréquence théorique de l'évènement ou encore de probabilité de l'événement. »
- **Act. 2** (p.341) : dé cubique, faces de 1 à 6. 1) Ensemble des issues. 2) La probabilité d'apparition d'un nombre impair est le double de celle d'un nombre pair : probabilité de chaque événement élémentaire. 3) Probabilité de A « Obtenir un nombre pair », B « Obtenir un nombre impair inférieur ou égal à 3 », C « Obtenir un nombre pair strictement supérieur à 3 », D « Obtenir un multiple de 3 ou un nombre pair ». (complément du lecteur : impair 2/9, pair 1/9 ; 1/3 ; 4/9 ; 2/9 ; 5/9.)
- **Act. 3** (p.341–342) : E ensemble fini, p « une loi de probabilité » sur E, A et B deux parties de E. 1) A et B incompatibles : prouver p(A ∪ B) = p(A) + p(B). 2) Déduire p(A̅) = 1 – p(A). 3) A₁ = ensemble des éléments de A n'appartenant pas à B. a. Vérifier A = A₁ ∪ (A ∩ B) et A ∪ B = A₁ ∪ B. b. Déduire p(A ∪ B) = p(A) + p(B) – p(A ∩ B).

**L'essentiel du cours** (p.342), verbatim :

> **Langage probabiliste** — « Lorsqu'on fait une expérience aléatoire : • Un résultat est appelé issue. • L'ensemble des issues possibles est appelé univers des possibles. • Un événement est une partie de l'univers des possibles. • Un événement qui se réduit à une seule issue est appelé événement élémentaire. • Deux évènements sont dits incompatibles, si leur intersection est vide. • L'évènement complémentaire d'un événement A est dit l'événement contraire de A. • La réunion de deux événements A et B est dite événement A ou B. • L'intersection de deux événements A et B est dite événement A et B. »

> **Probabilité** — « Soit E l'ensemble des issues d'une expérience aléatoire et P(E) l'ensemble des parties de E. On appelle probabilité sur E, toute application p, de P(E) dans [0,1] telle que • p(E) =1; • L'image p(A) d'un évènement A, est la somme des images des évènements élémentaires de A; • L'image p(∅) de l'ensemble vide est égale à 0. »

> **Vocabulaire et notation** — « Soit E = {a₁, a₁,…., aₙ } [sic] l'ensemble des issues d'une expérience aléatoire et p une probabilité sur E. L'évènement E est toujours réalisé. On dit que E est l'événement certain. L'évènement vide n'est jamais réalisé. On dit que le vide est l'évènement impossible. L'image p(A) d'un événement A, est appelée probabilité de A. La probabilité d'un événement élémentaire {aᵢ} est notée p(aᵢ). »

> **Propriétés** — « Soit E un ensemble fini et p une probabilité sur E. Soit A et B deux événements, alors • p(A̅) = 1– p(A). • p(A∪B) = p(A) + p(B) – p(A∩B) . • p(A∪B) = p(A) + p(B) si A et B sont incompatibles. »

**Auto évaluation** (p.343)

1. Sac de jetons « non identiques » numérotés de 10 à 19 ; on en tire un ; probabilités d'apparition :

| aᵢ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|---|
| pᵢ | 0.2 | 0.1 | 0.05 | 0.06 | 0.04 | 0.1 | 0.1 | 0.15 | 0.15 | 0.05 |

   Probabilité que « le chiffre obtenu » : 1. soit pair ; 2. soit un carré ; 3. ne soit pas un carré ; 4. soit un multiple de 3 ou un multiple de 4 ; 5. ne soit ni multiple de 3 ni multiple de 4. (complément du lecteur : 0,54 ; 0,1 ; 0,9 ; 0,4 ; 0,6.)
2. Classe de troisième année : 35 % des élèves ont 17 ans, 55 % ont 18 ans, le reste 19 ans. Un élève au hasard : A « l'élève a plus de 17 ans » ; B « l'élève a au plus 18 ans ». (complément du lecteur : 0,65 ; 0,9.)
3. Jeu de 40 cartes, deux cartes tirées simultanément : A « on tire deux figures » ; B « on tire deux cartes rouges » ; C « on tire deux figures ou deux cartes rouges ». (complément du lecteur, avec 12 figures et 20 rouges : 11/130 ; 19/78 ; 241/780.)

### II. Equiprobabilité (p.343–345)

**Activités de découverte**

- **Act. 1** (p.343) : « Lorsque dans une expérience aléatoire toutes les issues ont la même probabilité d'apparaître, on dit qu'il y a équiprobabilité. » Exemples : pièce bien équilibrée, dé non pipé, boule tirée au hasard parmi d'autres, toutes indiscernables au toucher. Donner deux expériences aléatoires où il y a équiprobabilité.
- **Act. 2** (p.344) : trois urnes et trois boules indiscernables au toucher ; « Une épreuve consiste à répartir les trois boules chacune dans une urne. » 1) Déterminer l'ensemble des issues. 2) Vérifier qu'il s'agit d'un cas d'équiprobabilité.
- **Act. 3** (p.344) : E ensemble des issues dans une situation d'équiprobabilité, p la probabilité sur E, N = card(E). Montrer que : 1) la probabilité de tout évènement élémentaire est 1/N ; 2) celle d'un évènement A est card(A)/N.

**L'essentiel du cours** (p.344), verbatim :

> « Soit E l'ensemble des issues dans une situation d'équiprobabilité. Si le cardinal de E est égal à N et si p est la probabilité sur E, on a: • Pour tout évènement élémentaire ai , p(aᵢ) = 1/N . • Pour tout événement A, p(A) = card (A)/N . »

**Auto évaluation** (p.344–345)

1. Sondage auprès de 500 clients : 200 apprécient A et pas B ; 120 apprécient à la fois A et B ; 150 apprécient B et pas C ; 180 n'apprécient ni B ni C. Un client au hasard ; probabilité qu'il : apprécie A ; n'apprécie pas C ; apprécie C ; apprécie B. (complément du lecteur : 320/500 = 0,64 ; 330/500 = 0,66 ; 0,34 ; la quatrième n'est pas déterminée par les données, voir Écarts.)
2. Bonbonnière : trois caramels et sept mentholés ; trois bonbons au hasard : A « les bonbons sont des caramels » ; B « les bonbons sont de même type » ; C « il y a au plus un mentholé ». (complément du lecteur : 1/120 ; 3/10 ; 11/60.)
3. Puces pour cartes téléphoniques : 15 % ont un défaut D₁, 24 % un défaut D₂, 10 % les deux. A « la puce a au moins l'un des deux défauts » ; B « la puce n'a ni le défaut D₁ ni le défaut D₂ » ; C « la puce a un seul défaut ». (complément du lecteur : 0,29 ; 0,71 ; 0,19.)
4. Cinq paires de chaussures de couleurs différentes ; deux chaussures au hasard : A « les chaussures appartiennent à la même paire » ; B « il y a un pied droit et un pied gauche ». (complément du lecteur : 1/9 ; 5/9.)
5. Quatre livres sur trois étagères ; probabilité que : 1) tous soient sur la même étagère ; 2) chaque livre soit dans une étagère différente ; 3) au moins deux livres soient sur une même étagère ; 4) seulement deux livres soient sur la même étagère. (complément du lecteur, livres placés indépendamment et au hasard : 1/27 ; 0 ; 1 ; 4/9 pour une répartition 2-1-1, 2/3 si l'on compte aussi 2-2-0.)

### III. Expériences indépendantes (p.345–346)

**Activité de découverte** (non numérotée, p.345) : on jette un dé parfaitement équilibré (faces 1 à 6) puis une pièce non truquée. 1) Probabilité d'obtenir l'une des faces : a. du dé ; b. de la pièce ? 2) A évènement réalisé lors du jet du dé, B lors du lancer de la pièce : la réalisation de A influe-t-elle sur celle de B ? 3) E ensemble des issues possibles. a. Déterminer et dénombrer E. b. Probabilité d'un évènement élémentaire de E ? c. Comparer la probabilité obtenue avec p(A) × p(B). (complément du lecteur : 1/6 ; 1/2 ; card(E) = 12 ; 1/12.)

**L'essentiel du cours** (p.346), verbatim :

> « On convient que la probabilité d'un p-uplet de résultats d'expériences aléatoires indépendantes est le produit des probabilités de chaque résultat. »

**Auto évaluation** (p.346)

1. Urne : deux boules blanches et huit rouges. 1) Une boule au hasard : a. probabilité d'une blanche ; b. en déduire celle d'une rouge. 2) Expérience répétée trois fois avec remise ; probabilité de : a. dans l'ordre rouge, blanche, rouge ; b. deux rouges et une blanche ; c. la seconde est blanche ; d. aucune n'est blanche ; e. la dernière est blanche ; f. au moins une blanche. (complément du lecteur : 1/5 ; 4/5 ; 16/125 ; 48/125 ; 1/5 ; 64/125 ; 1/5 ; 61/125.)
2. Trois élèves A, B, C travaillent indépendamment sur un problème ; probabilités de le résoudre : A 1/2, B 1/3, C 2/5. Probabilité qu'il ne soit résolu ni par A ni par B ni par C ; en déduire celle qu'il soit résolu. (complément du lecteur : 1/5 ; 4/5.)
3. Pièce bien équilibrée jetée dix fois de suite : probabilité d'obtenir « pile » au moins une fois ? (complément du lecteur : 1023/1024.)
4. Sac de quatre boules : une rouge et trois vertes ; au maximum deux tirages : si la boule est rouge, on s'arrête ; sinon on la remet et on tire une deuxième boule. Probabilité d'obtenir une boule rouge ? (complément du lecteur : 7/16.)

### IV. Expériences dépendantes (p.347–348)

**Activité de découverte** (non numérotée, p.347) : un libraire dispose de six livres rares, quatre en français et deux en arabe. 1) Il vend un livre : probabilité qu'il soit a. en français ; b. en arabe ? 2) Il vend un second livre : peut-on déterminer la probabilité qu'il soit en français ? 3) Le premier livre vendu étant en français, probabilité que le second soit a. en français ; b. en arabe. 4) La vente du premier influe-t-elle sur celle du second ? 5) Vente successive de deux livres : a. couples de ventes possibles et leurs probabilités ; b. comparer chaque probabilité avec le produit des probabilités des ventes respectives. (complément du lecteur : 2/3 ; 1/3 ; 3/5 ; 2/5 ; (F,F) 2/5, (F,A) 4/15, (A,F) 4/15, (A,A) 1/15.)

**L'essentiel du cours** (p.347), verbatim :

> « On considère une expérience aléatoire, constituée de n expériences aléatoires successives. Soit A₁ un événement réalisé lors de la première expérience, A₂ un événement réalisé lors de la deuxième expérience,… et Aₙ est un événement réalisé lors de la nⁱᵉᵐᵉ expérience. On dit que les évènements sont dépendants si la réalisation de l'un influe sur la réalisation du suivant. Soit p₁ la probabilité de A₁, p₂ la probabilité de A₂ si A₁ se réalise,…. et pₙ la probabilité de Aₙ si l'événement Aₙ₋₁ se réalise. Alors la probabilité que les évènements A₁, A₂, …et Aₙ se réalisent successivement est égale à p₁x p₂ x…x pₙ. »

**Auto évaluation** (p.347–348)

1. Une personne est emprisonnée dans une pièce à quatre portes d'apparence identiques, numérotées de 1 à 4 ; seule la porte 1 donne accès à l'extérieur ; sinon elle doit faire un autre essai. 1) À chaque essai, elle ne se souvient pas de l'essai précédent ; probabilité de : A « La personne choisit la porte numéro 1 au premier essai » ; B « … au deuxième essai » ; C « … au sixième essai ». [aucune question 2) imprimée] (complément du lecteur : 1/4 ; 3/16 ; 243/4096.)
2. (p.348) Examen : tirer successivement et au hasard trois questions parmi 27 : 9 d'analyse, 9 de géométrie, 4 de probabilité, 5 d'arithmétique. Probabilités : 1) trois questions d'analyse ; 2) aucune d'analyse ; 3) au moins une de probabilité et une seule d'arithmétique ; 4) que des questions de géométrie et de probabilité. (complément du lecteur, sans remise : 28/975 ; 272/975 ; 2/15 ; 22/225.)
3. Deux joueurs tirent à tour de rôle une boule d'une urne (quatre rouges, deux noires), sans remise ; celui qui extrait une rouge gagne. 1) Probabilité que le deuxième joueur gagne ? 2) En déduire celle que le premier gagne. (complément du lecteur : 4/15 ; 11/15.)
4. « Reprendre les questions de l'activité 4 [sic, 3] en supposant que l'urne contient quatre boules rouges et trois boules noires. » (complément du lecteur : 11/35 ; 24/35.)
5. Urne : deux rouges et trois blanches ; on tire une boule, on la remet en ajoutant une boule de la même couleur, puis on tire une nouvelle boule. A « obtenir deux boules rouges » ; B « obtenir une boule rouge et une boule blanche ». (complément du lecteur : 1/5 ; 2/5.)
6. Urne : boules numérotées de 12 à 2007 ; deux boules successivement et sans remise. a. Combien de boules portent un nombre impair ? b. Probabilité que le produit des nombres obtenus soit impair ? c. En déduire celle qu'il soit pair. (complément du lecteur : 998 sur 1996 ; 997/3990 ; 2993/3990.)

### Travaux pratiques (p.349)

- **TP1** : les moteurs des avions ont tous le même risque de tomber en panne, indépendamment ; un avion reste en vol si au moins la moitié de ses moteurs fonctionnent. Que préférer, deux ou quatre moteurs ? « Apparemment un avion à quatre moteurs est plus sécurisant, mais ! » Stratégie : q la probabilité qu'un moteur tombe en panne. 1) Probabilité a qu'un avion à deux moteurs reste en vol. 2) Probabilité b pour quatre moteurs. 3) Étudier suivant q le signe de b – a. 4) Répondre à la question. (complément du lecteur : a = 1 – q² ; b = 1 – 4q³ + 3q⁴ ; b – a = q²(1 – q)(1 – 3q), donc quatre moteurs si q < 1/3, deux si q > 1/3.)
- **TP2** : le père, meilleur joueur d'échecs de la famille, augmentera l'argent de poche de son fils s'il gagne deux parties successives sur trois jouées contre sa mère et lui en changeant à chaque fois d'adversaire. Avec qui commencer ? Stratégie : a probabilité de vaincre le père, b de vaincre la mère, b > a. 1) Alternative Père – Mère – Père : montrer que la probabilité p de gagner est p = aba + ab(1 – a) + (1 – a)ba = ab(2 – a). 2) Alternative Mère – Père – Mère : montrer q = bab + ba(1 – b) + (1 – b)ab = ab(2 – b). 3) Montrer que p > q. Commentaire imprimé : le fils a intérêt à commencer avec son père, car il doit nécessairement gagner la deuxième partie ; il vaut donc mieux la jouer avec sa mère.

### Avec l'outil informatique (p.350)

Urne de m boules blanches (m ≥ 2) et n noires (n ≥ 2) indiscernables au toucher ; on tire successivement deux boules et on note leurs couleurs ; A « Les deux boules tirées sont de même couleur ». 1) Élaborer un programme permettant : la saisie de m, n et du type de tirage (avec ou sans remise) ; le calcul de la probabilité p de A ; l'affichage du résultat. 2) Fixer m = 50 et faire varier n entre 2 et 100 : pour chaque type de tirage, valeur de n pour laquelle p est plus proche de 0.5. (complément du lecteur : avec remise n = 50, p = 0,5 ; sans remise n = 61, p ≈ 0,50041, juste devant n = 60, p ≈ 0,49958.) Aucun programme imprimé.

### Exercices et problèmes (p.350–354)

- **Ex. 1** (p.350) : objets d'un enfant : tout rouge 3, tout vert 5, tout bleu 6, bleu et rouge 2, vert et bleu 4. Un objet est dit rouge s'il est rouge ou contient du rouge, de même pour les autres couleurs. Un objet au hasard : A rouge ; B bleu ; C bleu et rouge ; D bleu ou rouge ; E ni rouge ni bleu ; F pas rouge. (complément du lecteur : 1/4 ; 3/5 ; 1/10 ; 3/4 ; 1/4 ; 3/4.)
- **Ex. 2** (p.350) : longueur des mots d'un texte : 12 % une lettre, 18 % deux, 9 % trois, 17 % quatre, 16 % cinq. Probabilité que le mot ait : a. moins de cinq lettres ; b. en déduire, au moins cinq lettres. (complément du lecteur : 0,56 ; 0,44.)
- **Ex. 3** (p.351) : vingt bijoux emballés de la même manière : 7 montres, 7 colliers, 3 bracelets, 3 bagues ; quatre pris simultanément. A « un bijou de chaque sorte » ; B « les quatre de même nature » ; C « les trois bagues » ; D « au moins un collier ». (complément du lecteur : 147/1615 ; 14/969 ; 1/285 ; 826/969.)
- **Ex. 4** (p.351) : sac de trois boules rouges, quatre bleues, cinq jaunes ; on extrait trois boules. A « les trois sont jaunes » ; B « aucune rouge » ; C « au moins une rouge » ; D « les trois de couleurs différentes ». (complément du lecteur : 1/22 ; 21/55 ; 34/55 ; 3/11.)
- **Ex. 5** (p.351) : deux voitures V et W, trois voies de péage numérotées de gauche à droite 1, 2, 3 ; elles s'engagent au hasard dans des voies différentes. A « côte à côte » ; B « pas côte à côte » ; C « la voie numéro 3 reste libre » ; D « V passe à gauche de W ». (complément du lecteur : 2/3 ; 1/3 ; 1/3 ; 1/2.)
- **Ex. 6** (p.351) : feu tricolore : rouge et vert durent 24 secondes, l'orangé 12 secondes ; deux feux successifs indépendants. A « le conducteur rencontre deux feux rouges » ; B « un feu vert et un feu rouge » ; C « ne s'arrête à aucun des deux feux ». (complément du lecteur : 4/25 ; 8/25 ; 4/25 si l'on s'arrête à l'orangé, 9/25 sinon.)
- **Ex. 7** (p.351) : six arômes de glace, trois enfants en choisissent chacun un. A « arômes deux à deux distincts » ; B « un arôme et un seul est choisi par les trois » ; C « deux arômes et deux seulement ». Remarque : la probabilité de C se calcule de façon directe ou indirecte. (complément du lecteur : 5/9 ; 1/36 ; 5/12.)
- **Ex. 8** (p.352) : urne de deux boules rouges et trois blanches ; trois tirées simultanément ; n = nombre de blanches. 1) Valeurs possibles de n. 2) Aₙ « le nombre de boules blanches tirées est n » : probabilité pour chaque n. (complément du lecteur : n = 1, 2, 3 ; 3/10, 3/5, 1/10.)
- **Ex. 9** (p.352) : urne de deux blanches et cinq rouges ; quatre tirées successivement sans remise ; n = rang de la première rouge. 1) Valeurs possibles. 2) Rₙ « le rang de la première boule rouge tirée est n » : probabilité pour chaque n. (complément du lecteur : n = 1, 2, 3 ; 5/7, 5/21, 1/21.)
- **Ex. 10** (p.352) : lycée : 40 % aiment les sciences informatiques, 55 % les mathématiques, 15 % les deux. Probabilité qu'un élève aime : a. l'informatique mais pas les mathématiques ; b. les mathématiques mais pas l'informatique ; c. ni l'une ni l'autre. (complément du lecteur : 0,25 ; 0,40 ; 0,20.)
- **Ex. 11** (p.352) : urne de dix boules, sept jaunes et trois rouges : montrer que la probabilité de tirer simultanément deux rouges est supérieure à celle de les tirer successivement et avec remise. (complément du lecteur : 1/15 et 9/100. Voir Écarts.)
- **Ex. 12** (p.352) : urne de trois blanches, trois noires, quatre vertes ; trois tirées simultanément. a. même couleur ; b. une de chaque couleur ; c. deux couleurs différentes. (complément du lecteur : 1/20 ; 3/10 ; 13/20.)
- **Ex. 13** (p.352–353) : 1) permutation des jetons N, R, J (trois cases en ligne) : A « un seul jeton est à sa place » ; B « aucun jeton n'est à sa place ». 2) Permutation des jetons V, N, R, J : A « un seul jeton à sa place » ; B « deux jetons seulement à leurs places » ; C « aucun jeton à sa place ». (complément du lecteur : 1/2 ; 1/3 ; puis 1/3 ; 1/4 ; 3/8.)
- **Ex. 14** (p.353) : cinq jetons rouges et cinq verts, numérotés de 1 à 5 dans chaque couleur ; cinq tirés simultanément. a. A « même couleur » ; B « avoir trois jetons blancs [sic, verts] et deux jetons rouges » ; C « numéros deux à deux distincts ». b. Probabilité qu'à la fois un jeton et un seul porte le numéro 1, et quatre jetons et quatre seulement soient verts. (complément du lecteur : 1/126 ; 25/63 avec « verts » ; 8/63 ; 17/252.)
- **Ex. 15** (p.353) : quatre élèves E, F, G, H ; le professeur leur remet leurs livres au hasard. A « chaque élève retrouve son livre » ; B « deux élèves seulement » ; C « l'élève E seulement » ; D « aucun élève ». (complément du lecteur : 1/24 ; 1/4 ; 1/12 ; 3/8.)
- **Ex. 16** (p.353) : urne de huit boules : trois rouges marquées -1, quatre vertes 1, 1, 1, 1, une orange 2 ; deux tirées simultanément. 1) Probabilité que la somme soit : A (-2) ; B (-1) ; C nulle ; D 1 ; E 2 ; F 3. 2) Vérifier P(A) + P(B) + P(C) + P(D) + P(E) + P(F) = 1 et justifier. (complément du lecteur : 3/28 ; 0 ; 3/7 ; 3/28 ; 3/14 ; 1/7.)
- **Ex. 17** (p.354) : première boîte : deux jetons rouges 1, 2 ; seconde : trois blancs 0, 1, 2 ; un jeton de chaque ; p = produit des deux nombres. 1) Montrer que p ∈ {0, 1, 2, 4}. 2) a. Probabilité de Aₚ « le produit des deux numéros obtenus est p » pour chaque p. b. Calculer P(A₀) + P(A₁) + P(A₂) + P(A₄) et justifier. (complément du lecteur : 1/3 ; 1/6 ; 1/3 ; 1/6 ; somme 1.)
- **Ex. 18** (p.354) : usine, 3 % des ordinateurs défectueux ; échantillon de cinquante assimilé à un tirage avec remise. Probabilité qu'il contienne : a. aucun défectueux ; b. un seul ; c. au moins un. (complément du lecteur : 0,97⁵⁰ ≈ 0,218 ; 50 × 0,03 × 0,97⁴⁹ ≈ 0,337 ; ≈ 0,782.)
- **Ex. 19** (p.354) : cinq enfants, deux filles et trois garçons ; pendant 7 jours, on tire au sort chaque jour qui fait la vaisselle. A « aucun garçon ne fait la vaisselle pendant les 7 jours » ; B « au moins une fille fait la vaisselle pendant les 7 jours ». (complément du lecteur : (2/5)⁷ = 128/78125 ; 1 – (3/5)⁷ = 75938/78125.)
- **Ex. 20** (p.354) : urne de deux blanches et trois noires. 1) Deux boules successivement sans remise : A « une noire puis une blanche » ; B « une blanche puis une noire ». 2) On tire une première boule sans la remettre : si elle est blanche, on ajoute une noire ; si elle est noire, on ajoute deux blanches ; on tire une deuxième boule. A' « dans l'ordre une blanche, une noire » ; B' « dans l'ordre une noire, une blanche ». (complément du lecteur : 3/10 ; 3/10 ; 8/25 ; 2/5.)

### Mathématiques et culture (p.355)

Girolamo Cardano (1501–1576), premier à jeter les bases de la théorie, probabilité comme fréquence relative. 1654 : Antoine Gombauld pose à Blaise Pascal (1623–1662) le problème du partage de l'enjeu d'un jeu inachevé ; échanges avec Pierre Fermat (1601–1665), fondements de la théorie moderne. Christian Huygens (1629–1695). Jean Bernoulli (1667–1748) : permutation et combinaison ; son frère Jacques : loi des grands nombres ; Daniel, fils de Jean (1738). Abraham de Moivre (1667–1754) : premier théorème limite (1733), loi normale, écart type. Six portraits.

### Vocabulaire et notations officiels

- Termes : expérience aléatoire, issue, univers des possibles, événement, événement élémentaire, événement certain, événement impossible, événement contraire, événements incompatibles, événement A ou B, événement A et B, fréquence théorique, probabilité sur E, équiprobabilité, indiscernables au toucher, dé non pipé, pièce bien équilibrée, expériences indépendantes, événements dépendants.
- Notations : E pour l'ensemble des issues (**pas Ω**) ; **p(A)** en minuscule dans le cours, P(A) dans les exercices 16 et 17 ; P(E) = ensemble des parties de E ; A̅ ; p(aᵢ) ; card(A)/N.
- Graphies « évènement » et « événement » employées indifféremment. Décimales au point (0.268, 0.5).

### Bornes de scope

- ✅ **INCLUS** : simulation et stabilisation de la fréquence ; langage des événements ; définition d'une probabilité sur un ensemble fini ; p(A̅), p(A ∪ B) ; équiprobabilité ; dénombrement des tirages simultanés, successifs avec et sans remise ; produit des probabilités pour des expériences indépendantes ; produit p₁ × p₂ × … × pₙ pour des événements successifs dépendants.
- ⛔ **ABSENT du manuel** (grep sur tout le texte) : « probabilité conditionnelle » et toute notation p(B/A) (le cours dit « la probabilité de A₂ si A₁ se réalise ») ; formule des probabilités totales ; « variable aléatoire » ; loi binomiale (l'exercice 18 se fait par produit). L'espérance et l'écart type d'une loi ne figurent que dans la page de culture (p.355).
- ⛔ Pas de définition de deux événements indépendants par p(A ∩ B) = p(A) × p(B) : le cours ne parle que d'**expériences** indépendantes, par convention (p.346).
- ⛔ Pas d'arbre de probabilités dans ce chapitre (aucun arbre imprimé, mot absent p.339–355) ; l'arbre de choix est au ch. 14.
- « loi de probabilité » n'apparaît qu'une fois (p.341, activité 3), sans définition.

### Écarts constatés

- **p.344, auto évaluation 1 — donnée insuffisante** : la probabilité que le client apprécie B ne se déduit pas des quatre données ; le nombre de clients appréciant B et C n'est pas fixé (il peut aller de 0 à 150, donc B de 150 à 300 clients).
- **p.353, ex. 14 B — erreur** : « trois jetons blancs » alors que la boîte ne contient que des rouges et des verts ; pris à la lettre, probabilité 0. [sic, verts]
- **p.352, ex. 11 — erreur** (recalculée) : l'énoncé demande de montrer que la probabilité du tirage simultané est supérieure ; c'est l'inverse : 3/45 = 1/15 ≈ 0,067 contre (3/10)² = 0,09.
- **p.347, auto évaluation 1** : une question 1) sans question 2) ; la suite attendue (la personne se souvient des essais précédents) manque.
- **p.348, auto évaluation 4** : renvoie à « l'activité 4 », c'est-à-dire à elle-même ; il faut lire 3.
- p.342 : E = {a₁, a₁, …, aₙ} [sic, a₁, a₂] ; p.344 « ai » sans indice.
- p.347, cours : pₙ est défini par « si l'événement Aₙ₋₁ se réalise » ; en général il faut que A₁, …, Aₙ₋₁ soient tous réalisés.
- p.343, auto évaluation 1 : « le chiffre obtenu » pour des nombres de 10 à 19 ; [sic, nombre]. p.340 : tableau dit « ci-contre » mais placé dessous. p.341 : numérotation 1) puis a., b. rattachés à « Combien y a-t-il d'issues » ; « tend-t-elle » [sic]. p.345 : « entreprise fabrique » [sic, Une entreprise]. p.349 : « joueur d'échec », « se décider » [sic]. p.353–354 : « bôite » [sic, boîte], « jetons rouge » [sic]. p.354, ex. 20 : la consigne « on tire une deuxième boule » est imprimée dans le seul second cas.
- p.355 : de Moivre dit « mathématicien français » puis « (anglais, 1667–1754) » ; légende « Blaise » pour Pascal.
- Doutes d'interprétation : p.344 act. 2 (trois boules indiscernables, « chacune dans une urne » : si les répartitions se comptent boule par boule, 27 issues équiprobables ; si seul le contenu des urnes compte, 10 issues non équiprobables) ; p.345 AE 5.4 ; p.351 ex. 6 C (orangé) ; p.348 AE 2 (« successivement » sans préciser sans remise).
- Aucun passage illisible.

### Notions du chapitre

1. Expérience aléatoire, simulation, fréquence et probabilité (p.340–341)
2. Langage des événements (p.342)
3. Probabilité sur un ensemble fini, événement contraire, réunion (p.341–343)
4. Équiprobabilité, p(A) = card(A)/N, tirages (p.343–345)
5. Expériences indépendantes, produit des probabilités (p.345–346)
6. Expériences successives dépendantes (p.347–348)
7. Problèmes : jeux, fiabilité, contrôle de qualité (p.349–354)
