# Audit — 07-fonctions-rationnelles-irrationnelles-trigonometriques

31 questions (quiz 5, pratique 7, boss 7, révision 6, défi 6) re-résolues à la main puis par sympy : **31 clés justes**.
`ordering` (révision 2) : un seul ordre valide. Lecture graphique (pratique 1) : zéro −1, asymptotes x = 2 et y = 1, ordonnée −1/2 en 0 ⇒ (x + 1)/(x − 2), clé juste.
Cours et résumé : calculs refaits, justes. Mesure 375 px : 0 débordement. « homographique », arcsin, réciproque, composée : absents.
Aucune formule du chapitre 8 n'est exigée (défi 3 se fait sans duplication ; boss 5 se contrôle par les valeurs remarquables, prérequis de la p.178).

## BLOCKER

Aucun.

## MAJOR

### M1. `cours.md`, section « Étudier x ↦ sin(ax + b)… » : exemple déjà publié
f(x) = sin(2x + π/3) sur [0 ; π], mêmes étapes, est l'exemple de `math-3eme-sec-sciences-exp/08-fonctions-trigonometriques/cours.md` (« Étudier f(x) = sin(2x + π/3) »). On passe à sin(2x + π/6), et on y ajoute la lecture du signe (voir M6). Figure : fichier `n3.svg` (code en annexe).

- « On veut tracer la courbe de x ↦ sin(2x + π/3). » → « On veut tracer la courbe de x ↦ sin(2x + π/6). »
- Exemple →

```
::: exemple f(x) = sin(2x + π/6) sur [0 ; π]

1. La période vaut π : l'intervalle [0 ; π] suffit.
2. f′(x) = 2 cos(2x + π/6).
3. f′(x) = 0 pour 2x + π/6 = π/2 ou 3π/2, soit x = π/6 ou 2π/3.
4. f croît jusqu'à 1 en π/6, décroît jusqu'à −1 en 2π/3, puis croît.
5. f(x) = 0 pour x = 5π/12 et x = 11π/12 : la courbe y coupe l'axe.
6. f(x) < 0 sur ]5π/12 ; 11π/12[ : la courbe y est sous l'axe.

:::
```
- Piège : « garder seulement 2x + π/3 entre 0 et π.** Pour x dans [0 ; π], la quantité 2x + π/3 va de π/3 à 7π/3. » → « garder seulement 2x + π/6 entre 0 et π.** Pour x dans [0 ; π], la quantité 2x + π/6 va de π/6 à 13π/6. »

### M2. `cours.md`, section « La fonction x ↦ √(ax + b) » : exemple déjà publié
√(2x + 4) est l'exemple (et la figure) de `math-3eme-sec-techniques/05-etude-fonctions/cours.md`. On passe à √(3x + 3). Figure : `n2.svg`.

- « Un carré d'aire 2x + 4 a pour côté √(2x + 4). » → « Un carré d'aire 3x + 3 a pour côté √(3x + 3). »
- Exemple →

```
::: exemple Étudier f(x) = √(3x + 3)

1. 3x + 3 ≥ 0 équivaut à x ≥ −1 : c'est l'ensemble de définition.
2. Pour x > −1, f′(x) = 3/(2√(3x + 3)) > 0 : f est croissante de 0 vers +∞.
3. À droite en −1, le taux (f(x) − 0)/(x + 1) tend vers +∞ : demi-tangente verticale.
4. En +∞, f(x)/x tend vers 0 : branche parabolique de direction (O, i⃗).

:::
```
- Piège : « remplacer y = √(2x + 4) par y² = 2x + 4 seul.** Le point (0 ; −2) vérifie » → « remplacer y = √(3x + 3) par y² = 3x + 3 seul.** Le point (2 ; −3) vérifie »

### M3. `02-boss.json` n° 1 : quasi-doublon
« Pour quels m l'équation f(x) = m n'a-t-elle aucune solution ? » est la tâche, sur la même famille (degré 2 sur degré 1), de `math-3eme-sec-math/06-fonction-derivee/exercices/04-defi.json` n° 4 (x²/(x − 1), clé ]0, 4[). Remplacement par l'inéquation trigonométrique qui manque (type p.178 et Ex. 24, autres données) :

