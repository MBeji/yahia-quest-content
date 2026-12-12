# Lot PC — notes du lecteur (Physique 223333P00.pdf, pages physiques 106–153)

## (a) Plages exactes et décalage

- **Décalage pages imprimées / pages physiques : 0** (numéro de pied de page = page du PDF, vérifié p.106, 107,
  124, 130, 137, 138, 146, 153 et p.154 pour la borne aval).
- **p.106 = page de titre de partie** « MOUVEMENTS DE TRANSLATION » (Chapitre 5- ETUDE CINEMATIQUE / Chapitre 6-
  ETUDE DYNAMIQUE / Chapitre 7- ÉNERGIE CINÉTIQUE / Chapitre 8- MOUVEMENTS DANS LES CHAMPS) : n'appartient à aucun
  chapitre ; elle ouvre la partie.
- **Ch.05 Étude cinématique d'un solide en mouvement de translation : p.107–137** (titre + objectifs p.107 ;
  cours p.108–123 ; exercices résolus p.124–129 ; L'essentiel p.130 ; TP p.131 ; exercices p.132–136 ; Pour en
  savoir plus p.137).
- **Ch.06 Étude dynamique d'un solide en mouvement de translation : p.138–153** (titre + objectifs p.138 ; cours
  p.139–143 ; exercice résolu p.144–145 ; L'essentiel p.146 ; TP p.147–148 ; exercices p.149–152 ; Pour en savoir
  plus p.153). Titre exact relevé : « ETUDE DYNAMIQUE D'UN SOLIDE EN MOUVEMENT DE TRANSLATION » (contenu :
  référentiel galiléen, 2e loi de Newton, théorème du centre d'inertie).
- **Borne aval** : p.154 = page de titre du **ch.07 « ÉNERGIE CINÉTIQUE »** (en-tête « Ch.7 - Energie
  cinétique »), juste après ma plage ; lue en couche texte seulement pour la borne. Les bornes 106–153 du brief
  sont donc exactes à la page près.

## (b) Pages lues par barreau

- **Couche texte (L0, pdftotext -layout)** : p.106–155 (toutes ; p.154–155 uniquement pour la borne).
- **Image (L3, 110 dpi)** : rendues pour toute la plage 106–153 ; lues (Read) : p.107, 114, 118, 120, 121, 122,
  125, 127, 130, 131, 132, 133, 134, 135, 136, 140, 141, 142, 144, 145, 146, 149, 150, 151, 152 (25 pages : toutes
  les pages à encadrés de formules, exercices résolus, Essentiels, graphiques et schémas d'exercices).
  Agrandissements à 250 dpi : Doc.8 (p.151) et Doc.10 (p.152) pour relever les positions.
- Pages lues en couche texte seule (prose fiable, formules simples reconstituées et cohérentes avec les pages
  voisines vues en image) : p.108–113, 115–117, 119, 123, 124, 126, 128, 129, 137, 138, 139, 143, 147, 148, 153.
  Risque résiduel faible : notation vectorielle (flèches) restituée par cohérence.
- PNG et agrandissements supprimés en fin de travail.

## (c) Sondage (confrontation intégrale texte ↔ PNG)

Pages confrontées en entier : **p.114, 122, 125, 130, 132, 141, 145, 146, 151, 152** (10 pages sur 48, parmi les
plus denses). Écarts substantiels de la couche texte (tous corrigés dans la fiche d'après l'image) :
- p.114, 122, 141 : fractions, exposants et indices éclatés sur plusieurs lignes (d²x/dt², (2π/T)², Σᵢ₌₁ⁿ) ;
  flèches de vecteurs perdues ; 𝒯⃗/𝒩⃗ (Frenet) et 𝒱_m, 𝒜_m calligraphiés non distingués.
- p.122 : la couche texte donne « ω² X_m sin(2π t + φ_x + π)/T » mal ordonné ; l'image confirme
  ω² X_m sin((2π/T) t + φ_x + π).
- p.125 : la couche texte écrit « aT = a sin α et aT = a cos α » — l'image confirme la coquille (voir (d)).
- p.130 : Essentiel — l'image porte « a⃗·v⃗ ⩾ 0 » (la couche texte donne « > 0 »).
- p.117/118 : la couche texte donne « a.v > 0 » / « a.v < 0 » dans la phrase où l'image porte ⩾ / ⩽ (vérifié
  p.118 sur l'image).
- p.140/141/145/146 : « ^ » parasites de la couche texte = flèches de vecteurs ; 𝓕⃗ calligraphié p.140.
- p.151/152 : Doc.8 et Doc.10 n'ont aucun contenu numérique exploitable dans la couche texte (positions lues sur
  l'image agrandie).
- p.132 : la couche texte entremêle les deux colonnes de QCM ; l'image confirme l'absence de question n°2.
Aucun écart de prose (hors formules) entre couche texte et image.

## (d) Incertitudes, erreurs de la source [sic], pages illisibles

Erreurs imprimées :
1. **p.125, Exercice résolu n°1, 2-b** : « ‖a⃗_T‖ = ‖a⃗‖ sin α et ‖a⃗_T‖ = ‖a⃗‖ cos α » — la seconde relation est
   **‖a⃗_N‖ = ‖a⃗‖ cos α** (les résultats 1,11 et 2,79 m.s⁻² sont justes). Le manuel donne des valeurs : la composante
   tangentielle algébrique est négative (a⃗ = −3 j⃗, v_y > 0 : mouvement retardé à t = 1 s).
2. **p.132, QCM ch.05** : numérotation 1, 3, 4, … 9 — **la question n°2 manque** (non imprimée).
3. **p.152, Ex-5 ch.06 (appontage)** : question 1 « Tracer x en fonction de t² » puis exploiter ce graphe pour
   l'accélération. Les positions du Doc.10 (écarts 4,2 → 1,4 m par 0,1 s) décrivent un mouvement retardé qui ne
   part pas du repos à t = 0 : x(t²) **n'est pas une droite** (Δx/Δ(t²) passe de ≈ 10 à ≈ 2,5). Démarche
   incohérente avec les données [sic probable] ; méthode juste : v(t) par v ≈ (x_{n+1} − x_{n−1})/2τ ou les
   différences secondes Δ²x = a τ² ≈ −0,4 m ⇒ a ≈ −40 m.s⁻², ‖F⃗‖ ≈ 4,8.10⁵ N (complément du lecteur, lecture
   graphique ± 10 %).
4. **p.144, Doc.3** (exercice résolu ch.06) : la flèche f⃗ semble dessinée verticale vers le bas sous le skieur
   [?] alors que f⃗ est horizontale opposée au mouvement (correctement dessinée sur Doc.4 p.145). Défaut de figure,
   sans effet sur le calcul.
5. Coquilles d'orthographe sans portée scientifique (gardées dans le verbatim) : « se garde » (p.116),
   « accélérération instantanné » (p.116), « instantannée » (p.111, 118, 121), « se retouve » (p.120),
   « Sytème » (p.142, 145), « mase » (p.141), « précicera » (p.124), « emplace » (p.125), « grandeur grandeur »
   (objectifs p.107), « dérivé » pour « dérivée » (p.113), « appelé » pour « appelée » (p.146).
6. p.120 : la suite d'égalités x(t + T) = … omet les signes « = » entre les lignes (mise en page).

Vérifications de calcul (toutes justes sauf mention) : ER1 ch.05 (trajectoire y = −0,06x² + 0,64x + 1,96 ;
v = 5,39 m.s⁻¹ ; α = 21,8° ; r = 10,41 m, 10,39 avec v² = 29) ; ER2 ch.05 (φ_v = 5π/6, X_m = 0,06 m, φ_x = π/3,
t = π/20 + kT) ; ER ch.06 (a = 0,25 m.s⁻², T = 99 N). Cohérence des données d'exercices vérifiée (Ex-3, 4, 5, 6, 10,
11, 12 ch.05 ; Ex-2, 3, 4 ch.06) : solubles sans contradiction.

