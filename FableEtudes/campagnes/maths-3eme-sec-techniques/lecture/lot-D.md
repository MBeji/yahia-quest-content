# Lot D — lecture du manuel 222351 (3ème année, Sciences techniques) : fiches 9, 10 et 11

## 2.9 Chapitre 9 — Probabilités (manuel 222351, p.149–165)

**1ʳᵉ partie, chapitre 9.** Titre imprimé : « PROBABILITÉS ». Exergue (p.149) : « Ne compter que sur le hasard est fou ; ne pas compter sur le hasard est plus fou encore ». Rémy de Gourmont. Plan effectif : Introduction (activités 1 à 3, p.149–151) ; Cours : PROBABILITÉ D'UN ÉVÈNEMENT (p.152–154), PROPRIÉTÉS D'UNE PROBABILITÉ (p.154–157) ; Résumé (p.158) ; Exercices et Problèmes (p.159–164, 29 exercices) ; Math et Culture (p.165).

### Introduction (p.149–151)

- **Texte d'introduction** (p.149) : un phénomène déterminé par une loi connue permet des prévisions (d = v . t donne la distance en fonction de la vitesse et du temps, le chauffeur peut **prévoir** son heure d'arrivée) ; dans une partie de pile ou face on ne peut pas dire à l'avance ce qui sortira : « Un tel phénomène est dit **aléatoire**. » Question posée : accepteriez-vous de jouer si pile fait gagner 1 dinar et face perdre 2 dinars ? « Vraisemblablement non, car on pense intuitivement que face a **autant de chance** de sortir que pile ! » « L'objet de la probabilité c'est l'étude des **phénomènes aléatoires**. »
- **Activité 1** (p.149–150) : dé cubique, faces numérotées 1, 2, 3, 4, 5, 6 ; on le lance une fois et on lit le numéro de la face supérieure. « Le lancer du dé est une épreuve. Le résultat de la lecture est une **éventualité**. » 1) 7 est-il une éventualité ? et 5 ? 2) ensemble de toutes les éventualités : « On le note Ω et on l'appelle **univers** des cas possibles » ; compléter Ω = {…}. 3) éventualités où le nombre lu est pair : « L'ensemble A de ces éventualités est appelé un **évènement** ». 4) déterminer l'évènement B : « Le nombre lu est multiple de 3 ». 5) a) C : « obtenir la face numérotée 4 » ; compléter C = {…} ; « C est appelé un évènement **élémentaire** » ; b) déterminer tous les évènements élémentaires de Ω. 6) déterminer « Obtenir le numéro 1 ou 2 ou 3 ou 4 ou 5 ou 6 » et « Obtenir un numéro supérieur à 7 » ; « Ω est appelé l'évènement **certain**. ∅ est appelé l'évènement **impossible**. »
  - (complément du lecteur) Ω = {1, 2, 3, 4, 5, 6} ; A = {2, 4, 6} ; B = {3, 6} ; C = {4}.
- **Activité 2** (p.150) : même univers Ω = {1, 2, 3, 4, 5, 6}. 1) D : « obtenir un nombre non multiple de 3 » ; a) déterminer D ; « D s'appelle l'évènement **contraire** de B et noté B̄ » ; b) déterminer B ∪ B̄ et B ∩ B̄. 2) déterminer l'évènement contraire de Ω.
  - (complément du lecteur) D = {1, 2, 4, 5} ; B ∪ B̄ = Ω ; B ∩ B̄ = ∅ ; Ω̄ = ∅.
- **Tableau « Définitions et langage probabiliste »** (p.150) et **Remarque** (p.151) : voir « Résultats à retenir ».
- **Activité 3** (p.151) : deux dés distincts D₁ et D₂, faces numérotées de 1 à 6 ; on observe les numéros des deux faces supérieures ; le couple (3, 5) signifie 3 sur D₁ et 5 sur D₂. 1) a) déterminer l'univers Ω ; combien contient-il d'éléments ? b) A : « La somme des numéros inscrits sur les deux faces supérieures est égale à 8 » ; compléter A = {…}, Ā = {…}. 2) B : « le produit des numéros obtenus est un multiple de 5 » ; a) déterminer B ; b) déterminer « A ou B » puis « A et B ».
  - (complément du lecteur) card Ω = 36 ; A = {(2,6), (3,5), (4,4), (5,3), (6,2)} ; B = couples contenant au moins un 5, 11 éléments ; A ∩ B = {(3,5), (5,3)} ; card(A ∪ B) = 14.

### Cours — Activités

**Probabilité d'un évènement** (p.152–154)

- **Activité 4** (p.152) : urne de trois boules blanches numérotées de 1 à 3 et cinq boules vertes numérotées de 1 à 5, indiscernables au toucher ; on tire au hasard une boule. Ω = {B₁, B₂, B₃, V₁, V₂, V₃, V₄, V₅}. Chaque boule a « une chance sur huit » d'être tirée : « On traduit ce fait, en disant que : la probabilité de chaque événement élémentaire est égale à 1/8 ». Évènements : A « la boule tirée est blanche » ; B « la boule tirée porte un numéro supérieur ou égal à 4 » ; C « la boule tirée est verte et porte un numéro pair ». A = {B₁, B₂, B₃}, « trois chances sur huit », « on écrit p(A) = 3/8 ». 1) déterminer B et C, donner p(B) et p(C). 2) a) déterminer A ∪ B ; b) déterminer p(A ∪ B) et vérifier que p(A ∪ B) = p(A) + p(B) ; c) a-t-on p(B ∪ C) = p(B) + p(C) ?
  - (complément du lecteur) B = {V₄, V₅}, p(B) = 1/4 ; C = {V₂, V₄}, p(C) = 1/4 ; p(A ∪ B) = 5/8 ; p(B ∪ C) = 3/8 ≠ 1/2, car B ∩ C = {V₄}.
- **Activité 5** (p.153) : (Ω, 𝒫(Ω), p) espace probabilisé fini, Ω = {e₁, e₂, …, eₙ}. Montrer que Σ_{i=1}^{n} p({eᵢ}) = 1 (formule encadrée).
- **Activité 6** (p.153) : Ω = {e₁, e₂, e₃}, p({e₁}) = 1/4 et p({e₂}) = 1/5. a) montrer que p({e₃}) = 11/20 ; b) déterminer 𝒫(Ω) et calculer la probabilité de chacun de ses éléments.
  - (complément du lecteur) p(∅) = 0 ; p({e₁, e₂}) = 9/20 ; p({e₁, e₃}) = 4/5 ; p({e₂, e₃}) = 3/4 ; p(Ω) = 1.
- **Activité 7** (p.153) : (Ω, 𝒫(Ω), p) espace probabilisé fini. 1) A₁, A₂, …, A_k évènements deux à deux incompatibles : montrer que p(A₁ ∪ A₂ ∪ … ∪ A_k) = p(A₁) + p(A₂) + … + p(A_k). 2) Ω = {e₁, …, eₙ}, n ∈ ℕ*. « Dans le cas ou tous les réels p({eᵢ}) 1 ≤ i ≤ n, sont égaux on dit que les évènements élémentaires sont équiprobables ». a) montrer qu'alors p({eᵢ}) = 1/n pour tout i ∈ {1, …, n} ; b) A ∈ 𝒫(Ω) tel que Card A = m (0 ≤ m ≤ n) : montrer que p(A) = m/n = card A / card Ω.

**Propriétés d'une probabilité** (p.154–157)

- **Activité 8** (p.154–155) : (Ω, 𝒫(Ω), p) espace probabilisé fini. Démontrer P₁, P₂, P₃ (énoncés dans « Résultats à retenir »). Le manuel démontre P₃ :
  - A ∪ B = (A−B) ∪ (B−A) ∪ (A ∩ B), parties deux à deux disjointes, donc p(A ∪ B) = p(A−B) + p(B−A) + p(A ∩ B) (1).
  - A = (A−B) ∪ (A ∩ B), parties disjointes, donc p(A) = p(A−B) + p(A ∩ B), d'où p(A−B) = p(A) − p(A ∩ B) (2).
  - De même p(B−A) = p(B) − p(A ∩ B) (3).
  - (1), (2) et (3) donnent p(A ∪ B) = p(A) + p(B) − p(A ∩ B).
  - *Figure (p.155)* : diagramme de deux ellipses sécantes ; B (jaune, en haut à gauche) et A (bleue, en bas à droite), étiquettes B et A reliées par un trait ; les trois zones sont notées « B−A », « A ∩ B » (au centre) et « A−B ».
- **Activité 9** (p.155) : montrer que pour tous A, B et C de 𝒫(Ω), p(A ∪ B ∪ C) = p(A) + p(B) + p(C) − p(A ∩ B) − p(A ∩ C) − p(B ∩ C) + p(A ∩ B ∩ C).
- **Activité 10** (p.157) : reprendre l'exercice résolu 3 (jetons) avec un tirage successif **avec remise**.
  - (complément du lecteur) card Ω = 12³ = 1728 ; p(A) = (27 + 64 + 125)/1728 = 1/8 ; p(B) = 360/1728 = 5/24 ; p(C) = 2/3.

### Cours — Définitions, théorèmes, propriétés à retenir (VERBATIM)

> **Définitions et langage probabiliste** (p.150) — « Soit une épreuve dont l'univers des cas possibles est Ω »
>
> | Langage ensembliste | Langage probabiliste |
> |---|---|
> | A : une partie de Ω ou un sous-ensemble de Ω | A est un évènement |
> | A = Ω | A est l'évènement certain |
> | A = ∅ : ensemble vide | A est l'évènement impossible |
> | e : un élément de Ω, e ∈ Ω | e est une éventualité ou un cas possible. |
> | {e} est un singleton, {e} ⊂ Ω | {e} est un évènement élémentaire |
> | A ∪ B est la réunion de A et B | A ∪ B est l'évènement « A ou B » |
> | A ∩ B est l'intersection de A et B | A ∩ B est l'évènement « A et B » |
> | Ā = C_Ω A est le complémentaire de A dans Ω | Ā est l'évènement contraire de A. |
> | Si A ∩ B = ∅ ; A et B sont deux parties disjointes de Ω. | A et B sont deux évènements incompatibles. |

> **Remarque** (p.151) — « L'ensemble des parties de Ω est noté 𝒫(Ω). Soit A une partie de Ω, on écrit : A ⊂ Ω ou A ∈ 𝒫(Ω) »

> **Définition** (p.153) — « Ω étant un ensemble fini et 𝒫(Ω) l'ensemble des parties de Ω. On appelle probabilité définie sur 𝒫(Ω) toute application p : 𝒫(Ω) → [0,1] vérifiant : a) p(Ω) = 1 b) Pour tout (A, B) de 𝒫(Ω) x 𝒫(Ω) tel que A ∩ B = ∅. On a p(A ∪ B) = p(A) + p(B). • Le triplet (Ω, 𝒫(Ω), p) est appelé espace probabilisé fini. »

> **Formule encadrée** (p.153, activité 5) — « Σ_{i=1}^{n} p({eᵢ}) = 1 »

> **Théorème** (p.154) — « Soit (Ω, 𝒫(Ω), p) un espace probabilisé fini tel que tous les évènements élémentaires sont équiprobables. Pour tout évènement A de 𝒫(Ω) on a : p(A) = m/n = card A / card Ω »

> **Note en marge** (p.154) — « Dans le cas d'équiprobabilité on dit que : p(A) = nombre des cas favorables / nombre des cas possibles »

> **Propriétés** (p.154–155, énoncées dans l'activité 8, étiquettes encadrées)
> **P₁** « Pour tout A de 𝒫(Ω) ; p(Ā) = 1 – p(A). En déduire que p(∅) = 0 »
> **P₂** « Pour tous A et B de P(Ω), si A ⊂ B alors p(A) < p(B) » **[sic]** — version juste : p(A) ≤ p(B) (l'inégalité est large : A = B, ou B−A de probabilité nulle, donnent l'égalité).
> **P₃** « Pour tous A et B de P(Ω), p(A ∪ B) = p(A) + p(B) − p(A ∩ B) »

### Exemples et exercices résolus

- **Exercice résolu** (p.154) — On lance trois fois de suite une pièce équilibrée. 1) Déterminer l'univers. 2) Probabilité de A : « obtenir deux fois pile » ; B : « obtenir pile au premier lancer et face au troisième lancer » ; C : « obtenir au moins une fois face ».
  **Solution** : 1) P et F désignent pile et face ; une éventualité est un triplet de l'ensemble {P, F} ; (F, P, F) est noté FPF. Ω = {PPP, PPF, PFP, PFF, FPP, FPF, FFP, FFF}, card Ω = 8. 2) La pièce étant non truquée, les évènements élémentaires sont équiprobables ; pour tout w ∈ Ω, p({w}) = 1/8. A = {PPF, PFP, FPP}, p(A) = 3/8 ; B = {PPF, PFF}, p(B) = 1/4 ; C = Ω−{PPP}, p(C) = 7/8.
- **Exercice 1** (p.155–156) — Dans une ville 50 % des habitants parlent le français, 20 % l'anglais et 10 % les deux à la fois. Un habitant est pris au hasard. Probabilité que l'habitant a) parle le français ou l'anglais ; b) ne parle ni français ni anglais ; c) parle le français sans parler anglais.
  **Solution** : p(F) = 0,5 ; p(A) = 0,2 ; p(F ∩ A) = 0,1. a) p(F ∪ A) = 0,5 + 0,2 – 0,1 = 0,6. b) p(complémentaire de F ∪ A) = 1 – 0,6 = 0,4. c) p(F−A) = p(F) – p(F ∩ A) = 0,5 − 0,1 = 0,4.
