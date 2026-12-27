# AUDIT-25 : `25-formation-du-personnel`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), puis comparées ; calculs refaits par script :
**30 clés sur 30 retrouvées. 0 BLOCKER, 16 MAJOR, 9 MINOR.**
Verdict : **à corriger avant livraison**. Le cours est juste et fidèle ; les défauts sont dans les questions : énoncé ou bon sens qui donne la clé,
et exemples du cours rejoués.

Mesures : 17 QCM, 4 `numeric`, 8 `multi`, 1 `matching`. Clé la plus longue 0/17, la plus courte 3/17 ; positions a 4, b 4, c 5, d 4.
`content:check` passe ; `qa:strict` : seulement les étiquettes « not declared » (fusion à venir) ; `figures:check` : rien.

## Points demandés

- **Quiz Q1, pratique Q5, défi Q6** : les trois se résolvent sans le cours (M1, M9, M16). Même défaut : quiz Q2, Q3, Q5, Q6, boss Q6, révision Q1, Q3, Q4, Q6, défi Q5.
- **Types et modes** : une seule réponse juste partout. Un énoncé à resserrer : pratique Q1, où l'apprentissage est lui aussi une formation initiale (m2).
- **Définitions usuelles** (intra, inter, cours du soir, à distance) : justes, compatibles avec la fiche, jamais attribuées au manuel.
- **Données datées** : aucun taux. Le dispositif d'aide est annoncé comme passé dans le cours, le résumé et les trois énoncés qui l'emploient.
- **Bac** : ni coût, ni calcul de ristourne, ni offre de cabinet. Aucun doublon avec les ch. 16 à 19 du Bac, ni avec les ch. 23 et 24 du sujet.
- **Questions chiffrées** : 11 ; 4 ; 4 ; 24, toutes confirmées. La pratique Q4 refait l'exemple (M8). Avec boss Q1 et défi Q2, 6 questions portent sur les cumuls : c'est le
  plafond de la leçon 25, ne pas en ajouter.
- **Rejeux** : pratique Q2 (piège), Q3 (exemple), Q4 (exemple).
- **Marques et entreprises réelles** : aucune. **Tableau Markdown dans un énoncé** : aucun.
- **Figures** : les 2 sont rendues et regardées. Textes lisibles, rien de coupé ; les points de la courbe correspondent au tableau (recalculés au pixel près) ; aucune clé révélée.
- **À retenir** : tous les éléments sont dans le cours. 7 notions.

Les textes de remplacement ci-dessous ont été relus contre le cours, les autres questions et le test du voisin ; longueurs mesurées, aucune clé n'est strictement la plus longue.
Sans mention, une option ne prend pas d'étiquette.

## MAJOR

**M1. `quiz` Q1 : l'énoncé donne le critère, les options donnent la réponse.** Le cours de photo est absurde, une prime n'est pas une formation, et le cas a est celui du boss Q3.
Remplacer (mcq, d2, clé **a**) : « Un directeur écrit : « Formation réussie : la production monte de 8 %. » Que manque-t-il à son bilan pour conclure ? »
- a « Que les salariés y ont trouvé ce qu'ils attendaient »
- b « Que toutes les heures de cours prévues ont été faites »
- c « Que le formateur venait d'un organisme public ou privé »
- d « Que la nouvelle machine a été entièrement payée »

Explication : « Une formation réussie répond aux attentes de l'entreprise et à celles des salariés. Le bilan ne parle que de la production. Les heures mesurent l'effort, pas le résultat. »

**M2. `quiz` Q2 : « ceux qui concernent les chauffeurs eux-mêmes » définit la réponse**, et seules les deux clés contiennent « chauffeurs ». Finir l'énoncé par « Coche les résultats sociaux. »
Options (clés **b, e**) :
- a « Les clients, mieux reçus à la livraison, commandent davantage »
- b « Chaque tournée est désormais choisie par celui qui la fait, comme demandé »
- c « Les chauffeurs consomment moins de carburant par tournée »
- d « Les chauffeurs abîment moins de colis pendant le transport »
- e « Deux salariés passent à un grade plus élevé, mieux payé »

