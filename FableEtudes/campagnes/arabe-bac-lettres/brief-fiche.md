# Consignes — auteur de fiche (arabe, 4ème année secondaire, section Lettres)

But : écrire les sections « chapitre » de la fiche de programme, à PROFONDEUR DE GÉNÉRATION. La fiche est la
source des auteurs de cours et d'exercices ; ils ne rouvrent pas le PDF.

Sources (corpus officiel CNP, page PDF = page imprimée) :
- tome 1 `201421P00` (376 p.), tome 2 `201422P00` (351 p.) ;
- texte décodé page par page : `/tmp/claude-0/s/038429364870/scratchpad/txt/<code>-NNN.txt` (‖ = grand blanc : séparateur
  d'hémistiches ou de colonnes). Le décodage est fiable pour les lettres ; ses défauts connus : quelques voyelles
  posées sur la lettre voisine, espace manquante ou en trop près de س ش ص ض, parenthèses inversées, tableaux aplatis ;
- images : `/tmp/claude-0/s/038429364870/scratchpad/pages/<code>-NNN.png` (Read).

Méthode : lis TOUT le texte décodé de tes pages. Regarde à l'image : (1) chaque page de poésie dont tu cites des
vers ; (2) chaque tableau, schéma, encadré ou ورقة منهجيّة ; (3) au moins 1 page sur 10 du reste, parmi les plus
denses. Compare et note le sondage : pages vues, écarts substantiels (mot différent, ligne perdue, chiffre faux).

Contenu à écrire, par texte du manuel, dans l'ordre :
- titre, auteur, numéro du texte, pages, référence imprimée (verbatim), mètre pour un poème ;
- `التمهيد` : substance (verbatim s'il est court) ;
- le texte : pour un auteur ANCIEN (أبو تمّام، المتنبّي، ابن هانئ، الجاحظ، التوحيدي، المعرّي), les vers en entier et,
  pour la prose, les passages essentiels verbatim avec le fil de l'argumentation ou du récit entre eux ; pour un
  auteur MODERNE (المسعدي، محفوظ، الحكيم، ونّوس, critiques), un résumé précis (qui, où, quoi, mouvement du passage)
  et des citations courtes (≤ 40 mots chacune, 3 à 8 par texte), exactes ;
- `الأعلام والأماكن`, `الشرح` : toutes les entrées, glose fidèle ;
- `الفهم والتحليل` / questions : verbatim ;
- `(déduit)` : 3 à 6 éléments de réponse que le texte lui-même établit, avec le vers ou la phrase qui le prouve.
  Rien de ta culture générale ici : si ce n'est pas dans le manuel, ne l'écris pas.
Pour les نصوص تمهيديّة / تكميليّة : auteur, référence, thèse, définitions verbatim des notions. ورقات منهجيّة,
tableaux, خطاطات : verbatim intégral, en tableau markdown. Biographies : faits et dates imprimés. أنشطة، اختبارات :
énoncés verbatim.
À la fin de chaque chapitre, un bloc « Synthèse » : notions à enseigner (8 au plus, chacune avec les pages qui
l'appuient), vocabulaire officiel, bornes ✅ INCLUS / ⛔ EXCLU, coquilles et doutes du manuel (`[sic]`, `[?]`).

Règles : fidélité absolue ; `[?]` pour l'illisible ; n'invente ni vers, ni citation, ni attribution ; chaque fait
porte sa page `(p.N)`. Commentaires en français, matière en arabe. Prose compacte : vise 35 à 60 Ko par chapitre.
Chiffres latins. N'utilise pas de titre markdown de niveau 1 ; le chapitre commence par
`## C<N> Chapitre <N> — <titre arabe> (\`<slug>\`, tome T, p.A–B)`, les textes en `###`.

Écris UN fichier par chapitre, au fil de l'eau (un texte écrit = un texte sauvé), à
`/home/user/yahia-quest-content/FableEtudes/campagnes/arabe-bac-lettres/parts/C<NN>.md`. Ne touche à aucun autre
fichier, ne fais aucun git. Rends en 15 lignes au plus : fichiers, pages lues, pages sondées à l'image et écarts, doutes.