```json
{
  "prompt": "Dans [0 ; 2π], quel est l'ensemble des solutions de l'inéquation suivante ?\ncos(x/2 + π/4) < 0",
  "options": [
    { "id": "a", "text": "]π/2 ; 2π]" },
    { "id": "b", "text": "[0 ; π/2[" },
    { "id": "c", "text": "]π/2 ; 5π/4]" },
    { "id": "d", "text": "]π/4 ; 2π]" }
  ],
  "correctOption": "a",
  "explanation": "On pose X = x/2 + π/4. Quand x décrit [0 ; 2π], X décrit [π/4 ; 5π/4]. Sur cet intervalle, cos X < 0 pour X ∈ ]π/2 ; 5π/4]. Alors x/2 > π/4, soit x > π/2 : l'ensemble est ]π/2 ; 2π]. Garder ]π/2 ; 5π/4], c'est donner les valeurs de X et non celles de x ; ]π/4 ; 2π] oublie de multiplier par 2 ; sur [0 ; π/2[, le cosinus est positif.",
  "difficulty": 2
}
```
Conséquence : dans `chapter.json`, retirer `"math.ana.extremum-valeur-et-antecedent-confondus"` de `coursePitfalls` (l'option b de l'ancien n° 1 était son seul porteur).

### M4. `03-revision.json` n° 1 : donnée du manuel et quasi-doublon
g(x) = sin(2x − π/3) avec (g(x + π/2) − g(π/2))/x est mot pour mot l'activité 1, 2) a, p.176 ; la même tâche est dans `math-3eme-sec-techniques/06-fonctions-circulaires/exercices/03-revision.json` n° 2. De plus l'explication est fausse pour −2 : « ignore le cosinus de 2π/3 » donnerait 2. Nouvelle version (cosinus, autre point) :

```json
{
  "prompt": "Dans un tableur, A2 contient un réel x proche de 0, avec x ≠ 0. On saisit en B2 puis en C2 les formules suivantes.\n=COS(3*(A2+PI()/6)+PI()/3)\n=(B2-COS(5*PI()/6))/A2\nDe quel nombre C2 s'approche-t-il quand A2 tend vers 0 ?",
  "options": [
    { "id": "a", "text": "−3/2" },
    { "id": "b", "text": "3/2", "misconceptionTag": "math.der.signe-derivee-cosinus" },
    { "id": "c", "text": "−3√3/2" },
    { "id": "d", "text": "−1/2", "misconceptionTag": "math.trig.coefficient-interne-oublie" }
  ],
  "correctOption": "a",
  "explanation": "C2 calcule le taux d'accroissement en π/6 de g(x) = cos(3x + π/3), car g(π/6) = cos(5π/6). Sa limite est g′(π/6) = −3 sin(5π/6) = −3 × 1/2 = −3/2. Le nombre 3/2 oublie le signe − de la dérivée du cosinus, −1/2 oublie le facteur 3 et −3√3/2 vient de 3 cos(5π/6), où l'on a gardé le cosinus au lieu de passer au sinus.",
  "difficulty": 2
}
```