Explication : « Un résultat social touche la situation ou la satisfaction des personnes : la tournée choisie, le grade. Les commandes, le carburant et les colis sont des résultats de
l'entreprise, même quand la phrase parle des chauffeurs. »

**M3. `quiz` Q3 : trois options loin du poste, une seule au poste.** L'expression courante suffit. Même énoncé, clé **b**, d1 :
- a « Un ancien lui apprend son poste, selon un plan de six semaines »
- b « Il occupe son poste dès le premier jour et demande au besoin »
- c « Il suit au dépôt le stage de six semaines prévu par son école »
- d « Il suit chaque samedi, au dépôt, des séances fixées d'avance »

Explication : « Sur le tas, on apprend par la pratique, sans programme fixé. Les trois autres apprennent aussi dans l'entreprise, mais selon un plan, un programme d'école ou un calendrier. »

**M4. `quiz` Q5 : le bon sens suffit** (loin de tout, horaires changeants, donc à distance). Remplacer (mcq, d2, clé **d**) :
« Rania suit un cours de comptabilité. Quel fait suffit pour dire que c'est une formation continue ? »
- a « C'est la société qui règle le prix du cours » (`forme-continue-confondue`)
- b « Le cours a lieu dans un institut privé de la ville » (`forme-continue-confondue`)
- c « Le cours dure plusieurs mois, sans interruption » (`forme-continue-confondue`)
- d « Elle a déjà un poste dans la société qui l'inscrit »

Explication : « La formation continue est destinée au personnel en activité. Une entreprise peut aussi payer la formation initiale d'un jeune, dans un institut. « Continue » ne veut pas dire
« sans interruption ». »

**M5. `quiz` Q6 : la réponse est dans l'énoncé** (non soumise à la TFP, donc pas de TFP), et l'explication donne la clé f du boss Q5, qui a le même artisan.
Remplacer (mcq, d2, clé **c**) : « Donnée de l'exercice (dispositif d'une date passée) : trois programmes de l'État aident à former le personnel. Un hôtel paie une TFP bien plus élevée que
ses dépenses de formation. Il apprend à ses serveurs une nouvelle façon de servir, sans rien acheter. Quelle aide lui convient ? »
- a « Le PRONAFOC, car il paie les frais de toute entreprise » (`aide-mal-choisie`)
- b « L'aide technologique, car le service change de méthode » (`aide-mal-choisie`)
- c « La ristourne, car sa taxe dépasse ses dépenses »
- d « Aucune, car il a les moyens de payer seul » (`aide-mal-choisie`)

Explication : « Il paie la TFP : il peut en déduire une partie ou la totalité. Le PRONAFOC vise les entreprises dont la TFP ne suffit pas, et l'aide technologique suppose un investissement
dans une technologie. »

