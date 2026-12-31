# audit-gestion-retouches-2015-2019 — rapport de l'auditeur

**Verdict : PEUT PARTIR.**

- **Re-résolues :** 76 questions sur 76, dans 36 missions.
- **Clés fausses :** 0. Aucune lettre de clé n'a changé.
- **Calculs par script :** clés et distracteurs de 49 questions chiffrées, sans aucun écart. Dans les 27 autres, le script a refait les chiffres là où il y en a ; le reste est jugé à la lecture, face au sujet officiel.
- **Non recalculé :** l'origine d'un distracteur, 2017 contrôle ex5 Q6 option c (285 200 D). Il est faux de toute façon.
- **Graphique 2015 principale ex2 :** version de Q4 affichée et lisible. Les deux autres versions ont été lues dans le code seulement.

**BLOCKER : aucun.**

**MAJOR : aucun.**

**MINOR : 5**, tous facultatifs avant publication. Les chemins partent de `/home/user/yahia-quest-content/content/gestion-bac-eco-gestion/`.

**1. Fuite résiduelle, 2019 contrôle ex6, Q6 vers Q5**
Fichier : `28-plan-programmes-budgets/exercices/10-examen-2019-controle-ex6-budgets-tva-encaissements-decaissements-tresorerie.json`

Le nouvel énoncé de Q6 annonce « une légère insuffisance pendant un seul mois ». Or, à Q5, la clé (−3 642 D) est la seule option négative : l'élève peut la choisir sans calculer.

- **Q6, énoncé :** « Un budget de trésorerie prévoit une insuffisance pendant un seul mois, puis des excédents nets les mois suivants. Quel conseil est le plus adapté ? »
- **Q5, option d** (question non retouchée par le relecteur) : remplacer « +51 798 D » par « −183 642 D ». C'est le résultat si l'on oublie la trésorerie initiale : 265 013 − 448 655, vérifié.
- **Q5, explication, dernière phrase :** « Piège courant : changer le signe (+3 642 D), oublier l'investissement (+234 358 D) ou oublier la trésorerie initiale (−183 642 D). »

**2. Clé la plus longue et réponse à moitié donnée, 2017 principale ex2, Q4**
Fichier : `19-remuneration-du-personnel/exercices/09-examen-2017-principale-ex2-heures-supplementaires-et-salaire-brut.json`

La clé fait 27 caractères contre 26 pour les trois autres options. De plus, « 2 h à 150 % » figure désormais dans les quatre options.

- **Option b :** « 10 h à 125 % et 0 h à 150 % » (27 caractères, donc à égalité avec la clé). Elle est fausse et son total de 10 h ne donne pas la réponse de Q1 (15 h).
- **Explication :** remplacer « ne retenir que les heures au-delà de 48 h (0 h et 2 h) » par « oublier la semaine 2 et tout majorer à 25 % (10 h et 0 h) ».

**3. Explication qui cite une donnée supprimée, 2018 principale ex3, Q2**
Fichier : `15-execution-suivi-ventes/exercices/09-examen-2018-principale-ex3-charges-indirectes-cout-de-revient-et-part-de-marche.json`

L'explication parle des « 2 points de part de marché gagnés en 2016 », qui ne sont plus dans l'énoncé.

- **Explication, dernière phrase :** « Piège courant : y voir la croissance, alors que le chiffre d'affaires n'augmente presque plus et que la part de marché est stable, ou un déclin, qui supposerait des ventes en recul. »

**4. Mot qui renvoie à un contexte supprimé, 2018 contrôle ex3, Q3**
Fichier : `26-bilan-fonctionnel-ratios/exercices/11-examen-2018-controle-ex3-rentabilite-delais-rotation-equilibre-tresorerie.json`

Dans l'option c, « Allonger **encore** les délais » n'a plus de référent.

- **Option c :** « Allonger les délais accordés aux clients pour accroître les ventes de l'année suivante ». La clé b (88 caractères) reste plus courte que a (99) et d (103).

**5. Français, 2019 principale ex2, Q4**
Fichier : `19-remuneration-du-personnel/exercices/12-examen-2019-principale-ex2-nouveaux-vendeurs-masse-salariale-et-faisabilite.json`

« **Leur** rémunération mensuelle » n'a plus d'antécédent pluriel depuis que « 4 vendeurs » a été retiré.

- **Énoncé :** remplacer « Leur rémunération mensuelle est de 500 D de fixe plus 8 % du chiffre d'affaires si celui-ci est inférieur ou égal à 6 000 D » par « La rémunération mensuelle d'un vendeur est de 500 D de fixe plus 8 % de son chiffre d'affaires mensuel si celui-ci est inférieur ou égal à 6 000 D ». La suite ne change pas.

Je n'ai modifié aucun fichier du dépôt. Script de recalcul : `/tmp/claude-0/s/790749684716/scratchpad/chk/audit-rg/calc.py`.
