# Lot PB — notes du lecteur (Physique 223333P00.pdf, pages physiques 72–105)

## (a) Plages exactes et décalage

- **Décalage pages imprimées / pages physiques : 0** (le numéro de pied de page égale le numéro de page du
  PDF sur toute la plage : vérifié p.72, 73, 89, 99, 102, 105, et p.106 pour la borne aval).
- **Ch.03 Interaction gravitationnelle : p.72–98** (page de titre/objectifs p.72 ; « Pour en savoir plus »
  p.97–98). Borne amont confirmée : p.71 = fin du ch.02 (« Pour en savoir plus — La balance de Cotton »,
  en-tête « Ch.2 - Interaction magnétique »), lue en couche texte seulement pour la borne.
- **Ch.04 Interaction forte : p.99–105** (page de titre/objectifs p.99 ; « Pour en savoir plus » p.105).
- **Borne aval** : p.106 = **page de titre de partie** « MOUVEMENTS DE TRANSLATION », listant « Chapitre 5-
  ETUDE CINEMATIQUE / Chapitre 6- ETUDE DYNAMIQUE / Chapitre 7- ÉNERGIE CINÉTIQUE / Chapitre 8- MOUVEMENTS
  DANS LES CHAMPS » (lue en couche texte seulement, pour la borne) — elle tombe juste après ma plage et
  n'appartient pas au ch.04. La page de titre du ch.05 est donc ≥ p.107 (lot suivant).
- Plage du sommaire confirmée à la page près : 72–98 et 99–105.

## (b) Pages lues par barreau

