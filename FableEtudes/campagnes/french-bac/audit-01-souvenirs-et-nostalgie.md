# Audit indépendant — french-bac / 01-souvenirs-et-nostalgie — missions d'examen (05 à 14)

Audit du 2026-12-24, contexte vierge. Périmètre : 10 missions, 77 questions, et la ligne `sources[]` de `chapter.json`.

**Bilan : 0 BLOCKER, 15 MAJOR, 20 MINOR. Aucune clé fausse** : les 77 clés re-résolues concordent avec le fichier.
Fidélité : les 10 pages de texte officielles ont été lues à l'image, et chaque citation comparée par script à la transcription. **Aucune erreur de transcription relevée** dans les 10 textes ; pages de questions vues à l'image pour 2010 contrôle, 2014 contrôle techniques et 2019 contrôle techniques seulement.
Mesures : clé strictement la plus longue 0/84 (chapitre entier), positions 21/21/21/21, `lot-lint` sans remarque, `content:qa:strict` 0 erreur.

## Les trois points signalés par l'auteur

1. **06 Q7, « qu'elle ne m'a pas entendu » : clé maintenue.** Le passé composé se rencontre dans l'usage quand le fait vaut encore au présent ; ici rien ne le rattache au présent, et l'énoncé demande explicitement la phrase qui « respecte la concordance des temps », règle du cours. Clé unique. Ne reste qu'une phrase à ajouter à l'explication (MINOR ci-dessous).
2. **11 Q3, les « trois grands événements » : choix maintenu.** L'extrait donne ces trois faits, chacun change sa condition (enlevée, aimée, emprisonnée) ; la naissance du fils n'est proposée dans aucune option, donc pas de concurrence. En revanche l'explication et un distracteur sont à reprendre (MAJOR ci-dessous).
3. **05 Q6/Q7 : paire à garder.** Ce sont les items a et b du sujet, deux savoir-faire distincts (nommer le rapport, puis réécrire), et l'explication de Q6 ne cite pas « pourtant ». À alléger seulement (MINOR ci-dessous).

## MAJOR

