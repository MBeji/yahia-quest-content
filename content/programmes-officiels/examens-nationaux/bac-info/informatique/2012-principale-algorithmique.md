---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: algorithmique et programmation
session: 2012
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2012-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Algorithme/algorithme-2012-principale.pdf"
consulte_le: 2026-12-23
sha256: 7f3f8d08fa7a3ecd93978a15b5e246b4ecf714dfab8b1d4f71e49fd22880d21b
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2012 — SESSION PRINCIPALE — SECTION : Sciences de l'Informatique — Épreuve : Algorithmique et Programmation — Durée : 3h — Coefficient : 2,25 — pages numérotées « 1/4 », « 2/4 » (la page 3 est tronquée à la source, la page 4 manque).

## Exercice 1 (3,5 points)

Soient les tableaux de déclarations des types et des objets suivants :

```
Types
Jours = (Lundi, Mardi, Mercredi, Jeudi, Vendredi, Samedi, Dimanche)
Enreg = Enregistrement
             Jrs : Jours
             CodeArt : Chaîne [10]
             QteVendue : Réel
        Fin Enreg
Article = Fichier de Enreg
Fiche = Fichier d'Entier
Vect = Tableau [Lundi .. Dimanche] de Enreg
```

| Objet | Nature/Type | Rôle |
| --- | --- | --- |
| Va | Vect | Vecteur d'articles vendus |
| Fa | Article | Fichier d'articles vendus |
| Fe | Fiche | Fichier d'entiers |
| Avend | Enreg | Les données d'un article vendu |
| Test | Booléen | Variable booléenne |
| R | Réel | Variable réelle |
| Cj | Jours | Compteur |
| Ft | Texte | Fichier contenant les noms des articles |

Recopier le tableau suivant sur votre feuille de copie puis le compléter en mettant dans la 2ᵉᵐᵉ colonne la lettre "**V**" si l'instruction donnée dans la 1ᵉʳᵉ colonne est valide ou par "**F**" dans le cas contraire, tout en justifiant la réponse si l'instruction est non valide.

| Instruction | Validité de l'instruction | Justification (Si Faux) |
| --- | --- | --- |
| Pour Cj de Mardi à Samedi Faire<br>&nbsp;&nbsp;Va[Cj].Jrs ← Cj<br>Fin Pour | | |
| Ecrire (Fa, Avend.CodeArt) | | |
| Lire (Avend.Jrs) | | |
| Test ← Fin_Fichier(Ft) = Faux | | |
| Ecrire (Fe, R) | | |
| Test ← Va[Lundi] > Va[Jeudi] | | |

## Exercice 2 (3,5 points)

Soient l'algorithme et le tableau de déclaration de nouveaux types suivants :

```
0) Def Proc Inconnue (N : Entier  ; Var M : Mat)
1) Pour L de 1 à N Faire
           Pour C de 1 à L Faire
                   M[L, C] ← 1
                   Pour P de C-1 à 1 Faire (pas -1)
                           M[L, P] ← M[L, P] + M[L, P-1]
                   Fin Pour
           Fin Pour
   Fin Pour
2) Fin Inconnue
```

[sic : pour P = 1, l'algorithme lit M[L, 0], case hors du tableau 10 x 10.]

**Tableau de déclaration des nouveaux types**

| Type |
| --- |
| Mat = Tableau de 10 x 10 d'entiers |

**Questions :**

a) Dresser le tableau de déclaration des objets locaux de la procédure **Inconnue**.
b) Quel est le résultat retourné par cette procédure pour N = 4 ?
c) En déduire le rôle de cette procédure.

## Exercice 3 (4 points)

Soit la formule suivante qui permet de déterminer une valeur approchée de **Cos(x)** :

Cos(x) = 1 − x²/2! + x⁴/4! − x⁶/6! + …

Ecrire un algorithme d'un programme intitulé **Calcul_Cos** qui permet de :

- saisir un réel **x** appartenant à l'intervalle **[-1, 1]**,
- calculer et afficher une valeur approchée de **Cos(x)** en utilisant la formule donnée ci-dessus. Le calcul s'arrête lorsque la différence entre deux termes consécutifs devient inférieure à **10⁻⁴**.

## Problème (9 points)

**Louis Braille**, est l'inventeur du système d'écriture tactile à points saillants, à l'usage des personnes aveugles ou fortement malvoyantes.

[Figure à droite : cellule Braille rectangulaire de 3 lignes et 2 colonnes, points numérotés ① ④ / ② ⑤ / ③ ⑥ ; le bas de la figure est coupé.]

En Braille standard :

- Un caractère est représenté par six poi[nts numérotés de 1 à 6 et …] [illisible : ligne coupée à mi-hauteur]

[fin du sujet absente du PDF : fichier tronqué à la source]