**M6. `01-pratique` Q2 : rejoue le piège et l'exemple de l'assurance** (agents d'une seule société, formateur venu de dehors). Inverser (mcq, d1, clé **b**) :
« Une banque réunit trente de ses agents dans un hôtel, avec son propre formateur. Dix places restent vides. Quelle décision en ferait un séminaire inter-entreprises ? »
- a « Faire venir le formateur d'un cabinet extérieur » (`forme-continue-confondue`)
- b « Les proposer à des agents d'autres banques »
- c « Tenir la séance dans un centre de formation » (`forme-continue-confondue`)
- d « Les proposer aux agents de ses autres agences » (`forme-continue-confondue`)

Explication : « Inter-entreprises : des salariés de plusieurs entreprises sont dans la salle. Une autre agence appartient à la même banque. Le lieu et le formateur ne changent rien. »

**M7. `01-pratique` Q3 : rejoue l'exemple « Trois demandes à l'entrepôt »** (devenir responsable, se perdre dans un nouvel appareil, poste supprimé), dans les mêmes catégories.
Remplacer (matching, d1, quatre paires) :
« Une imprimerie a formé son personnel. Associe chaque constat à ce que la formation a apporté à l'entreprise. »
- « Les graphistes utilisent la version du logiciel sortie ce mois-ci » ↔ « Connaissances actualisées »
- « Un conducteur arrête lui-même la presse dès qu'un tirage est pâle » ↔ « Personnel plus responsable »
- « La même équipe tire plus d'affiches, avec moins de déchets » ↔ « Personnel plus performant »
- « Moins de salariés parlent de partir ; plusieurs proposent des idées » ↔ « Personnel plus motivé »

Explication : « Actualiser, c'est mettre à jour. Être responsable, c'est prendre en charge son travail. Être performant, c'est produire mieux. Être motivé, c'est avoir envie de bien faire. »

**M8. `01-pratique` Q4 : même calcul que le tableau du centre d'appels, avec d'autres nombres.** Remplacer (numeric, d2, clé **3**, unité « (numéro de semaine) ») :
« Un atelier de poterie compare deux recrues. Voici l'écart des cumuls (avec formation − sans formation) à la fin de chaque semaine :
• semaine 1 : −6 pièces ;
• semaine 2 : −9 pièces ;
• semaine 3 : −4 pièces ;
• semaine 4 : 3 pièces.
Pendant quelle semaine la recrue formée a-t-elle produit, pour la première fois, plus que l'autre ? »
Explication : « L'écart bouge avec la différence de la semaine. Semaine 2 : −9 − (−6) = −3, elle produit moins. Semaine 3 : −4 − (−9) = 5, elle produit 5 pièces de plus. Son cumul ne passe
devant qu'en semaine 4. » (Erreur attendue, premier écart positif : 4, différente de la clé.)

**M9. `01-pratique` Q5 : seule d parle de responsabilité** ; le bon sens suffit. Le mot passe dans M7. La cause d'une formation n'est testée nulle part. Remplacer (mcq, d1, clé **a**) :
« Quatre ateliers changent quelque chose. Dans lequel ce changement ne crée-t-il aucun besoin de formation ? »
- a « Il remplace une presse usée par une autre du même modèle »
- b « Il remplace une presse à main par une presse à écran »
- c « Il confie à chaque ouvrier le réglage que faisait le chef »
- d « Il fait tourner sur tous les postes des ouvriers jusque-là fixes »

Explication : « Une machine neuve du même modèle se conduit comme l'ancienne. Une technologie nouvelle ou une autre organisation du travail demandent des compétences nouvelles, même sans achat. »

**M10. `02-boss` Q6 : bon sens pur** (elles vont à l'accueil, il faut les former à l'accueil), une seule étape pour d3. Remplacer (mcq, d3, clé **a**) :
« Un hôtel ferme son service de paie. Trois salariées sont formées :
• Amel quitte la paie pour la réception et suit un stage d'accueil ;
• Basma reste en cuisine et suit un cours sur les plats sans gluten, qu'elle rate souvent ;
• Chiraz est à la lingerie, veut en devenir la responsable et suit un stage sur les nouveaux détachants.
Quel jugement est exact ? »
- a « La formation de Chiraz la perfectionne, sans préparer la promotion voulue »
- b « La formation d'Amel la perfectionne, sans la préparer au poste qui l'attend » (`attente-salarie-confondue`)
- c « La formation de Basma la reconvertit, alors qu'elle garde son emploi » (`attente-salarie-confondue`)
- d « Les trois formations répondent à ce que chaque salariée attend » (`attente-salarie-confondue`)

Explication : « Amel change d'emploi : son stage la reconvertit. Basma garde le sien et comble une lacune : elle se perfectionne. Chiraz veut monter, mais son stage améliore seulement son
travail actuel. »

**M11. `03-revision` Q1 : les clés se reconnaissent à « La même équipe » (deux fois sur trois) et les deux distracteurs sont des opinions.** Remplacer (multi, d2, clés **b, d**) :
« Une menuiserie a formé ses douze ouvriers. Coche les constats qui montrent que le personnel est devenu plus performant. »
- a « Chaque ouvrier a suivi trente heures de cours, contre dix l'an dernier »
- b « À effectif et machines inchangés, l'atelier assemble plus de chaises par heure »
- c « L'atelier livre plus de chaises depuis l'arrivée de six ouvriers de plus »
- d « La part des chaises à refaire baisse, avec le même bois et les mêmes outils »
- e « Les ouvriers demandent une nouvelle session de formation »

Explication : « Être performant, c'est produire mieux : plus de chaises par heure, moins de chaises à refaire. Les heures mesurent l'effort. Six ouvriers de plus suffisent à expliquer
les livraisons. Demander une session montre une envie, pas un résultat. »

**M12. `03-revision` Q3 : l'énoncé donne le critère (« dans le même emploi ») et chaque clé le répète** (« continue à », « reste à », « toujours aux »). Remplacer (multi, d2, clés **a, c**) :
« Coche les salariés qui cherchent à se perfectionner. »
- a « Une traductrice bute sur les textes juridiques que son service reçoit depuis peu »
- b « Un guide, dont les visites sont supprimées, apprend à tenir les réservations »
- c « Un mécanicien, dont le garage reçoit des moteurs hybrides, apprend à les réparer »
- d « Un vendeur apprend à encadrer une équipe avant de demander le poste de chef de rayon »
- e « Un caissier, remplacé par des bornes, apprend à les dépanner : ce sera son poste »

Explication : « La traductrice et le mécanicien gardent leur emploi et comblent une lacune. Le guide et le caissier changent d'emploi : ils se reconvertissent. Le vendeur prépare une promotion. »

**M13. `03-revision` Q4 : l'énoncé élimine trois options** (« aucun collègue », « une seule salariée ») et c et d disent la même chose. L'apprentissage et l'alternance sont peu testés.
Remplacer (mcq, d2, clé **b**) : « Sonia, 17 ans, apprend la coiffure toute la semaine dans un salon, où une coiffeuse la guide. Quel changement en ferait une formation par alternance ? »
- a « Passer une semaine sur deux dans un autre salon de la ville » (`mode-initial-confondu`)
- b « Passer deux jours par semaine dans un centre de formation »
- c « Travailler le matin à la coupe et l'après-midi à la couleur » (`mode-initial-confondu`)
- d « Suivre un programme écrit par le salon, étape par étape » (`mode-initial-confondu`)

Explication : « L'alternance partage la formation entre un établissement, qui donne la théorie, et une entreprise. Deux salons, ou deux tâches dans un salon, restent en entreprise :
c'est toujours un apprentissage. »

**M14. `03-revision` Q6 : trois distracteurs absurdes** (diplôme sans valeur, changer de métier, diplôme à vie) et la clé reprend « remplacée ». Remplacer (mcq, d2, clé **d**) :
« Quatre sociétés décrivent leur politique. Laquelle pratique la formation permanente du personnel ? »
- a « Une longue formation donnée à chacun, une fois, à l'embauche »
- b « Un centre ouvert toute l'année, réservé aux jeunes débutants »
- c « Un formateur employé à vie, qui accueille chaque nouveau »
- d « Des séances, courtes ou longues, dès que le travail change »

Explication : « La formation permanente aide le personnel à acquérir de nouvelles connaissances pour s'adapter, sous différentes formes. Ce n'est ni le centre ni le formateur qui est
permanent : les trois autres ne forment que les débutants ou les nouveaux. »

**M15. `04-defi` Q5 : simple élimination**, trop facile pour d3 (« suivie seul » contre « ensemble », « cours du soir » contre « refusent après le travail »). Demander la cause d'un échec
(mcq, d3, clé **c**) : « Une société de Bizerte a inscrit ses 25 agents de saisie à un séminaire, en cinq groupes. Dans chaque salle, il y avait des salariés d'autres sociétés, et les exercices portaient
sur des dossiers inventés. Tous connaissent maintenant le logiciel, mais ils se trompent encore sur les dossiers de la société. Quel changement traite la cause ? »
- a « Refaire ce séminaire inter-entreprises, avec un autre formateur »
- b « Refaire ce séminaire inter-entreprises, dans un hôtel de Bizerte »
- c « Commander un séminaire intra-entreprise, même hors de ses locaux »
- d « Inscrire les agents à des cours du soir, dans un institut public »

Étiquette `forme-continue-confondue` sur a, b et d. Explication : « Un séminaire ouvert à plusieurs sociétés ne peut pas porter sur les dossiers d'une seule. L'intra-entreprise est
organisé pour elle, avec ses cas. Changer de formateur, de lieu ou d'heure laisse la cause en place. »

**M16. `04-defi` Q6 : l'énoncé donne d (« ne dit rien sur les tisserands ») et c (« l'année où… ») ; b se trahit par « entièrement ».** Remplacer (multi, d3, clés **b, d**) :
« Un an après une formation, un atelier de tapis note :
• heures de formation : 40 par tisserand, contre 10 l'année d'avant ;
• tapis à refaire : de 12 à 5 par mois ;
• métiers à tisser : tous remplacés le mois de la formation ;
• tisserands : même poste, et ils réussissent le point serré, qu'ils rataient.
Coche les conclusions que ces faits permettent. »
- a « Le progrès obtenu est quatre fois plus grand que l'année d'avant »
- b « Les tisserands se sont perfectionnés »
- c « Les tisserands se sont reconvertis, puisque leur outil a changé »
- d « La baisse des tapis à refaire peut aussi venir des nouveaux métiers à tisser »
- e « La qualité des tapis est un résultat social, car elle dépend des tisserands »