- MAJOR · 06-examen-2010-controle · Q3 · la réponse « un recueillement qui l'isole de son entourage » n'est pas prouvée par l'extrait, qui montre au contraire la grand-mère interpellant l'enfant ; la preuve (« il lui arrivait de m'oublier ») est coupée · extrait : « … répétait à tout moment ma grand-mère […]. Elle était radieuse […]. Souvent, toute à sa contemplation du rivage, il lui arrivait de m'oublier. Les mains jointes sur la poitrine, elle souriait, muette, des larmes plein les yeux. »
- MAJOR · 06-examen-2010-controle · Q5→Q6 · fuite : l'option et l'explication de Q5 (« “Leçon” correspond à un autre sens du mot “cours” ») donnent la clé de Q6 (le cours du professeur) · Q6, option c : « Le cours du blé a baissé de moitié en une semaine. » (50 signes, non la plus longue) ; explication Q6 : « Dans la phrase du blé, le “cours” est un prix. Dans les trois autres… »
- MAJOR · 08-examen-2012-controle · Q2 · « il ne réagit aux ordres qu'avec beaucoup de retard » et l'explication (« les ordres doivent être répétés ») reposent sur un passage non cité ; seul « enfin » y fait allusion · ouvrir l'extrait par « “Jacques, mets la table, pour la troisième fois.” Il mettait enfin la table… »
- MAJOR · 08-examen-2012-controle · Q5 · « ravin » et « raviner » remontent, par « ravine », au latin rapina, de la famille de rapere, d'où vient « ravir » : ces distracteurs sont défendables par l'étymologie et « la ressemblance n'est que de forme » est faux · b : « Il s'était ravisé avant de rendre son vieux livre. » ; c : « Un camion ravitaillait chaque jour son quartier. » ; explication : « “Raviver” est formé sur “vif”, “se raviser” sur “aviser” et “ravitailler” sur l'ancien mot “vitaille” (vivres) : la ressemblance n'est que de forme. » Éviter aussi « ravage », de la même famille que « ravir ».
- MAJOR · 09-examen-2013-controle-techniques · Q6 · citation réécrite sans le signaler : « combien ce monde demeure vivant » n'est ni dans le texte ni dans la consigne · rétablir : « … de vérifier combien ce village, ces gens, ce monde demeurent à jamais vivants au fond de moi. »
- MAJOR · 10-examen-2014-controle-techniques · Q2 · la réponse « une attention nouvelle aux êtres qui l'entourent » s'appuie sur la phrase remplacée par […] : question insoluble seule · rétablir dans l'extrait : « À partir de ce moment, je prêtais une attention inquiète à tous les êtres humains. »
- MAJOR · 11-examen-2015-principale · Q2 · « je baisais sa main parcheminée », à chacune de ses visites, est un indice défendable d'« intérêt particulier » · question : « Quels indices montrent qu'il cherche à en savoir plus sur elle ? » ; le geste de respect devient faux sans ambiguïté.
- MAJOR · 11-examen-2015-principale · Q3 · l'explication affirme qu'elle « n'a pas épousé le bey » : le sujet ne dit pas qui est le grand-père, et ses enfants sont prince et princesse ; l'affirmation n'est pas vérifiable · option d : « son enfance heureuse, son retour auprès des siens, puis l'exil » ; explication : « Elle n'est pas née au palais, son enfance est celle d'une petite fille arrachée aux siens, et la prison n'est pas l'exil. »
- MAJOR · 12-examen-2015-principale-techniques · Q6→Q7 · fuite : l'option « se suicidait » et l'explication (« le sens propre de se donner la mort ») livrent la clé de Q7 (mourir) · Q6, option a : « Elle se blessait pour moi. » (même étiquette) ; explication : « Ici “se tuer” est figuré : se dépenser jusqu'à l'épuisement. Il ne s'agit d'aucune blessure, … »
- MAJOR · 13-examen-2016-principale-techniques · Q1 · l'extrait ne dit nulle part qu'elle a été enlevée : rien n'y départage la clé de « l'accident qui l'a rendue sourde » · commencer par « Quand j'avais six ou sept ans, j'ai été volée. […] Pour moi, il n'y a rien eu avant, juste cette rue poussiéreuse, l'oiseau noir, et le sac. »
- MAJOR · 13-examen-2016-principale-techniques · Q5→Q6 · fuite : l'explication de Q5 (« la chasse au gibier ») donne la clé de Q6 (le lièvre) · explication Q5 : « “Poursuivre”, c'est courir après quelqu'un, ce que la maîtresse, couchée, ne fait pas ; “retenir” dit le contraire… »
- MAJOR · 14-examen-2019-controle-techniques · Q2→Q4 · fuite : Q2 associe déjà le passage des « pépites » à l'« encouragement bienveillant », et « bienveillance » n'apparaît que dans la clé de Q4 · Q2, remplacer l4 par « il avait répondu en souriant qu'il ne croyait pas aux ensembles vides » et r3 par « humour » ; explication, dernière proposition : « répondre par un jeu de mots mathématique aux élèves qui se vantent de leurs zéros, de l'humour. »
- MAJOR · 14-examen-2019-controle-techniques · Q6 · indice de forme : « enfoncer du gouffre », « réparer du gouffre », « remontrer du gouffre » sont agrammaticaux, seule la clé se construit avec « du » ; de plus « réparer » n'est pas un sens de « remonter », l'étiquette sens-hors-contexte est donc inexacte · a « … à nous rapprocher du gouffre. » (contraire-pour-synonyme), b « … à nous préserver du gouffre. », c « … à nous avertir du gouffre. » (b et c sans étiquette), clé « … à nous extraire du gouffre. » (49 signes contre 51, 50, 48) ; explication : « Remonter quelqu'un d'un gouffre, c'est l'en faire sortir. “Rapprocher” va en sens inverse ; “préserver” et “avertir” supposent qu'il n'y est pas encore tombé. »
- MAJOR · 14-examen-2019-controle-techniques · Q6→Q7 · fuite : l'explication de Q6 (« un autre emploi de “remonter” (un mécanisme) ») donne la clé de Q7 (la montre) · réglé par la réécriture de Q6 ci-dessus ; ne rien garder du mécanisme.
- MAJOR · 14-examen-2019-controle-techniques · Q8→Q9 · fuite : l'explication de Q8 dit « “comme” signifie “puisque” », et « Puisque » est la clé de Q9 · explication Q8 : « En tête de phrase, “comme” introduit ici la raison du fait principal : l'attachement aux mathématiques explique le silence sur le bac. »

## MINOR

- MINOR · 05-examen-2010-principale · Q6/Q7 · paire proche (0,52) · Q7 : réduire les options à la seconde partie (« … ; pourtant, je restais insoumis envers elle. »), la première étant déjà dans l'énoncé ; recontrôler les longueurs.
- MINOR · 05-examen-2010-principale · Q7 · « c'est pourquoi » et « si bien que » disent la même conséquence : les deux s'éliminent ensemble · d : « …, afin que je reste insoumis envers elle. » et, dans l'explication, « “afin que” en ferait un but ».
- MINOR · 06-examen-2010-controle · Q3 · explication « ce sont des larmes de joie » incomplète : le texte dit « de joie et de vieillesse » · écrire « elle les explique elle-même par la joie, et par la vieillesse ».
- MINOR · 06-examen-2010-controle · Q4 · « sa voix puissante » est contredit à vue par « à voix basse » · « sa voix de chanteuse, digne d'un théâtre ».
- MINOR · 06-examen-2010-controle · Q7 · l'explication ne dit pas pourquoi le passé composé est écarté · ajouter : « Garder “n'a pas entendu” laisserait le temps du discours direct : la concordance demandée n'est pas faite. »
- MINOR · 07-examen-2011-controle-techniques · Q5 · « Elle réussit à rétablir » : coupe non signalée · « Elle réussit […] à rétablir… ».
- MINOR · 07-examen-2011-controle-techniques · Q5 · seule la clé garde la préposition « à » de « parvenir à » · citer aussi « elle se mit à les ranger par années » et remplacer « se perdre dans » par « se mettre à » (explication : « le début d'une action »).
- MINOR · 08-examen-2012-controle · Q4 · « faute de pouvoir la lire » n'est pas prouvé par l'extrait · ajouter « […] ces signes mystérieux, incompréhensibles pour elle ».
- MINOR · 08-examen-2012-controle · Q7 · « lisait tant qu'il oubliait » peut se lire « aussi longtemps que », et l'explication nomme mal l'outil · clé : « Jacques lisait tellement qu'il oubliait d'embrasser sa mère. » ; explication : « “Tellement … que” ».
- MINOR · 09-examen-2013-controle-techniques · Q3 · deux phrases soudées (« … de la famille, […] je ne comprenais rien ») et « des surveillants » absent de l'extrait · « … du cocon de la famille […]. Je ne comprenais rien à ce monde violent, aux vexations, aux menaces quotidiennes proférées par des surveillants d'une autre époque. »
- MINOR · 09-examen-2013-controle-techniques · Q5 · « grâce à elle » et « me l'approprier » sans antécédent · « … grâce à elle [la blessure] que j'étais devenu romancier. […] Banni du royaume de l'enfance, j'ai utilisé le moyen de l'écriture pour me l'approprier définitivement. »
- MINOR · 09-examen-2013-controle-techniques · Q7 · « Comme j'étais jeté » rend mal l'action accomplie · « Comme j'avais été jeté dans cette prison, j'aurais pu sombrer. » (62 signes, non la plus longue).
- MINOR · 10-examen-2014-controle-techniques · Q1 · phrase arrêtée à « sur le ventre. » sans marque de coupe · « sur le ventre […]. »
- MINOR · 11-examen-2015-principale · Q3 · la clé reprend les mots de l'extrait (terre, amour, prison) · « le rapt de l'enfant, la rencontre du grand-père, puis le cachot ».
- MINOR · 12-examen-2015-principale-techniques · Q4 · « Que ressent le narrateur ? la faute de… » : une faute ne se ressent pas · « la culpabilité de l'avoir déçue et la peine de n'avoir rien réparé » (66 signes contre 69 au plus long).
- MINOR · 13-examen-2016-principale-techniques · Q2 · coupe notée [...] au lieu de […] · uniformiser.
- MINOR · 14-examen-2019-controle-techniques · Q5 · l'étiquette contraire-du-texte de « sur de vrais sujets d'examen » n'est vérifiable qu'avec une phrase non citée · ajouter à l'extrait « Ce n'est pas du baccalauréat que nous allons nous occuper ici ».
- MINOR · 14-examen-2019-controle-techniques · Q9 · phrase de la consigne raccourcie sans marque (« une seule fois » supprimé) · la rétablir.
- MINOR · 05 Q6-Q7, 06 Q7, 08 Q6, 10 Q6, 14 Q8-Q9 · phrases composées ou adaptées par l'examinateur, présentées comme des citations de l'œuvre (Gorki n'écrit pas « une date importante », Pennac n'écrit pas « Comme il s'attachait… ») · écrire « D'après <auteur>, … », comme 05 Q8 et 08 Q7.
- MINOR · chapter.json · sources[2] · chemin sans le préfixe `content/`, que porte la ligne précédente · `content/programmes-officiels/examens-nationaux/…`. La ligne est exacte par ailleurs.

## Réserve pour l'orchestrateur (hors décompte)

Le cours du chapitre 1 n'enseigne ni les figures de style, ni les rapports logiques, ni le subjonctif que ces missions mobilisent ; l'anaphore vient au chapitre 2, la comparaison et la métaphore au chapitre 3. Le brief d'auteur les tient pour acquis des années antérieures : à confirmer, sinon un rappel est à ajouter au cours.

## Relevé par mission

| Mission | Questions | Clés confirmées | À reprendre (MAJOR) |
| --- | --- | --- | --- |
| 05 | 8 | 8 | — |
| 06 | 7 | 7 | Q3, Q6 |
| 07 | 7 | 7 | — |
| 08 | 7 | 7 | Q2, Q5 |
| 09 | 7 | 7 | Q6 |
| 10 | 8 | 8 | Q2 |
| 11 | 7 | 7 | Q2, Q3 |
| 12 | 9 | 9 | Q6 |
| 13 | 8 | 8 | Q1, Q5 |
| 14 | 9 | 9 | Q2, Q6 (règle aussi Q7), Q8 |

« Clé confirmée » : la clé est la bonne réponse au vu du texte intégral ; les MAJOR d'extrait portent sur ce que l'élève peut prouver avec la seule question.

## Re-vérification (après corrections de l'auteur, 2026-12-24)

Questions modifiées relues et re-résolues, avec leurs voisines exposées aux fuites (06 Q5, 12 Q7, 13 Q6, 14 Q4 et Q7).

**Verdict : favorable. Les 15 MAJOR sont levés, aucune clé fausse, aucune fuite nouvelle. Reste 1 MINOR.**
Mesures relancées : clé strictement la plus longue 0/84, positions 21/21/21/21, `content:qa:strict` 0 erreur, `lot-lint` sans remarque.

- MINOR · 08-examen-2012-controle · Q4 · la coupe casse la phrase (« ses doigts gourds […] d'approcher d'un peu plus près » : l'infinitif n'a plus de verbe) ; défaut né de la correction que j'avais proposée · rétablir : « … elle passait sur la page ses doigts gourds et ridés par l'eau des lessives comme si elle essayait de mieux connaître ce qu'était un livre, d'approcher d'un peu plus près ces signes mystérieux, incompréhensibles pour elle. »

Points tranchés :

- 12 Q6, « Elle se blessait pour moi. » : **l'auteur a raison, pas d'étiquette.** « Se blesser » n'est pas le sens propre de « se tuer » ; `fr.lexique.sens-figure-lu-au-propre` ne nommerait pas exactement l'erreur. Mon « même étiquette » est retiré.
- 05 Q6/Q7 (0,51) et 14 Q8/Q9 (0,47) : paires proches justifiées. Ce sont les items a et b du sujet officiel (nommer le rapport, puis réécrire), sur la même phrase imposée, et aucune ne livre plus l'autre. La seconde passe le seuil parce que la phrase officielle a été rétablie en entier.
- La réserve sur les notions absentes du cours (figures de style, rapports logiques, subjonctif) reste à trancher par l'orchestrateur.