- **Couche texte (L0, pdftotext -layout)** : p.72–106 (toutes ; p.71 et p.106 pour les bornes).
- **Image (L3, 110 dpi)** : **p.72 à p.105, toutes les 34 pages** (formules, encadrés, schémas, tableaux,
  exercices résolus, Essentiels sur l'image ; pages de prose également vérifiées). PNG supprimés en fin de
  travail.

## (c) Sondage (confrontation intégrale texte ↔ PNG)

Pages confrontées en entier : **p.73, 76, 84, 89, 93, 95, 101, 102** (8 pages sur 34, parmi les plus denses).
Écarts substantiels de la couche texte (tous corrigés dans la fiche d'après l'image) :
- p.73/74 : vecteurs, indices (𝒜)/(ℬ), exposants (r², 10⁻¹¹, m², kg⁻²) éclatés sur plusieurs lignes ; le
  champ 𝒢⃗ (G calligraphié) indiscernable de la constante G.
- p.74 : la couche texte donne « q . q' » ; l'image porte |q|.|q'| (valeurs absolues).
- p.75–76 : 𝒞 (constante de torsion), ℳ₁, ℳ₂, 2ℓ rendus en caractères quelconques ; l'unité « N.m⁻¹ » est
  bien celle imprimée.
- p.84 : tableau Doc.17 désaligné (degrés « 0 » détachés, « Nord/Sud » verticaux) ; reconstruit sur l'image.
- p.89 : dans le calcul de F_grav, l'ordre et les exposants des facteurs sont mélangés ; résultat imprimé
  3,6.10⁻⁴⁶ N confirmé sur l'image (erreur de la source, voir (d)).
- p.92 : « 1 0/0 » = 1 % sur l'image.
- p.93 : Essentiel en deux colonnes entremêlées dans la couche texte ; le doublon « Lune Lune » est bien
  imprimé.
- p.95 : Ex-5 — l'image confirme ‖P⃗₁‖ aux questions 1 ET 2 (erreur de la source).
- p.98 : « dans les 104 fois » : l'image montre bien « 104 » sans exposant visible.
- p.101 : les formules numériques et le résultat 10⁻³⁵ N, 10 N conformes.
- p.102 : tableau conforme ; « z>83 / z<83 » bien imprimés tels quels.
Aucun écart de prose (hors formules) entre couche texte et image.

## (d) Incertitudes, erreurs de la source [sic], pages illisibles

Erreurs scientifiques / de calcul imprimées :
1. **p.89, Exercice résolu n°1** : ‖F⃗_grav‖ électron–proton imprimé **3,6.10⁻⁴⁶ N** ; le calcul avec les
   données donne **3,6.10⁻⁴⁷ N**. Par suite, le rapport F_grav/F_élec imprimé **4,4.10⁻³⁹** vaut
   **4,4.10⁻⁴⁰**. (F_élec = 8,2.10⁻⁸ N est juste.)
2. **p.89** : charges inversées dans l'énoncé (q_e = +1,6.10⁻¹⁹ C, q_p = −q_e) ; l'électron est négatif.
   Sans effet sur les valeurs absolues.
3. **p.75** : unité de la constante de torsion 𝒞 imprimée « N.m⁻¹ » ; correcte : N.m.rad⁻¹ (N.m).
4. **p.102, tableau de l'Essentiel** : case électromagnétique/noyau « Négligeable pour les noyaux tels que
   z>83 » contredit le § 2.3 (répulsion prépondérante pour les noyaux à beaucoup de protons) ; lire Z<83.
5. **p.95, Ex-5 q.2** : le poids au niveau de la mer est noté ‖P⃗₁‖ ; lire ‖P⃗₀‖ (données P₀ = 490,06 N,
   P₁ = 489,3 N cohérentes avec G = 6,67.10⁻¹¹ : vérifié).
6. **p.98** : « dans les 104 fois plus grande » : exposant perdu (rapport réel ≈ 2.10³⁹ ; l'original
   Lévy-Leblond porte vraisemblablement 10⁴⁰).
7. **p.90** : sous-titre « Expression de la force exercée par la Terre sur la pomme » répété au-dessus de
   F⃗_p/T (lire « par la pomme sur la Terre »).
8. **p.82** : renvoi « (exercice résolu n°2) » pour 9,8 N.kg⁻¹ — la valeur est calculée à l'exercice n°3.
9. **p.87–88** : informations datées : « 9 planètes » dont Pluton (planète naine depuis 2006) ; « il y a
   40 ans » (relatif à la date d'édition) ; graphies « Altens » (Atens), « Armors » (Amors).
10. **p.95, Ex-5** : altitude du Mont Blanc donnée h₁ = 4932 m (réelle ≈ 4808 m) — donnée d'exercice, à
    conserver.
11. **p.84, Doc.17** : en-tête de colonne « Paris » au lieu de « Lieu ».

Coquilles typographiques signalées [sic] dans la fiche : « le pus simple » (p.77), « créé » pour « crée »
(p.80), « mase » (p.94), « Issac » (p.100), « ente eux » (p.99), « L'atome à une structure » (p.103),
« elfe » (p.105), « astétoïde(s) », « sytème », « dinausores » (p.87–88), « Lune Lune » (p.93).

Incohérences internes (non fautives mais à connaître) :
- Intensité de l'interaction forte : « environ mille fois plus élevée que l'interaction électrique »
  (Essentiel ch.04, p.102) — la fiche Bac (manuel 223433, p.272) dit « 100 fois plus intenses » ; garder la
  valeur de chaque manuel dans son niveau.
- Ch.04 annonce « quatre interactions fondamentales » mais le cours n'en détaille que trois ; la faible
  n'apparaît qu'en « Pour en savoir plus ».
- « Contrairement à l'interaction électromagnétique et gravitationnelle, l'interaction forte augmente avec
  la distance » coexiste avec « courte portée 10⁻¹⁵ m » : à transcrire tel quel (comportement des quarks).
- Ex-3 ch.03 : M = 80 kg donné, puis la question 3 demande « la masse M du rocher » (nouvelle valeur).
- Ex-1 ch.04 : G et k non fournis dans l'énoncé (fournis à l'Ex-2).
- Pas de Doc.9 au ch.03 (numérotation saute de Doc.8 à Doc.10).
- Aucune réponse aux exercices dans la plage (si le manuel a des corrigés en fin d'ouvrage, ils sont hors
  plage).

Pages illisibles : **aucune**. Valeurs lues sur graphique : aucune (pas de courbe dans la plage).

## (e) Slugs proposés et notion d'une ligne

- **`03-interaction-gravitationnelle`** — Loi de Newton F = G·m_A·m_B/r², champ de gravitation
  𝒢⃗ = −G·M/r²·u⃗ et champ de pesanteur g⃗, satellisation, marées.
- **`04-interaction-forte`** — L'interaction forte, attractive et de courte portée (10⁻¹⁵ m), assure la
  cohésion du noyau contre la répulsion électrique ; interaction prédominante selon l'échelle.

## (f) Programme officiel / sommaire

Ni la page « Programme officiel » ni le sommaire ne sont dans la plage p.72–105 : rien à transcrire.
(Seule la page de titre de partie p.106 — hors plage — a été lue pour la borne aval ; son contenu est
cité en (a).)
