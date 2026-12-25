# Brief commun des lecteurs : fiche « Mathématiques, 3ᵉ année secondaire, section Mathématiques »

Procédure `campagne`, étape 3. Tu es un **lecteur-transcripteur** : tu écris UNE partie de la fiche
`content/programmes-officiels/programme/3eme-sec-math/mathematiques.md`, à **profondeur de génération**.
L'auteur des leçons ne lira QUE ta partie, jamais le manuel. Tu transcris fidèlement, tu n'inventes rien ;
`[?]` pour l'illisible, `[sic]` pour les coquilles et les erreurs du manuel. Règles de fidélité :
`.claude/skills/content-ingest/SKILL.md` (R-1 à R-7).

## Sources (locales, hors git ; ne jamais copier un PDF, un PNG ou une page de texte dans le dépôt)

- Tome 1 `222343P00` (238 p., 12 chapitres), tome 2 `222344P00` (216 p., 11 chapitres), page PDF = page imprimée.
- Image de chaque page, déjà rendue : `~/.cache/yqa-manuels/png/<code>P00/p-NNN.png` (lis-la avec Read).
- Couche texte de chaque page : `~/.cache/yqa-manuels/txt/<code>P00/NNN.txt`.
- **La couche texte perd presque toutes les formules, les vecteurs et les repères** : lis l'IMAGE de TOUTES
  tes pages (une image coûte peu) ; plusieurs Read en parallèle dans un même appel. La couche texte sert à
  recopier la prose. Formule trop petite : `pdftoppm -r 200 -x -y -W -H` vers ton dossier de travail
  (scratchpad), puis Read.

## Format : imiter `content/programmes-officiels/programme/bac-math/mathematiques.md` § 2.1 (lignes 73-352)

Chaque chapitre commence par `## 2.N Chapitre N : <titre exact> (manuel <code>, p.X-Y)` (N continu de 1 à 23 :
le tome 2 commence à 13 ; indiquer « tome 2, chapitre 1 »), puis les sous-sections, avec les pages :

1. **Pour commencer** : chaque activité (énoncé, données, demande).
2. **Cours : activités**, dans l'ordre et sous les titres numérotés du manuel : chaque activité décrite avec
   TOUTES ses données numériques et ses questions.
3. **Cours : résultats à retenir (VERBATIM)** : 100 % des encadrés, définitions, théorèmes, propriétés,
   conséquences, tableaux, mot pour mot, hypothèses comprises, avec la page. Préciser « admis » si le manuel
   le dit, et si une démonstration est faite (dans une activité ou non).
4. **Exercices résolus** (énoncé + étapes de la solution imprimée), **Mobiliser ses compétences**.
5. **QCM** et **Vrai ou faux** : énoncés complets, options comprises. Les réponses ne sont pas imprimées :
   ajouter la tienne, calculée, marquée « complément du lecteur ».
6. **Exercices et problèmes** : chacun individuellement, données et demandes complètes (condensées, sans perdre
   un nombre) ; **Avec l'ordinateur**, **Math-culture** (faits historiques en 2 à 5 lignes).
7. **Notations et vocabulaire du manuel** : symboles exacts (vecteurs, repères, angles orientés, mesures
   algébriques, intervalles, ensembles, limites, dérivées, combinaisons, etc.), termes officiels.
8. **Figures** : décrire toute figure nécessaire à un énoncé (points, coordonnées lues, asymptotes, tableaux
   de variation, tableaux statistiques recopiés EN ENTIER) pour qu'un auteur puisse la redessiner.
9. **Bornes de scope** ✅ INCLUS / ⛔ NON traité dans ce chapitre (vrai pour CE manuel : regarder ce qui n'y est
   pas ; ex. notation, théorème ou méthode réservés au Bac).
10. **Lecture** : pages vues en image, doutes `[?]`, erreurs imprimées trouvées avec la valeur juste.

Style : phrases courtes, Markdown simple, maths en Unicode comme le modèle (√, ², ∈, ℝ, lim_{x→a}, AB⃗).
Longueur indicative : 250 à 400 lignes par chapitre.

## Sortie

- Un fichier par chapitre : `FableEtudes/campagnes/math-3eme-sec-math/parts/NN.md` (NN = 01 à 23), écrit **dès
  que le chapitre est lu** (une coupure ne doit rien perdre). Un fichier déjà complet ne se refait pas.
- Aucun autre fichier du dépôt ; pas de git.
- Réponse finale : 15 lignes au plus (pages lues, erreurs imprimées, doutes), pas la fiche.
