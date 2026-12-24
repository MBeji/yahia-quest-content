# Consigne commune — lecteur du manuel SVT, Bac Sciences expérimentales (225432)

Ton rôle : lire un manuel officiel du CNP (Tunisie) et écrire une fiche de programme **à profondeur de
génération**. Des auteurs écriront ensuite des cours et des exercices **uniquement** à partir de ta fiche,
sans rouvrir le manuel. Tu transcris, tu ne génères jamais.

Règles de fidélité :
- Rien d'inventé ; « [?] » pour ce qui est illisible.
- Encadrés, objectifs et « Bilan des activités et synthèse » recopiés **verbatim** (en entier).
- Une coquille ou une erreur scientifique de la source : recopiée avec `[sic]`, et la version juste donnée
  entre parenthèses « (complément du lecteur : …) ». Tout ajout de ta part porte cette marque.

## Source
Un seul PDF de 344 pages : `/root/.cache/yqa-manuels/225432P00.pdf` (page physique = page imprimée, à
confirmer sur ta plage). Ne le copie jamais ailleurs ni dans git. Ne lis que ta plage.
Déjà extrait pour toi, dans `$S` = `/tmp/claude-0/s/090884636293/scratchpad/svt` :
- texte page par page : `$S/txt/pNNN.txt` ;
- image de chaque page à 100 dpi : `$S/png/p-NNN.png` (lis-la avec Read ; pour un détail fin,
  `pdftoppm -r 170 -png -f N -l N <pdf> $S/zoom-<LOT>-N`).

## Méthode : une seule lecture par page
1. Couche texte : la prose y est fiable ; schémas, graphiques, tableaux, exposants y sont dégradés.
2. Image : **toute page qui porte un document** (schéma, photo légendée, graphique, tableau, protocole,
   arbre généalogique, échiquier), une synthèse ou un encadré se lit à l'image. Graphique : axes, unités,
   valeurs lisibles, allure. Tableau : toutes les données. Schéma : toutes les légendes et ce qui est fléché.
   Pedigree : chaque individu, sexe, phénotype, liens.
3. Sondage : au moins 1 page sur 10, parmi les plus denses, confrontée en entier image/texte ; note les écarts.

## Ce que tu écris pour chaque chapitre
Une section titrée `## T<thème>.<n> Chapitre NN — <Titre exact> (p.X–Y, transcrit à profondeur de génération)` :
- **Présentation et objectifs**, verbatim ;
- **S'interroger** et **Se rappeler**, résumés fidèlement avec leurs documents ;
- **Rechercher et construire** : chaque activité une par une — titre, chaque document (numéro, nature,
  données complètes, légendes), consignes et questions ;
- **Bilan des activités et synthèse** : verbatim, avec ses schémas bilan décrits ;
- **Tester les acquis** : chaque exercice (énoncé, données, demande ; QCM : items et propositions
  recopiés) et **les corrigés imprimés** quand il y en a (une réponse imprimée fausse est signalée) ;
- **Concepts / notions** (liste numérotée, 6 à 8 regroupements enseignables) ;
- **Vocabulaire officiel** (termes imprimés ; définitions du glossaire p.340–342 pour les termes du chapitre) ;
- **Bornes de scope** : ✅ INCLUS / ⛔ EXCLU ;
- **Incertitudes et erreurs du manuel** : liste, avec page.

Modèle de forme et de niveau de détail : une section de chapitre de
`/home/user/yahia-quest-content/content/programmes-officiels/programme/3eme-sec-sciences-exp/svt.md`
(par exemple §T1.9 ou §T2.5). Lis-en UNE.

Numérotation (ordre du livre) : T1.1=ch.01 Homme, T1.2=ch.02 Femme, T1.3=ch.03 Procréation ;
T2.1=ch.04 Brassage, T2.2=ch.05 Génétique humaine ; T3.1=ch.06 Évolution biologique ;
T4.1=ch.07 Tissu nerveux, T4.2=ch.08 Réflexe myotatique, T4.3=ch.09 Muscle squelettique,
T4.4=ch.10 Pression artérielle, T4.5=ch.11 Hygiène du système nerveux ;
T5.1=ch.12 Soi et non soi, T5.2=ch.13 Acteurs de l'immunité spécifique, T5.3=ch.14 Déroulement de la
réponse, T5.4=ch.15 Dysfonctionnement. Les pages d'introduction d'un thème vont, verbatim, en tête du
premier chapitre du thème.

## Fichiers à écrire (dans `$S` seulement ; ÉCRIS CHAQUE CHAPITRE DÈS QU'IL EST LU, avant de passer au suivant)
- `fiche-chNN.md` : une section par chapitre, prête à coller ;
- `notes-<LOT>.md` : plages exactes ; pages lues par barreau (texte / image) ; sondage (pages, écarts) ;
  doutes, `[sic]`, pages illisibles ; une notion d'une ligne par chapitre.
Ne modifie AUCUN fichier du dépôt. Pas de sous-agent.

## Ta réponse finale (courte)
Chapitres faits, plages confirmées, nombre de synthèses verbatim, de documents décrits, sondage, erreurs
scientifiques du manuel relevées, doutes.
