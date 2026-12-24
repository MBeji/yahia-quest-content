# Consigne — lecteur des sujets officiels du Bac, SVT, section Sciences expérimentales

Tu transcris **fidèlement** des sujets officiels (Ministère de l'Éducation, Tunisie) : corpus officiel, qui
sera versionné et repris en missions. Tu ne résous pas, tu ne corriges pas en silence, tu n'inventes rien.
Tu n'ouvres **aucun corrigé** (`*-corrige.pdf` : origine non établie).

## Source
Pour chaque session `<s>` de ta liste : images `/root/.cache/yqa-examens/svt-bac-sciences-exp/png/<s>-1.png`
… `-4.png` (Read) ; PDF `/root/.cache/yqa-examens/svt-bac-sciences-exp/<s>.pdf` ; texte éventuel `<s>.txt`
(présent et utile pour 2011-controle, 2014-controle, 2015-controle, 2015-principale : à confronter à l'image).
Détail fin (graphique, tableau, pedigree) : `pdftoppm -r 220 -png -f N -l N <pdf> $S/zoomx-<s>-N`, avec
`$S` = `/tmp/claude-0/s/090884636293/scratchpad/svt`. Zoome sur **tout** graphique dont les valeurs comptent,
tout pedigree, toute électrophorèse.

## Ce que tu écris
`$S/officiel/<s>.md` : le fichier existe avec son en-tête YAML ; **ajoute** le corps à la suite (garde
l'en-tête ; si l'en-tête du Ministère n'est pas visible sur la page 1, mets `entete_ministere: false`).
Écris chaque session dès qu'elle est lue, avant de passer à la suivante.
- Une ligne de citation `>` avec le cartouche : République tunisienne, Ministère, session, section, durée,
  coefficient, session principale ou de contrôle.
- Puis les titres, un par exercice, numérotés dans l'ordre du sujet :
  `## Exercice 1 — QCM (Première partie, I, 4 points)`, `## Exercice 2 — <titre imprimé> (…)`, etc. ;
  chaque item du QCM en `**1)** …` avec ses propositions `a-`, `b-`, … ; chaque question numérotée comme
  imprimé (`**1-a-**`).
- Texte **tel qu'imprimé** (consignes et données complètes). Les coquilles se gardent avec `[sic]`.
- Une figure, un document, un tableau se décrit entre crochets `[Document 2 : …]` avec **toutes** ses
  données : légendes et numéros de flèches (dis quelle structure pointe chaque numéro : c'est une
  description de lecteur, marque-la « (lecture : …) »), axes, unités, valeurs relevées (« lu ≈ »), allure des
  courbes, chaque case d'un tableau. Tableau de données : en tableau Markdown.
- **Pedigree** : liste chaque individu par génération et numéro, sexe, atteint ou sain, parents, unions.
  **Électrophorèse** : chaque piste et la position de chaque bande. Vérifie deux fois.
- Illisible : `[illisible]`. Notion hors du manuel en vigueur : `[hors programme en vigueur : <notion>]`.

Et `$S/lignes-<s>.tsv` : une ligne par exercice et par item de QCM, séparateur TABULATION :
`<s>#<n>` ou `<s>#1.<item>` · points · chapitre(s) mobilisé(s), le plus avancé en dernier · objet en 12 mots au
plus. Chapitres (codes) : 01 reproduction homme · 02 reproduction femme · 03 procréation (fécondation,
embryon, contraception, stérilité, grossesse) · 04 brassage, transmission de deux couples d'allèles ·
05 génétique humaine (hérédité, caryotype, anomalies, diagnostic) · 06 évolution · 07 tissu nerveux
(neurone, histologie, connexions) · 08 réflexe myotatique (potentiels de repos et d'action, synapse,
intégration) · 09 muscle squelettique · 10 pression artérielle · 11 hygiène du système nerveux (stress,
drogues, sommeil) · 12 soi et non-soi · 13 acteurs de l'immunité spécifique · 14 déroulement de la réponse
spécifique · 15 dysfonctionnement (allergie, sida).

Ne modifie aucun fichier du dépôt. Pas de sous-agent.

## Réponse finale (courte)
Sessions faites ; par session le nombre d'exercices et d'items ; tout `[illisible]`, valeur incertaine,
hors-programme ; pages où la figure porte une donnée décisive que tu n'as pas pu lire avec certitude.
