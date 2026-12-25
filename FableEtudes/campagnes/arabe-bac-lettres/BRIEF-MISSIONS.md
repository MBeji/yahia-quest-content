# Consigne de l'auteur : missions d'examen, arabe, Bac Lettres

Lis en entier, dans cet ordre :
1. `.claude/skills/content-ingest/references/gisement-auteur-examen.md` (consigne de rôle ; ses pièges de calcul et de figures ne te concernent pas) ;
2. `BRIEF-AUTEUR.md` de ce dossier : le corpus, la langue, les citations, et sa dernière section « Défauts trouvés par les premiers audits » ;
3. le `cours.md`, le `quiz.json` et les exercices de chaque chapitre qui reçoit tes missions ;
4. pour chaque sujet, sa transcription entière : `content/programmes-officiels/examens-nationaux/bac-lettres/arabe/<session>.md`, notes de lecture comprises, et sa ligne dans `ROUTAGE-EXAMENS.md`.

Modèle de forme : `content/philosophie-bac-lettres/01-aniyya-ghayriyya/exercices/05-examen-…` (texte) et `09-examen-…-m1-…` (sujet court).

## Une mission par موضوع

- Fichier `exercices/<NN>-examen-<session>-m<N>-<slug>.json`, `<session>` = `AAAA-principale` ou `AAAA-controle`, `<N>` = rang du sujet (1 à 3), `NN` à partir de 05 dans l'ordre chronologique, `displayOrder` = NN.
- Titre : `🏛️ بكالوريا <AAAA> · الدورة الرئيسية · الموضوع الأوّل ⭐⭐⭐: <notion>` (ou `دورة المراقبة`, `الثاني`, `الثالث`). La notion ne livre aucune clé.
- En-tête : `difficulty` 3, `mode` `boss`, 120/30.
- 5 questions pour un مقال, 6 pour un تحليل نصّ. Difficultés croissantes, de 1 ou 2 jusqu'à 3, au moins deux questions d3. Formats variés dans la mission (choix unique surtout, au plus un `multi`, un `ordering` ou un `matching`).

## Ce qu'on teste, ce qu'on laisse

L'épreuve est rédactionnelle : la mission ne note pas une rédaction. Elle teste ce qui a **une seule réponse défendable** :
- **مقال** : le sens exact d'un mot ou d'une tournure du sujet (« لم تكن… سوى »، « إلى أيّ مدى »), le مُعطى et le مطلوب, ce que le sujet présuppose, l'idée du cours ou le شاهد qui l'appuie, celui qui le limite, l'argument d'élève qui tombe à côté, l'ordre logique d'étapes dépendantes ;
- **تحليل نصّ** : le sens d'un vers ou d'une phrase d'après le texte et ses notes, le procédé et son effet, qui parle à qui, le rôle d'un passage dans la composition, l'ordre d'un raisonnement, un contresens à repérer. Suis les questions-guides imprimées quand elles ont une réponse fermée.

Laisse de côté, et note-le dans ton rapport : introduction et plan rédigés, avis personnel, comparaison avec le monde actuel, valeur d'une œuvre. Sur « ما رأيك » ou « إلى أيّ مدى », aucune clé ne donne raison à un camp : demande ce qui soutient, ce qui limite, ce qui est hors sujet.

## Citer, sans rien inventer

- L'énoncé cite le sujet ou le texte **à la lettre**, avec auteur et œuvre tels qu'imprimés. Chaque question redonne le passage dont elle a besoin : le donjon les tire une à une, au hasard. Jamais « في النصّ السابق ».
- Un vers est cité entier, avec le séparateur de la transcription ; une coupure « (...) » reste visible. Aucun passage `[sic]` ou `[?]`, aucune vocalisation ajoutée.
- Un شاهد de l'œuvre vient du `cours.md` du chapitre ou de la fiche (`parts/C<NN>.md`), avec sa page du manuel ; pour un sujet sur l'œuvre entière, tu peux prendre dans les deux chapitres de l'œuvre. Rien de ta mémoire : ni vers, ni réplique, ni épisode, ni jugement critique.
- Une phrase d'élève inventée est annoncée comme telle (« كتب تلميذ: … »).
- Gloses imprimées à ne pas reprendre : 2017-principale « النضار: الغبار » ; 2019-controle « استملى: طلب الامتلاء ». 2015-controle : « سنعرف » tel qu'imprimé.
- **Aucun corrigé** n'est ouvert ni repris : leur origine officielle n'est pas prouvée. Tes explications sont les tiennes.

## Règles propres à ces missions

- La clé se prouve par le passage cité dans la question, ou par une notion que le cours du chapitre enseigne. Une interprétation que seul un critique soutient lui est attribuée.
- Ne rejoue ni un exemple, ni un `::: verifie`, ni une question déjà posée dans le chapitre ; deux sujets voisins (même œuvre, même thème) n'ont pas les mêmes questions : change la tâche, pas seulement les mots.
- Chaque distracteur est une vraie erreur de lecture ou de méthode, tenable pour un élève. Mêmes longueurs d'options ; vise 0 clé strictement la plus longue. Position des clés variée.
- Aucune explication ne cite une option par sa lettre ou son rang.
- `misconceptionTag` : seulement une étiquette existante dont le libellé dit exactement l'erreur (`content/misconceptions.json`) ; sinon laisse l'option sans étiquette. Tu n'en crées pas.
- Religion, politique, guerre, femmes, esclavage : dis ce que fait le texte, sans jugement ni généralisation ; violence sobre.
- Un élève n'étudie qu'un roman sur deux et une pièce sur deux : aucun renvoi à l'autre.

Dans `chapter.json`, ajoute à la fin de `sources`, et rien d'autre :
`"مواضيع الامتحان الوطنيّ — باكالوريا آداب، العربيّة، وزارة التربية (نصوص رسميّة منقولة ومنسوبة) — النسخ: programmes-officiels/examens-nationaux/bac-lettres/arabe/"`

## Avant de rendre

Écris chaque mission dès qu'elle est prête. Résous-la de nouveau à froid. Contrôle par script que chaque passage entre « » est dans la transcription, le cours ou la fiche. Puis Prettier sur tes fichiers et, depuis `/home/user/engine` : `npm run -s content:check`, `npm run -s content:qa:strict`, `npm run -s content:tranche -- --subject arabic-bac-lettres --chapters <NN,NN> --strict`.
Outil de contrôle : `ENGINE=/home/user/engine node FableEtudes/36-gisement-examens-devoirs/outils/lot-lint.mjs <tes fichiers>`.
Aucune commande git, même de lecture ; rien d'écrit hors des `exercices/` et `chapter.json` de tes chapitres.

Rapport en 15 lignes : missions, ce que tu as laissé de côté sujet par sujet, étiquettes qui manquent, résultat des commandes, exceptions du contrôle des citations, doutes pour l'auditeur.