- **Exercice 2** (p.156–157) — On tire simultanément et au hasard 5 cartes d'un jeu ordinaire de 32 cartes. Probabilité de A : « obtenir exactement trois cartes cœurs » ; B : « obtenir au moins une carte cœur » ; C : « obtenir 2 as et 3 cartes carreaux ».
  **Solution** : rappel : 32 cartes = huit « valeurs » (sept, huit, neuf, dix, valet, dame, roi, as) dans quatre « couleurs » (trèfle, pique, cœur, carreau). Ω est l'ensemble des parties de 5 cartes parmi 32 : C₃₂⁵ = 201376 cas, équiprobables car le tirage est au hasard.
  a) 3 cœurs parmi 8 et 2 « non cœur » parmi 24 : card(A) = C₈³ × C₂₄² = 15456 ; p(A) = 69/899 ≈ 0,077.
  b) B̄ : « les cinq cartes tirées ne sont pas des cartes cœurs » ; imprimé « Ainsi card (B) = C₂₄⁵ = 42504 » **[sic]** — version juste : card(B̄) ; p(B̄) = 42504/201376 = 759/3596 ≈ 0,211, d'où p(B) = 1 – p(B̄) = 2837/3596 ≈ 0,789.
  c) « il faut éviter le raisonnement faux : choisir 2 as parmi 4 puis choisir 3 cœurs parmi 8 » **[sic]** — version juste : 3 **carreaux** parmi 8. Un cas favorable : « l'as carreau, un as non carreau, deux carreau parmi 7 et d'une carte ni as ni carreau parmi 21 **ou** 2 as non carreaux et 3 cartes carreaux parmi 7 ». card C = C₁¹ × C₃¹ × C₇² × C₂₁¹ + C₃² × C₇³ = 1428 ; p(C) = 51/7192 ≈ 0,007.
  (complément du lecteur) 1428 = 1323 + 105 ; tous les calculs ont été refaits et sont justes. C se lit « exactement 2 as et exactement 3 carreaux ».
- **Exercice 3** (p.157) — Une boîte contient 3 jetons blancs, 4 rouges et 5 noirs, indiscernables au toucher. On tire au hasard trois jetons successivement sans remise. Probabilité de A : « les trois jetons tirés sont de la même couleur » ; B : « … tous de couleurs différentes » ; C : « … de deux couleurs différentes seulement ».
  **Solution** : Ω est l'ensemble des arrangements de 3 jetons parmi 12 ; imprimé « Card Ω = A₁₃³ = 12 x 11 x 10 = 1320 » **[sic]** — version juste : A₁₂³.
  a) Card A = A₃³ + A₄³ + A₅³ = 90 ; p(A) = 90/1320 = 3/44.
  b) un blanc, un rouge et un noir dans un ordre quelconque ; imprimé « Card A = A₃¹ × A₄¹ × A₅¹ × 3! = 360 » **[sic]** — version juste : Card B ; p(B) = 360/1320 = 3/11.
  c) C̄ = A ∪ B ; A ∩ B = ∅, donc p(C̄) = 3/44 + 3/11 = 15/44 ; p(C) = 1 – 15/44 = 29/44.

### Activités calculatrice / logiciel

Aucune dans ce chapitre.

### Résumé du chapitre (p.158, VERBATIM)

> « Soit (Ω, 𝒫(Ω), p) un espace probabilisé fini. p(Ω) = 1, p(Ø) = 0. Pour tout A ∈ 𝒫(Ω), p(A) ∈ [0, 1] ; p(Ā) = 1 − p(A) »

> « Pour tout (A,B) ∈ 𝒫(Ω) x 𝒫(Ω), p(AUB) = p(A) + p(B) – p(A ∩ B) ; p(A−B) = p(A) – p(A ∩ B) »

> « Si les évènements élémentaires sont équiprobables, pour tout événement A on a : p(A) = card A / card Ω = nombre des cas favorables / nombres des cas possibles »

(La formule p(A−B) = p(A) – p(A ∩ B) n'est encadrée qu'ici ; dans le cours elle est l'égalité (2) de la démonstration de P₃.)

### Exercices et problèmes (p.159–164) — 29 exercices

- **Ex. 01** (p.159) : (Ω, 𝒫(Ω), p) espace probabilisé fini, A et B deux évènements. a) comparer p(A ∩ B), p(A ∪ B) et p(A) ; b) calculer p(B) sachant que p(A) = 0,42, p(A ∩ B) = 0,10 et p(A ∪ B) = 0,67 ; c) calculer p(A ∩ B) sachant que p(A) = 0,5, p(B) = 0,2 et p(A ∪ B) = 0,6.
- **Ex. 02** (p.159) : Ω = {a, b, c, d}, p({a}) = 1/2, p({b}) = 1/4 et p({c}) = 2 p({d}). Déterminer p({d}), p({c}), p({a, c, d}).
- **Ex. 03** (p.159) : deux dés cubiques différents D₁ et D₂, faces de 1 à 6, équiprobabilité. a) probabilité de A : « Obtenir au moins une face supérieure qui porte le nombre 1 » ; B : « Obtenir une somme égale à 5 ». b) définir les évènements Ā, B̄, A ∩ B, A ∪ B, Ā ∩ B, A ∩ B̄ puis calculer leurs probabilités respectives.
- **Ex. 04** (p.159) : urne de cinq boules rouges et trois noires ; on extrait successivement et sans remise trois boules. a) définir Ω et calculer card Ω ; b) probabilité d'obtenir deux rouges et une noire ; c) une rouge et deux noires ; d) trois boules de même couleur.
- **Ex. 05** (p.159) : urne de 5 boules rouges, 4 noires et une blanche, indiscernables ; tirage simultané de trois boules. A : « Deux boules au moins, parmi les trois, sont rouges » ; B : « Deux boules au moins, parmi les trois, sont de même couleur » ; C : « les trois boules sont de couleurs différentes ». Calculer p(A), p(B), p(C).
- **Ex. 06** (p.159) : on prend au hasard trois élèves dans un groupe de 15 dont cinq de la section sciences techniques. Probabilité de : a) aucun élève n'est de la section sciences techniques ; b) un élève et un seul en est ; c) au moins un élève en est.
- **Ex. 07** (p.159–160) : club de 100 membres ; 48 hommes et 12 femmes parlent une langue étrangère ; 16 hommes et 24 femmes n'en parlent aucune. On choisit une personne au hasard. Probabilité qu'elle a) soit un homme ; b) soit une femme ; c) parle une langue étrangère ; d) ne parle aucune langue étrangère ; e) soit un homme parlant une langue étrangère.
- **Ex. 08** (p.160) : lot de 20 pièces, 4 défectueuses et 16 bonnes ; on prélève simultanément et au hasard 4 pièces. A : « les 4 pièces prélevées sont défectueuses » ; B : « L'une au moins des 4 pièces prélevées est défectueuse » ; C : « 3 au moins des 4 pièces prélevées sont défectueuses ».
- **Ex. 09** (p.160) : on distribue au hasard à un joueur 8 cartes d'un jeu de 32. Probabilité que la « main » contienne a) un carré d'as ; b) deux carrés ; c) un carré exactement ; d) au moins un as.
- **Ex. 10** (p.160) : accident de travail, 5 ouvriers témoins dont deux seulement sont menteurs, on ignore lesquels. On choisit au hasard deux témoins et on les questionne. Probabilité d'obtenir a) à chaque fois une description véridique ; b) deux versions contradictoires ; c) deux versions fausses.
- **Ex. 11** (p.160) : sac de n jetons noirs (n ≥ 2) et 10 jetons rouges ; tirage simultané de 2 jetons. Déterminer n pour que la probabilité d'avoir 2 jetons noirs soit égale à 2/7.
- **Ex. 12** (p.160) : usine de 12 ouvriers spécialisés et 8 manœuvres ; le patron en choisit 3 au hasard pour un stage. A : « Le patron a choisi deux ouvriers spécialisés » ; B : « Le patron a choisi un ouvrier spécialisé » ; C : « Le patron a choisi au moins un manœuvre » ; D : « Le groupe choisi est de la même catégorie ».
- **Ex. 13** (p.160) : boîte de 15 jetons, 4 rouges et 11 blancs ; tirage simultané de 4 jetons ; « On suppose que les triages [sic : tirages] sont équiprobables ». Probabilité que 1) les 4 jetons soient blancs ; 2) aucun jeton ne soit blanc ; 3) un jeton au moins soit blanc.
- **Ex. 14** (p.161) : sac de cinq boules rouges numérotées 1, 1, 1, 0, 0 et quatre vertes numérotées 1, 1, 1, 0, indiscernables ; tirage simultané de 3 boules. 1) A : « obtenir 3 boules de même couleur » ; B : « obtenir 3 boules portant le même numéro ». 2) a) calculer p(A ∩ B) ; b) probabilité d'avoir 3 boules de même couleur ou 3 boules portant le même numéro.
- **Ex. 15** (p.161) : urne de 6 boules : 3 rouges, 2 noires, une jaune. 1) tirage simultané de 3 boules : A « Obtenir exactement deux boules rouges » ; B « Obtenir au plus deux boules rouges » ; C « Obtenir au moins une boule rouge ». 2) tirage successif avec remise de 3 boules : a) E « Le tirage est tricolore » ; F « Le tirage est monocolore » ; G « Le tirage est bicolore » ; H « La boule jaune apparaît pour la première fois au deuxième tirage » ; K « La boule jaune apparaît pour la dernière fois au deuxième tirage ». (Un « a) » sans « b) ».)
- **Ex. 16** (p.161) : urne de 5 boules noires et 5 rouges. 1) tirage simultané de 3 boules. a) A « obtenir exactement une boule noire » ; B « obtenir au moins une boule noire » ; C « obtenir trois boules noires ». b) on gagne 5 dinars pour chaque boule noire obtenue ; X est le réel qui prend pour valeur la somme gagnée ; (i) déterminer l'ensemble E de valeurs k prises par X ; (ii) calculer la probabilité de chacun des événements {X=k}. (Un « 1) » sans « 2) ».)
- **Ex. 17** (p.161) : urne de 7 boules : 5 noires et 2 blanches, indiscernables ; on extrait ces 7 boules l'une après l'autre sans remise. 1) déterminer Ω et calculer Card(Ω). 2) E « La 1ère boule tirée est blanche » ; F « La 1ère boule tirée est noire et la 2ème est blanche » ; G « La 1ère boule blanche tirée est en 3ème position » ; H « La 1ère boule blanche tirée est en 6ème position ».
- **Ex. 18** (p.162) : sac de cinq jetons rouges numérotés 1, 2, 2, 3, 3, trois verts numérotés 2, 2, 3 et deux blancs numérotés 3, 4, indiscernables. 1) tirage simultané de 3 jetons. a) A « obtenir 3 jetons de même couleur » ; B « obtenir 3 jetons de même numéro » ; C « obtenir au moins un jeton portant un numéro pair ». b) chaque jeton rouge rapporte un dinar, chaque vert 2 dinars, chaque blanc rien : E « On gagne 6 dinars » ; F « On gagne 8 dinars ». 2) on tire l'un après l'autre et sans remise tous les jetons : a) probabilité que le premier jeton soit blanc ; b) probabilité que le premier jeton vert tiré apparaisse pour la première fois au troisième tirage. 3) n tirages successifs avec remise : probabilité d'avoir au moins un jeton numéro 2.
  - (complément du lecteur) F est l'évènement impossible : le gain maximal est 6 dinars (3 jetons verts).
- **Ex. 19** (p.162) : sac de deux jetons rouges numérotés −1, −1 et cinq blancs numérotés 0, 1, 1, 1, 1. 1) tirage simultané de 2 jetons : A « deux jetons de même couleur » ; B « de même numéro » ; C « de même numéro et de même couleur » ; D « de même numéro ou de même couleur » ; E « Obtenir une somme nulle » ; F « Obtenir un produit nul ». 2) X est la somme des chiffres marqués sur les deux jetons : a) déterminer l'ensemble E de valeurs k prises par X ; b) probabilité de chacun des événements {X=k}. 3) on tire successivement 2 jetons : si le jeton tiré est rouge on le garde à l'extérieur, s'il est blanc on le remet dans le sac ; probabilité d'obtenir deux jetons de couleurs différentes.
- **Ex. 20** (p.162) : urne de n boules bleues (n ≥ 2), 5 rouges et 3 vertes ; tirage simultané de deux boules. 1) probabilité pₙ d'obtenir 2 boules de même couleur ; 2) calculer lim_{n→+∞} pₙ. Ce résultat est-il prévisible ?
- **Ex. 21** (p.163) : quatre ingénieurs A, B, C et D laissent leur clef au gardien ; son remplaçant remet au hasard une clef à chacun. E₁ « Les quatre ingénieurs retrouvent leur clef » ; E₂ « Deux ingénieurs seulement retrouvent leur clef » ; E₃ « L'ingénieur A est le seul à retrouver sa clef ».
- **Ex. 22** (p.163) : dans un jeu de 32 cartes, on a remplacé une carte autre que le valet carreau par un second valet carreau. On prend au hasard et simultanément 3 cartes parmi les 32. Probabilité de s'apercevoir que le jeu est truqué ?
- **Ex. 23** (p.163) : 3 billes numérotées 1, 2, 3 à mettre dans 3 trous a, b et c (chaque trou peut contenir les trois billes). 1) cardinal de Ω ; 2) A « L'un des trous contient au moins deux billes » ; B « Chaque trou contient une bille » ; C « L'un des trous contient les trois billes ».
- **Ex. 24** (p.163) : dé tétraédrique régulier, faces numérotées 1, 2, 5, 10 ; posé sur une face, il en montre trois. La probabilité de se poser sur une face est proportionnelle au nombre marqué sur cette face. 1) probabilité de se poser sur les faces 1, 2, 5 et 10 ; 2) S est la somme des nombres visibles : probabilité que a) S soit égale à 8 ; b) S soit égale à 16 ; c) S soit supérieure ou égale à 16.
- **Ex. 25** (p.163) : tirage simultané de trois cartes d'un jeu de 32. A « Les trois cartes tirées sont des trèfles » ; B « Les trois cartes tirées constituent une tierce », c'est-à-dire trois trèfles, trois carreaux, trois cœurs ou trois piques qui se suivent.
- **Ex. 26** (p.163–164) : dé cubique non pipé : trois faces portent le 3, deux faces le 2, une face le 1. 1) déterminer l'espace probabilisé de l'épreuve « jeter le dé et examiner le point de la face supérieure » ; 2) déterminer l'espace probabilisé de l'épreuve « jeter deux dés indiscernables du type précédent et examiner les points des faces supérieures » ; calculer dans ce cas la probabilité de A « Les deux points obtenus sont pairs » ; B « Les deux points obtenus sont impairs » ; C « La somme des points obtenus est paire ».
- **Ex. 27** (p.164) : deux dés cubiques parfaits, faces 1 à 6. Probabilité d'obtenir au moins un six ?
- **Ex. 28** (p.164) : dé à six faces truqué ; tableau : p(1) = 0,4 ; p(2) = 0,15 ; p(3) = 0,15 ; p(4) = 0,05 ; p(5) = a ; p(6) = b. 1) calculer p(5) et p(6), sachant que p(5) = 4 p(6) ; 2) probabilité d'obtenir un numéro pair.
- **Ex. 29** (p.164) : urne de n boules rouges et 2n blanches, indiscernables ; on tire simultanément p boules au hasard et sans remise. 1) si n = 5 et p = 4, probabilité a) d'obtenir 2 rouges et 2 blanches ; b) d'obtenir au moins une blanche. 2) n entier naturel non nul quelconque et p = 2 : a) probabilité pₙ d'obtenir deux boules de couleurs différentes ; b) sens de variation de la suite (pₙ) ; c) limite de cette suite.

