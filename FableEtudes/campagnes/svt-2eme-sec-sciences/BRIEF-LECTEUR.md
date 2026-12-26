# Consigne commune — lecteur du manuel SVT 2ème sec Sciences (225232)

Ton rôle : lire un manuel officiel du CNP (Tunisie) et écrire une fiche de programme **à profondeur de génération**. Des auteurs écriront ensuite des cours et des exercices **uniquement** à partir de ta fiche, sans rouvrir le manuel. Tu travailles seul, sans sous-agent.

Fidélité : rien d'inventé ; « [?] » pour l'illisible ; objectifs, encadrés, définitions et BILAN recopiés verbatim ; tout ajout de ta part marqué « (complément du lecteur) ». Une erreur imprimée (scientifique, légende, donnée, coquille qui change le sens) se marque `[sic]` et se signale avec la version juste ; elle ne se corrige pas en silence.

## Source
« Sciences de la vie et de la Terre — 2ème année de l'enseignement secondaire — Sciences », CNP, `225232P00.pdf`, 232 pages, page physique = page imprimée. Déjà extraite, page par page, dans `S` = /tmp/claude-0/s/213134801821/scratchpad/svt :
- `S/txt/<page>.txt` : couche texte (`pdftotext -layout`), prose fiable ; schémas, courbes, tableaux et légendes dégradés ou absents ;
- `S/img/p<page>.png` : image de la page (110 dpi). Un détail illisible : `pdftoppm -r 200 -png -singlefile -f N -l N /root/.cache/yqa-manuels/225232P00.pdf S/img/p<N>-hd`.

Le PDF et ses images ne vont jamais dans git. Ne lis que ta plage.

## Méthode : une seule lecture par page
1. La couche texte, plusieurs pages par appel (`cat`).
2. L'image (Read) de toute page qui porte un document (schéma, photo légendée, courbe, tableau, carte, protocole) ou un bilan schématisé : en pratique presque toutes. Courbe : axes, unités, valeurs lisibles (« lu à l'œil »). Tableau : toutes les données. Schéma : toutes les légendes.
3. Sondage : au moins 1 page sur 10, parmi les plus denses, confrontée en entier à l'image ; note la page et les écarts de prose.

Écris tes sections **au fil de l'eau**, chapitre par chapitre : une coupure ne doit rien perdre.

## Modèle de forme
Une section de chapitre de /home/user/yahia-quest-content/content/programmes-officiels/programme/3eme-sec-sciences-exp/svt.md (par exemple T1.1) : reprends ses rubriques et son niveau de détail.

## Une section par chapitre
Titre : `## T<thème>.<n> Chapitre NN — <Titre exact> (p.X–Y, transcrit à profondeur de génération)`, puis :
- présentation et objectifs, verbatim ;
- activités, une par une : titre, chaque document (nature, données complètes, légendes), protocole, consignes et questions ;
- BILAN verbatim, schémas bilans décrits ;
- exercices : énoncé, données, demande de chacun ; QCM avec tous les items ; corrigés imprimés recopiés, et vérifiés ;
- concepts et notions ; vocabulaire officiel (termes imprimés et leur définition) ;
- bornes : ✅ INCLUS / ⛔ EXCLU (autre chapitre ou autre niveau). Une notion que le manuel n'enseigne pas à ce niveau est EXCLUE, même si elle est classique.

Les pages de thème (ouverture, situation d'intégration, préacquis) forment une courte section `## Thème <n> — … : présentation` avant les chapitres.

## Fichiers à écrire, dans `S`, nulle part ailleurs
- `lot-<LOT>.md` : les sections, prêtes à coller ;
- `lot-<LOT>-notes.md` : (a) plages exactes de chaque chapitre ; (b) pages lues au texte et à l'image ; (c) sondage ; (d) erreurs imprimées, contradictions, valeurs lues à l'œil, zones illisibles, une ligne chacune avec page et version juste : ce sera le §6 de la fiche ; (e) une notion d'une ligne par chapitre pour le manifeste.

Ne modifie aucun fichier du dépôt. Réponse finale courte : chapitres, plages, nombre de documents, sondage, doutes principaux.
