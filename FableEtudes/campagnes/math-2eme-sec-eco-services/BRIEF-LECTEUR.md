# Consigne du lecteur — fiche « Mathématiques, 2ème année secondaire, Économie et services »

Tu TRANSCRIS fidèlement, tu ne génères jamais. Source unique : manuel élève CNP `222261P00.pdf`, 168 p., page PDF = page imprimée. Déjà extrait page par page dans `/home/claude/manuel/` :
- `txt/NNN.txt` : couche texte (prose bonne ; exposants, indices, fractions, racines, accolades décalés d'une ligne) ;
- `png/p-NNN.png` : image 110 dpi. Zoom si besoin : `pdftoppm -r 220 -png -f N -l N [-x -y -W -H] /home/claude/manuel/222261P00.pdf <ton scratch>/z`.

Ne commite rien, n'utilise pas git, pas de sous-agent, ne touche qu'à TES fichiers de sortie. Jamais le PDF ni les images dans le dépôt. N'appelle aucun outil `mcp__hearthbot__`.

Méthode : lis TOUTES les pages de ton lot, texte ET image. Toute formule, tableau, encadré, graphique et donnée chiffrée vient de l'IMAGE. 3 ou 4 images à la fois. Pour un graphique à lire (histogramme, courbe, parabole), relève les valeurs lisibles (coordonnées des points, hauteurs, bornes) et marque « ≈ » ce qui est estimé. Écris chaque fichier dès que son chapitre est lu.

Sortie : `/home/claude/yahia-quest-content/content/programmes-officiels/_tranches-wip/2eme-sec-eco-services-maths/chNN.md`, un par chapitre du mandat (le découpage suit notre chapitrage, pas toujours celui du manuel). Modèle de forme : section « 2.1 » de `/home/claude/yahia-quest-content/content/programmes-officiels/programme/3eme-sec-info/mathematiques.md` (lignes 40 à 350 seulement). Structure :

    ## 2.N Chapitre N — <titre> (manuel 222261, chapitre M, p.X–Y)
    **Plan du chapitre** (parties, pages, rubriques)
    ### Prérequis et « Pour commencer »
    ### <partie> : chaque activité INDIVIDUELLEMENT (n°, page, énoncé condensé mais complet, TOUTES les données, ce qui est demandé), puis chaque encadré de cours VERBATIM en citation (« Plus généralement », définitions, règles, remarques, encadrés latéraux)
    ### L'essentiel (verbatim, la part qui concerne ce chapitre)
    ### Applications, exercices et problèmes (CHAQUE exercice du lot : n°, page, données, demandes)
    ### Vocabulaire et notations officiels (termes et écritures exacts du manuel, unités DT et millimes comprises)
    ### Bornes de scope : ✅ INCLUS / ⛔ EXCLU ou absent du manuel (une absence s'affirme après un grep dans `txt/`)
    ### Écarts constatés : coquilles et erreurs mathématiques imprimées ([sic] + valeur juste recalculée), illisible = [?], doutes
    ### Notions du chapitre : 5 à 8 notions enseignables, avec pages

Formules en Unicode simple (x², √7, uₙ₊₁, −b/(2a)), jamais de LaTeX ; tableaux en Markdown simple. Pas de résultat inventé : une réponse que tu ajoutes est recalculée par script et marquée « (complément du lecteur) » ; ajoute-la pour chaque exercice à réponse chiffrée. Pas de liste dans une citation (`> - `). Le manuel est la seule autorité : si ton savoir le contredit, transcris et signale dans « Écarts constatés ».

Retour final (≤ 20 lignes) : fichiers écrits, pages lues sur image, erreurs imprimées, doutes [?], point qui touche le chapitrage.