### Math et culture (p.165) — « Les problèmes du chevalier de Méré »

Naissance du calcul des probabilités dans la correspondance Pascal–Fermat (1654), sur deux problèmes du chevalier de Méré : (1) a-t-on plus de chances d'obtenir un six au moins une fois en lançant un dé quatre fois, ou un double-six au moins une fois en lançant deux dés 24 fois ? (2) partage de 64 pistoles (32 chacun), premier à 3 piles ou 3 faces, jeu interrompu après un premier lancer « pile ».
Notices : Blaise Pascal (1623–1662), Pierre de Fermat (1601–1665), le chevalier de Méré (noble de la cour de Louis XIV). Aucune réponse n'est imprimée.

### Vocabulaire et notations du manuel

- Épreuve, éventualité (ou cas possible), univers des cas possibles **Ω**, évènement, évènement élémentaire {e}, évènement certain, évènement impossible ∅ (aussi imprimé Ø), évènement contraire **Ā**, évènements incompatibles, équiprobables, équiprobabilité, espace probabilisé fini **(Ω, 𝒫(Ω), p)**, cas favorables, cas possibles, main, tierce, carré.
- Orthographe : le manuel alterne « évènement » (dominant) et « événement ».
- Probabilité : **p minuscule**, p(A), p({eᵢ}). Cardinal : card A, Card Ω, CardA. Différence : **A−B** (jamais A\B). Réunion ∪ (parfois un U). Complémentaire C_Ω A.
- Dénombrement : combinaisons **C avec n en indice et p en exposant** (C₃₂⁵) ; arrangements **A avec n en indice et p en exposant** (A₃³) ; factorielle 3!. Pas de coefficient binomial entre parenthèses.
- Décimaux à la virgule, valeur approchée ≈. Dans les exercices 16 et 19, X est « le réel qui prend pour valeur… », et l'évènement se note {X=k}.

### Bornes de scope

- ✅ INCLUS : vocabulaire ensembliste et probabiliste ; probabilité sur 𝒫(Ω), Ω fini ; somme des probabilités élémentaires = 1 ; équiprobabilité et card A / card Ω ; non-équiprobabilité (probabilités données par un tableau, proportionnelles à un nombre) ; p(Ā), p(∅), croissance, p(A−B), p(A ∪ B), p(A ∪ B ∪ C) ; tirages simultanés (combinaisons), successifs sans remise (arrangements), avec remise (puissances) ; en exercice seulement : valeurs d'un gain X et p{X=k}, suite de probabilités (pₙ), sens de variation et limite.
- ⛔ EXCLU (absent du chapitre) : probabilité conditionnelle, indépendance, probabilités totales, Bayes, arbres pondérés ; les mots « variable aléatoire », « loi de probabilité », « espérance », « variance », « loi binomiale » ; univers infini, lois continues ; simulation, loi des grands nombres.

### Sondage et incertitudes

- Pages lues sur image : 149 à 165, toutes. Aucun `[?]`.
- `[sic]` relevés : (1) p.155, P₂ : « p(A) < p(B) » au lieu de ≤ ; (2) p.156, « card (B) = C₂₄⁵ » au lieu de card(B̄) ; (3) p.157, « 3 cœurs parmi 8 » au lieu de 3 carreaux ; (4) p.157, « A₁₃³ » au lieu de A₁₂³ ; (5) p.157, « Card A = … = 360 » au lieu de Card B ; (6) p.160, ex. 13, « triages » pour tirages. Coquilles d'accord sans effet : « jetons noires » (p.157), « jetons … numérotées » (p.162), « nombres des cas possibles » (p.158).
- Ambiguïté signalée : ex. 12, A et B se lisent « exactement deux » et « exactement un » (le manuel ne le dit pas).

## 2.10 Chapitre 10 — Statistiques (manuel 222351, p.166–192)

**1ʳᵉ partie, chapitre 10.** Titre imprimé : « Statistiques ». Exergue (p.166) : « Dans un avenir rapproché, pour être un citoyen effectif, il sera aussi important de savoir raisonner statistiquement que de savoir lire et écrire » H.G.Wells. Plan effectif : Introduction = rappels sur les séries à un caractère (activités 1 à 8, deux exercices résolus, p.166–174) ; Cours : SÉRIE STATISTIQUE À DEUX CARACTÈRES (p.175), PRÉSENTATION D'UNE SÉRIE STATISTIQUE À DEUX CARACTÈRES EN TABLEAU (p.175–178), DISTRIBUTIONS MARGINALES (p.178–179), NUAGE DE POINTS (p.180–183) ; Résumé (p.184) ; Exercices et Problèmes (p.185–191, 16 exercices) ; Math et Culture (p.192).

### Introduction — rappels, séries à un caractère (p.166–174)

« En classe de 2ème année secondaire, les élèves ont été initiés à l'étude d'une série statistique à un caractère. Dans ce chapitre les élèves apprendront à étudier une série statistique à deux caractères. Auparavant nous proposons quelques activités à titre de rappel. » (p.166)

- **Activité 1** (p.166) : nombre d'enfants par famille, élèves de troisième d'un lycée, 40 données :
  3 1 3 1 4 2 3 5 3 2 / 2 4 2 3 6 4 2 3 5 4 / 1 2 1 2 5 3 2 3 1 3 / 2 6 3 1 3 4 2 4 3 5.
  a) caractère étudié ? b) tableau des effectifs ; c) diagramme en bâtons des effectifs ; d) effectifs cumulés croissants et décroissants ; e) polygone des effectifs cumulés croissants et polygone des effectifs cumulés décroissants dans un même graphique.
  - (complément du lecteur) effectifs de 1 à 6 : 6, 10, 12, 6, 4, 2.
- **Activité 2** (p.166) : interventions journalières des pompiers d'une ville durant une année.

  | xᵢ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
  |---|---|---|---|---|---|---|---|
  | nᵢ | 84 | 105 | 72 | 59 | 28 | 15 | 2 |

  1) fréquences cumulées croissantes et décroissantes ; 2) mode ; 3) moyenne, médiane et quartiles Q₁ et Q₃.
  - (complément du lecteur) n = 365 ; mode 1 ; X̄ = 625/365 ≈ 1,71 ; Mₑ = 1 ; Q₁ = 1 ; Q₃ = 3.
- **Activité 3** (p.167–168) : durée de vie X (heures) des compresseurs d'une entreprise.

  | Classe | [50 000 ; 60 000[ | [60 000 ; 70 000[ | [70 000 ; 80 000[ | [80 000 ; 90 000[ | [90 000 ; 100 000[ |
  |---|---|---|---|---|---|
  | Nombre | 1 800 | 3 200 | 5 300 | 2 700 | 2 000 |

  1) durée de vie moyenne X̄ et écart-type σ (arrondis à l'unité) ; 2) nombre de compresseurs dans l'intervalle [X̄ − σ, X̄ + σ], à exprimer en pourcentage du total.
  - (complément du lecteur) n = 15 000 ; X̄ ≈ 74 933 ; σ ≈ 11 860 ; par interpolation linéaire, environ 9 350 compresseurs dans [63 073 ; 86 793], soit environ 62 %.
- **Activité 4** (p.168–169) : prix de vente d'un CD (millimes) et nombre de CD vendus : 350 → 83 ; 400 → 48 ; 450 → 32 ; 500 → 20 ; 600 → 17. a) valeurs de la série ; b) fréquence de chacune ; c) moyenne et écart-type, que représentent ces nombres ? d) diagramme en bâtons ; e) mode et médiane.
  - (complément du lecteur) n = 200 ; X̄ = 414,25 ; σ ≈ 75,06 ; mode 350 ; Mₑ = 400.
- **Activité 5** (p.169) : classe de 15 filles et 15 garçons, tailles en cm.
  Filles : 155, 164, 162, 168, 158, 164, 152, 160, 158, 162, 155, 160, 158, 160, 150. Garçons : 159, 161, 170, 168, 170, 159, 162, 167, 168, 165, 174, 170, 168, 171, 172.
  1) a) moyenne des filles puis des garçons ; b) en déduire la moyenne de la classe. 2) a) une médiane des filles puis des garçons ; b) une médiane de la classe. 3) écart-type de chaque série ; quelle est la plus dispersée ? 4) écart interquartile de chacune des deux séries. Conclure.
  - (complément du lecteur) moyennes ≈ 159,07 et ≈ 166,93, classe 163 ; médianes 160 et 168, classe 162 ; écarts-types ≈ 4,60 et ≈ 4,57 ; en prenant pour Q₁ et Q₃ les 4ᵉ et 12ᵉ valeurs : filles 155 et 162 (écart 7), garçons 162 et 170 (écart 8). Les deux critères ne classent pas les séries dans le même ordre.
- **Activité 6** (p.173) : paquets de farine marqués 1 kg, échantillon de 100 paquets (masse en g).

  | [992 ; 996[ | [996 ; 1000[ | [1000 ; 1004[ | [1004 ; 1008[ | [1008 ; 1012[ | [1012 ; 1016[ |
  |---|---|---|---|---|---|
  | 3 | 5 | 24 | 35 | 21 | 12 |

  1) fréquences en pourcentage, fréquences cumulées croissantes et décroissantes ; 2) les deux polygones dans le même repère ; 3) médiane graphiquement ; 4) moyenne et écart-type ; 5) la machine est-elle bien réglée ? Il faut que la moyenne soit comprise entre 1004 et 1012, que l'écart-type soit inférieur à 2 g et que 68 % de l'échantillon soit dans [X̄ − σ, X̄ + σ].
  - (complément du lecteur) X̄ = 1006,08 ; σ ≈ 4,73 ; Mₑ ≈ 1006,06 ; l'écart-type dépasse 2 g : machine mal réglée.
- **Activité 7** (p.174) : taille en cm de 550 nourrissons.

  | xᵢ | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 | 53 | 54 | 55 | 56 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | nᵢ | 20 | 31 | 52 | 56 | 65 | 90 | 80 | 82 | 38 | 18 | 9 | 9 |

  a) paramètres de position et de dispersion ; b) « diagramme en boîtes » de cette série.
  - (complément du lecteur) mode 50 ; X̄ ≈ 49,95 ; Q₁ = 48 ; Mₑ = 50 ; Q₃ = 52 ; étendue 11 ; V ≈ 6,07 ; σ ≈ 2,46.
- **Activité 8** (p.174) : vitesses relevées au radar sur une route limitée à 90 km/h, données par un histogramme. 1) classe modale ; 2) a) tableau des effectifs ; b) fréquences et fréquences en pourcentage ; 3) a) vitesse moyenne et écart-type ; b) pourcentage des véhicules qui respectent la limitation ; c) vitesse médiane.
  - *Figure* : axe horizontal « Vitesse (km/h) » gradué de 10 en 10 jusqu'à 150 ; axe vertical gradué 1, 2, sans nom ni unité, dix petites graduations par unité ; six rectangles accolés de largeur 10. Hauteurs (lues sur la figure) : [70, 80[ → 0,4 ; [80, 90[ → 1,2 ; [90, 100[ → 2 ; [100, 110[ → 1,6 ; [110, 120[ → 1 ; [120, 130[ → 0,2.
  - (complément du lecteur) l'unité d'ordonnée n'est pas donnée, donc les effectifs ne sont connus qu'à un facteur près ; en lisant une hauteur par km/h, ils valent 4, 12, 20, 16, 10, 2 (total 64). Résultats indépendants du facteur : classe modale [90, 100[ ; moyenne ≈ 98,4 ; σ ≈ 12,1 ; 25 % respectent la limitation ; médiane 98.

### Cours — Activités (séries à deux caractères)

**Série statistique à deux caractères** (p.175) — Exemples du manuel : un médecin scolaire note taille et poids de chaque enfant ; des ingénieurs mesurent la vitesse d'un véhicule et la distance parcourue en ligne droite avant l'arrêt ; un sociologue relève l'âge et l'état matrimonial. « Dans chacun de ces cas, on obtient un ensemble de couples formant une série statistique à deux caractères. »

**Présentation d'une série statistique à deux caractères en tableau** (p.175–178)

- **Tableau élémentaire** (p.175) : quand l'effectif est faible, on écrit pour chaque individu ω le couple (X(ω), Y(ω)) ; tableau à trois lignes : individu 1, 2, …, i, …, n ; X : x₁, x₂, …, xᵢ, …, xₙ ; Y : y₁, y₂, …, yᵢ, …, yₙ. « Ainsi la population est étudiée individu par individu. »
- **Activité 9** (p.176) : production X de fonte et Y d'acier (millions de tonnes) de quatre pays européens.

  | | A | B | C | D | Totaux |
  |---|---|---|---|---|---|
  | X | 27,2 | 15,9 | 17,6 | 3,5 | |
  | Y | 37,5 | 19,8 | 26,7 | 9,8 | |
  | Totaux | | 35,7 | | | |

  1) recopier et compléter ; 2) que représente la somme des nombres a) de la 1ère ligne ? b) de la 3ème colonne ? c) de toutes les lignes et toutes les colonnes ? « Lorsque l'effectif est grand il est plus commode de représenter une série statistique double par un tableau à double entrée. »
  - (complément du lecteur) totaux de lignes 64,2 et 93,8 ; de colonnes 64,7 ; 35,7 ; 44,3 ; 13,3 ; total 158.