Explication : « Les heures mesurent l'effort, pas le progrès. Même poste et lacune comblée : ils se sont perfectionnés, pas reconvertis. La qualité est un résultat économique ; les machines
neuves peuvent aussi l'expliquer. »

## MINOR

- **m1. `quiz` Q4** : « sans être inscrite nulle part » souffle la clé, et d (« seulement le soir ») est peu crédible. Début : « Rim, qui a quitté l'école, a travaillé deux ans auprès d'un ébéniste pour
  obtenir une qualification. » Option d : « Un stage obligatoire est réservé aux élèves en alternance » (`mode-initial-confondu`).
- **m2. `01-pratique` Q1** : l'apprentissage (a) est aussi une formation initiale ; seul le manque de place l'écarte. Question : « Quelle solution est possible et donne une formation initiale ? »
  Retirer l'étiquette de a : l'erreur n'est pas une confusion de mode.
- **m3. Étiquette `effet-lu-sur-une-periode`** : elle ne mène pas aux options du boss Q1 (erreur d'addition), ni à b et d du défi Q2, qui lisent bien le cumul. La garder sur c du défi Q2 seulement.
- **m4. `02-boss` Q3, option a** : contredite mot pour mot par l'énoncé. Écrire : « Leur situation s'améliore, puisque leur travail est mieux fait ».
- **m5. `02-boss` Q5, option e** (payer les salaires du voisin) : absurde. Reprendre le piège du cours, sans distracteur aujourd'hui : « L'aide liée à la technologie rembourse une partie du prix du procédé ».
  Option c, plus claire : « La société peut obtenir une déduction, partielle ou totale, sur sa TFP ». Fin de l'explication : « et l'aide porte sur la formation, pas sur l'achat. »
- **m6. `04-defi` Q3** : « est continu », « sont initiaux » ne se disent pas. b : « Le stage imposé par une école relève de la formation continue, car il a lieu ici. » ; c : « Les cours du soir de nos salariés
  relèvent de la formation initiale, car on y apprend. » (garder les guillemets).
- **m7. `04-defi` Q4** : « a déjà utilisé toute la ristourne » et « sans technologie nouvelle » éliminent c et d. Après la phrase des trois aides : « Une société paie la TFP, mais ce montant est loin de couvrir ses besoins
  de formation. Elle veut former ses ouvriers à conduire la ligne robotisée qu'elle vient d'acheter, et ses magasiniers à tenir les fiches de stock. Quel choix est juste ? » Option d : « La ristourne seule pour les
  deux, puisque la société paie la TFP ». Dans l'explication, remplacer « la TFP est déjà utilisée » par « la TFP ne suffit pas ».
- **m8. `resume.md`** : le rythme de croisière, testé en révision Q5, manque. Ajouter : « Rythme de croisière = production par période quand elle ne change plus. »
- **m9. `cours.md`** : « se forme chez un boulanger de l'hôtel » → « auprès d'un boulanger de l'hôtel ». L'absentéisme est défini dans l'exemple de l'usine, puis jamais employé : retirer la phrase.

## Après correction

Clés des 17 QCM : a 6, b 5, c 3, d 3. Types inchangés : 17 QCM, 4 `numeric`, 8 `multi`, 1 `matching`. Relancer `extraire.py --mesure` après la pose.

## Contre-audit

2026-12-26, second auditeur en contexte vierge. 30 questions résolues sans les clés, avant la lecture de ce rapport : **30 clés sur 30 retrouvées**, calculs par script
(cumuls, écarts, rythme de croisière, tableau du centre d'appels). Les 16 MAJOR et les 9 MINOR ci-dessus sont traités dans le chapitre.

**Verdict : NON LIVRABLE en l'état, pour une seule question. 0 BLOCKER, 1 MAJOR, 2 MINOR.** Il devient LIVRABLE dès que C1 est posée et que les gates passent.

### MAJOR

**C1. `01-pratique` Q2 : le doute de l'auteur est fondé.** « Inter-entreprises » se traduit seul par « d'autres banques » : on répond sans le cours. La question retourne aussi le
piège du cours, et le défi Q5 teste déjà intra / inter, mieux (il faut trouver la cause d'un échec). À l'inverse, la formation à distance n'est testée nulle part.
Remplacer (`multi`, d1, clés **b, e**, aucune étiquette) :

Énoncé : « Cinq salariés se forment. Coche ceux qui suivent une formation à distance. »

- a Un soudeur de Tozeur passe deux mois d'études dans un institut de Marseille
- b Une comptable reçoit ses leçons par la poste et renvoie ses devoirs
- c Une caissière va le soir à l'institut voisin, où le cours passe sur écran
- d Un agent écoute, dans une salle de sa société, un formateur venu de loin
- e Un chauffeur écoute, à ses pauses, des leçons enregistrées envoyées par un institut

Explication : « Une formation à distance se suit sans se rendre sur place : par courrier ou avec des leçons enregistrées, par exemple. Le soudeur et la caissière vont à l'institut, et l'agent a son formateur devant lui. Ni un lieu lointain ni un écran ne suffisent. »

(Erreurs visées : « à distance » pris pour « loin », a et d ; pris pour « sur écran », c. Le `::: verifie` du cours ne montre que le module par Internet chez soi.)

### MINOR

- **c1. `01-pratique` Q5** : l'option d dit elle-même que rien ne change (« qui se conduit comme l'ancienne »). Option d : « Il remplace ses quatre presses usées par des neuves du même modèle » (clé **d** inchangée ; longueurs 60, 69, 74, 66).
  Première phrase de l'explication : « Des machines neuves du même modèle se conduisent comme les anciennes : il n'y a rien de nouveau à apprendre. » Le reste est inchangé.
- **c2. `resume.md`** : trois éléments testés manquent. Sous « L'entreprise et les salariés », ajouter : « Objectifs économiques : production, qualité, délais, coûts. Objectifs sociaux : satisfaction, motivation, situation des personnes. Les heures de formation mesurent l'effort, pas le résultat. »
  Sous « Formation continue », remplacer « formation à distance » par « formation à distance (sans se rendre sur place) ».

### Points contrôlés

- **Textes réécrits par l'auteur** : quiz Q1 (M1), quiz Q6 (M5), pratique Q3 (M7), défi Q5 (M15) et défi Q6 (M16), à garder ; une seule réponse à chaque fois. Dans le défi Q6, l'ancien métier gardé rend bien b vérifiable. Pratique Q5 (M9) : voir c1.
- **Autres questions (28)** : une seule réponse défendable, notion enseignée, ni rejeu, ni doublon avec les chapitres 23, 24, 26 ou le chapitre 18 du Bac.
- **Cumuls** : 6 questions, au plafond, mais six inconnues différentes. **Figures** : les 2 rendues et regardées, justes et lisibles.
- Répartition après C1 : 16 QCM, 9 `multi`, 4 `numeric`, 1 `matching` ; clés des QCM a 4, b 4, c 4, d 4. Le texte de C1 n'a pas été relu par un tiers.
