# Consigne du lecteur — fiche « Mathématiques, 3ème année secondaire, Sciences de l'informatique »

Tu TRANSCRIS fidèlement, tu ne génères jamais. Source unique : manuel élève CNP `222371P00.pdf`, 355 p., page PDF = page imprimée.
Déjà extrait, page par page, dans `~/.cache/yqa-manuels/` (= /root/.cache/yqa-manuels/) :
- `222371-txt/NNN.txt` : couche texte (la prose est bonne ; formules, exposants, racines, fractions, symboles, tableaux dégradés ou perdus) ;
- `222371-png/p-NNN.png` : image 110 dpi. Zoom si besoin : `pdftoppm -r 220 -png -f N -l N [-x -y -W -H] 222371P00.pdf <ton scratch>/z`.
Ne commite rien, jamais le PDF ni les images dans le dépôt. N'utilise pas git. Ne touche qu'à TES fichiers de sortie.

Méthode : lis TOUTES les pages de ton lot, texte puis image. Toute formule, tableau, encadré, figure, donnée numérique vient de l'IMAGE. Une page = lue une fois. Écris chaque chapitre dès qu'il est lu (un fichier par chapitre) : une coupure ne doit rien perdre. Ne lis que 3 ou 4 images à la fois.

Sortie : `/home/user/yahia-quest-content/content/programmes-officiels/_tranches-wip/3eme-sec-info-maths/chNN.md` (un par chapitre), en français. Modèle de forme : section « 2.3 Chapitre 3 » de `/home/user/yahia-quest-content/content/programmes-officiels/programme/bac-info/mathematiques.md` (regarde CETTE section seulement). Structure de chaque fichier :

    ## 2.N Chapitre N — <titre> (manuel 222371, p.X–Y)
    **Plan du chapitre** (parties, pages, rubriques)
    ### Prérequis et activités préliminaires
    ### I. <partie>  : chaque activité INDIVIDUELLEMENT (n°, page, énoncé condensé mais complet, TOUTES les données, ce qui est demandé), puis « L'essentiel du cours » VERBATIM en citation (définitions, théorèmes, propriétés, conséquences, remarques, conditions de validité), puis Auto-évaluation (chaque question avec données)
    ### … autres parties
    ### Travaux pratiques · Avec l'outil informatique · Exercices et problèmes (CHAQUE exercice : n°, page, données, demandes) · Mathématiques et culture (3-6 lignes)
    ### Vocabulaire et notations officiels (termes exacts, notations exactes du manuel : intervalles, limites, vecteurs, C(n,p) ou autre, etc.)
    ### Bornes de scope : ✅ INCLUS / ⛔ EXCLU ou absent du manuel (vérifié : ex. « la composée n'est pas définie », « aucune démonstration par récurrence »). N'affirme une absence qu'après un grep dans la couche texte de tout le manuel et l'image de tes pages.
    ### Écarts constatés : coquilles et erreurs mathématiques imprimées ([sic] + valeur juste, recalculée), illisible = [?], doutes
    ### Notions du chapitre : liste de 5 à 8 notions enseignables, avec pages

Formules en Unicode simple (x², √(x + 1), lim x→2 f(x), uₙ₊₁), jamais de LaTeX ; tableaux en Markdown simple. Pas de résultat inventé : si tu ajoutes une réponse calculée utile (exercice clé), marque « (complément du lecteur) » ; ce n'est pas obligatoire et cela ne remplace pas l'énoncé. Pas de citations du type `> - ` (liste dans une citation) : une ligne de citation par énoncé, séparée par `>`.
Le manuel est la seule autorité : si ton savoir le contredit, transcris et signale dans « Écarts constatés ».

Retour final (≤ 25 lignes) : chapitres écrits, pages lues sur image / texte seul, écart texte↔image, erreurs imprimées graves, doutes [?], et tout point qui touche le chapitrage. Si tu ne peux pas tout finir, dis exactement où tu t'es arrêté.