- **Activité 10** (p.176–177) : 40 logements, X = nombre de pièces, Y = nombre de personnes ; couples (X, Y) des logements 1 à 40 :
  1–10 : (2,3) (2,1) (4,4) (2,3) (3,4) (3,5) (4,5) (3,2) (2,3) (4,4) ; 11–20 : (3,3) (2,2) (3,3) (4,3) (3,2) (2,1) (3,4) (3,2) (2,3) (3,3) ; 21–30 : (4,3) (3,2) (3,1) (4,3) (4,5) (2,2) (3,3) (2,4) (3,4) (2,2) ; 31–40 : (4,2) (2,2) (3,4) (3,3) (4,3) (4,5) (3,3) (2,4) (3,5) (4,4).
  1) valeurs prises par X et par Y ; 2) a) compléter le tableau à double entrée (X = 2, 3, 4 en lignes ; Y = 1 à 5 en colonnes ; seule la case X = 2, Y = 4 est remplie : 2) ; b) que représente ce 2, à l'intersection de la première ligne et de la quatrième colonne ? « Cette valeur est notée n₁₄ » ; c) donner n₂₂ et n₃₂ ; 3) tableau similaire des fréquences par rapport à l'effectif total.
  - (complément du lecteur, compté sur les 40 couples) X = 2 : 2, 4, 4, 2, 0 ; X = 3 : 1, 4, 6, 4, 2 ; X = 4 : 0, 1, 4, 3, 3 ; donc n₂₂ = 4 et n₃₂ = 1.
- **Activité 11** (p.177–178) : résultats du baccalauréat d'un lycée, 2005/2006.

  | Résultat \ Section | Lettre | Math | Sc. exp. | Tech. | E.G. | Total |
  |---|---|---|---|---|---|---|
  | Admis | 32 | 27 | 34 | 36 | 20 | |
  | Refusés | 18 | 3 | 12 | 4 | 8 | |
  | Total | | | | | | |

  1) modalités quantitatives ou qualitatives ? Puis (numéroté « 1) » une seconde fois) a) compléter la dernière ligne et la dernière colonne, « qui sont appelées les marges » ; b) déterminer n₁₄ et n₂₁ ; c) que représente la valeur ligne « Admis », colonne « Total » ? « Cette valeur s'appelle l'effectif marginal de la catégorie "Admis" et notée n₁. (lu n1 point) » ; d) valeur colonne « sciences techniques », ligne « Total » : « notée n.₄, (lu n point 4) est l'effectif marginal de la catégorie "Techniques". On a : n.₄ = n₁₄ + n₂₄ = 40 ». 2) a) tableau des fréquences en pourcentage par rapport à l'effectif total ; b) colonne « techniques », ligne « Total » : « fréquence marginale en pourcentage de la catégorie "Techniques", notée p.₄ » ; c) ligne « Admis », colonne « Total » : fréquence marginale en pourcentage notée p₁.
  - (complément du lecteur) marges : 50, 30, 46, 40, 28 ; Admis 149 ; Refusés 45 ; total 194.

**Distributions marginales** (p.178–179)

- **Activité 12** (p.179) : X = âge de 20 personnes (années, en tranches), Y = loisir préféré (variable qualitative).

  | X \ Y | Sport | Cinéma | Télé | Lecture |
  |---|---|---|---|---|
  | [12, 30[ | 3 | 2 | 1 | 1 |
  | [30, 40[ | 1 | 3 | 1 | 0 |
  | [40, 60[ | 0 | 2 | 2 | 4 |

  1) a) compléter par les distributions marginales de X et de Y ; b) « Déterminer le mode de Y et la classe modale de Y » **[sic]** — version juste : la classe modale **de X** (Y est qualitative) ; 2) moyenne, variance et écart type de X.
  - (complément du lecteur) marges de X : 7, 5, 8 ; de Y : 4, 7, 4, 5 ; mode de Y : Cinéma ; X̄ = 36,1 ; V(X) = 157,39 ; σ(X) ≈ 12,55. Les classes de X ont des amplitudes inégales (18, 10, 20) : avec la hauteur h de la p.171 la classe modale est [30, 40[, alors que le plus grand effectif est celui de [40, 60[ ; piège à éviter dans un exercice.
- **Activité 13** (p.179) : 400 employés, Y = revenu mensuel en dinars, X = nombre d'enfants à charge.

  | X \ Y | [400, 500[ | [500, 600[ | [600, 700[ | [700, 800[ | [800, 900[ | [900, 1000[ |
  |---|---|---|---|---|---|---|
  | 0 | 12 | 7 | 5 | 0 | 0 | 0 |
  | 1 | 10 | 28 | 22 | 6 | 0 | 0 |
  | 2 | 4 | 30 | 81 | 13 | 2 | 0 |
  | 3 | 0 | 11 | 40 | 55 | 7 | 0 |
  | 4 | 0 | 0 | 12 | 29 | 10 | 1 |
  | 5 | 0 | 0 | 0 | 5 | 7 | 3 |

  1) a) distribution marginale de X ; b) sa moyenne et sa variance. 2) a) distribution marginale de Y ; b) médiane, premier et troisième quartile ; c) moyenne et écart-type ; d) proportion d'employés dont le revenu est dans l'intervalle imprimé « [X̄ − 2σ, X̄ + 2σ] » **[sic]** — version juste : [Ȳ − 2σ, Ȳ + 2σ], puisque le revenu est Y.
  - (complément du lecteur) marges de X : 24, 66, 130, 113, 52, 15 ; X̄ = 2,37 ; V(X) ≈ 1,41 ; marges de Y : 26, 76, 160, 108, 26, 4 ; Ȳ = 661 ; σ(Y) ≈ 102,85 ; Mₑ = 661,25 ; Q₁ ≈ 597,4 ; Q₃ ≈ 735,2.

**Nuage de points** (p.180–183)

- **Activité 14** (p.180) : longueur d'un ressort selon la masse accrochée.

  | Observation | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
  |---|---|---|---|---|---|---|---|
  | Masse X (g) | 100 | 200 | 300 | 500 | 1000 | 1500 | 2000 |
  | Longueur Y (cm) | 20,3 | 20,8 | 21,2 | 22 | 23,9 | 26 | 28 |

  1) représenter les points Mᵢ(xᵢ, yᵢ) dans un repère orthogonal ; 2) placer G(X̄, Ȳ) ; 3) « En examinant **le nuage** de points, peut-on conclure qu'il existe une relation entre Y et X ? De quel type ? »
  - (complément du lecteur) G(800 ; ≈ 23,17) ; points presque alignés.
- **Activité 15** (p.180) : ventes d'ordinateurs (en milliers), « de 2000 (année 0) à 2005 (année 5) » : xᵢ = 0, 1, 2, 3, 4, 5 ; yᵢ = 14 ; 22 ; 28 ; 33,5 ; 38,5 ; 41. 1) représenter les points Mᵢ (2 cm pour une année, 1 cm pour 4000 ordinateurs) ; 2) calculer X̄ et Ȳ, placer G(X̄, Ȳ) ; 3) a) équation de la droite Δ de coefficient directeur 5,4 passant par G ; b) construire Δ. Que remarquez-vous ?
  - (complément du lecteur) G(2,5 ; 29,5) ; Δ : y = 5,4x + 16.
- **Activité 16** (p.182–183) : taille et temps au « 60 mètres » de 52 filles ; classes [149,5 ; 154,5[, …, [169,5 ; 174,5[ et [8 ; 9[, …, [12 ; 13[ ; tableau par centres de classes.

  | Taille xᵢ \ Temps yⱼ | 8,5 | 9,5 | 10,5 | 11,5 | 12,5 |
  |---|---|---|---|---|---|
  | 152 | | | | | 2 |
  | 157 | | 6 | 3 | | |
  | 162 | 2 | 11 | 7 | 2 | |
  | 167 | | 8 | 4 | 2 | |
  | 172 | | 3 | 2 | | |

  1) déterminer n₃₁ et n₅₂ ; 2) a) distribution marginale de X ; b) taille médiane et taille moyenne ; c) variance V(X) et « son écart-type G (X) » **[sic]** — version juste : σ(X) ; 3) a) distribution marginale de Y ; b) mode, moyenne, variance, écart-type ; 4) construire le nuage de points.
  - (complément du lecteur) n₃₁ = 2 ; n₅₂ = 3 ; marges de X : 2, 9, 22, 14, 5 ; X̄ ≈ 163,06 ; V(X) ≈ 23,40 ; σ(X) ≈ 4,84 ; marges de Y : 2, 28, 16, 4, 2 ; mode 9,5 ; Ȳ ≈ 10,04 ; V(Y) ≈ 0,71 ; σ(Y) ≈ 0,84.
- **Activité 17** (p.183) : 50 logements, P = nombre de pièces principales, S = surface en m², donnés par un nuage de points avec effectifs. 1) reconstituer le tableau ; 2) a) distribution marginale de P (valeurs 1, 2, 3, 4, 5) ; b) P̄ et σ(P) ; 3) a) distribution marginale de S (valeurs 30, 50, 70, 90, 120) ; b) S̄ et σ(S).
  - *Figure* : axe P de 0 à 6, axe S gradué de 10 en 10 jusqu'à 140 ; points (P ; S) et effectif entre parenthèses : (1 ; 30) (1) ; (2 ; 30) (1) ; (2 ; 50) (2) ; (3 ; 50) (1) ; (2 ; 70) (2) ; (3 ; 70) (6) ; (4 ; 70) (2) ; (3 ; 90) (6) ; (4 ; 90) (16) ; (5 ; 90) (4) ; (4 ; 120) (5) ; (5 ; 120) (4). Total 50.
  - (complément du lecteur) marges de P : 1, 5, 13, 23, 8 ; P̄ = 3,64 ; σ(P) ≈ 0,93 ; marges de S : 2, 3, 10, 26, 9 ; S̄ = 86,6 ; σ(S) ≈ 21,69.

### Cours — Définitions et propriétés à retenir (VERBATIM)

> **Les paramètres de position d'une série statistique sont :** (p.167)
> « ❖ la moyenne est : X̄ = (Σ_{i=1}^{p} nᵢ xᵢ) / n
> ❖ Un mode : C'est une valeur du caractère pour laquelle l'effectif est le plus élevé.
> ❖ La médiane : est la valeur Mₑ du caractère telle que l'effectif des individus dont la valeur du caractère est inférieure à Mₑ est égal à l'effectif des individus dont la valeur du caractère est supérieure à Mₑ.
> ❖ C'est aussi la valeur du caractère qui correspond à un effectif cumulé égal à n/2 (ou (n+1)/2)
> ❖ Les quartiles : Q₁, Q₂, Q₃
> • Q₁ est la valeur du caractère pour laquelle 25% de l'effectif ont des valeurs du caractère inférieure ou égale à Q₁,
> • Q₁ est aussi la valeur du caractère qui correspond à une fréquence cumulée croissante égale à 1/4.
> • Q₂ est la médiane.
> • Q₃ est la valeur du caractère pour laquelle 75% de l'effectif ont des valeurs du caractère inférieures ou égales à Q₃.
> • Q₃ est aussi la valeur du caractère qui correspond à une fréquence cumulée croissante égale à 3/4. »

> **Rappel en marge** (p.168) — « On rappelle que pour une serie statistique : ❖ La variance est : V(X) = (1/n) Σ_{i=1}^{p} nᵢ xᵢ² − (X̄)² ❖ L'écart type est σ(X) = √V(X) »

> **Remarque** (p.168) — « Pour des séries statistiques continues et relativement symétriques : Au moins 68% de l'effectif a une valeur du caractère qui appartient à l'intervalle [X̄ − σ, X̄ + σ]. Au moins 75% de l'effectif a une valeur du caractère qui appartient à l'intervalle [X̄ − 2σ, X̄ + 2σ]. Au moins 88% de l'effectif a une valeur du caractère qui appartient à l'intervalle [X̄ − 3σ, X̄ + 3σ]. Si l'écart type d'une série est faible, les intervalles précédents sont de faibles amplitudes. Dans ces conditions, la moyenne est fiable et fournit un bon renseignement sur le caractère étudié »
> **[sic]** pour « Au moins 68% » — version juste : « **environ** 68 % » (repère valable pour une série proche d'une loi normale) ; ce n'est pas un minimum : l'activité 3 du manuel donne environ 62 %. Les seuils 75 % et 88 % sont, eux, des minimums vrais pour toute série.

> **Les paramètres de dispersion d'une série statistique** (p.169) — « • étendue : c'est la différence entre la plus grande et la plus petite des valeurs • variance et écart-type : calculés généralement en complément de la moyenne, pour mesurer la plus ou moins grande dispersion autour de celle-ci. • écart interquartile : (Q₃ − Q₁) mesure la dispersion des 50 % valeurs les plus centrales »

> **Encadré** (p.175) — « Une série statistique à deux caractères s'appelle une série statistique double »

> **Tableau élémentaire** (p.175, texte) — « Le tableau obtenu est dit : **Tableau élémentaire** »

> **Encadré** (p.177) — « Le nombre d'individus vérifiant simultanément X = xᵢ et Y = yⱼ est noté nᵢⱼ et appelé l'effectif associé au couple (xᵢ, yⱼ) »

> **Encadré** (p.177) — « fᵢⱼ = nᵢⱼ / n est la fréquence associée au couple (xᵢ, yⱼ) (Où n est l'effectif total) »

> **Encadré** (p.178) — « pᵢⱼ = 100 fᵢⱼ, est la fréquence en pourcentage associée au couple (xᵢ, yⱼ). »

> **Définition — Distributions marginales** (p.178)
> « • On appelle effectif marginal associé à la valeur (modalité) xᵢ de la variable X, la somme des effectifs correspondant à la ligne i du tableau à double entrée, il est noté nᵢ. (lu « nᵢ point ») : nᵢ. = nᵢ₁ + nᵢ₂ + ... + n_{iq}
> • On appelle effectif marginal associé à la valeur (modalité) yⱼ de la variable Y, la somme des effectifs correspondant à la colonne j du tableau à double entrée, il est noté n.ⱼ (lu « n point j ») : n.ⱼ = n₁ⱼ + n₂ⱼ + ... + n_{pj}
> • La fréquence marginale associée à chaque valeur (modalité) xᵢ de X est fᵢ. = nᵢ./n = fᵢ₁ + fᵢ₂ + ... + f_{iq}
> • La fréquence marginale associée à chaque valeur (modalité) yᵢ **[sic : yⱼ]** de Y est f.ⱼ = n.ⱼ/n = f₁ⱼ + f₂ⱼ + ... + f_{pj} »

> **Remarques** (p.178) — « 1) xᵢ (respectivement yᵢ) désigne selon le cas une valeur numérique de X (respectivement de Y) ou une classe si les valeurs de X (resp Y) sont regroupés en classes ou une modalité si la variable X (resp Y) est qualitative 2) nᵢ. représente l'effectif de l'ensemble (X = xᵢ). n.ⱼ représente l'effectif de l'ensemble (Y = yⱼ) 3) Déterminer **la distribution marginale** d'une série statistique double c'est déterminer les effectifs nᵢ. et n.ⱼ ou les fréquences fᵢ. et f.ⱼ pour i ∈ {1, 2, …, p} et j ∈ {1, 2, …, q} »

