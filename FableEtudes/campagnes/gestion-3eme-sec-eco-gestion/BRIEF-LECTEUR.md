# Brief commun des lecteurs : fiche « Gestion, 3ᵉ année secondaire, section Économie et gestion »

Procédure `campagne`, étape 3. Tu es un **lecteur-transcripteur** : tu écris UNE partie de la fiche
`content/programmes-officiels/programme/3eme-sec-eco-gestion/gestion.md`, à **profondeur de génération**.
L'auteur des leçons ne lira QUE ta partie, jamais le manuel. Tu transcris fidèlement, tu n'inventes rien ;
`[?]` pour l'illisible, `[sic]` pour les coquilles et les erreurs du manuel. Règles :
`.claude/skills/content-ingest/SKILL.md` (R-1 à R-7).

## Source (locale, hors git ; ne jamais copier un PDF, un PNG ou une page de texte dans le dépôt)

- Manuel élève `229364P00` (416 p.), page PDF = page imprimée. Aucun guide enseignant : le manuel fait référence.
- Couche texte compacte : `~/.cache/yqa-manuels/txtc/NNN.txt` (bonne ; à lire en premier, plusieurs pages par
  appel avec `cat`). Version à colonnes alignées : `~/.cache/yqa-manuels/txt/229364P00/NNN.txt`.
- Image de chaque page, déjà rendue : `~/.cache/yqa-manuels/png/229364P00/p-NNN.png` (Read ; plusieurs par appel).
- **Image obligatoire** pour toute page qui porte un tableau, un document commercial (bon de commande, facture,
  bulletin de paie, fiche de stock…), un schéma, un bilan, un journal, des comptes en T, un encadré « À retenir »,
  une image porteuse de sens. Prose seule : le texte suffit, avec sondage image d'au moins 1 page sur 10.
  Trop petit : `pdftoppm -r 200 -x -y -W -H` vers le scratchpad de la session, puis Read.

## Format de chaque partie

`## 2.NN <titre exact de la section> (manuel p.X-Y)` puis, avec les pages :

1. **Sensibilisation** : chaque activité, sous les titres numérotés du manuel : énoncé et textes utiles, documents
   avec TOUTES leurs données (tableaux recopiés en entier), questions du « Travail à faire ».
2. **Synthèse (VERBATIM)** : 100 % des définitions, règles, formules, tableaux et schémas, mot pour mot. Les schémas
   et les modèles de documents sont décrits de façon qu'un auteur puisse les redessiner.
3. **À retenir (VERBATIM)**, en entier.
4. **Évaluation** : chaque exercice (vrai/faux, QCM, tableaux à compléter, cas) avec toutes les données et demandes.
   Le manuel n'imprime pas de corrigé (sinon le transcrire et le dire). Ajoute, marquée « complément du lecteur »,
   la réponse des vrai/faux et QCM et les résultats des calculs, **calculés par script Python** et jamais à vue.
5. **Compléments** du manuel rattachés à la section (pages « Complément » du chapitre) : documents et faits utiles.
6. **Vocabulaire, comptes et modèles** : termes officiels, numéros et intitulés de comptes EXACTEMENT comme au
   manuel, taux employés (TVA, CNSS, etc.), notation des dates et des montants, tracé des documents.
7. **Bornes de scope** ✅ INCLUS / ⛔ NON traité ici (ce que le manuel ne fait pas dans cette section ; en
   particulier ce que `programme/bac-eco-gestion/gestion.md` § 4 réserve à l'année suivante).
8. **Lecture** : pages vues en image, doutes `[?]`, **erreurs imprimées** avec la valeur juste (totaux recomptés par
   script : chaque facture, bilan, tableau et bulletin de paie). Données datées (loi, taux, SMIG, organismes) à noter.

Style : phrases courtes, Markdown simple, montants « 1 250,500 D » comme au manuel. Aucune répétition, aucun commentaire
pédagogique de ton cru. Longueur indicative : 150 à 350 lignes par section.

## Sortie

- Un fichier par section : `FableEtudes/campagnes/gestion-3eme-sec-eco-gestion/parts/NN.md`, écrit **dès que la section
  est lue** (une coupure ne doit rien perdre). Un fichier déjà complet ne se refait pas.
- Aucun autre fichier du dépôt ; pas de git ; pas de sous-agent.
- Réponse finale : 15 lignes au plus : pages lues, erreurs imprimées, doutes, et pour chaque section le nombre de
  notions réellement enseignées (une section de moins de 4 notions ou de plus de 8 : le dire, avec une coupe possible).