### M5. `01-pratique.json` n° 5 : raisonnement non enseigné (point 1 de l'auteur : confirmé)
Écarter 9 et 6π demande « la différence de deux périodes est une période », absent du cours et du manuel. La question répète aussi le quiz n° 3 (multiples d'une période). Remplacement par une lecture graphique de courbe de type tangente (type Auto évaluation 1 p.175, autre période), décidable par la définition seule. Figure `n1.svg` à la place de `[FIGURE]` :

```json
{
  "type": "multi",
  "prompt": "La courbe ci-dessous, avec ses asymptotes verticales, est celle d'une fonction périodique f. Le même motif se répète indéfiniment des deux côtés.\n[FIGURE]\nCoche tous les réels qui sont des périodes de f.",
  "options": [
    { "id": "a", "text": "−6" },
    { "id": "b", "text": "1,5" },
    { "id": "c", "text": "4,5" },
    { "id": "d", "text": "9" },
    { "id": "e", "text": "3" },
    { "id": "f", "text": "0" }
  ],
  "answerKey": { "correct": ["a", "d", "e"] },
  "explanation": "La translation de vecteur 3i⃗ envoie chaque branche sur la suivante : 3 est une période. Ses multiples non nuls aussi : −6 = (−2) × 3 et 9 = 3 × 3. Le réel 1,5 ne convient pas : f(0) = 0, mais f n'est pas définie en 0 + 1,5. De même pour 4,5, abscisse d'une asymptote. Enfin 0 est exclu par la définition.",
  "difficulty": 2
}
```

### M6. Signe et inéquations trigonométriques non enseignés (point 3 : lacune confirmée)
Notion 7 de la fiche, p.178, Ex. 23-24 : rien dans le cours, alors que boss n° 6 utilise déjà le signe de sin sur [π ; 2π]. Se corrige par l'étape 6 de M1, la question M3 et le rappel suivant (`cours.md`, même section) :

« Rappels utiles : sin X = 0 équivaut à X = kπ, et cos X = 0 équivaut à X = π/2 + kπ, avec k ∈ Z. » →

```
Rappels utiles, avec k ∈ Z :

- sin X = 0 équivaut à X = kπ, et cos X = 0 équivaut à X = π/2 + kπ ;
- sin X > 0 sur ]0 ; π[ et sin X < 0 sur ]π ; 2π[ ;
- cos X > 0 sur ]−π/2 ; π/2[ et cos X < 0 sur ]π/2 ; 3π/2[.

Pour le signe de sin(ax + b) ou de cos(ax + b), on pose X = ax + b, on cherche l'intervalle décrit par X, puis on revient à x.
```
`resume.md`, dernière puce : « lire le signe de f′, puis translater de kT i⃗. » → « lire le signe de f′, puis translater de kT i⃗ ; pour le signe de f, poser X = ax + b et suivre l'intervalle décrit par X. »
On n'ajoute pas la résolution générale sur IR : elle appartient au chapitre 8. L'étude de tg est ⛔ dans la fiche ; la courbe lue en M5 suffit.

## MINOR

- **m1. `01-pratique.json` n° 6** : k est exactement la fonction k de l'Auto évaluation 1 p.177. « k(x) = x − sin²x + cos²x » → « k(x) = 2x − 3sin²x + cos²x » ; clé −1 → **−2** ; explication → « On dérive les carrés : (sin²x)′ = 2 sin x cos x et (cos²x)′ = −2 cos x sin x. Donc k′(x) = 2 − 6 sin x cos x − 2 sin x cos x = 2 − 8 sin x cos x. En π/4, sin x cos x = 1/2, d'où k′(π/4) = 2 − 4 = −2. »
- **m2. `03-revision.json` n° 6** : cos x/(1 − sin x) est la fonction H de l'Auto évaluation 2 p.177. Énoncé → « Sur chaque intervalle où sin x/(1 + cos x) est définie, quelle est sa dérivée ? » ; options a « −1/(1 + cos x) », b « −cos x/sin x » (étiquette inchangée), c « 1/(1 + cos x) » (clé), d « 1/(1 + cos x)² » ; explication → « Le numérateur de la dérivée est cos x (1 + cos x) − sin x × (−sin x) = cos x + 1, car cos²x + sin²x = 1. Il se simplifie avec (1 + cos x)² : la dérivée est 1/(1 + cos x). Dériver séparément le haut et le bas donne −cos x/sin x. »
- **m3. `03-revision.json` n° 3** : « 4x − 1 sur 2x + 6 » reprend le `::: verifie` du cours ((4x − 1)/(2x − 6), même réponse y = 2). l1 → « 10x − 1 sur 2x + 6 », r1 → « y = 5 », explication « soit 4/2 = 2 puis » → « soit 10/2 = 5 puis ».
- **m4. `02-boss.json` n° 5, explication** : « la pente vaut 2, −1 puis −2 : aucune de ces listes ne convient. Ne garder que π/3 oublie les deux solutions situées aux bornes. » → « la pente vaut 2, −1 puis −2 : ces réels ne conviennent pas. Il ne faut pas oublier 0 et π, situés aux bornes. » (aucune option ne garde π/3 seul).
- **m5. `quiz.json` n° 3** : « 25 + 1 » et « 5 + 1/5 » sont des sommes non effectuées, de forme étrange. → « 26 » et « 8 ».
- **m6 (RETIRÉ, erreur de l'auditeur : voir Contre-vérification). `04-defi.json`** : aucune question de difficulté 4, contre une dans les défis 03 à 06. n° 6 (aire constante) : `"difficulty": 3` → `4`.
- **m7. `04-defi.json` n° 2** : plus petite valeur de AM², voisin du ch. 06 défi n° 1 (distance minimale d'un point à y = x²). Courbe, réduction et type de réponse diffèrent : **gardé**.
- **m8. `cours.md`** : les 5 figures sont des `<svg>` nus, sans légende ; tous les autres chapitres du sujet emploient `::: figure <légende>`. Encadrer chacune par `::: figure …` et `:::` (ligne vide autour du bloc), avec, dans l'ordre :
  1. `::: figure La courbe suit ses asymptotes x = −1 et y = 3, qui se coupent en I`
  2. `::: figure Un maximum local en 0, un minimum local en 2, et deux asymptotes qui se coupent en I`
  3. `::: figure La courbe de √(3x + 3) part verticalement du point A(−1 ; 0), puis monte de moins en moins vite`
  4. `::: figure La courbe de x − E(x) : le même segment se répète à chaque entier`
  5. `::: figure Sur [0 ; π], la courbe de sin(2x + π/6) monte jusqu'en π/6, descend jusqu'en 2π/3, puis remonte`

## Points de l'auteur

1. Pratique n° 5 : oui, à remplacer (M5).
2. Gabarits : **deux faux positifs**. Révision n° 4 emploie la dérivée a/(2√(ax + b)) et des erreurs propres à la racine ; le ch. 04 n° 7 porte sur 1/x. Boss n° 4 demande une discussion sur le signe de x avant d'élever au carré ; le ch. 06 n° 3 est un tableau de signes de polynôme. Seule la phrase d'énoncé est commune.
3. Inéquations : lacune réelle (M6, M3). Courbe de tg : pas de tâche d'étude au programme ; lecture ajoutée (M5).

## Figures

Six figures rendues en PNG et regardées : courbes, asymptotes, extremums, points pleins et vides justes ; rien de coupé, pas de fuite de clé. L'étiquette « x = −1 » est lisible, à gauche de l'asymptote, sans chevauchement. Les trois figures nouvelles ont été rendues et regardées aussi.

## Doublons

Énoncés, options et cours cherchés par motif dans tous les `content/math-*` ; énoncés de 3ᵉ math 07-08, sciences exp. 07-08, techniques 05-06, bac info 05 et 3ᵉ info 02-06 lus un par un. Aucune des questions de remplacement n'y figure (données ni tâche ; voisin le plus proche de M3 : cos(x + π/3) ≥ 1/2, `math-3eme-sec-sciences-exp/13-trigonometrie` boss n° 6, sans coefficient de x et sur le cercle).

## Verdict

**À corriger avant merge** : 0 BLOCKER, 6 MAJOR, 7 MINOR à appliquer (m1 à m6 et m8 ; m7 : rien à faire). Contre-vérification utile sur M1 à M6, m1 et m2, puis gates et mesure 375 px.

## Annexe — code des trois figures

```python
import sys,math
sys.path.insert(0,'/home/user/yahia-quest-content/FableEtudes/campagnes/maths-3eme-sec-info')
from svgplot import *
o='./'  # dossier de sortie
# pratique 5 : tg(pi x/3), zeros multiples de 3, asymptotes 1,5+3k
r=Repere(-4.8,8,-3,3,w=320,h=210,title="Courbe périodique et ses asymptotes verticales en tirets",grads_x=[(k,'') for k in(-3,3,6)],grads_y=[(-1,''),(1,'')])
for k,t in((-3,'−3'),(3,'3'),(6,'6')): r.texte(k,0,t,12,15)
r.texte(0,1,'1',-10,4);r.texte(0,-1,'−1',12,4)
for a in(-4.5,-1.5,1.5,4.5,7.5): r.pointilles(a,-3,a,3)
for a,t in((-1.5,'−1,5'),(1.5,'1,5'),(4.5,'4,5')): r.texte(a,-3,t,0,12)
f=lambda x: math.tan(math.pi*x/3)
for k in range(-1,3): r.courbe(f,3*k-1.5+.02,3*k+1.5-.02,n=300)
r.courbe(f,7.5+.02,8,n=60)
open(o+'n1.svg','w').write(r.svg())
r=Repere(-3,7,-1,5,w=300,h=200,title="Courbe de la fonction racine carrée de 3x + 3",grads_x=[-2,-1,1,2,3,4,5,6],grads_y=[1,2,3,4])
r.courbe(lambda x: math.sqrt(3*x+3) if x>=-1 else 1/0,-1,7,n=400)
r.vecteur(-1,0,-1,1.2); r.point(-1,0,"A",-6,-8,c=O)
open(o+'n2.svg','w').write(r.svg())
P=math.pi
r=Repere(-.25,P+.25,-1.4,1.5,w=300,h=200,title="Courbe de sin(2x + π/6) sur l'intervalle de 0 à π",grads_x=[(P/6,''),(5*P/12,''),(2*P/3,''),(11*P/12,''),(P,'π')],grads_y=[(-1,'−1'),(1,'1')])
r.pointilles(P/6,0,P/6,1); r.pointilles(2*P/3,0,2*P/3,-1)
r.texte(P/6,0,'π/6',0,14);r.texte(5*P/12,0,'5π/12',-18,15);r.texte(2*P/3,0,'2π/3',-4,-6);r.texte(11*P/12,0,'11π/12',-15,-7)
r.courbe(lambda x: math.sin(2*x+P/6),0,P,n=240)
r.point(P/6,1,c=O); r.point(2*P/3,-1,c=O)
open(o+'n3.svg','w').write(r.svg())
```

## Contre-vérification

Portée : le diff depuis `2cf3ea6aa`, et lui seul.

- **m6 retiré, à tort demandé** : `schema.ts` ligne 713 borne la difficulté d'une question à 1-3 ; seul l'exercice va jusqu'à 4 (ligne 1043). Aucun défi du sujet n'a de question à 4 : j'avais compté la difficulté de l'exercice. L'auteur a eu raison de ne pas l'appliquer.
- **Questions remplacées ou retouchées** : clés recalculées par sympy, toutes justes et uniques. Pratique n° 5 (−6, 9 et 3), pratique n° 6 (−2), boss n° 1 (]π/2 ; 2π]), révision n° 1 (−3/2), n° 3 (y = 5), n° 6 (1/(1 + cos x)), quiz n° 2 (−15). Boss n° 5 : explication corrigée. Aucune clé n'est l'option la plus longue.
- **Erreurs citées** : chacune redonne son distracteur (révision n° 1 : 3/2, −1/2, −3√3/2 ; révision n° 6 : −cos x/sin x ; boss n° 1 : ]π/2 ; 5π/4] et ]π/4 ; 2π]).
- **Quiz réordonné** : difficultés 1, 1, 2, 2, 2 ; clés et explications ont suivi leur question.
- **Cours et résumé** : exemples √(3x + 3) et sin(2x + π/6), pièges, rappels de signe et méthode X = ax + b justes ; rien du chapitre 8 n'est exigé.
- **Déjà résolu dans un cours ?** Non, pour aucun remplacement (recherche dans tous les `content/math-*`, écritures équivalentes comprises). Les plus proches sont cos(x − π/6) > 0 et cos(x − π/6) ≤ 0 (3ᵉ math ch. 15, sciences exp. ch. 13) : autres données, sans coefficient de x, sur IR.
- **Figures** : les 7 du chapitre regardées en PNG, justes, lisibles, légendes conformes, 5 blocs `::: figure` pour 5 dessins du cours.
- **`coursePitfalls`** : chaque étiquette est portée par un distracteur, et chaque étiquette portée est listée.
- **375 px** : 255 éléments mesurés, 0 débordement. Les autres gates n'ont pas été lancés ici.

**Verdict : PUBLIABLE**, sous réserve des gates de la CI. Aucun défaut restant.