> **Encadré — Nuage de points** (p.180) — « Lorsque les deux caractères sont quantitatives, l'ensemble des points Mᵢ(xᵢ, yᵢ) dans un repère orthogonal est appelé nuage de points. Le point G(X̄, Ȳ) est appelé le point moyen du nuage. Si l'un des deux caractère est continu par exemple X, xᵢ est le centre de la iᵉᵐᵉ classe »

> **Encadré — Nuage pondéré** (p.181) — « Dans le cas où la série statistique est présentée à l'aide d'un tableau à double entrée, on appelle nuage de points l'ensemble des points Mᵢⱼ(xᵢ, yⱼ), chacun de ces points est accompagné de l'effectif nᵢⱼ qu'il représente (on peut aussi le marquer par une tache circulaire ou carrée dont l'aire est proportionnelle à l'effectif nᵢⱼ) »

### Exemples et exercices résolus

- **Exercice résolu n° 1** (p.169–170) — 80 familles selon le nombre d'enfants : xᵢ = 0, 1, 2, 3, 4, 5, 6, 7 ; nᵢ = 5, 3, 14, 24, 20, 9, 2, 3. 1) fréquences cumulées croissantes en pourcentage ; 2) a) mode et médiane ; b) quartiles Q₁ et Q₃ ; 3) moyenne, variance, écart type.
  **Solution** (tableau tel qu'imprimé ; pᵢ = fréquence en %, Pᵢ↗ = fréquence cumulée croissante en %) :

  | xᵢ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Total |
  |---|---|---|---|---|---|---|---|---|---|
  | nᵢ | 5 | 3 | 14 | 24 | 20 | 9 | 2 | 3 | 80 |
  | pᵢ | 6,25 | 3,75 | 17,5 | 30 | 25 | 11,25 | 2,5 | 3,75 | 100 |
  | Pᵢ↗ | 6,25 | 10 | 27,5 | 57,5 | 82,5 | 93,75 | 96,25 | 100 | |
  | nᵢ.xᵢ | 0 | 3 | 28 | 72 | 80 | **445 [sic : 45]** | 12 | 21 | 261 |
  | nᵢ.xᵢ² | 0 | 3 | 56 | 216 | 320 | **255 [sic : 225]** | 72 | 147 | **1069 [sic : 1039]** |

  2) a) mode 3 enfants (plus haut effectif) ; médiane 3 : la fréquence cumulée y est 57,5, « immédiatement supérieure à 50% ». b) Q₁ = 2 et Q₃ = 4. 3) X̄ = 261/80 = 3,3 (arrondi de 3,2625), « 3,3 signifie que 10 familles ont en moyenne 33 enfants » ; imprimé V(X) = 1069/80 − (261/80)² ≃ 2,72 **[sic]** et σ(X) ≃ 1,6 **[sic]** — version juste : V(X) = 1039/80 − (261/80)² ≃ 2,34 et σ(X) ≃ 1,53. (Le total 261 est juste ; l'erreur vient de 9 × 5² = 225 écrit 255.)
- **Exercice résolu n° 2** (p.170–173) — Notes d'oral en mathématiques de 145 candidats : [0,5[ 5 ; [5,8[ 7 ; [8,10[ 6 ; [10,12[ 17 ; [12,15[ 57 ; [15,18[ 40 ; [18,20[ 13. 1) a) histogramme des effectifs ; b) classe modale ; 2) a) polygone des effectifs cumulés croissants ; b) médiane graphiquement ; c) médiane par le calcul ; 3) moyenne et écart type.
  **Solution** :
  1) a) Les classes n'ont pas la même amplitude ; on choisit 2 comme unité d'amplitude ; la hauteur du rectangle de la classe [xᵢ, xᵢ₊₁[ est hᵢ = nᵢ · 2/(xᵢ₊₁ − xᵢ) : 2 ; 4,6 ; 6 ; 17 ; 38 ; 26,6 ; 13 (4,6 et 26,6 sont tronqués ; arrondis : 4,7 et 26,7). b) classe modale [12, 15[.
  *Histogramme (p.171)* : axe horizontal « Note sur 20 », bornes 0, 5, 8, 10, 12, 15, 18, 20 ; rectangles accolés portant l'effectif 5, 7, 6, 17, 57, 40, 13 ; légende : un petit carré = 1,0 % ; repères sous l'axe : Q₁ en 12, Mₑ en 14 environ, Q₃ un peu après 16. **[sic]** Les hauteurs dessinées (≈ 1,7 ; 4 ; 5,3 ; 14,5 ; 32,5 ; 23 ; 11,5 lues sur la figure) ne sont pas les hᵢ du tableau : la figure est à l'échelle des pourcentages. Pour redessiner : prendre les hᵢ du tableau.
  2) a) effectifs cumulés croissants Eᵢ↗ : 5, 12, 18, 35, 92, 132, 145. « Rappelons qu'on obtient le polygone des effectifs croissants en joignant les points de coordonnées (xᵢ₊₁, Eᵢ↗), le premier point étant (x₁, 0) » : points (0 ; 0), (5 ; 5), (8 ; 12), (10 ; 18), (12 ; 35), (15 ; 92), (18 ; 132), (20 ; 145). *Figure (p.172)* : ces points joints par des segments, pointillés rouges de l'ordonnée 73 à l'abscisse 14.
  b) n = 145, impair : la médiane correspond à l'effectif cumulé (n+1)/2 = 73 ; lecture : Mₑ ≃ 14, « c'est-à-dire 50% des candidats ont une moyenne supérieure à 14 ».
  c) 73 est entre 35 et 92, donc Mₑ ∈ [12, 15[ ; (Mₑ − 12)/(15 − 12) = (73 − 35)/(92 − 35), d'où Mₑ = 14.
  3) centres Cᵢ : 2,5 ; 6,5 ; 9 ; 11 ; 13,5 ; 16,5 ; 19. nᵢCᵢ : 12,5 ; 45,5 ; 54 ; 187 ; 769,5 ; 660 ; 247 ; total 1975,5. Dernière ligne intitulée « nᵢ² Cᵢ » **[sic]** — version juste : nᵢCᵢ² : 31,25 ; 295,75 ; 486 ; 2057 ; 10388,25 ; 10890 ; 4693 ; total 28841,25 (valeurs justes). Centre de classe imprimé « Cᵢ = (xᵢ₊₁ − xᵢ)/2 » **[sic]** — version juste : Cᵢ = (xᵢ + xᵢ₊₁)/2. X̄ = 1975,5/145 ≃ 13,6. V(X) = 28841,25/145 − (13,6)² ≃ 13,29. σ(X) ≃ 3,64.
  (complément du lecteur) 13,29 est la valeur exacte arrondie, obtenue avec X̄ non arrondi ; avec 13,6 on trouverait 13,95 : l'égalité imprimée est donc à refaire avec X̄ = 1975,5/145. σ ≈ 3,645.
- **Exercice résolu** (p.181–182) — Classe de 3ème ; X = note en mathématiques, Y = note en physique.

  | X \ Y | [0, 4[ | [4, 8[ | [8, 12[ | [12, 16[ | [16, 20] |
  |---|---|---|---|---|---|
  | [0, 4[ | 1 | | | | |
  | [4, 8[ | 1 | 3 | 2 | | |
  | [8, 12[ | | 2 | 5 | 1 | 1 |
  | [12, 16[ | | | 2 | 4 | 2 |
  | [16, 20] | | | 1 | 3 | 2 |

  1) représenter la série (X, Y) par un nuage de points ; 2) placer le point moyen G.
  **Solution** : centres de classes xᵢ et yⱼ : 2, 6, 10, 14, 18. Distribution marginale de X : 1, 6, 9, 8, 6 ; de Y : 2, 5, 10, 8, 5 ; total 30. X̄ = 11,6 et Ȳ = 11,2, donc G(11,6 ; 11,2).
  *Figure (p.182)* : axes gradués de 1 en 1 (x jusqu'à 25, y jusqu'à 20) ; points avec effectif : (2 ; 2) (1) ; (6 ; 2) (1) ; (6 ; 6) (3) ; (10 ; 6) (2) ; (6 ; 10) (2) ; (10 ; 10) (5) ; (14 ; 10) (2) ; (18 ; 10) (1) ; (10 ; 14) (1) ; (14 ; 14) (4) ; (18 ; 14) (3) ; (10 ; 18) (1) ; (14 ; 18) (2) ; (18 ; 18) (2) ; G en gris. Calculs refaits, justes.

### Activités calculatrice / logiciel — « Avec l'outil informatique » (p.174)

Répartition des élèves d'une classe selon le nombre de frères et sœurs : xᵢ = 0, 1, 2, 3, 4, 5 ; nᵢ = 3, 6, 12, 9, 3, 2. 1) ouvrir Excel ; 2) a) nouvelle feuille ; b) saisir et enregistrer le tableau sous le nom « Activité » ; 3) a) se placer en D5, menu Insertion > Fonction, catégorie « Statistiques », choisir « MEDIANE », sélectionner la plage A5:B11 puis valider ; reprendre pour les autres paramètres ; b) comparer « avec ceux que vous avez obtenu dans I) » (aucun « I) » n'existe sur la page) ; 4) Insertion > Graphique, choisir le type puis valider.
**[sic]** La plage A5:B11 mélange valeurs et effectifs : MEDIANE y renvoie la médiane de tous les nombres du tableau (3), pas celle de la série — version juste : n = 35, la médiane est la 18ᵉ valeur, soit 2 ; il faudrait saisir les 35 données une à une. (complément du lecteur)

### Résumé du chapitre (p.184, VERBATIM)

> « Soient deux variables X et Y définies sur une même population E d'effectif total n. Si x₁, x₂, …, x_p désignent les valeurs (modalités) de X et y₁, y₂, …, y_q celles de Y. On peut organiser ces donnés dans un tableau à double entrée : »
>
> | X \ Y | y₁ | ... | yⱼ | ... | y_q | Distribution Marginale de X |
> |---|---|---|---|---|---|---|
> | x₁ | n₁₁ | ... | n₁ⱼ | ... | n₁q | n₁. |
> | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ |
> | xᵢ | nᵢ₁ | ... | nᵢⱼ | ... | nᵢq | nᵢ. |
> | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ |
> | x_p | n_p1 | ... | n_pj | ... | n_pq | n_p. |
> | Distribution Marginale de Y | n.₁ | ... | n.ⱼ | ... | n.q | n |
>
> « • nᵢⱼ est l'effectif de (X = xᵢ et Y = yᵢ) » **[sic]** — version juste : Y = yⱼ.
> « • nᵢ. = nᵢ₁ + nᵢ₂ + ... + n_{iq} et n.ⱼ = n₁ⱼ + n₂ⱼ + ... + n_{pj} »
> « • La distribution marginale de X est donnée par le tableau suivant : » ligne « X » : n₁. … nᵢ. … n_p. ; ligne « Effectif marginal » : x₁ … xᵢ … x_p **[sic]** — version juste : les deux lignes sont inversées (X : x₁ … x_p ; effectif marginal : n₁. … n_p.).
> « La fréquence marginale associée à chaque valeur (modalité) xᵢ de X est fᵢ. = nᵢ./n »
> « • La moyenne marginale de X est X̄ = (Σ_{i=1}^{p} nᵢ. xᵢ)/n = Σ_{i=1}^{p} fᵢ. xᵢ »
> « • La variance marginale de X est V(X) = (1/n) Σ_{i=1}^{p} nᵢ. xᵢ² − (X̄)² ; l'écart type est σ(X) = √V(X) »

### Exercices et problèmes (p.185–191) — 16 exercices

- **Ex. 01** (p.185) : boulons d'un diamètre de 20 mm, contrôle de 100 boulons : [18 ; 18,4[ 1 ; [18,4 ; 18,8[ 1 ; [18,8 ; 19,2[ 11 ; [19,2 ; 19,6[ 18 ; [19,6 ; 20[ 33 ; [20 ; 20,4[ 17 ; [20,4 ; 20,8[ 11 ; [20,8 ; 21,2[ 7 ; [21,2 ; 21,6[ 1. 1) diamètre moyen ; 2) courbe des effectifs cumulés croissants, estimer le diamètre médian ; 3) normes : moyenne de 20 mm à 5 % près ; 80 % des boulons ont un diamètre de 20 mm à 6 % près. La machine est-elle réglée ?
- **Ex. 02** (p.185) : médiane, 1er et 3ème quartiles des tailles en cm (44 enfants) : 104 107 107 107 108 108 109 110 111 111 112 / 112 112 112 113 113 114 114 114 114 115 115 / 115 115 115 116 116 117 117 117 118 118 118 / 119 119 120 120 120 121 121 122 123 123 125.
- **Ex. 03** (p.185) : notes et fréquences : [2 ; 4[ 0,05 ; [4 ; 6[ 0,08 ; [6 ; 8[ 0,15 ; [8 ; 10[ 0,20 ; [10 ; 12[ 0,25 ; [12 ; 14[ 0,12 ; [14 ; 18[ 0,10 ; [18 ; 20[ 0,05. 1) Q₁, Mₑ, Q₃ ; 2) moyenne et écart-type ; 3) on résume la série aux quatre intervalles [2 ; Q₁[, [Q₁ ; Mₑ[, [Mₑ ; Q₃[ et [Q₃ ; 20] : a) moyenne et écart-type de cette nouvelle série ; b) comparer à la question 2.
- **Ex. 04** (p.186) : effectifs des notes d'une classe.

  | Note | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Maths | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 3 | 4 | 4 | 1 | 3 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 |
  | Physique | 0 | 1 | 0 | 0 | 2 | 0 | 1 | 2 | 1 | 1 | 4 | 2 | 2 | 0 | 3 | 2 | 1 | 0 | 1 | 0 | 1 |

  1) a) médiane Mₑ, quartiles Q₁ et Q₃ en Maths ; b) médiane M'ₑ, quartiles Q'₁ et Q'₃ en Physique ; c) diagrammes en boîte, interpréter ; 2) a) moyennes m et m', interpréter ; b) écarts-types (Maths ; σ' en Physique), interpréter. (24 élèves.)
- **Ex. 05** (p.186) : 35 notes : 8 16 9 18 9 11 9 13 7 3 14 7 / 10 10 10 17 13 14 10 13 5 15 13 19 / 10 6 12 5 12 1 9 9 8 8 4. 1) valeur approchée de la moyenne X̄ ; 2) cinq groupes : [0 ; 4[ faible, [4 ; 8[ médiocre, [8 ; 12[ moyen, [12 ; 16[ satisfaisant, [16 ; 20[ très bon : effectifs, puis moyenne Ȳ par les centres de classes ; 3) autre regroupement : [0 ; 5[ très faible, [5 ; 10[ insuffisant, [10 ; 15[ convenable, [15 ; 20[ très satisfaisant : moyenne Z̄.
- **Ex. 06** (p.187) : classe de 30 élèves, notes par classe [0, 4[, [4, 8[, [8, 12[, [12, 16[, [16, 20[ ; effectif masculin 2, 3, 2, 1, 2 ; féminin 2, 4, 6, 4, 4. 1) fréquences cumulées croissantes de chaque série, polygones sur le même graphique ; 2) moyenne et écart-type de chaque série ; sans faire le tableau du regroupement, déduire la moyenne de la classe.
- **Ex. 07** (p.187) : loisir favori de 150 élèves, diagramme circulaire : Télé 24 %, Musique 20 %, Danse 6 %, Sport 42 %, Lecture 8 %. 1) compléter le tableau (loisir, fréquence en % pᵢ, effectif nᵢ, total) ; 2) diagramme à bâtons des effectifs ; 3) peut-on calculer la moyenne ? Pourquoi ?
- **Ex. 08** (p.187) : 100 jets de deux dés ; X = nombre de six, Y = somme des deux numéros.

  | X \ Y | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | 0 | 3 | 7 | 9 | 10 | 15 | 9 | 8 | 6 | 2 | | |
  | 1 | | | | | | 5 | 4 | 6 | 5 | 7 | |
  | 2 | | | | | | | | | | | 4 |

  1) nuage de points du couple (X, Y) ; 2) moyennes et variances de X et Y.
- **Ex. 09** (p.188) : 200 élèves, X = note en mathématiques, Y = note en physique.

  | X \ Y | [0, 4[ | [4, 8[ | [8, 12[ | [12, 16[ | [16, 20] |
  |---|---|---|---|---|---|
  | [0, 4[ | 4 | 10 | 4 | | |
  | [4, 8[ | 2 | 24 | 20 | 6 | |
  | [8, 12[ | | 6 | 56 | 24 | 2 |
  | [12, 16[ | | 2 | 10 | 20 | 4 |
  | [16, 20] | | | | 2 | 4 |

  1) nuage de points ; 2) distribution marginale de X, moyenne, médiane, écart-type ; 3) idem pour Y.
- **Ex. 10** (p.188) : prix de vente X d'un logiciel (dinars) et nombre Y d'entreprises acheteuses, sur 100 : xᵢ = 600, 650, 700, 750, 800, 850, 900, 950 ; yᵢ = 76, 70, 65, 61, 55, 49, 45, 39. 1) a) chiffre d'affaires au prix de 950 dinars ; b) prix donnant le meilleur chiffre d'affaires ; 2) a) nuage Mᵢ(xᵢ, yᵢ) (2 cm pour 100 dinars à partir de 500 ; 2 cm pour 10 entreprises) ; b) coordonnées du point moyen G ; c) équation de la droite Δ passant par G de coefficient directeur −0,1 ; la construire. Que remarquez-vous ?
- **Ex. 11** (p.189) : 100 élèves, X = taille (cm), Y = poids (kg).

  | X \ Y | [40, 50[ | [50, 60[ | [60, 70[ | [70, 80[ |
  |---|---|---|---|---|
  | [140, 150[ | 18 | 10 | 2 | 0 |
  | [150, 160[ | 3 | 16 | 5 | 1 |
  | [160, 170[ | 0 | 5 | 13 | 5 |
  | [170, 180[ | 0 | 2 | 6 | 14 |

  1) a) distribution marginale de X ; b) histogramme des effectifs ; 2) moyenne et variance de X et de Y ; 3) nuage de points.
- **Ex. 12** (p.189) :

  | X \ Y | [4, 12[ | [12, 20[ | [20, 28[ | [28, 36[ | [36, 44[ |
  |---|---|---|---|---|---|
  | [2, 4[ | 8 | 2 | | | |
  | [4, 6[ | 1 | 15 | 6 | | |
  | [6, 8[ | | 4 | 23 | 6 | |
  | [8, 10[ | | | 6 | 16 | 4 |
  | [10, 12[ | | | | 2 | 7 |

  1) distributions marginales de X et Y, moyennes et écarts-types ; 2) a) nuage de points et point moyen ; b) peut-on conclure à l'existence d'une relation entre X et Y ?
- **Ex. 13** (p.189–190) : intensité du travail fourni xᵢ (kJ/min) et fréquence cardiaque yᵢ (battements/min) de 8 personnes : xᵢ = 9,6 ; 12,8 ; 18,4 ; 31,2 ; 36,8 ; 47,2 ; 49,6 ; 56,8 ; yᵢ = 70, 86, 90, 104, 120, 128, 144, 154. 1) nuage Mᵢ(xᵢ, yᵢ) ; 2) moyennes X̄ et Ȳ, écarts-types σ_X et σ_Y ; 3) point moyen G.
- **Ex. 14** (p.190) : production de blé B et d'orge O d'un pays sur 12 années (en 10⁶ m³) : bᵢ = 12,9 ; 15,4 ; 18,1 ; 17,8 ; 19,1 ; 15 ; 16,1 ; 17,5 ; 21 ; 19,5 ; 23,5 ; 22,8 ; oᵢ = 8,1 ; 9 ; 10,5 ; 10,8 ; 10 ; 9,3 ; 8,2 ; 10,3 ; 11,3 ; 11,2 ; 11,8 ; 10,2. 1) moyennes B̄ et Ō ; 2) représenter graphiquement la série.
- **Ex. 15** (p.190) : assurance, X = âge des assurés, Y = nombre d'accidents ; « de 0 à 2 » / « de 3 à 5 » : [20, 26[ 23 / 22 ; [26, 50[ 54 / 21 ; [50, 80[ 16 / 14. « **Convention :** les classes de la variable discrète Y seront résumées en leurs centres 1 et 4. » On étudie si le nombre d'accidents décroît selon l'âge. 1) a) distribution marginale de X ; b) X̄ et σ(X) ; c) peut-on dire que la majeure partie des assurés a moins de 35 ans ? 2) a) distribution marginale de Y ; b) Ȳ et σ(Y) ; c) peut-on dire qu'un conducteur sur 4 a plus de 3 accidents ? d) que peut-on conclure ?
- **Ex. 16** (p.191) : puissance X (chevaux DIN) et cylindrée Y (cm³) de 8 voitures diesel : A (37 ; 993), B (55 ; 1579), C (60 ; 1761), D (60 ; 1697), E (65 ; 1935), F (70 ; 1986), G (72 ; 1997), H (76 ; 2498). 1) nuage (4 cm pour 10 chevaux ; 1 cm pour 100 cm³) ; 2) puissance et cylindrée moyennes ; 3) G₁ et G₂ points moyens des sous-nuages A, B, C, D et E, F, G, H : a) coordonnées arrondies à 10⁻² ; b) équation de la droite (G₁G₂), la tracer.

### Math et culture (p.192) — « Divers aspects de la statistique »

Embryons de statistique en Chine il y a environ 4000 ans (tables agricoles), dénombrements des états (troupes, impôts) ; caractère purement descriptif jusqu'au XVIIIᵉ siècle.
Repères imprimés : Cardan (1570), Graunt (1662, mortalité à Londres), Halley (1693, assurances vie), premier recensement moderne en Finlande (1749), en Suède (1750) ; puis le calcul des probabilités donne à la statistique son fondement scientifique.

### Vocabulaire et notations du manuel

- Un caractère : effectif nᵢ, effectif total n, fréquence, fréquence en pourcentage pᵢ, effectifs cumulés croissants **Eᵢ↗**, fréquences cumulées croissantes en pourcentage **Pᵢ↗**, diagramme en bâtons, histogramme, polygone, mode, classe modale, moyenne **X̄**, médiane **Mₑ**, quartiles **Q₁, Q₂, Q₃**, étendue, écart interquartile Q₃ − Q₁, variance **V(X)**, écart type **σ(X)** (aussi σ_X ; écrit « écart-type » ou « écart type »), diagramme en boîte(s), centre de classe Cᵢ.
- Deux caractères : série statistique double, tableau élémentaire, tableau à double entrée, **X en lignes (indice i, 1 à p), Y en colonnes (indice j, 1 à q)**, effectif nᵢⱼ, fréquence fᵢⱼ, fréquence en pourcentage pᵢⱼ = 100 fᵢⱼ, marges, effectif marginal **nᵢ.** (« nᵢ point ») et **n.ⱼ** (« n point j »), fréquences marginales fᵢ. et f.ⱼ, pᵢ. et p.ⱼ, distribution marginale, moyenne marginale, nuage de points Mᵢ(xᵢ, yᵢ) ou Mᵢⱼ(xᵢ, yⱼ), point moyen **G(X̄, Ȳ)**.
- Classes [a, b[ ou [a ; b[ (les deux séparateurs coexistent) ; dernière classe parfois fermée [16, 20]. Le manuel dit « caractère » et « variable » indifféremment ; « modalité » pour le qualitatif.

### Bornes de scope

- ✅ INCLUS : rappel complet des séries à un caractère (paramètres de position et de dispersion, histogramme à classes inégales avec hᵢ, polygones cumulés, médiane par interpolation, diagramme en boîte) ; série double, tableau élémentaire et à double entrée ; effectifs et fréquences des couples ; distributions marginales, moyenne, variance et écart type marginaux ; nuage simple ou pondéré ; point moyen ; droite de coefficient directeur **donné** passant par G ; droite (G₁G₂) des points moyens de deux sous-nuages (exercice 16) ; constat visuel d'une relation.
- ⛔ EXCLU (absent du chapitre) : ajustement affine nommé, méthode des moindres carrés, droite de régression, méthode de Mayer nommée, covariance, coefficient de corrélation linéaire, distributions et fréquences conditionnelles, indépendance de deux caractères, ajustement exponentiel, prévision chiffrée par une droite.

### Sondage et incertitudes

- Pages lues sur image : 166 à 192, toutes ; histogrammes des p.171 et 174 relus à 200 dpi. Tous les tableaux ont été resommés : ils sont cohérents avec les totaux annoncés.
- `[sic]` relevés : (1) p.168, « Au moins 68% » ; (2) p.170, 445 au lieu de 45 ; (3) p.170, 255 au lieu de 225, d'où 1069 au lieu de 1039, V ≃ 2,72 au lieu de 2,34 et σ ≃ 1,6 au lieu de 1,53 ; (4) p.171, histogramme dont les hauteurs ne sont pas les hᵢ ; (5) p.172, « nᵢ² Cᵢ » au lieu de nᵢCᵢ² ; (6) p.173, centre de classe avec un signe − ; (7) p.173, (13,6)² ne donne pas 13,29 ; (8) p.174, MEDIANE sur A5:B11 ; (9) p.178, yᵢ au lieu de yⱼ ; (10) p.179, « classe modale de Y » au lieu de X ; (11) p.179, X̄ au lieu de Ȳ ; (12) p.183, « G (X) » au lieu de σ(X) ; (13) p.184, « Y = yᵢ » au lieu de yⱼ ; (14) p.184, lignes du tableau marginal inversées. Coquille : p.176, logement 10 numéroté « 0 ».
- p.176, logement 18 : un petit rectangle parasite touche la valeur X ; relu à 200 dpi, X = 3 sans doute possible.
- p.174, activité 8 : l'axe des ordonnées n'a pas d'unité (voir le complément).
- Quartiles d'une série discrète : le manuel n'énonce pas de règle de rang ; dans l'exercice résolu n° 1 il prend la première valeur dont la fréquence cumulée dépasse 25 % ou 75 %.

## Pages de partie (p.193–194)

- **p.193** — « DEUXIEME PARTIE » : Angles orientés ; Formules trigonométriques ; Equations et inéquations trigonométriques ; Produit scalaire dans le plan ; Nombres complexes ; Vecteurs de l'espace, Repère cartésien de l'espace ; Droites et plans de l'espace ; Produit scalaire dans un repère orthonormé de l'espace ; Produit vectoriel . Produit mixte.
- **p.194** — « SOMMAIRE ( 2ème PARTIE ) » : ch. 1 Angles orientés, 195 ; ch. 2 Formules trigonométriques, 207 ; ch. 3 Equations et inéquations trigonométriques, 218 ; ch. 4 Produit scalaire dans le plan, 232 ; ch. 5 Nombres complexes, 247 ; ch. 6 Vecteurs de l'espace, Repère cartésien de l'espace, 268 ; ch. 7 Droites et plans de l'espace, 287 ; ch. 8 Produit scalaire dans un repère orthonormé de l'espace, 306 ; ch. 9 Produit vectoriel . Produit mixte, 323.

## 2.11 Chapitre 11 — Angles orientés (manuel 222351, p.195–206)

**2ᵉ partie, chapitre 1** (le manuel imprime « Chapitre 1 »). Plan imprimé sous le titre (p.195) : « • Angle orienté de deux demi-droites • Mesure d'un angle orienté • Angle orienté de deux vecteurs non nuls ». Plan effectif : Introduction (p.195) ; Cours : ANGLE ORIENTÉ DE DEUX DEMI-DROITES (p.196–197), MESURES D'UN ANGLE ORIENTÉ DE DEUX DEMI-DROITES (p.197–199), RELATION DE CHASLES (p.199), IMAGE D'UN ANGLE ORIENTÉ DE DEUX DEMI-DROITES PAR UNE SYMÉTRIE ORTHOGONALE, PAR UNE TRANSLATION (p.200), ANGLE ORIENTÉ DE DEUX VECTEURS NON NULS (p.201–203) ; Résumé (p.204) ; Exercices et Problèmes (p.205–206, 11 exercices).

**Écriture dans cette fiche** : le manuel distingue l'angle orienté (ox⃗, oy⃗), sans chapeau, d'**une mesure** de cet angle, le même couple surmonté d'un chapeau. Le chapeau est écrit ici **(ox⃗, oy⃗)^** ; l'angle géométrique, imprimé avec chapeau et sans flèches, est écrit **xOy^**.

### Introduction (p.195)

- **Activité 1** : [Ox) et [Oy) deux demi-droites ; α et β mesures de l'angle xOy^ en radian et en degré. Compléter le tableau (colonnes α, β, Cos α, Sin α, tg α), une donnée par ligne : α = π/2 ; β = 180 ; α = π/3 ; β = 30 ; α = 3π/4 ; Cos α = √2/2.
  - (complément du lecteur) α = π/2 : 90, 0, 1, tg non définie ; π : 180, −1, 0, 0 ; π/3 : 60, 1/2, √3/2, √3 ; π/6 : 30, √3/2, 1/2, √3/3 ; 3π/4 : 135, −√2/2, √2/2, −1 ; π/4 : 45, √2/2, √2/2, 1.
- **Activité 2** : cercle 𝒞 de centre O passant par A ; construire un point M de 𝒞 tel que AOM^ = π/3.
  - *Commentaire imprimé* : on trouve deux points M₁ et M₂ ; la relation AOM^ = π/3 « ne définit pas avec précision la position de M ». Pour la déterminer, « on oriente le cercle 𝒞 en supposant qu'il y a deux sens de parcours » (encadrés de sens ci-dessous).
  - *Figure* : cercle de centre O, A à droite, M₁ au-dessus et M₂ au-dessous, symétriques par rapport à (OA), angle α marqué entre [OA) et [OM₁) (le dessin montre plutôt 45° que 60°).
  - *Figure des sens* : deux cercles ; flèche dans le sens contraire des aiguilles d'une montre, « sens positif » ; flèche dans le sens des aiguilles, « sens négatif ».

### Cours — Activités

**Angle orienté de deux demi-droites** (p.196–197)

- **Activité 3** (p.196) : dans le plan orienté P, [Ox) donnée ; construire [Oy) telle que xOy^ = π/4.
  - *Commentaire* : deux demi-droites [Oy) et [Oy'), symétriques par rapport à (Ox) ; deux couples ([Ox), [Oy)) et ([Ox), [Oy')) tels que xOy^ = xOy'^ = π/4.
  - *Figures* : [Ox) horizontale vers la droite, [Oy) à 45° au-dessus, [Oy') à 45° au-dessous ; puis [ox) avec M dessus, [oy) avec N dessus, flèche courbe de [ox) vers [oy).
- **Illustration** (p.196) : une montre, à côté de la convention de sens.

**Mesures d'un angle orienté de deux demi-droites** (p.197–199)

- **Texte** (p.197), avec (ox⃗, oy⃗) de l'activité 3, xOy^ = π/4 :
  - [Ot) tourne autour de O dans le sens positif, de [Ox) à [Oy) : π/4 est une mesure, en radians, de l'angle orienté (ox⃗, oy⃗).
  - [Ot) ne s'arrête en [Oy) qu'après n tours dans le sens positif, n ∈ ℕ* : π/4 + n.2π est une mesure.
  - [Ot) tourne dans le sens négatif et ne s'arrête en [Oy) qu'après n tours, n ∈ ℕ* : imprimé « π/4 + n.2π est une mesure » **[sic]** — version juste : π/4 − n.2π.
  - « Conclusion : L'ensemble des mesures en radians de l'angle orienté (ox⃗, oy⃗) est {π/4 + n.2π, n ∈ ℤ} ».
  - « [Oy') étant la demi-droite symétrique de [Oy) par rapport à (Ox). Expliquer pourquoi {π/4 + n.2π, n ∈ ℤ} est l'ensemble des mesures, en radian, de l'angle orienté (ox⃗, oy'⃗) » **[sic]** — version juste : {−π/4 + n.2π, n ∈ ℤ}.
  - *Figure* : [Ox), [Oy) et quatre positions intermédiaires de [Ot), la première en rouge.
- **Activité 4** (p.197) : triangle ABC rectangle isocèle en A tel que +π/2 soit une mesure de (AB⃗, AC⃗). a) ensemble des mesures de (AB⃗, AC⃗) ; b) montrer que −11π/2 est une mesure de (AB⃗, AC⃗) ; c) ensemble des mesures de (BA⃗, BC⃗). *Figure* : A en bas à gauche, B à droite, C au-dessus de A.
  - (complément du lecteur) a) {π/2 + k.2π} ; b) −11π/2 = π/2 − 3 × 2π ; c) {−π/4 + k.2π}, k ∈ ℤ.
- **Activité 5** (p.198) : 𝒞 cercle trigonométrique de centre O, A un point de 𝒞. Placer M, N, R, S : (OA⃗, OM⃗)^ = π/6 + k.2π ; (OA⃗, ON⃗)^ = 3π/4 + k.2π ; (OA⃗, OR⃗)^ = −2π/3 + k.2π ; (OA⃗, OS⃗)^ = −5π/6 + k.2π, k ∈ ℤ.
- **Activité 6** (p.198) : a) −179π/6 est une mesure de (oz⃗, ot⃗) ; déterminer la mesure θ telle que −π < θ ≤ π ; b) [Oz) étant donnée, construire [Ot) telle que (Oz⃗, Ot⃗)^ = −179π/6 + k.2π, k ∈ ℤ.
  - (complément du lecteur) θ = −179π/6 + 15 × 2π = π/6.
- **Exercice** (p.199) : (ox⃗, oy⃗) a pour mesure −29π/4 ; donner sa mesure principale, en déduire la mesure de l'angle géométrique xOy^.
  - (complément du lecteur) −29π/4 + 4 × 2π = 3π/4 ; xOy^ = 3π/4.

**Relation de Chasles** (p.199)

- **Activité 7** : [ox) donnée. a) construire [oz) et [oy) telles que (ox⃗, oz⃗)^ = π/2 + k.2π et (oz⃗, oy⃗)^ = π/3 + k'.2π, k, k' ∈ ℤ ; b) mesure principale de (ox⃗, oy⃗) et de (oy⃗, oz⃗) ; c) vérifier que (ox⃗, oz⃗)^ = (ox⃗, oy⃗)^ + (oy⃗, oz⃗)^ + k''.2π, k'' ∈ ℤ. « Plus généralement on admet la relation » (encadré ci-dessous).
  - (complément du lecteur) b) 5π/6 et −π/3.
- **Exercice 1** : montrer, par la relation de Chasles, que pour toutes demi-droites [ox) et [oy), (oy⃗, ox⃗)^ = −(ox⃗, oy⃗)^ + k.2π, k ∈ ℤ.
- **Exercice 2** : (xx') et (yy') deux droites sécantes en O. Montrer, par la relation de Chasles, que « (ox⃗, oy⃗)^ = −(ox'⃗, oy'⃗)^ + k.2π, k ∈ ℤ » **[sic]** — version juste, sans le signe moins : (ox⃗, oy⃗)^ = (ox'⃗, oy'⃗)^ + k.2π (angles opposés par le sommet ; (ox'⃗, oy'⃗)^ = π + (ox⃗, oy⃗)^ + π à 2π près). *Figure* : (xx') horizontale, x à droite, x' à gauche ; (yy') oblique montante, y en haut à droite, y' en bas à gauche.

**Image d'un angle orienté par une symétrie orthogonale, par une translation** (p.200)

- **Activité 8** : Δ est la médiatrice de [AA'] et de [BB'], OA = BB' et OAB^ = α en radian. 1°) a) déterminer S_Δ(A), S_Δ(B) et S_Δ(O) ; b) en déduire que OA'B'^ = α. 2°) le plan P étant orienté, donner une mesure principale des angles (AO⃗, AB⃗) et (A'O⃗, A'B'⃗). 3°) a) déterminer t_{AO⃗}(A), t_{AO⃗}(B) et t_{AO⃗}(O) ; b) montrer que A'OB'^ = α ; c) déterminer la mesure principale de (OA'⃗, OB'⃗).
  - *Figure* : trapèze isocèle AA'B'B, A en bas à gauche, A' en bas à droite, O milieu de [AA'] ; B et B' au-dessus ; en unités de quadrillage (lues sur la figure) O(0 ; 0), A(−4 ; 0), A'(4 ; 0), B(−2 ; 3), B'(2 ; 3) ; Δ verticale rouge par O ; [OB'] en pointillés.
  - *Commentaires imprimés* : « (A'O⃗, A'B'⃗) est l'image de l'angle orienté (AO⃗, AB⃗) par S_Δ et on a : (A'O⃗, A'B'⃗)^ = −(AO⃗, AB⃗)^ + k.2π, k ∈ ℤ » ; « (OA'⃗, OB'⃗) est l'image de l'angle orienté (AO⃗, AB⃗) par t_{AO⃗} et on a : (OA'⃗, OB'⃗)^ = (AO⃗, AB⃗)^ + k.2π, k ∈ ℤ ».
  - (complément du lecteur) 1°) A', B', O ; 2°) α et −α ; 3°) a) O, B', A' ; c) α.
- *Figures sous l'encadré (p.200)* : à gauche, angle bleu de sommet O (de x vers y dans le sens négatif) et son image rouge de sommet O' par la symétrie d'axe Δ (de x' vers y' dans le sens positif) : le sens est inversé ; à droite, angle bleu de sommet O et son image rouge de sommet O' par la translation de vecteur OO'⃗ : même sens.

**Angle orienté de deux vecteurs non nuls** (p.201–203)

- **Activité 9** (p.201) : u⃗, v⃗ non nuls, A et A' distincts. a) construire B, C, B', C' tels que AB⃗ = u⃗, AC⃗ = v⃗, A'B'⃗ = u⃗ et A'C'⃗ = v⃗ ; b) montrer que (A'B'⃗, A'C'⃗)^ = (AB⃗, AC⃗)^ + k.2π, k ∈ ℤ. *Figure* : u⃗ horizontal vers la droite (5 carreaux), v⃗ oblique montant (2 à droite, 4 vers le haut), lus sur la figure.
- **Activité 10** (p.201) : ABCD carré direct, donc (AB⃗, AD⃗)^ = π/2 + k.2π. Déterminer (DA⃗, DB⃗)^, (BD⃗, BA⃗)^ et (BC⃗, BD⃗)^. *Figure* : A en haut à gauche, B en bas à gauche, C en bas à droite, D en haut à droite.
  - (complément du lecteur) π/4 + k.2π pour les trois.
- **Activité 11** (p.202) : démontrer par la relation de Chasles, pour u⃗ et v⃗ non nuls : (u⃗, −v⃗)^ = (u⃗, v⃗)^ + π + k.2π ; (−u⃗, v⃗)^ = (u⃗, v⃗)^ + π + k.2π ; (−u⃗, −v⃗)^ = (u⃗, v⃗)^ + k.2π, k ∈ ℤ.
- **Activité 12** (p.202) : ABC triangle du plan orienté. 1°) montrer que (CA⃗, CB⃗)^ = (AC⃗, CB⃗)^ + π + k.2π et (BC⃗, BA⃗)^ = (CB⃗, BA⃗)^ + π + k.2π ; 2°) en déduire que dans tout triangle ABC : (AB⃗, AC⃗)^ + (CA⃗, CB⃗)^ + (BC⃗, BA⃗)^ = π + n.2π, n ∈ ℤ.
- **Activité 13** (p.202) : ABC isocèle de sommet principal A, H milieu de [BC], α une mesure de (AB⃗, AC⃗). 1) a) montrer que (AB⃗, AH⃗)^ = (AH⃗, AC⃗)^ + k.2π ; b) en déduire (AB⃗, AH⃗)^ = α/2 + mπ, m ∈ ℤ. 2) a) montrer que (BC⃗, BA⃗)^ = (CA⃗, CB⃗)^ + n.2π, n ∈ ℤ ; b) montrer, par la somme des angles orientés d'un triangle, que (BC⃗, BA⃗)^ = π/2 − α/2 + pπ, p ∈ ℤ.
- **Activité 14** (p.202) : montrer que u⃗ et v⃗ (non nuls) sont colinéaires si et seulement si (u⃗, v⃗)^ = kπ, k ∈ ℤ. *Figures* : sens contraires, (u⃗, v⃗)^ = π + k.2π ; même sens, (u⃗, v⃗)^ = k.2π.
- **Activité 15** (p.203) : A et B distincts. Compléter : [AB] − {A, B} = {M ∈ P, (MA⃗, MB⃗)^ = ……} ; (AB) − {A, B} = {M ∈ P, (MA⃗, MB⃗)^ = ……}.
  - (complément du lecteur) π + k.2π ; kπ, k ∈ ℤ.
- **Activité 16** (p.203) : montrer que u⃗ et v⃗ (non nuls) sont orthogonaux si et seulement si (u⃗, v⃗)^ = π/2 + kπ, k ∈ ℤ. *Figures* : u⃗ vers la droite et v⃗ vers le haut, π/2 + k2π ; u⃗ vers la gauche et v⃗ vers le haut, −π/2 + k2π.
- **Activité 17** (p.203) : (O, i⃗, j⃗) repère orthonormé ; cocher « direct » ou « indirect » pour (O, i⃗, j⃗) (direct, déjà coché), (O, j⃗, i⃗), (O, −i⃗, j⃗), (O, −i⃗, −j⃗), (O, i⃗, −j⃗).
  - (complément du lecteur) indirect ; indirect ; direct ; indirect.

### Cours — Définitions, propriétés à retenir (VERBATIM)

> **Sens de parcours** (p.195) — « ❖ Le sens contraire de celui dans lequel tournent les aiguilles d'une montre, par convention c'est le sens **positif** ou **direct** ou encore **trigonométrique**. ❖ L'autre sens est appelé sens **négatif** ou **indirect** ou encore **rétrograde**. »

> **Encadré** (p.196) — « Un plan P est orienté si tous les cercles de ce plan sont orientés suivant la convention décrite précédemment »

> **Encadré** (p.196) — « Dans le plan orienté le sens positif est le sens contraire dans lequel tournent les aiguilles d'une montre. »

> **Définition** (p.196) — « On appelle cercle trigonométrique tout cercle orienté de rayon 1. »

> **Notation** (p.196) — « • L'angle orienté défini par le couple ([ox), [oy)) est noté (ox⃗, oy⃗) • Si M est un point de [ox) distinct de O et N un point de [oy) distinct de O, l'angle orienté (ox⃗, oy⃗) est aussi noté : (OM⃗, ON⃗) »

> **Remarques** (p.197) — « • (ox⃗, ox⃗) est l'angle nul • Si [Ox) et [Oy) sont opposées l'angle orienté (ox⃗, oy⃗) est dit plat • Si [Ox) et [Oy) sont perpendiculaires l'angle orienté (ox⃗, oy⃗) est dit droit »

> **Notation** (p.198) — « Pour exprimer que α est une mesure, en radian, de l'angle orienté (ox⃗, oy⃗) on écrit (ox⃗, oy⃗)^ = α + k.2π, k ∈ ℤ »

> **Encadré** (p.198) — « Si α est une mesure en radian de l'angle orienté (ox⃗, oy⃗), l'ensemble des mesures de cet angle est {α + k.2π, k ∈ ℤ} »

> **« On a : »** (p.198) — « • (ox⃗, ox⃗)^ = k.2π, k ∈ ℤ • [Ox) et [Oy) sont opposées si et seulement si (ox⃗, oy⃗)^ = π + k.2π, k ∈ ℤ • (ox⃗, oy⃗) est un angle droit positif ou direct si et seulement si (ox⃗, oy⃗)^ = π/2 + k.2π, k ∈ ℤ • (ox⃗, oy⃗) est un angle droit négatif ou indirect si et seulement si (ox⃗, oy⃗)^ = −π/2 + k.2π, k ∈ ℤ »

> **Propriété** (p.198) — « Pour toute demi-droite [Ox) et pour tout réel α il existe une unique demi-droite [Oy) telle que (ox⃗, oy⃗)^ = α + k.2π, k ∈ ℤ »

> **Définition — mesure principale** (p.199) — « La mesure principale d'un angle (ox⃗, oy⃗) est la mesure θ de cet angle telle que −π < θ ≤ π. »

> **Encadré** (p.199) — « Si θ est la mesure principale de (ox⃗, oy⃗) alors |θ| = xoy^ »

> **Relation de Chasles** (p.199) — « Pour toutes demi-droites [ox), [oy) et [oz) du plan orienté on a : (ox⃗, oz⃗)^ = (ox⃗, oy⃗)^ + (oy⃗, oz⃗)^ + k''.2π, k'' ∈ ℤ. Cette relation est appelée relation de Chasles pour les mesures des angles orientés de demi-droites du plan »

> **Encadré — images** (p.200) — « Si [o'x') = S_Δ([ox)) et [o'y') = S_Δ([oy)) on a : (o'x'⃗, o'y'⃗)^ = −(ox⃗, oy⃗)^ + k.2π » / « Si [o'x') = t_{u⃗}([ox)) et [o'y') = t_{u⃗}([oy)) on a : (o'x'⃗, o'y'⃗)^ = (ox⃗, oy⃗)^ + k.2π » (dans cet encadré, les flèches sur ox, oy, o'x', o'y' ne sont pas imprimées)

> **Définition — angle orienté de deux vecteurs** (p.201) — « u⃗ et v⃗ étant deux vecteurs non nuls du plan orienté. A, B et C étant des points du plan tels que AB⃗ = u⃗, AC⃗ = v⃗. L'angle orienté des vecteurs u⃗ et v⃗ noté (u⃗, v⃗) est par définition l'angle orienté des demi-droites [AB) et [AC). Une mesure de (u⃗, v⃗) est notée (u⃗, v⃗)^ et on a : (u⃗, v⃗)^ = (AB⃗, AC⃗)^ + k.2π, k ∈ ℤ »

> **Remarque** (p.201) — « (AB⃗, AC⃗)^ désigne à la fois une mesure de l'angle orienté des vecteurs AB⃗ et AC⃗ et une mesure de l'angle des deux demi droites [AB) et [AC). »

> **Propriétés** (p.201) — « u⃗, v⃗ et w⃗ étant des vecteurs non nuls • (u⃗, u⃗)^ = k.2π • (u⃗, −u⃗)^ = π + k.2π • (u⃗, v⃗)^ = −(v⃗, u⃗)^ + k.2π • (u⃗, w⃗)^ = (u⃗, v⃗)^ + (v⃗, w⃗)^ + k.2π (Relation de Chasles pour les angles des vecteurs) »

> **Sens d'un repère orthonormé** (p.203) — « Soit (O, i⃗, j⃗) un repère orthonormé du plan orienté P. On a deux cas qui se présentent : • (i⃗, j⃗)^ = π/2 + k2π, k ∈ ℤ, dans ce cas (O, i⃗, j⃗) est dit direct • (i⃗, j⃗)^ = −π/2 + kπ, k ∈ ℤ, dans ce cas (O, i⃗, j⃗) est dit indirect »
> **[sic]** pour le second cas — version juste : −π/2 + **k2π** (avec kπ, on retrouverait aussi les repères directs). *Figures* : i⃗ vers la droite, j⃗ vers le haut (direct) ; i⃗ vers la gauche, j⃗ vers le haut (indirect).

### Exemples et exercices résolus

Aucun exercice résolu dans ce chapitre : les activités et les trois exercices d'application de la p.199 sont sans solution imprimée.

### Activités calculatrice / logiciel

Aucune.

### Résumé du chapitre (p.204, VERBATIM)

> « • Si α est la mesure principale de l'angle orienté (ox⃗, oy⃗) on a : −π < α ≤ π et (ox⃗, oy⃗)^ = α + k.2π, k ∈ ℤ »

> « • Quelles que soient les demi-droites [ox), [oy) et [oz) on a : (ox⃗, oz⃗)^ = (ox⃗, oy⃗)^ + (oy⃗, oz⃗)^ + k.2π, k ∈ ℤ »

> « Quels que soient les vecteurs non nuls u⃗, v⃗ et w⃗ ➢ (u⃗, w⃗)^ = (u⃗, v⃗)^ + (v⃗, w⃗)^ + k.2π (Relation de Chasles pour les angles des vecteurs) ➢ (u⃗, v⃗)^ = −(v⃗, u⃗)^ + k.2π ➢ (u⃗, −v⃗)^ = (u⃗, v⃗)^ + π + k.2π ➢ (−u⃗, v⃗)^ = (u⃗, v⃗)^ + π + k.2π ➢ u⃗ et v⃗ sont colinéaires si et seulement si (u⃗, v⃗)^ = kπ, k ∈ ℤ ➢ u⃗ et v⃗ sont orthogonaux si et seulement si (u⃗, v⃗)^ = π/2 + kπ, k ∈ ℤ »

> « • Le repère orthonormé (O, i⃗, j⃗) est direct si et seulement si (i⃗, j⃗)^ = π/2 + k2π, k ∈ ℤ »

### Exercices et problèmes (p.205–206) — 11 exercices

- **Ex. 01** (p.205) : ABCD carré tel que (AB⃗, AD⃗)^ = π/2 + k2π (figure : A en bas à gauche, B en bas à droite, C en haut à droite, D en haut à gauche, O centre). Mesure principale de (AC⃗, AB⃗), (CA⃗, CD⃗), (OA⃗, OB⃗), (OD⃗, OC⃗), (CB⃗, AB⃗), (CD⃗, BC⃗).
- **Ex. 02** (p.205) : ABC isocèle de sommet principal A, (AB⃗, AC⃗)^ = π/6 + k2π. Mesure principale de (BA⃗, BC⃗), (CB⃗, CA⃗), (AB⃗, CA⃗).
- **Ex. 03** (p.205) : ABCD trapèze rectangle tel que (AB⃗, AD⃗)^ = π/3 + k2π (figure : A en bas à gauche, B en bas à droite, C au-dessus de B, D en haut à gauche ; angles droits en B et C). Mesure principale de (BA⃗, BC⃗), (CB⃗, CD⃗), (DA⃗, DC⃗), (AB⃗, DC⃗), (CD⃗, AB⃗), (AD⃗, BC⃗).
- **Ex. 04** (p.205) : u⃗, v⃗ non nuls, (u⃗, v⃗)^ = −3π/4 + k.2π, k ∈ ℤ. Mesure principale de (−u⃗, v⃗), (v⃗, u⃗), (−u⃗, −v⃗).
- **Ex. 05** (p.205) : α mesure en radian de (ox⃗, oy⃗) ; mesure principale pour α = 17π/2 ; 134π/3 ; −67π/6 ; 2005π.
- **Ex. 06** (p.205) : [Ox) donnée ; (Ox⃗, Oy⃗)^ = 31π/4 + k2π, (Ox⃗, Oz⃗)^ = −46π/3 + n2π. a) mesure principale de (Ox⃗, Oy⃗) et (Ox⃗, Oz⃗) ; b) construire [Oy) et [Oz) ; c) donner une mesure de (Oy⃗, Oz⃗).
- **Ex. 07** (p.205) : « Soit un triangle isocèle de sommet principal A » (ABC, non nommé dans l'énoncé) tel que (BC⃗, BA⃗)^ = −π/6 + k2π. Calculer (CB⃗, CA⃗)^ et (AB⃗, AC⃗)^.
- **Ex. 08** (p.205) : A et B distincts du plan orienté P. Déterminer C₁ = {M ∈ P, (MA⃗, MB⃗)^ = π/2 + k2π, k ∈ ℤ} ; C₂ = {M ∈ P, (MA⃗, MB⃗)^ = −π/2 + k2π, k ∈ ℤ} ; C = {M ∈ P, (MA⃗, MB⃗)^ = π/2 + kπ, k ∈ ℤ}.
- **Ex. 09** (p.205) : ABCD losange tel que (AB⃗, AD⃗)^ = −π/3 + k2π, k ∈ ℤ. Une mesure en radian de (BA⃗, BC⃗), (CB⃗, CD⃗), (DC⃗, DB⃗), (CA⃗, CD⃗).
- **Ex. 10** (p.206) : ABC triangle, S_O symétrie centrale de centre O. 1) construire A', B', C' images de A, B, C ; 2) montrer que (AB⃗, AC⃗)^ = (A'B'⃗, A'C'⃗)^ + k2π, k ∈ ℤ.
- **Ex. 11** (p.206) : cercle C de centre O, A ∈ C ; M ∈ C tel que (OA⃗, OM⃗)^ = π/3 + k2π ; Mₙ ∈ C tel que (OA⃗, OMₙ⃗)^ = nπ/6 + k2π, k ∈ ℤ, n entier naturel. 1°) construire A, M₀, M₁ et M₂ ; pour quelles valeurs de n 2°) M et Mₙ sont-ils confondus ? 3°) M et Mₙ sont-ils diamétralement opposés ? 4°) OM⃗ et OMₙ⃗ sont-ils orthogonaux ?

### Math et culture

Aucune rubrique : le chapitre s'arrête à la p.206, le chapitre suivant commence p.207 (sommaire p.194).

### Vocabulaire et notations du manuel

- Sens positif, direct ou trigonométrique ; sens négatif, indirect ou rétrograde ; plan orienté P ; cercle trigonométrique 𝒞 ; angle orienté, angle géométrique ; angle nul, plat, droit ; angle droit positif (direct), négatif (indirect) ; mesure, mesure principale θ ; carré direct ; repère orthonormé direct, indirect ; sommet principal.
- Demi-droites **[Ox)**, aussi écrites [ox) ; angle orienté de demi-droites **(ox⃗, oy⃗)**, de vecteurs **(u⃗, v⃗)** ; une mesure = même couple **surmonté d'un chapeau**.
- Égalité modulo : toujours « **= α + k.2π, k ∈ ℤ** » (aussi k2π, n.2π) ; la notation [2π] ou « modulo 2π » n'apparaît jamais.
- Symétrie orthogonale S_Δ ; translation t_{u⃗}, t_{AO⃗} ; symétrie centrale S_O ; différence d'ensembles avec « − » ; tangente **tg** ; radian par défaut, degré seulement à l'activité 1.

### Bornes de scope

- ✅ INCLUS : orientation du plan et du cercle ; angle orienté de deux demi-droites, puis de deux vecteurs non nuls ; ensemble des mesures ; mesure principale et lien avec l'angle géométrique ; construction d'une demi-droite ou d'un point du cercle à partir d'une mesure ; relation de Chasles et conséquences (opposés, somme des angles d'un triangle, triangle isocèle) ; effet d'une symétrie orthogonale et d'une translation (symétrie centrale en exercice) ; colinéarité, orthogonalité ; ensembles de points {M, (MA⃗, MB⃗)^ = 0, π, ±π/2 …} ; sens d'un repère orthonormé.
- ⛔ EXCLU (absent du chapitre) : notation [2π] ; cosinus et sinus d'un angle orienté, formules trigonométriques (chapitre suivant), équations trigonométriques ; coordonnées polaires ; angle inscrit et cocyclicité ; ensembles (MA⃗, MB⃗)^ = α quelconque ; rotation, similitude ; longueur d'arc ; déterminant de deux vecteurs.

### Sondage et incertitudes

- Pages lues sur image : 193 à 206, toutes ; p.197, 199, 200 et 203 relues à 200 dpi pour les signes. Aucun `[?]`.
- `[sic]` relevés : (1) p.197, « π/4 + n.2π » pour n tours dans le sens négatif (juste : π/4 − n.2π) ; (2) p.197, ensemble des mesures de (ox⃗, oy'⃗) donné avec π/4 (juste : −π/4) ; (3) p.199, exercice 2, signe moins en trop ; (4) p.203, repère indirect avec kπ (juste : k2π).
- Imprécisions sans erreur : p.195, figure de l'activité 2 dessinée à 45° environ pour π/3 ; p.196, « le sens contraire dans lequel tournent » (il manque « de celui ») ; p.205, ex. 07, triangle non nommé.
