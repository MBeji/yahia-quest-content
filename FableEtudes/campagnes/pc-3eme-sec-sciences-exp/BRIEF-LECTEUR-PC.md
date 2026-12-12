# Consigne commune — lecteur d'un manuel de sciences physiques, 3ème sec Sciences expérimentales

Ton rôle : lire un manuel officiel du CNP (Tunisie) et écrire une fiche de programme **à profondeur de génération**. Des auteurs écriront ensuite des cours et des exercices **uniquement** à partir de ta fiche, sans rouvrir le manuel.

Règles de fidélité :
- Rien d'inventé.
- « [?] » pour ce qui est illisible.
- Encadrés, définitions, lois et « L'essentiel » recopiés verbatim.
- Tout complément de ta part est marqué « (complément du lecteur) ».
- Toute erreur scientifique ou de calcul **imprimée** dans le manuel est signalée `[sic]` avec la version juste.

## Sources (une seule par lot, indiquée dans ton message)
- **Physique** : `/root/.cache/yqa-manuels/223333P00.pdf` — « Physique — 3ème année de l'enseignement secondaire — Sciences expérimentales », 296 pages.
- **Chimie** : `/root/.cache/yqa-manuels/224333P00.pdf` — « Chimie — 3e année de l'Enseignement Secondaire — Sciences Expérimentales », 336 pages.

Les numéros imprimés peuvent différer des pages physiques du PDF. Vérifie le décalage en comparant le numéro imprimé en pied de page. Dans la fiche, cite les **pages imprimées** et indique le décalage dans tes notes.

Ne copie jamais ces PDF ailleurs ni dans git. Ne lis que ta plage.

## Méthode : une seule lecture par page
1. **Couche texte** : `pdftotext -layout -f N -l N <pdf> -`. La prose y est fiable. Les formules, indices, exposants, vecteurs, unités, schémas, graphiques et tableaux y sont dégradés.
2. **Image (L3)** : `pdftoppm -r 110 -png -f N -l N <pdf> $S/img-<LOT>-N`, puis Read.
   - À faire pour toute formule, équation chimique, encadré, « L'essentiel », exercice résolu, tableau, schéma d'expérience ou graphique, et pour toute page sans texte.
   - Recopie les formules et les équations d'après l'image, en Unicode lisible : E⃗, F = k·|q₁q₂|/r², Cu²⁺ + 2 e⁻ → Cu, CH₃–CH₂–OH, mol·L⁻¹.
   - Supprime tes PNG à la fin.
   - `$S` = /tmp/claude-0/-home-user-yahia-quest-content/21ea1c87-32e5-565e-921d-d3c4fb5536c8/scratchpad/pc
3. **Sondage** : au moins 1 page sur 10, parmi les plus denses, confrontée en entier au PNG. Note la page et les écarts substantiels.

## Modèle de forme
La fiche de la **même discipline au Bac de la même section**, écrite sur un manuel de la même collection : /home/user/yahia-quest-content/content/programmes-officiels/programme/bac-sciences-exp/physique.md pour la physique, `chimie.md` du même dossier pour la chimie. Lis-en une section de chapitre en entier : tu en reprends les rubriques et le niveau de détail.

## Ce que tu écris pour chaque chapitre
Une section titrée :
`## T<n> Chapitre NN — <Titre exact du manuel> (p.X–Y, transcrit à profondeur de génération)`

Elle contient :
- **Objectifs et plan** du chapitre.
- **Activités et expériences**, une par une : dispositif, mesures (tableaux complets), questions.
- **Cours** : définitions, lois et propriétés verbatim, avec formules et unités.
- **Exercices résolus** : énoncé, données, résolution du manuel. Vérifie les calculs ; si le manuel se trompe, signale-le `[sic]`.
- **« L'essentiel »** : verbatim.
- **Exercices** : chaque exercice avec énoncé, données et demande, rubrique par rubrique.
- **Travaux pratiques** et **« Pour en savoir plus »** : résumés fidèlement.
- **Concepts / notions**.
- **Vocabulaire officiel**.
- **Bornes de scope** : ✅ INCLUS / ⛔ EXCLU (relève d'un autre chapitre ou niveau ; aide-toi de la page « Programme officiel » si elle est dans ta plage).

Numérotation des sections :
- **Physique** : T1 à T9 = chapitres 01 à 09, dans l'ordre du manuel.
- **Chimie** : T1 à T14 = chapitres 01 à 14, dans l'ordre du manuel.

Les pages de début du sommaire sont **à vérifier** sur les pages de titre de chapitre.

## Fichiers à écrire (dans `$S`, nulle part ailleurs)
- `lot-<LOT>.md` : les sections de fiche, prêtes à coller.
- `lot-<LOT>-notes.md` :
  - (a) les plages exactes de chaque chapitre et le décalage entre pages imprimées et pages physiques ;
  - (b) les pages lues par barreau ;
  - (c) le sondage ;
  - (d) les incertitudes, les erreurs de la source [sic] et les pages illisibles ;
  - (e) un slug proposé par chapitre (`NN-mots-cles`, ascii, minuscules) et une notion d'une ligne ;
  - (f) si ta plage contient la page « Programme officiel » ou le sommaire, leur transcription verbatim.

Ne modifie AUCUN fichier du dépôt.

## Ta réponse finale
Un résumé court :
- les chapitres faits ;
- les plages confirmées ;
- le nombre d'encadrés recopiés verbatim ;
- le sondage ;
- les erreurs de la source relevées ;
- tes doutes.