Incertitudes de lecture :
- **TP ch.05 (Doc.20, p.131)** : l'intervalle de temps entre deux images n'est pas indiqué ; les positions
  correspondent à τ = 0,1 s et g = 9,8 m.s⁻² (complément du lecteur).
- **Ex-9 ch.05 (Doc.28)** : la date de fin du palier à 200 m.s⁻¹ n'est pas graduée (entre 30 et 40 s, ≈ 35 s à la
  lecture) [?]. La valeur 200 m.s⁻¹ est bien imprimée.
- **Ex-8 ch.05 (Doc.27)** : v(0) ≈ 1,7 cm.s⁻¹ lu sur le graphe (non coté) ; zéros à t ≈ 2 s et 5 s.
- **Ex-10 ch.05** : « bille lancée dans le sens Ox » alors que v₀ = −6 m.s⁻¹ et que Doc.29 oriente i⃗ vers x' :
  formulation ambiguë mais données cohérentes (bille lancée vers O).
- **Ex-3 et Ex-5 ch.06** : positions de Doc.8 et Doc.10 lues sur image agrandie (± 0,5 m et ± 0,2 m).
- Aucune page illisible.

## (e) Slugs proposés

- `05-etude-cinematique-translation` — Décrire le mouvement d'un solide en translation : référentiel, vecteurs
  position, vitesse, accélération (cartésien et Frenet), mouvements rectilignes uniforme, uniformément varié et
  sinusoïdal.
- `06-etude-dynamique-lois-newton` — Relier les forces au mouvement : référentiel galiléen, deuxième loi de Newton
  et théorème du centre d'inertie Σ F⃗_ext = m a⃗_G, solide isolé ou pseudo-isolé.

## (f) Programme officiel / sommaire

Ni la page « Programme officiel » ni le sommaire ne sont dans la plage 106–153. Seule la page de titre de partie
(p.106) liste les chapitres, verbatim : « MOUVEMENTS DE TRANSLATION — Chapitre 5- ETUDE CINEMATIQUE — Chapitre 6-
ETUDE DYNAMIQUE — Chapitre 7- ÉNERGIE CINÉTIQUE — Chapitre 8- MOUVEMENTS DANS LES CHAMPS ».
