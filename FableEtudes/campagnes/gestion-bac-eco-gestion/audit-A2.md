# Audit A2 — missions d'examen du Bac, gestion, chapitres 11 à 14

Auditeur indépendant, contexte vierge. Aucun fichier modifié. Chaque question re-résolue au script python (dossier `/tmp/claude-0/s/405687907607/scratchpad/gestion/audA2/`) puis comparée à la clé.

Note de procédure : en cherchant le dossier de travail, j'ai ouvert par erreur `scratchpad/gestion/a2/mk.py` et le début de `a2/m11_05.py` (scripts générateurs de l'auteur, qui contiennent les clés de 11/05). Je ne les ai plus ouverts ensuite. Pour 11/05, la re-résolution a été faite au script quand même ; aucune autre mission n'a été vue par ce biais.

## Chapitre 11 — prévisions et réalisations

### 11/05 — 2009-controle ex1 (blouson)
Sondage image : p. 5, Annexe I (fiche ligne tissu 1,2 / 12,000 / 14,400 ; tableau d'écart global, coût préétabli tissu **43 200**) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 32,9 | c 32,9 | OK |
| 2 | 98 700 | d | OK |
| 3 | 106 070 | b | OK |
| 4 | 790 déf. (base 3 200, posée par l'énoncé) | a | OK |
| 5 | 1 520 déf. | c | OK |
| 6 | 1 920 déf. | a | OK |
| 7 | −400 fav. | b | OK |
| 8 | défavorable, compensation partielle (1 520+100+320−650−500 = 790) | d | OK |

**Point signalé par l'auteur (base 3 200 contre 3 000) — tranché :** l'Annexe I du sujet impose bien un coût préétabli du tissu de 43 200 D = 1,2 × 12 × **3 000** : le sujet compare le réel de 3 200 au préétabli de la production *prévue* (écart global attendu 106 070 − 98 700 = 7 370 D ; tissu 47 600 − 43 200 = 4 400 D ; écart sur quantité (4 000 − 3 600) × 12 = 4 800 D). Le cours du chapitre (§ « Le coût préétabli de la production réelle », piège « Calculer le coût préétabli sur la production qu'on avait prévue ») enseigne l'inverse. La mission suit le cours et **pose explicitement la base** dans Q4 (« au coût préétabli de ces mêmes 3 200 blousons ») et Q5-Q7 (« Pour 3 200 blousons, la fiche autorise… ») : chaque clé est juste et unique sous l'énoncé tel qu'il est écrit, et la valeur du sujet (7 370, 4 800) apparaît comme distracteur nommé. Pas de BLOCKER.
- **MINOR (fidélité, Q4)** : les nombres du sujet ne sont pas trahis, mais la base d'activité imposée par l'annexe (43 200) est remplacée sans le dire. Correctif : ajouter à la fin de l'explication de Q4 : « Le tableau de l'annexe du sujet de 2009 portait le tissu à 43 200 D, soit le coût préétabli des 3 000 blousons prévus ; le cours compare au préétabli de la production réelle, ce que fait cette question. » (ne change pas la longueur des options).
- **MINOR (étage)** : sept questions d2 sur huit, seule Q8 d3 (lecture de signes). Le d3 annoncé est tenu de justesse ; acceptable pour une boss d'examen, rien à changer si le lot ne remonte pas d'autres réserves d'étage.
- Doublons : gabarit générique du chapitre (fiche → écart global → décomposition), données propres au sujet ; aucun doublon avec 01-04.

### 11/06 — 2011-principale ex2 (Papier Extra)
Sondage image : p. 1 (fiche 2,7 kg à 1,100 ; 30 s à 1 D/min ; 12 min à 2,500 D/h ; 20 000 rames prévues) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 3,970 | d | OK |
| 2 | 62 370 | c | OK |
| 3 | −288,75 fav. | b | OK |
| 4 | 1 155 déf. | a | OK |
| 5 | −1 443,75 fav. | c | OK |
| 6 | 0 (10 500 − 10 500) | d | OK |
| 7 | prix plus bas, excès de consommation, l'économie l'emporte | b | OK |

- **MINOR (Q5, valeur intermédiaire)** : « (la fiche autorisait 56 700 kg) » ne livre aucune clé, mais réduit Q2 (62 370 = 56 700 × 1,1) à une multiplication pour qui a vu Q5 avant (donjon). Q5 n'en a pas besoin pour sa clé ; elle ne sert qu'au distracteur −1 417,5. Correctif : remplacer par « (la fiche autorisait 2,7 kg par rame) ».
- **MINOR (Q7)** : l'énoncé redonne −288,75 / +1 155 / −1 443,75, clés de Q3, Q4, Q5. Q7 (d3) est émise après elles dans la mission : pas de fuite en avant ; seul le tirage aléatoire du donjon l'exposerait. Une question d'interprétation ne peut se passer des valeurs : à garder tel quel.
- Ligne main-d'œuvre de l'annexe (écart nul aussi) non exploitée : choix d'auteur, sans défaut.

### 11/07 — 2014-principale ex3 = Dossier 1 (blouson)
Sondage image : p. 5/8, Annexe A (fiche et éléments constatés) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 36,000 | c | OK |
| 2 | 97 675 | d | OK |
| 3 | 7 675 déf. | b | OK |
| 4 | 5 200 déf. | a | OK |
| 5 | 4 500 déf. | d | OK |
| 6 | 700 déf. | c | OK |
| 7 | 2 800 déf. | b | OK |
| 8 | agir sur la consommation | a | OK |

- **MAJOR (fuite en avant, Q3 → Q4 et Q7)** : l'explication de Q3 (d2, émise avant Q4 et Q7) détaille « tissu +5 200, … main-d'œuvre +2 800 » : clés de Q4 et Q7. Correctif : supprimer la phrase « Il est la somme algébrique… main-d'œuvre +2 800. » et écrire le piège ainsi : « Piège courant : inverser la soustraction (−7 675 D), ne retenir que deux des cinq éléments (8 000 D) ou additionner les écarts par élément en valeur absolue (8 575 D) sans retrancher les économies. »
- **MAJOR (doublon de gabarit avec 11/05)** : les deux sujets (2009 contrôle, 2014 principale) recyclent le même blouson ; les deux missions ont la même chaîne question par question (fiche → coût réel → écart global → tissu global/quantité/coût → commentaire) et les mêmes distracteurs (30 min lues 0,3 h ou 1 h, oubli de l'élément décoratif, quantités réelles aux coûts de la fiche, fermetures 2 500 au lieu de 2 550). Elles ne diffèrent que par les nombres. Correctif : garder Q3-Q8 de 11/07 et remplacer Q1-Q2 par la décomposition du travail sur machine, que 11/05 n'a pas : « Pour 2 500 blousons, la fiche prévoit 30 minutes de machine par blouson à 22 D l'heure ; il a été utilisé 1 300 heures machines à 21 D l'heure. Quel est l'écart sur quantité du travail sur machine, en D ? » clé « 1 100 D, défavorable » ((1 300 − 1 250) × 22) ; distracteurs « 1 050 D, défavorable » (au coût réel 21), « −1 300 D, favorable » (écart sur coût pris pour l'écart sur quantité), « −200 D, favorable » (écart global). Et une seconde : écart sur coût machine, clé « −1 300 D, favorable » ((21 − 22) × 1 300) ; distracteurs « −1 250 D, favorable » (× quantité préétablie), « 1 300 D, défavorable » (signe), « 1 100 D, défavorable » (écart sur quantité).
- **MAJOR (étage)** : fichier en d4/challenge, mais aucune question au-delà de d3 et six d2 de calcul direct. Correctif : `difficulty` 3, `mode` boss, `xpReward` 120, `rewardCoins` 30 (ou, après le correctif ci-dessus, garder d4 seulement si l'interprétation croisée tissu/main-d'œuvre/machine est réellement d3).
- **MINOR (Q4, distracteur absurde)** : « 42 685 D » (42 700 − 15) ne tente personne. Correctif : « 4 500 D, défavorable » (écart sur quantité pris pour l'écart global) — vérifié : options 5 200 / −5 200 / 4 500 / 5 900, distinctes, clé non la plus longue.
- Q6 « (la fiche autorisait 3 125 m) » et Q8 (4 500 / 700 / 2 800) redonnent des valeurs de Q4-Q7 ; Q6 et Q8 sont émises après les questions dont elles reprennent les clés : pas de fuite en avant.

### 11/08 — 2015-controle ex4 = Dossier 2 (tables de jardin)
Sondage image : p. 4/6, Annexe B (200 / 120 tables ; 200 D ; variable 100 / 100 ; fixe 60 / 100) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 12 000 | a | OK |
| 2 | 0 | c | OK |
| 3 | 4 800 (coût de la fiche 160 D × 120) — **mais 0 défendable** | b | ERREUR (ambiguïté) |
| 4 | 4 800 déf. | d | OK |
| 5 | répartition des charges fixes | a | OK |
| 6 | 2 400 | b | OK |
| 7 | 96 000 | c | OK |

- **BLOCKER (Q3, deux réponses défendables)** : « Quel est le résultat prévu pour la production réelle de 120 tables ? ». Avec le coût de revient unitaire prévu (100 + 60), on trouve 4 800 D (clé, conforme à l'intention du sujet). Mais les charges fixes prévues sont de 60 × 200 = 12 000 D au total (l'explication de Q1 le dit, et Q5 de la même mission enseigne qu'elles « ne dépendent pas de la quantité produite ») : un élève qui budgète 120 tables avec 12 000 D de charges fixes trouve 120 × 100 − 12 000 = **0 D**, qui est une option. Correctif de l'énoncé : remplacer « Quel est le résultat prévu pour la production réelle de 120 tables, en D ? » par « En appliquant à chacune des 120 tables le coût de revient prévu par table (100 D variable + 60 D fixe), quel est le résultat prévu de la production réelle, en D ? ». Q4 (« le résultat que la fiche prévoyait pour ces 120 tables ») n'a pas d'option « 0 / écart nul » : clé unique, mais ajouter la même précision « (coût de revient prévu : 160 D par table) » pour la cohérence.
- **MAJOR (fuite en avant, Q2 → Q3)** : l'explication de Q2 (d2, émise avant Q3) écrit « les calculer au coût fixe prévu de 60 D par table (12 000 − 7 200 = 4 800 D) » : c'est exactement le calcul et la clé de Q3. Correctif : remplacer ce membre par « les calculer au coût fixe prévu de 60 D par table, ce qui ne donne pas le résultat réel ».
- **MINOR (Q6, étage et distracteur)** : la question donne « 200 par mois » et « 12 mois » : c'est une multiplication (d1, pas d2), et « 2 000 (10 mois) » n'a aucun appui dans l'énoncé. Correctif : `difficulty` 1, et distracteur « 2 000 » remplacé par « 1 200 » (200 × 6, production d'un semestre prise pour l'année) — options 200 / 2 400 / 1 440 / 1 200, distinctes.
- Q7 redonne « charges fixes 12 000 D par mois » (clé de Q1, émise avant) : pas de fuite en avant.

### 11/09 — 2016-principale ex2 (Meubles Plast)
Sondage image : p. 2/7 (7 500 kg / 15 000 D / 1 500 tables ; 7 800 kg / 15 444 D) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 444 déf. | b | OK |
| 2 | 600 déf. (2 D/kg) | a | OK |
| 3 | −156 fav. (1,98 D/kg) | c | OK |
| 4 | 10,296 | d | OK |
| 5 | la surconsommation l'emporte | a | OK |

- **MAJOR (fuite en avant, Q1 → Q2)** : l'explication de Q1 (première émise, toutes d2) dit « prendre l'écart sur quantité (600 D) pour l'écart global » : c'est la clé de Q2. Correctif le plus sûr (aucune étiquette ni option à changer) : réordonner le fichier en Q2, Q3, Q1, Q4, Q5 (toutes d2, l'ordre stable reproduit ce nouvel ordre) ; Q2 et Q3 ne dépendent pas de Q1. À défaut, retirer « ou prendre l'écart sur quantité (600 D) pour l'écart global » et remplacer l'option « 600, défavorable » de Q1 par « 15 444, défavorable » (coût réel pris pour l'écart) — moins bon.
- Q5 redonne 444 / −156 / +600 (clés de Q1-Q3), émise en dernier : pas de fuite en avant.
- Mission très proche du chapitre (gabarit écart matière à deux nombres), mais données du sujet : pas de doublon avec 01-04 ; l'interprétation (Q5) est le miroir de 11/06 Q7 (là l'économie de prix l'emporte, ici la surconsommation) : acceptable.

## Chapitre 12 — lot économique

### 12/05 — 2010-controle ex1 (Royal marbre)
Sondage image : p. 4/4, Annexe I (1 lot 600 000 / 300 000 ; 2 lots lancement 6 000 ; 3 lots 200 000 / 100 000 / 9 000 / 18 000 ; 5 lots 120 000) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 3 000 | b | OK |
| 2 | 9 % | a | OK |
| 3 | 18 750 (75 000 × 9 % + 12 000) | c | OK |
| 4 | N* = √(54 000 ÷ 6 000) = 3 | d | OK |
| 5 | 18 000 | c | OK |

- Aucun défaut bloquant ni majeur. La case « coût global 18 000 » de la ligne 3 lots a été retirée des énoncés : bien vu (elle aurait donné Q5).
- **Point signalé (« 12/05 Q5 redonne une valeur intermédiaire »)** : Q5 n'apporte rien de plus que l'énoncé commun ; elle ne livre aucune clé. L'explication de Q3 (d2) redonne 3 000 D et 9 % (clés de Q1 et Q2, émises avant) : pas de fuite en avant. RAS.
- **MINOR (Q5)** : l'énoncé donne déjà le coût de possession à 3 lots (9 000) et le coût de lancement unitaire se lit (6 000 ÷ 2) ; avec N* = 3, la question se réduit à 9 000 + 9 000. C'est le sujet ; acceptable en d3 parce qu'il faut d'abord trouver N*.

### 12/06 — 2015-controle ex5 = Dossier 3 (TUNIMEUBLES)
Sondage image : p. 3/6 (72 000 kg à 2 D ; 240 D ; 0,240 D/kg ; délai 8 j ; sécurité 7 j ; remise 3 % dès 18 000 kg) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 1 400 | d | OK |
| 2 | 1 600 (défini dans l'énoncé) | c | OK |
| 3 | 6 | b | OK |
| 4 | 12 000 | a | OK |
| 5 | 146 880 | c | OK |
| 6 | 142 800 (139 680 + 960 + 2 160) | d | OK |
| 7 | 4 080 en faveur de la remise | b | OK |

- **Point signalé par l'auteur (stock minimum) — tranché : clé juste.** Le cours du chapitre 07 (`07-gestion-previsionnelle-stocks/cours.md` l. 28-30 et résumé) définit le stock minimum comme la consommation pendant le délai et le stock d'alerte comme minimum + sécurité. Le sujet demande séparément b) sécurité, c) minimum : il suit la même nomenclature (sinon c) répéterait b) ou demanderait le stock d'alerte sous son nom). L'énoncé de Q2 glose la notion ; 1 600 est unique, 3 000 (stock d'alerte) reste un distracteur nommé. RAS.
- **MAJOR (Q7, vote sur les options)** : options « 4 320 avec / 4 080 avec / 240 sans / 4 080 sans » : la valeur 4 080 paraît deux fois et « avec remise » deux fois, leur croisement donne la clé sans calcul. Correctif (plan 2 × 2, chaque valeur et chaque sens deux fois) : remplacer a) « 4 320 D en faveur de l'offre avec remise » par « 240 D en faveur de l'offre avec remise » (option à deux erreurs, sans étiquette). Options finales : 4 080 avec (clé) / 4 080 sans / 240 sans / 240 avec. Retirer de l'explication le membre « ne compter que la remise (4 320 D) ».
- **MINOR (Q1, distracteur)** : « 14 000 » (72 000 ÷ 36) suppose une erreur de virgule peu crédible. Correctif : « 1 800 » (9 jours = délai + 1, ou 72 000 ÷ 40) n'est pas mieux ; proposer « 3 000 » (sécurité + délai, soit le stock d'alerte pris pour le stock de sécurité). Options 1 600 / 2 800 / 3 000 / 1 400, distinctes, clé non la plus longue.
- Le « (soit 12 % du prix d'achat) » ajouté aux énoncés est exact (0,24 ÷ 2) et nécessaire pour la formule du cours en Q × cu × i : bon ajout.

### 12/07 — 2017-principale ex1 (choix de fournisseurs, panneaux MDF)
Sondage image : p. 1/8, tableau des deux fournisseurs (180/100 ; 95/100 ; 200/121,875 ; 12/13 ; 7/8 j ; 65/75 j) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | N*₂ = √(1 200 × 13 ÷ 243,75) = 8 | b | OK |
| 2 | q*₁ = 200 | c | OK |
| 3 | les deux respectent (200 ≥ 180 ; 150 ≥ 100) | d | OK |
| 4 | 116 400 | a | OK |
| 5 | 121 950 | b | OK |
| 6 | fournisseur 1 | d | OK |

- **MINOR (Q6, option qui nie une prémisse)** : c) « Aucun des deux : leurs délais de livraison dépassent l'exigence d'une livraison sous 10 jours » contredit l'énoncé, qui donne 7 et 8 jours. Correctif : « Aucun des deux : un crédit de 65 ou 75 jours dépasse le paiement à 30 jours fin de mois exigé » (lecture à l'envers de « au minimum », erreur réelle d'élève).
- **MINOR (notion)** : la formule de Wilson avec un coût de possession par unité (√(Q × p ÷ 2CL)) n'est pas écrite au cours (qui donne Q × cu × i), mais elle s'en déduit (i = p ÷ cu) et l'explication de Q1 le dit. Acceptable ; pour l'autonomie, on peut ajouter à l'énoncé commun « (la possession par panneau équivaut à cu × i) ».
- L'explication de Q2 (d2) mentionne q*₂ = 150 et N*₂ = 8 : Q1 (clé 8) est émise avant ; 150 n'est la clé d'aucune question (Q3 demande une conclusion) : pas de fuite.

### 12/08 — 2019-principale ex1 (INFAC)
Sondage image : p. 1/10, tableau 2018/2019 (2 250 / 4 500 ; 10,320 / 8,050 ; 180 / 225 D par commande) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 12 | a | OK |
| 2 | 10,400 | c | OK |
| 3 | √(28 080 ÷ 195) = 12 | b | OK |
| 4 | égaux | d | OK |
| 5 | 8,100 | a | OK |
| 6 | 221 107,50 | b | OK |
| 7 | économie 62 032,50 (283 140 − 221 107,5) | c | OK |

- **MINOR (Q4, option qui nie une prémisse)** : c) « la formule de Wilson ne s'applique pas à une consommation régulière » contredit l'énoncé et le cours, s'écarte à vue. Correctif : « Le nombre réel est inférieur de moitié : l'entreprise devrait passer 24 commandes par an » (N* sans racine prise sur 576, erreur du facteur 2 déjà étiquetée en Q3).
- **MINOR (Q1, distracteur)** : « 0,08 » (rapport inversé) n'est pas un nombre de commandes plausible. Correctif : « 18 » (27 000 ÷ 1 500, en lisant le lot de 2019 divisé par 3) n'a pas d'appui ; préférer « 13 » (12 commandes + 1 pour le stock initial)… à défaut, garder : défaut cosmétique.
- Les énoncés de Q3, Q6, Q7 redonnent 280 800 D et 218 700 D (donc 10,400 et 8,100, clés de Q2 et Q5). Le sujet officiel les donne lui-même (« vérifiez que… ») ; Q3 et Q6 sont émises après Q2 et Q5 : pas de fuite en avant.
- Gabarit voisin de 12/06 (offre de remise contre Wilson, coût global) : les données et la difficulté propre (transport par commande intégré au coût unitaire, constat N réel = N*) diffèrent ; pas un doublon.

## Chapitre 13 — étude de marché

Notions absentes de TOUS les cours 01-15 (vérifié par recherche) : taux d'évolution / d'accroissement, coût pour mille, écarts sur chiffre d'affaires (écart sur prix / sur quantité vendue), coefficient multiplicateur. Elles doivent être données dans chaque énoncé qui les emploie. Présentes : marge de sécurité, seuil, point mort (ch. 09), unité d'œuvre (ch. 08), taux de marge / de marque, TVA (ch. 13-14), cycle de vie, segmentation, méthode des scores (ch. 14).

### 13/05 — 2009-principale ex3 = Dossier 1 (pâte « Pâte d'or »)
Sondage image : p. 5, Annexe II (prix psychologique, 10 lignes) et Annexe III (390 000 / 400 000 / 375 000 ; 0,680 / 0,730 / 0,780 ; 187 500 ; 40 000) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | long (grossistes) + court (grandes surfaces) | a | OK |
| 2 | 0,600 | d | OK |
| 3 | 0,750 | b | OK |
| 4 | 60 000 | c | OK |
| 5 | 0,850 (84 acheteurs) | d | OK |
| 6 | 0,730 | b | OK |
| 7 | 21,67 %, non atteint | a | OK |
| 8 | 30 200 | c | OK |
| 9 | 181 071 | b | OK |
| 10 | niveau 3 (résultats 30 200 / 52 000 / 65 000 ; MS ≈ 114 088 / 165 043 / 181 071) | d | OK |

- **Point signalé (13/05 Q7 redonne des valeurs)** : Q6 redonne 0,850 (clé de Q5), Q7 redonne 0,600 (clé de Q2) et 0,730 (clé de Q6) ; Q6 et Q7 sont toutes d2 et écrites APRÈS Q2, Q5, Q6 : l'ordre stable les émet après. Pas de fuite en avant. RAS.
- **MAJOR (étage)** : fichier en d4/challenge, huit questions d2 sur dix, deux d3 seulement (Q9 marge de sécurité avec le seuil donné, Q10 choix). Rien n'y est de niveau défi. Correctif : `difficulty` 3, `mode` boss, `xpReward` 120, `rewardCoins` 30.
- **MINOR (Q10, option fausse sur une donnée lisible)** : a) « Le niveau 3, car il fait vendre le plus grand nombre de sachets » est contredit par l'énoncé (375 000 < 400 000) : option à deux erreurs, sans étiquette, acceptable, mais elle s'écarte à vue. Correctif possible : « Le niveau 3, car il a le prix de vente le plus élevé des trois niveaux » (vrai fait, mauvais critère).
- **MINOR (Q9, distracteur)** : « 149 642 » (dinars − sachets) n'est guère tentant. Correctif : « 232 142 » (marge de sécurité en quantité 375 000 − 142 858, donnée en sachets prise pour des dinars).
- Q1 ajoute « grossistes, qui revendent à des détaillants » (absent du sujet) : ajout nécessaire pour trancher « long », sans défaut.

### 13/06 — 2010-principale ex3 = Dossier 1 (Sarra Plast)
Sondage image : p. 2/6, tableau des CA 2007-2009 (2 000 000 / 2 300 000 / 2 760 000 ; 6 000 000 / 6 600 000 / 7 600 000) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 10 360 000 | d | OK |
| 2 | 26,64 % | b | OK |
| 3 | 20 % (formule donnée) | a | OK |
| 4 | plus vite que le secteur, gagne des parts (25 % → 25,84 % → 26,64 %) | c | OK |
| 5 | croissance | a | OK |

- **MINOR (Q5, notion et lecture directe)** : la définition donnée dans l'énoncé caractérise la croissance par un « taux d'accroissement qui augmente », notion absente des cours (ch. 13-14) et non définie dans Q5 (elle ne l'est que dans Q3). La clé reste atteignable (les trois autres phases sont contredites par des ventes en hausse), donc pas de clé fausse, mais d) « les ventes reculent chaque année » nie les données. Correctifs : dans Q5, remplacer « taux d'accroissement qui augmente » par « hausse de plus en plus forte d'une année sur l'autre » ; remplacer d) par « La maturité : l'entreprise détient déjà plus du quart du marché » (confusion niveau / rythme, étiquetable).
- Le cycle de vie est enseigné au chapitre 14 (après le 13) : la définition donnée dans l'énoncé couvre le besoin. RAS.
- Gabarit proche de 13/10 et 13/12 (parts sur plusieurs années, taux d'évolution, entreprise contre secteur) : voir la note de doublon à 13/12.

### 13/07 — 2011-principale ex3 = Dossier 1 (analyse de la situation actuelle)
Sondage image : p. 6/7, Annexe 3 pivotée (CA 1 600 000 / 1 800 000 ; coût de revient 2010 1 600 000 ; résultats 260 000 / 330 000 ; secteur 7 400 000 / 8 500 000 / 10 000 000) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 700 000 | d | OK |
| 2 | 20 % (400 000 ÷ 2 000 000) | c | OK |
| 3 | 20 % | b | OK |
| 4 | 11,11 % (formule donnée) | a | OK |
| 5 | 17,65 % (formule donnée) | b | OK |
| 6 | elle recule (21,62 → 21,18 → 20 %) | a | OK |
| 7 | réduire d'abord les charges variables de production | c | OK |

- **MAJOR (fuite en avant, Q1 → Q2)** : l'explication de Q1 (d2, émise avant Q2) écrit « donner le résultat final (400 000 D), qui s'obtient en retranchant encore les charges fixes de 300 000 D » : Q2 se réduit alors à 400 000 ÷ 2 000 000. Correctif : remplacer ce membre par « ou retrancher aussi les charges fixes, ce qui donne le résultat et non la marge sur coût variable » (le nombre disparaît ; l'option 400 000 reste étiquetée).
- **MINOR (Q7, distracteurs absurdes)** : a) « Réduire son chiffre d'affaires pour réduire ses charges, ce qui maintiendrait automatiquement la marge » et b) « Augmenter ses charges fixes de publicité… qui améliorent la marge » ne tentent pas un élève de terminale. Correctifs : a) « Réduire d'abord les charges variables de distribution, car elles suivent les quantités vendues » (vrai levier mais pas le premier poste : 200 000 contre 1 100 000) ; b) « Augmenter les quantités vendues sans toucher aux coûts : la baisse de prix se compense d'elle-même » (erreur fréquente : volume contre marge unitaire). Vérifier ensuite que c) n'est pas la plus longue.
- **Taux d'évolution** : formule donnée dans Q4 et Q5, les deux questions qui la calculent ; Q6 se résout par les parts de marché (cours). Conforme.
- Q4 « taux d'évolution en 2010 » : la formule donnée dit « valeur initiale » sans préciser l'année de base ; écrire « en 2010 par rapport à 2009 » (l'option 25 % = base 2008 devient alors sans ambiguïté un distracteur). MINOR.

### 13/08 — 2011-controle ex2 (segmentation, pantalons)
Sondage image : p. 2/6, tableau de l'enquête (600/200/400/320/1 520 ; 200/40/160/80/480 ; totaux) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | connaître la demande par sexe, âge, lieu | b | OK |
| 2 | sexe et âge (démographiques), lieu (géographique) | c | OK |
| 3 | 76 % | a | OK |
| 4 | hommes − 30 ans centre-ville, 30 % | d | OK |
| 5 | tout produit décline | a | OK |

- **MAJOR (fuite en avant, Q3 → Q4)** : l'explication de Q3 (d2, émise avant Q4) dit « celle d'un seul segment (600 ÷ 2 000 = 30 %) » : c'est le segment et le pourcentage clés de Q4. Correctif : remplacer dans Q3 l'option « 30 % » par « 36 % » et le membre d'explication par « celle des femmes du centre-ville ((400 + 320) ÷ 2 000 = 36 %) ». Options finales 76 / 24 / 40 / 36 %, distinctes.
- **MAJOR (placement : notions enseignées au chapitre suivant)** : la segmentation, le ciblage et le cycle de vie sont enseignés au chapitre 14 (`14-provocation-des-ventes/cours.md`, § « La segmentation et le ciblage », § « Le cycle de vie »), pas au 13 ni avant. Q2 donne les familles de critères dans l'énoncé (bien), mais Q5 s'appuie sur le cycle de vie (« tout produit finit par atteindre son déclin ») sans le donner. Correctif préféré : déplacer la mission en `14-provocation-des-ventes` (renuméroter) ; à défaut, ajouter à Q5 : « Un produit suit un cycle de vie : lancement, croissance, maturité, déclin. »
- **MINOR (Q2, clé la plus courte)** : c) est nettement plus courte que les trois autres. Correctif : « Le sexe et l'âge, deux critères démographiques, et le lieu du magasin (centre-ville ou banlieue), critère géographique » (vérifier qu'elle ne devient pas la plus longue : a) 105 car., b) 107, d) 100 ; la nouvelle c) fait ~110 : raccourcir en « Le sexe et l'âge, critères démographiques, et le lieu du magasin, centre-ville ou banlieue, critère géographique » ~103 car.).
- **MINOR (Q5, distracteurs absurdes)** : b) « ne permet jamais de dégager de bénéfice », c) « la segmentation interdit de s'adresser à un seul segment », d) « le coût variable unitaire augmente automatiquement » ne tentent pas. Correctif : b) « Parce qu'un seul modèle ne touche qu'un segment : le chiffre d'affaires reste plafonné par la taille de ce segment » est vrai aussi → à éviter ; préférer b) « Parce qu'un seul produit oblige à vendre au prix le plus bas du marché », c) « Parce que le segment le plus nombreux est toujours saturé par la concurrence », d) garder.

### 13/09 — 2011-controle ex3 = Dossier 1 (La délicieuse, prix psychologique)
Sondage image : p. 5/6, Annexe 1 (10 prix, colonnes B et D, G = 168 à 4,720) : fidèle ; totaux 400/400 contrôlés.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 4,720 (168 acheteurs) | b | OK |
| 2 | 4,000 | c | OK |
| 3 | 1,000 D et 25 % | d | OK |
| 4 | 50 000 | a | OK |
| 5 | 150 000 | d | OK |
| 6 | 21 000 | b | OK |

- **MAJOR (fuite en avant, Q4 → Q5)** : Q4 et Q5 sont toutes deux d3, Q4 émise d'abord ; son explication finit par « ou donner le seuil en valeur (50 000 × 3 = 150 000 D) » : clé de Q5. Correctif : remplacer dans Q4 l'option « 150 000 » par « 29 167 » (70 000 ÷ (4 − 1,6), marge calculée sur le prix hors TVA payé par le consommateur au lieu du prix facturé de 3 D) et le membre d'explication par « ou calculer la marge avec le prix hors TVA du consommateur (70 000 ÷ (4 − 1,6) ≈ 29 167) ». Options 50 000 / 43 750 / 23 334 / 29 167, distinctes, clé non la plus longue.
- **MINOR (Q3, étiquette d'option)** : « 1,720 D et 57,33 % » est l'option à deux erreurs ; l'explication la commente comme « cumuler les deux erreurs » : elle doit rester sans étiquette (vérifier le `misconceptionTag` s'il existe).
- Doublon de gabarit partiel avec 13/05 (prix psychologique puis prix aux distributeurs) : la conversion TTC → HT et le taux de marque du distributeur distinguent les deux missions. Acceptable.

### 13/10 — 2013-controle ex4 = Dossier 2 (parures de lit, couettes)
Sondage image : p. 6/7, Annexe 4 pivotée (ventes parures 988 000 / 832 000 / 728 000 ; couettes 3 031 000 / 3 208 000 / 3 360 000 ; CA 5 000 000 / 4 995 400 / 5 001 500 ; secteur 50 / 52 / 53 M) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 14,56 % | a | OK |
| 2 | −12,50 % (formule donnée) | d | OK |
| 3 | 4,74 % (formule donnée) | b | OK |
| 4 | 9,44 % | c | OK |
| 5 | CA stagne, part recule (10 → 9,61 → 9,44 %) | a | OK |
| 6 | soutenir les couettes, relancer les parures | d | OK |

- **MINOR (Q6, appariement de mots)** : l'énoncé pose « celles de couettes progressent plus vite que le secteur » et seule la clé reprend « qui progressent plus vite que le marché » ; a) « Abandonner les couettes » et b) « Ne rien changer » s'écartent à vue. Correctif : retirer de l'énoncé la phrase « Les ventes de parures de lit reculent chaque année, tandis que celles de couettes progressent plus vite que le secteur. » (la question devient un vrai d3 : comparer 4,74 % à 1,92 %), et remplacer b) par « Concentrer la publicité sur les parures de lit, seul produit dont les ventes reculent, et laisser les couettes en l'état » (demi-vérité tentante).
- Taux d'évolution : formule donnée dans Q2 et Q3, les seules qui la calculent ; Q5 se juge par les parts (cours). Conforme.

### 13/11 — 2015-principale ex3 = Dossier 1 (chocolat, segments)
Sondage image : p. 7/8, Annexes 1 et 2 (parts 2013 12,50 / 11,11 / 12,50 % ; taux secteur 2,50 / 3,26 / −4,58 / 17,33 % ; TTC 7 257 000 et 1 711 000 ; HTVA 7 700 000 ; rentabilité 9,20 % et 6,80 % ; résultats 962 500 et 98 600 ; coût de revient 5 584 200) : fidèle. Contrôle de cohérence : les parts et taux imprimés se retrouvent avec « marché = entreprise + concurrents » (6 ÷ 48 = 12,5 % ; 1,2 ÷ 1,17 − 1 …), comme le pose l'énoncé.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 11,05 % | d | OK |
| 2 | −3,33 % (formule donnée) | a | OK |
| 3 | 6 150 000 | c | OK (mais clé visible ailleurs) |
| 4 | 565 800 | b | OK |
| 5 | 12,50 % | c | OK |
| 6 | 1 351 400 | a | OK |
| 7 | 10,63 % (1 626 900 ÷ 15 300 000) | b | OK |
| 8 | cacao (12,50 → 12,66 %) | d | OK |

- **MAJOR (clé livrée par d'autres énoncés, Q3)** : Q3 demande le CA hors TVA de la confiserie à partir de 7 257 000 D TTC ; or Q1, Q2 et Q8 (Q1 et Q2 émises avant Q3) listent « Confiserie : 2014, 6 150 000 » : l'élève reconnaît la clé parmi les options sans calcul. Correctif : faire porter Q3 sur la case (A) du sujet, le TTC de la tablette : « Le chiffre d'affaires hors TVA de la tablette de chocolat est de 7 700 000 D, avec une TVA de 18 %. Quel est son chiffre d'affaires TTC, en D ? » ; clé « 9 086 000 » ; distracteurs « 6 525 424 » (diviser par 1,18 au lieu de multiplier), « 9 240 000 » (ajouter 20 % au lieu de 18 %… préférer) → « 1 386 000 » (la TVA seule, 7 700 000 × 0,18), « 7 718 000 » (ajouter 18 000 D). Options distinctes ; la clé n'est pas la plus longue. Vérifier qu'aucun autre énoncé ne contient 9 086 000 : l'explication de Q5 le cite (« chiffre d'affaires TTC de 9 086 000 D ») mais Q5 est émise après Q3 ; garder.
- **MAJOR (Q8, énoncé qui ne se lit pas seul)** : « Sur ce segment, les ventes du secteur reculent de 4,58 % en 2014 » : « ce segment » n'a pas d'antécédent dans Q8 (phrase reprise de Q2). Correctif : « Sur le cacao en poudre sucré, les ventes du secteur reculent de 4,58 % en 2014. »
- **MINOR (Q8, option qui nie les données)** : c) « le chiffre d'affaires de l'entreprise recule dans tous les segments » est contredit par l'énoncé (confiserie et tablette progressent). Correctif : « Aucun segment : sur chacun, les ventes de l'entreprise progressent moins vite que celles du secteur, ou reculent » (faux pour la confiserie, à égalité, et le cacao).
- **MINOR (notion)** : le « taux de rentabilité » (résultat ÷ CA HT) n'est dans aucun cours ; Q5 le définit, Q7 l'utilise sans le définir mais en donnant les trois taux et leurs bases, ce qui suffit à le lire. Pour l'autonomie, ajouter à Q7 « (résultat ÷ chiffre d'affaires hors TVA) ».
- Q7 redonne 565 800 et 12,50 % (clés de Q4 et Q5, émises avant) : pas de fuite en avant.

### 13/12 — 2016-controle ex3 = Dossier 1 (COSMETICA)
Sondage image : p. 2/6, tableau 2013-2015 (secteur 9 250 000 / 10 625 000 / 12 500 000 ; CA 2 000 000 / 2 250 000 / 2 500 000 ; taux par segment 13 / 11,25 ; 13 / 9,3 ; 12 / 11 %) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | baisse de 1,62 point (21,62 → 20 %) | d | OK |
| 2 | 2 702 703 | b | OK |
| 3 | soins de la peau, −3,7 points | c | OK |
| 4 | 6,54 points en défaveur (11,11 % contre 17,65 %) | a | OK |
| 5 | relancer d'abord les soins de la peau | c | OK |

- **MAJOR (Q4, notion non donnée)** : Q4 exige deux taux d'évolution du chiffre d'affaires ; la notion n'est dans aucun cours et l'énoncé de Q4 ne la définit pas (aucune question de cette mission ne la définit d'ailleurs). Correctif : ajouter à l'énoncé de Q4 « Le taux d'évolution se calcule par (valeur de l'année − valeur de l'année précédente) ÷ valeur de l'année précédente. »
- **MAJOR (vote terme à terme, Q1 et Q4)** : Q1 — « baisse » paraît 3 fois, « 1,62 » 3 fois, « point(s) » 3 fois : le croisement donne la clé. Correctif (plan 2 × 2, une seule dimension d'unité) : options « Une baisse de 1,62 point » (clé), « Une hausse de 1,62 point » (sens), « Une baisse de 1,18 point » (période 2014-2015 au lieu de 2013-2015 : 21,18 → 20), « Une hausse de 1,18 point » (deux erreurs, muette). Ne PAS utiliser « une baisse de 7,50 % » : la baisse relative de la part (1,62 ÷ 21,62) vaut bien 7,5 %, ce serait une seconde bonne réponse. Q4 — « 6,54 » deux fois, « en défaveur » trois fois : remplacer c) « 7,65 points en défaveur » par « 5,00 points en faveur de la société » ; options : 6,54 défaveur (clé) / 6,54 faveur / 5,00 défaveur / 5,00 faveur (muette).
- **MINOR (Q3, étage et lecture directe)** : chaque option porte déjà la perte calculée de son segment ; il suffit de prendre le plus grand nombre. Ce n'est pas un d3 : passer en d2, ou retirer les valeurs des options (« Les soins de la peau » / « Les crèmes solaires » / « Les colorations » / « Aucun : les trois ralentissent autant »).
- **MINOR (Q5, distracteurs faibles)** : a) « concentrer toute l'activité sur les seules crèmes solaires » et b) « Ne rien changer… la part va remonter d'elle-même » ne tentent pas. Correctif b) « Baisser les prix de toute la gamme, puisque le secteur croît plus vite que la société » (réponse réflexe, sans diagnostic par segment).
- **MINOR (étage du fichier)** : fichier d2/practice alors que quatre questions sur cinq sont marquées d3. Aligner : soit le fichier en d3/boss, soit les questions en d2 (préférable, vu leur contenu après correctifs).
- **Note de doublon (13/06, 13/07, 13/10, 13/12)** : quatre missions partagent le gabarit « parts de marché sur trois ans, taux d'évolution, comparaison au secteur, recommandation ». Chacune garde un élément propre (13/06 CA du secteur et cycle de vie ; 13/07 résultat différentiel ; 13/10 parts par produit ; 13/12 variation en points, CA nécessaire pour garder la part, segments). Pas un doublon au sens strict ; à surveiller si d'autres annales du même type s'ajoutent au chapitre.

## Chapitre 14 — provocation des ventes

### 14/05 — 2010-controle ex6 = Dossier 4 (supports publicitaires)
Sondage image : p. 3/4 (TV 20 j × 30 s à 400 D les 30 s ; radios 40 j, 5 fois/j, 100 D par jour ; affichage 100 panneaux × 40 j × 2 D ; conception 3 000 D) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 8 000 | b | OK |
| 2 | 4 000 (tarif « par jour ») | a | OK |
| 3 | 8 000 | c | OK |
| 4 | 23 000 | d | OK |
| 5 | charge fixe, le seuil monte | c | OK |

- **Point signalé (14/05 Q4)** : Q4 ne redonne aucune valeur intermédiaire ; c'est Q5 qui redonne 23 000 D (clé de Q4), émise après. Pas de fuite. RAS.
- **MINOR (Q5, clé la plus courte)** : c) « Elle s'ajoute aux charges fixes, ce qui relève le seuil de rentabilité » est nettement plus courte que les trois autres. Correctif : « Elle s'ajoute aux charges fixes de la période, ce qui relève le seuil de rentabilité à atteindre ».
- **MINOR (Q2, distracteur)** : « 200 » est un nombre de diffusions, pas un coût : s'écarte à vue. Correctif : « 2 000 » (20 jours au lieu de 40, confusion avec la durée de la télévision).
- Gabarit « coût de chaque support puis budget » partagé avec 14/13 et 14/16 : voir la note de doublon à 14/16.

### 14/06 — 2012-principale ex4 = Dossier 2 (Tunisie Aluminium, politique de prix)
Sondage image : p. 6/6, Annexe 3 (1 200 000 / 108 000 ; 1 210 000 / 726 000 / 360 000 ; 1 190 000 / 699 000 / 360 000) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 484 000 | d | OK |
| 2 | 131 000 | b | OK |
| 3 | 900 000 | a | OK |
| 4 | 872 505 | c | OK |
| 5 | 317 495 | a | OK |
| 6 | niveau 2 (131 000 > 124 000 ; MS 317 495 > 310 000) | d | OK |

- **MINOR (fuite partielle, Q1 → Q3)** : l'explication de Q1 (d2) ajoute « soit 40 % du chiffre d'affaires » ; Q3 (d3) se réduit alors à 360 000 ÷ 0,4. Correctif : supprimer « , soit 40 % du chiffre d'affaires ».
- Q5 redonne 872 505 (clé de Q4) : Q4 et Q5 sont d3, Q4 écrite avant : pas de fuite en avant.
- **MINOR (Q6, distracteur absurde)** : b) « il fait baisser le chiffre d'affaires, donc les charges de l'entreprise » ne tente pas. Correctif : « Garder la situation actuelle : un chiffre d'affaires de 1 200 000 D vaut mieux qu'une baisse à 1 190 000 D » (lecture par le CA seul). Garder alors l'équilibre 2 × 2 des niveaux n'est plus possible ; accepter.
- Gabarit voisin de 13/05 Q8-Q10 (choix d'un niveau de prix par résultat et marge de sécurité, même formule d'option « il donne le meilleur résultat et la plus large marge de sécurité ») : notions identiques mais données et chapitres d'ancrage différents (13/05 part d'un prix psychologique) ; acceptable, à ne pas multiplier.


### 14/07 — `07-examen-2012-controle-ex3-ventes-couts-alignement-prix-climatiseurs.json` (Bac 2012 contrôle, 2ᵉ partie, dossier 1)

Re-résolution aveugle (python) : Q1 1 500 vs 1 420 (c) ✓ · Q2 800/13 000 = 6,15 % (d) ✓ · Q3 (a) ✓ · Q4 1 150 (b) ✓ · Q5 634 + 500 520/800 = 1 259,65 (c) ✓ · Q6 866 (b) ✓ · Q7 500 520/866 = 577,97 → 578 (d) ✓ · Q8 1 000 × 786 − 500 520 = 285 480 (a) ✓ · Q9 93 200 (b) ✓ · Q10 (d) ✓ **sous réserve de la prémisse +25 %**. 10 clés conformes.
Image : `render/2012-controle-2.png` (tableau « Ventes annuelles » 960 / 1 440 000 ; 800 / 1 200 000 ; 11 040 / 15 676 800 ; 12 200 / 17 324 000) — fidèle à la transcription et à la mission. Note de source : le sujet lui-même est incohérent (516 D × 800 = 412 800 ≠ 500 520 D de charges fixes annuelles) ; la mission hérite de cette incohérence.

- **BLOCKER — Q5** : l'énoncé donne à la fois « 516 D de charges fixes par unité » et « charges fixes annuelles 500 520 D » pour les mêmes 800 unités (516 × 800 = 412 800). L'option a) 1 150,00 (= 634 + 516) est défendable par un élève qui prend la charge fixe unitaire donnée : deux bonnes réponses. Correctif : remplacer l'option a) « 1 150,00 » par « 1 775,65 » (double compte 1 150 + 625,65) et ajouter à l'énoncé « (les 516 D par unité sont calculés sur une activité normale de 970 unités ; pour l'équilibre, retenez les charges fixes annuelles réelles de 500 520 D) ». Vérifié : 500 520/516 = 970 ; la clé 1 259,65 n'est pas la plus longue (1 775,65 de même longueur) ; aucune prémisse niée.
- **BLOCKER — Q10** : l'énoncé omet la prémisse « l'alignement permettrait d'augmenter les quantités vendues de 25 % » (présente en Q8 et Q9). Tel qu'écrit (quantités inchangées), le résultat devient 800 × 786 − 500 520 = 128 280 < 192 280 : l'option a) « Non… son résultat baisse » est alors juste et la clé d) fausse. Correctif : insérer après « … inchangées. » la phrase « En 2012, l'alignement permettrait d'augmenter les quantités vendues de 25 % par rapport à 2011. » (texte de Q8).
- MAJOR — Q4-Q10 (énoncé commun) : même incohérence 516 × 800 ≠ 500 520 posée à l'élève sans explication ; Q4 n'est pas ambiguë (1 259,65 n'est pas proposé) mais l'incohérence se lit. Le correctif de Q5 (activité normale 970 unités) est à reporter dans l'énoncé commun de Q4 à Q10.
- MAJOR — étage : mission ⭐⭐⭐⭐ (d4) avec 7 questions d2 sur 10 et aucune d4 ; voir note transverse.
- MINOR — Q1 : vote terme à terme (« plus cher » ×2, « 1 500 contre 1 420 » ×2 dont la clé). Correctif : d) → « Elle vend moins cher que ses concurrents : 1 500 D contre 1 420 D » n'est pas défendable (niée par les chiffres) ; préférer d) « Elle vend plus cher que ses concurrents : 1 420 D contre 1 500 D » (double erreur silencieuse inversion des prix), laissant a)/c) en plan 2×2.
- Point auteur (Q8-Q10, valeurs reprises) : Q3 reprend 6,15 %/6,48 % (clé de Q2, d2 comme Q3 et émise avant : reprise arrière) ; Q9 et Q10 reprennent 192 280 (donnée, non une clé) ; l'explication de Q9 cite 285 480 (clé de Q8, d3 émise avant) ; aucune fuite en avant constatée. L'explication de Q8 cite 128 280, piège de Q9/Q10 et non une clé : OK.

### 14/08 — `08-examen-2013-principale-ex3-prix-psychologique-cout-de-production-gel-jasmin.json` (Bac 2013 principale, dossier 1)

Re-résolution : Q1 canal court (c) ✓ · Q2 500 − 305 = 195 (b) ✓ · Q3 max acheteurs 305 à 5,900 (a) ✓ · Q4 4 × 1,25 × 1,18 = 5,900 (d) ✓ · Q5 4 × 0,7 = 2,800 (c) ✓ · Q6 1,55 + 0,5 + 0,15 + 0,8 = 3,000 (b) ✓ · Q7 1/4 = 25 %, non atteint (d) ✓ · Q8 0,8/4 = 20 %, tout juste (a) ✓. 8 clés conformes.
Image : `render/2013-principale-5.png` (annexe 2, ligne non-acheteurs 500/305/205/195/235/340/490, acheteurs 0 … 265 … 0) — fidèle.

- MINOR — Q4 : la clé 5,900 est aussi la clé de Q3 (d2, émise avant). Ce n'est pas une fuite (Q4 ne dépend pas de Q3) et c'est le constat voulu par le sujet (« Que constatez-vous ? »), mais l'élève peut reconnaître la valeur. Correctif : compléter l'explication de Q4 par « Constat : le prix au consommateur coïncide avec le prix psychologique de 5,900 D, ce qui est favorable au lancement. » (rend la coïncidence pédagogique au lieu d'un indice).
- MINOR — Q8 : « taux de rentabilité » n'est enseigné qu'au ch22 ; l'énoncé le définit (résultat ÷ prix de vente HTVA) : conforme à la règle, rien à corriger. Noter que la convention retenue (rapport au prix de vente) est celle qui rend 20 % « tout juste » ; l'option b (25 %, rapport au coût de revient) est correctement neutralisée par la définition.
- MINOR — gabarit : prix psychologique (tableau non-acheteurs → acheteurs → maximum) déjà traité en 13/05 (Q1-Q3) ; contexte et chiffres différents, pas un doublon de tâche, mais deux missions à 3 questions identiques de forme. À garder (examens distincts), signaler seulement.

### 14/09 — `09-examen-2013-controle-ex1-canaux-distribution-methode-des-scores.json` (Bac 2013 contrôle, 1ʳᵉ partie, ex. 1)

Re-résolution : Q1 part de marché 8,4 (b) ✓ · Q2 canaux 2 et 3 à 6,5 (a) ✓ · Q3 181,65 (c) ✓ · Q4 183,79 (d) ✓ · Q5 212,98 > 183,79 > 181,65 → 2, 3, 1 (a) ✓. 5 clés conformes.
Image : `render/2013-controle-1.png` (tableau importance/notes des trois canaux) — fidèle.

- MINOR — Q4 : le distracteur « 147,30 » ne correspond à aucune erreur nommée (l'explication annonce « oublier le critère le plus lourd », qui donne 183,79 − 54,60 = 129,19). Correctif : remplacer c) « 147,30 » par « 129,19 ». Aussi, l'explication dit « 27,10 ne donne que la somme brute » alors que l'option a) est « 26,10 » : aligner (option a) → « 27,10 »).
- MINOR — titre ⭐⭐⭐ pour un `difficulty` 2 (14/08 : ⭐⭐⭐ = 3) : aligner le nombre d'étoiles du titre sur la difficulté déclarée (⭐⭐).
- RAS fuite : Q5 (d3) reprend 181,65 et 183,79, clés de Q3/Q4 (d2, émises avant) — reprise arrière. Pas de doublon avec 14/01-04 (14/03 Q4 parle de canal mais pas de méthode des scores).

### 14/10 — `10-examen-2014-controle-ex1-calculs-commerciaux-taux-de-marge-taux-de-marque.json` (Bac 2014 contrôle, ex. 1)

Re-résolution : Q1 3 000 × 0,8 = 2 400 (a) ✓ · Q2 2 400 × 1,24 = 2 976 (b) ✓ · Q3 576 (c) ✓ · Q4 576/2 976 = 19,35 % (d) ✓ · Q5 « Meubles modernes », 24 D (c) ✓. 5 clés conformes.
Image : `render/2014-controle-1.png` (énoncé ex. 1 : 20 %, 3 000 D, 24 % du prix d'achat, NB hors taxes) — fidèle.

- MINOR — titre ⭐⭐⭐ pour `difficulty` 2 (voir note transverse).
- MINOR — gabarit : « taux de marque à partir d'un prix d'achat et d'un prix de vente » est déjà la tâche de 14/01 Q4 et 14/04 Q3 ; ici la tâche est enchaînée (prix d'achat retrouvé par le taux de marque d'un autre commerçant), donc différente : à garder.
- RAS fuite : les explications de Q2-Q5 reprennent 2 400 / 2 976 / 576 dans l'ordre d'émission (reprise arrière seulement). Q5 : pas de vote (24 ×2, chaque commerçant ×2).

### 14/11 — `11-examen-2014-controle-ex4-unites-oeuvre-prix-de-vente-prix-psychologique-eaux-aromatisees.json` (Bac 2014 contrôle, dossier 2)

Re-résolution : Q1 52 000/2 600 000 = 0,0200 (d) ✓ · Q2 0,0400 (b) ✓ · Q3 0,230 + 0,060 = 0,290 (c) ✓ · Q4 0,300 (a) ✓ · Q5 0,390 (c) ✓ · Q6 cumuls 200 + 70 = 270 → 130 (b) ✓ · Q7 acheteurs 0/75/120/147/130/80/0 → 0,590 (d) ✓ · Q8 0,500 (a) ✓ · Q9 0,500 − 0,390 = 0,110 (b) ✓. 9 clés conformes.
Image : `render/2014-controle-7.png` (annexe 2 : B = 0/25/45/53/77/90/110, D = 100/90/80/60/40/30/0, totaux 400) — fidèle ; annexe B (tableau Réservoirs/Embouteillage) conforme à la transcription.

- MAJOR — fuite en avant Q3 → Q4 : l'explication de Q3 (d3, émise avant Q4) dit « ajouter les frais de distribution, ce qui donne le coût de revient (0,300) » : c'est la clé de Q4. Correctif : remplacer ce passage par « ou ajouter les frais de distribution, qui n'entrent pas dans le coût de production ».
- MAJOR — étage : mission ⭐⭐⭐⭐ (d4) avec 2 d2 et 7 d3, aucune d4 (note transverse).
- Point auteur Q9 (valeurs reprises 0,390 / 0,300 / 0,590) : ce sont les clés de Q5, Q4 et Q7, toutes émises avant Q9 (dernière question d3) : reprise arrière, admise. RAS. Les explications de Q5, Q7, Q8 reprennent des clés antérieures seulement.
- MINOR — gabarit : prix psychologique par cumuls (Q6-Q7) recoupe 14/08 Q2-Q3 et 13/05 ; ici la méthode des cumuls est complète (différente) : à garder.

### 14/12 — `12-examen-2015-principale-ex4-cout-variable-seuil-rentabilite-creme-a-tartiner.json` (Bac 2015 principale, dossier 2)

Re-résolution : Q1 2,804 (d) ✓ · Q2 2,804 + 1,060 = 3,864 (a) ✓ · Q3 1,060 × 500 000 = 530 000 (c) ✓ · Q4 530 000/2,196 = 241 347,9 → 241 348 (b) ✓ · Q5 568 000 (a) ✓ · Q6 568 000/2 500 000 = 22,72 % (b) ✓. 6 clés conformes.
Image : `render/2015-principale-5.png` (annexe B : 2 D ; 0,100 ; 4 D/1 000 ; 0,900/0,500 ; 120 D/100 cartons ; 0,600/carton ; 0,070/0,050 ; 0,090 ; base 500 000 pots) — fidèle.

- **BLOCKER — Q6** : « une marge d'au moins 20 % de son chiffre d'affaires » ne dit pas quelle marge ; l'option c) « Oui : la marge sur coût variable représente 43,92 % du chiffre d'affaires » est alors exacte et conclut aussi « Oui » : deux réponses défendables. Correctif : écrire dans l'énoncé « La société vise une marge bénéficiaire (résultat) d'au moins 20 % de son chiffre d'affaires hors taxes. » La clé b) reste seule juste ; elle n'est pas la plus longue après correction (inchangée).
- MAJOR — fuite en avant Q1 → Q2 : l'explication de Q1 (d2, émise avant Q2 d2) dit « ou ajouter les coûts fixes (3,864 D) » : c'est la clé de Q2. Correctif : remplacer l'option c) de Q1 « 3,864 » par « 2,704 » et, dans l'explication, « ou ajouter les coûts fixes (3,864 D) » par « ou oublier le carton (2,704 D) ».
- Point auteur Q4-Q5 (2,804 et 530 000 repris dans l'énoncé) : clés de Q1 (d2) et Q3 (d3), émises avant Q4/Q5 ; Q6 reprend 568 000 (clé de Q5, émise avant). Reprises arrière : admises, RAS.
- MINOR — titre ⭐⭐⭐ / `difficulty` 3 cohérent ; la donnée « prix acceptable entre 5,900 et 8,260 D » du sujet n'est pas exploitée (question 2 rédactionnelle non transposée) : acceptable.

### 14/13 — `13-examen-2016-principale-ex5-communication-publicite-promotion-cuisines-equipees.json` (Bac 2016 principale, dossier 3)

Re-résolution : Q1 2 500 + 15 × 700 = 13 000 (a) ✓ · Q2 10 × 500 = 5 000 (d) ✓ · Q3 10 000 (b) ✓ · Q4 30 000 (c) ✓ · Q5 13 000/30 000 = 43,33 % (b) ✓. 5 clés conformes.
Image : `render/2016-principale-5.png` (dossier 3 : 2 500 D ; 15 jours × 30 s à 700 D ; séjour 500 D pour une famille, 10 familles ; 1 000 tee-shirts à 10 D ; facture 2 000 D) — fidèle.

- MINOR — Q1-Q5 (énoncé commun) : « un séjour d'une valeur de 500 D offert à 10 familles » se lit aussi « un seul séjour » (option a) de Q2, 500). Correctif : « un séjour d'une valeur de 500 D par famille, offert à chacune des 10 familles tirées au sort (le séjour couvre une famille de 5 personnes) ».
- MINOR — distracteurs peu plausibles : Q2 d) « ne retenir que 5 familles (2 500) » et Q5 d) « diviser par 3 supports (33,33 %) » ; proposer Q2 c) → « 7 000 » (5 000 + facture de l'agence, erreur symétrique de Q3 d) et Q5 d) → « 52,00 % » (13 000/25 000, total sans facture ni conception… ) ou garder, faible enjeu.
- MINOR — titre ⭐⭐⭐ pour `difficulty` 2 ; mission entièrement d2/d3 de calcul simple (la question 3 du sujet, impact sur la structure des charges, n'est pas transposée : on pourrait ajouter une question d3 « la campagne augmente les charges fixes de 30 000 D, donc le seuil de rentabilité »).
- RAS fuite (Q4/Q5 reprennent des clés antérieures). Pas de doublon avec 14/01-04 ni 14/05-12.

### 14/14 — `14-examen-2016-controle-ex4-suivi-animation-promotion-objectifs-realisations.json` (Bac 2016 contrôle, dossier 2)

Re-résolution : Q1 120 000/6 = 20 000 (b) ✓ · Q2 −30 000 défavorable (c) ✓ · Q3 −10 000 défavorable (d) ✓ · Q4 10 000/110 000 = +9,09 % (a) ✓ · Q5 2 000/18 000 = +11,11 % (c) ✓ · Q6 (a) ✓. 6 clés conformes.
Image : `render/2016-controle-3.png` (déjà confrontée : promotion 2014 CA 110 000 / marge 18 000 ; 2015 objectifs 150 000 / 30 000 ; réalisé 120 000, marge 1/6 ; −10 %) — fidèle.

- Notions hors cours (pourcentage d'évolution, écart en valeur) : définies dans CHAQUE question ✓ (conforme à la règle).
- MINOR — titre ⭐⭐⭐ pour `difficulty` 2.
- MINOR — la donnée « −10 % du prix habituel » n'est utilisée par aucune question : la garder (fidélité) ou l'exploiter en Q6 ; sans effet sur les clés.
- RAS fuite : l'explication de Q2 cite 10 000 (écart 2015-2014), étape et non clé de Q4 (9,09 %) ; Q3/Q5/Q6 reprennent 20 000 (clé de Q1, émise avant).

### 14/15 — `15-examen-2017-principale-ex3-ecarts-chiffre-affaires-revision-des-tarifs-fromages.json` (Bac 2017 principale, dossier 1)

Re-résolution : Q1 250 000 − 210 000 = +40 000 (d) ✓ · Q2 240 000 − 269 500 = −29 500 (a) ✓ · Q3 0,1 × 50 000 = +5 000 (c) ✓ · Q4 −5 000 × 12,9 = −64 500 (b) ✓ · Q5 agir sur les volumes (c) ✓ · Q6 min 7,608 < 9,5 → 3,648 × 27 000 = 98 496 (b) ✓ · Q7 min 15,6 > 15 → 3,6 × 120 000 = 432 000 (d) ✓ (voir BLOCKER) · Q8 4,43 × 70 000 = 310 100 (a) ✓ · Q9 840 596 vs 740 000 (d) ✓. 9 clés conformes à la convention du sujet.
Image : `render/2017-principale-8.png` (annexe 4 : concurrents 9,500/12,000/15,000 ; actuel 10/13/18 ; coût de revient 5,852/7,570/12,000 ; quantités 27 000/70 000/120 000) — fidèle ; annexe A conforme à la transcription.

- **BLOCKER — Q7 (et règle commune Q6-Q9)** : l'énoncé dit seulement qu'un prix « peut s'aligner sur celui des concurrents lorsque ce dernier est inférieur au prix actuel, sans que la marge soit inférieure à 30 % du coût de revient ». Pour la pâte molle (15 < 15,6), il ne dit pas quel prix retenir : garder le prix actuel de 18 D (option b, 720 000) est aussi défendable que le prix minimum 15,6 D (clé d, 432 000). Correctif (énoncé commun de Q6 à Q9) : ajouter « Si le prix des concurrents est inférieur au prix minimum (coût de revient majoré de 30 %), la société fixe son prix à ce prix minimum. » Puis l'explication de Q7 reste valable.
- Notions hors cours (écart sur CA, décomposition prix/quantité) : définies dans Q1-Q5 ✓. Q2 (écart sur résultat) : la définition générale « réel moins prévu » suffit avec le cours ch11 ✓.
- Point auteur Q9 (valeurs reprises 98 496 / 310 100 / 432 000) : clés de Q6-Q8, toutes émises avant Q9 : reprise arrière, admise ; Q5 reprend +5 000 / −64 500 (clés de Q3/Q4, émises avant) : admis. RAS fuite en avant.
- MAJOR — étage : mission ⭐⭐⭐⭐ (d4), 1 d2 + 8 d3, aucune d4 (note transverse).
- MINOR — Q6 d) « 3 648 » (résultat unitaire exprimé en millimes) détonne face à des montants en D. Correctif : libeller « 3,648 » (erreur réelle « s'arrêter au résultat unitaire », en D) ; l'explication reste juste en remplaçant « (3 648 en millimes) » par « (3,648 D) ».

### 14/16 — `16-examen-2017-principale-ex4-plan-de-communication-comparaison-de-journaux.json` (Bac 2017 principale, dossier 2)

Re-résolution : Q1 trois remises (c) ✓ · Q2 15 000 × 0,92 = 13 800 (a) ✓ · Q3 15 300 × 0,9 = 13 770 (d) ✓ · Q4 14 700 × 0,95 = 13 965 (b) ✓ · Q5 CPM 30,67 / 28,69 / 32,10 → journal 2 (d) ✓ · Q6 13 770 + 3 230 + 83 000 = 100 000 (a) ✓. 6 clés conformes.
Image : `render/2017-principale-4.png` (tableau des trois journaux : tirages 30 000/32 000/29 000 ; 1 000/1 020/980 D ; remises 8 % > 10, 10 % ≥ 14, 5 % > 6 ; honoraires 3 230 D) — fidèle.

- MAJOR — Q6 (autonomie, notion hors cours) : Q6 exige « le journal le plus pertinent » sans redonner le critère (coût pour mille, défini seulement en Q5) ni le journal retenu ; tirée seule au donjon, la question renvoie à un résultat non fourni. Pas d'ambiguïté de clé (le journal 2 est aussi le moins cher en coût total), d'où MAJOR et non BLOCKER. Correctif : ajouter à Q6 « Le journal le plus pertinent est celui dont le coût pour mille exemplaires diffusés (coût des parutions remise comprise ÷ (tirage × parutions ÷ 1 000)) est le plus faible. »
- MINOR — Q1 : distracteurs a), b), d) peu plausibles (« 15 ne dépasse pas 14 », « 15 ne dépasse pas 10 », « au-delà de 20 parutions » contredit les données — d) nie une prémisse). Correctif : a) → « Journaux 1 et 3 seulement, car la remise du journal 2 exige plus de 14 parutions » (lecture stricte), b) → « Journaux 2 et 3 seulement, car le journal 1 exige au moins 15 parutions… » laisser, d) → « Le journal 2 seulement, car c'est le seul seuil formulé en « au moins » ».
- MINOR — titre ⭐⭐⭐ pour `difficulty` 2.
- MINOR — gabarit : « coût d'une campagne = somme des supports + honoraires » recoupe 14/13 (et 14/05 pour la comparaison de supports) ; examens distincts, à garder.
- RAS fuite (Q5/Q6 reprennent 13 770 etc., clés émises avant). Q5 : le vote terme à terme (journal 3 ×2) désigne une mauvaise option : pas d'indice.

### 14/17 — `17-examen-2018-principale-ex4-prix-psychologique-marge-point-mort-ensemble-coton.json` (Bac 2018 principale, dossier 2)

Re-résolution : Q1 29 + 7,50 = 36,50 (b) ✓ · Q2 800 − 480 = 320 (d) ✓ · Q3 max 440 à 89,250 (c) ✓ · Q4 89,25/1,19 = 75,000 (a) ✓ · Q5 75 × 0,6 = 45,00 (c) ✓ · Q6 8,5/36,5 = 23,29 % (b) ✓ · Q7 90 000/18 = 5 000 (d) ✓ · Q8 126 000 (a) ✓. 8 clés conformes.
Image : `render/2018-principale-09.png` (annexe 5 : 800 / 236 / 480 / 410 / 360-440 / 210 / 40 / 0) — fidèle.

- MAJOR — étage : mission ⭐⭐⭐⭐ (d4), 2 d2 + 6 d3, aucune d4 (note transverse).
- MINOR — Q1 d) « 7 529,00 » absurde pour un coût unitaire d'ensemble en coton ; correctif : « 32,75 » (charges fixes réparties sur 24 000 = 12 000 × 2 pièces — erreur « pull et pantalon ») ou « 37,25 » (90 000 ÷ 12 000 compté 1,1 fois) — préférer « 32,75 ».
- RAS fuite : Q4, Q5, Q6 reprennent dans l'énoncé 89,250 / 75,000 / 45 et 36,50, clés de Q3, Q4, Q5, Q1, toutes émises avant (reprise arrière). Pas de doublon de tâche avec 14/08 et 14/11 (même méthode du prix psychologique mais tableau mixte non-acheteurs/acheteurs, ici différent) — signalé seulement comme gabarit voisin.

### 14/18 — `18-examen-2018-controle-ex2-calculs-commerciaux-circuit-de-distribution-bains-d-huile.json` (Bac 2018 contrôle, ex. 2)

Re-résolution : Q1 canal long (c) ✓ · Q2 236/1,18 = 200 (b) ✓ · Q3 200/1,25 = 160 (a) ✓ · Q4 160 × 0,8 = 128 (d) ✓ · Q5 128 × 0,6 = 76,80 (b) ✓ · Q6 51,20/200 = 25,60 % (c) ✓. 6 clés conformes.
Image : `render/2018-controle-1.png` (ex. 2 : 236 D TTC, 25 %, 20 %, 40 % du prix de vente) — fidèle. La mission précise « 25 % du prix d'achat » (convention du cours, absente du sujet) : correct.

- MINOR — Q1 : clé la plus courte (`SHORTEST`). Correctif : c) → « Un canal long : deux intermédiaires successifs, les grossistes puis les détaillants ».
- RAS fuite : Q4 reprend 200 (clé de Q2), Q5 et Q6 reprennent 128 (clé de Q4), toutes émises avant ; le sujet lui-même donne 128 D à vérifier.
- MINOR — gabarit : « remonter le circuit du prix public au prix producteur » recoupe 14/01-04 (14/02 Q2 : verrerie, prix TTC → prix HT fabricant) ; ici chaîne à deux intermédiaires et deux conventions (marge/marque) : à garder.

### 14/19 — `19-examen-2019-principale-ex4-repartition-canaux-rentabilite-portes-fenetres.json` (Bac 2019 principale, dossier 2)

Re-résolution : Q1 750 (c) ✓ · Q2 1 000 (b) ✓ · Q3 2 097 500 (d) ✓ · Q4 2 097 500 − 1 463 000 = 634 500 (a) ✓ · Q5 105/350 = 30,00 % (b) ✓ · Q6 82/320 = 25,63 % (d) ✓ · Q7 634 500/2 097 500 = 30,25 % > 29,49 % et tous les taux > 25 % (c) ✓. 7 clés conformes.
Image : `render/2019-principale-04.png` (répartition 3/4–1/4, 80 % – reste ; 1 000 / 5 000 ; 320/350 ; 350/370 ; 238/245 ; 29,49 % en 2018) — fidèle.

- MINOR — Q7 : « L'entreprise vise 25 % de rentabilité au minimum pour chaque produit » généralise le sujet, qui ne fixe 25 % que pour les portes (le dossier 1 du même sujet fixait 30 % aux fenêtres). Sans effet sur la clé (fenêtres à 30,00 % et 33,78 %), mais fidélité : écrire « 25 % au minimum pour les portes, sur chaque canal ».
- MINOR — Q7 b) « les portes du canal 1 sont sous 25 % » contredit la donnée 25,63 % fournie dans le même énoncé (option qui nie une prémisse). Correctif : b) → « Taux global de 30,25 %, mais les fenêtres du canal 1 restent sous les 30 % de 2018 : objectif non atteint » (erreur de référence plausible).
- RAS fuite : Q4 reprend 2 097 500 (clé de Q3, émise avant) ; Q7 reprend 25,63 % et 30,00 % (clés de Q6/Q5, émises avant). Pas de doublon avec 13/x (marge par canal en 13/09 : contexte et tâche différents — taux de rentabilité par canal ici).

### 14/20 — `20-examen-2019-controle-ex4-alternatives-commerciales-capacites-ateliers.json` (Bac 2019 contrôle, dossier 2)

Re-résolution : Q1 980 000 × 0,644 = 631 120 (c) ✓ · Q2 1 008 000 − 784 000 = 224 000 (b) ✓ · Q3 2 508 000 − 1 654 000 − 600 000 = 254 000 (d) ✓ · Q4 1 118 440 − 720 000 = 398 440 (a) ✓ · Q5 398 440/2 630 000 = 15,15 % (b) ✓ · Q6 2 630 000/50 282 000 = 5,23 % (c) ✓ · Q7 alternative 2 (a) ✓ · Q8 1 800 × 0,25 = 450 (d) ✓ · Q9 min(450/1,5 ; 4 200/14) = 300 (b) ✓. 9 clés conformes.
Image : `render/2019-controle-09.png` (annexe 4 : 500/400, 550/350 ; 1 500 000 / 1 008 000 / 2 508 000 ; 1 650 000 / 980 000 / 2 630 000 ; 870 000 / 784 000 / 1 654 000 ; 880 440 / … / 1 511 560 ; 630 000 ; 769 560 / 348 880 / 1 118 440 ; 600 000 ; 254 000) — fidèle. L'annexe 3 du même sujet (CA du secteur 2018 = 52 000 000 D, part 4,5 %) confirme que le « secteur » inclut l'entreprise ; la mission ajoute bien le CA de l'entreprise aux 47 652 000 D des concurrents (cours ch13).

- Point auteur Q4, Q5, Q7 (valeurs reprises) : Q4 donne la MCV globale 1 118 440 D, valeur imprimée dans l'annexe du sujet et clé d'aucune question (Q1 demande le coût variable CCS 631 120) ; Q5 reprend 398 440 (clé de Q4, d3 émise avant) ; Q7 reprend 15,15 % et 5,23 % (clés de Q5 et Q6, émises avant) et 10,13 % / 5,00 % (non demandés ailleurs). Aucune fuite en avant : RAS.
- MAJOR — étage : mission ⭐⭐⭐⭐ (d4) avec 9 questions d3 et aucune d4 (note transverse).
- MINOR — Q7 : clé la plus courte (`SHORTEST`). Correctif : a) → « L'alternative 2, la seule qui atteint à la fois l'objectif de rentabilité et celui de part de marché ».
- MINOR — Q8 b) « 75 » (somme des pourcentages, sans unité) peu plausible ; correctif : « 1 260 » (= 1 800 × 0,70, erreur de lecture 45 % → 40 %) ou « 540 » (1 800 × 30 %, oubli de CCH) — préférer « 540 ».
- MINOR — Q6 : la part de marché suppose « marché = entreprise + concurrents » (convention du cours ch13, non rappelée) ; ajouter « (marché = chiffre d'affaires de l'entreprise + celui des concurrents) » sécurise l'option a) 5,52 %.

---

## Notes transverses (groupe A2)

1. **Étage d4 (MAJOR, 7 missions)** : 11/07, 13/05, 14/07, 14/11, 14/15, 14/17, 14/20 sont titrées ⭐⭐⭐⭐ / `difficulty` 4 mais ne portent aucune question d4 (au mieux des d3, parfois majoritairement d2). Soit passer ces missions en `difficulty` 3 (⭐⭐⭐), soit hisser la question de synthèse finale de chacune en d4 (celle qui croise deux résultats : 14/07 Q10, 14/11 Q9, 14/15 Q9, 14/17 Q6, 14/20 Q7, 13/05 Q10, 11/07 Q8). Comptées une fois par mission dans les MAJOR ci-dessus.
2. **Étoiles du titre ≠ `difficulty` (MINOR, 5 missions)** : 14/09, 14/10, 14/13, 14/14, 14/16 affichent ⭐⭐⭐ pour `difficulty` 2 ; toutes les autres missions des chapitres 11-14 sont cohérentes. Aligner le titre (⭐⭐) ou la difficulté.
3. **Notions hors cours** (taux d'évolution, écarts sur CA, coût pour mille, taux de rentabilité) : redonnées dans chaque question qui les emploie, sauf **14/16 Q6** (coût pour mille, MAJOR) et **13/12 Q4** (taux d'évolution, MAJOR, déjà signalé).
4. **Doublons** : aucun doublon de tâche strict entre 05-20 du chapitre 14 ni avec 01-04 ; gabarits voisins signalés en MINOR (prix psychologique 13/05-14/08-14/11-14/17 ; coût de campagne 14/13-14/16 ; taux de marque 14/01-14/04-14/10 ; circuit de prix 14/02-14/18).

## Bilan chiffré

- Missions auditées : **33** (11/05-09, 12/05-08, 13/05-12, 14/05-20).
- Questions re-résolues à l'aveugle (python) : **222 / 222**.
- **Clés fausses : 0** (toutes les clés égalent la valeur recalculée sous l'énoncé de l'auteur ; les BLOCKER sont des ambiguïtés à deux bonnes réponses ou une prémisse manquante).
- Constats : **5 BLOCKER · 24 MAJOR · 56 MINOR** (comptage par puce ; l'étage d4 compte un MAJOR par mission).
- Transcriptions à corriger : **aucune**. Pages confrontées à l'image et trouvées fidèles : 2009-controle p5, 2009-principale p5, 2010-principale p2, 2010-controle p1/p3/p4, 2011-principale p1/p6, 2011-controle p1/p2/p5, 2012-principale p5-6, 2012-controle p2, 2013-principale p5, 2013-controle p1/p6, 2014-principale p5, 2014-controle p1/p7, 2015-principale p5/p7, 2015-controle p3/p4, 2016-principale p1/p2/p5, 2016-controle p2/p3, 2017-principale p1/p3/p4/p8, 2018-principale p09, 2018-controle p1, 2019-principale p01/p03/p04, 2019-controle p09. (Incohérence interne du **sujet** 2012 contrôle : 516 × 800 ≠ 500 520 — pas une faute de transcription.)

## Liste des BLOCKER

1. **11/08 Q3** — 0 aussi défendable (charges fixes totales 12 000) ; préciser « en appliquant à chacune des 120 tables le coût de revient prévu par table (100 D variable + 60 D fixe) ».
2. **14/07 Q5** — énoncé à la fois « 516 D de charges fixes par unité » et « 500 520 D annuels » pour 800 unités : 1 150 (option a) et 1 259,65 (clé) défendables ; préciser que les 516 D sont calculés sur une activité normale de 970 unités et remplacer a) par 1 775,65.
3. **14/07 Q10** — la prémisse « +25 % de quantités » est absente : sous l'énoncé tel qu'écrit, a) « Non, le résultat baisse » est juste ; ajouter la phrase de Q8.
4. **14/12 Q6** — « une marge d'au moins 20 % du CA » : l'option c) (MCV = 43,92 % → « Oui ») est aussi juste ; écrire « marge bénéficiaire (résultat) ».
5. **14/15 Q7** (règle commune Q6-Q9) — rien ne dit quel prix retenir quand le prix des concurrents est sous le prix minimum : garder 18 D (720 000) est aussi défendable que 15,6 D (432 000) ; ajouter « la société fixe alors son prix au prix minimum ».

## Points signalés par l'auteur — verdicts

- 11/05 base 3 200 vs 3 000 : base posée explicitement, conforme au cours → pas de BLOCKER (MINOR de fidélité dans l'explication).
- 12/06 stock minimum vs stock d'alerte : 1 600 = stock minimum (consommation pendant le délai) conforme au cours ch07 → correct.
- Valeurs intermédiaires reprises (14/07 Q8-Q10, 14/11 Q9, 14/12 Q4-Q5, 14/15 Q9, 14/20 Q4-Q5-Q7, 13/05 Q7, 12/05 Q5, 14/05 Q4) : toutes des reprises **arrière** (clés de questions émises avant, ou données de l'annexe) ; aucune ne livre la clé d'une question émise après. Les vraies fuites en avant trouvées sont ailleurs, dans des **explications** : 11/07 Q3, 11/08 Q2, 11/09 Q1, 13/07 Q1, 13/08 Q3, 13/09 Q4, 14/11 Q3, 14/12 Q1 (MAJOR, correctifs donnés).

---

## Revérification (après corrections de l'auteur)

Méthode : chaque question modifiée a été re-résolue à l'aveugle (python), puis comparée à la clé. J'ai aussi passé un balayage automatique sur les 34 missions (chapitres 11-14, 21 du ch. 14 comprise) : pour chaque question, il cherche dans son **énoncé** la valeur de la clé d'une autre question de la même mission. Le tirage du donjon étant aléatoire, une telle reprise compte comme une fuite, quel que soit l'ordre (règle du coordinateur). J'ai écarté à la main les coïncidences de données (« 30 ans », « 15 parutions », tarifs du tableau de prix, etc.).

### A. Corrections vérifiées — OK

| Point | Re-résolution | Verdict |
|---|---|---|
| 11/08 Q3 (160 D par table) et Q4 | Q3 : 120 × (200 − 160) = 4 800 (b) ; Q4 : 0 − 4 800 = 4 800 défavorable (d) | OK |
| 14/07 Q5 (option 1 775,65) et énoncé « activité normale 970 u. » | 634 + 500 520/800 = 1 259,65 (c) ; 516 × 970 = 500 520 ✓ ; Q4 1 150 (b) | OK (MINOR : explication Q5, écrire « ajouter la part fixe de 625,65 D au coût de revient de 1 150 D (double compte des charges fixes) » au lieu de « additionner le coût de revient et le prix d'équilibre ») |
| 14/07 Q10 (+25 %) | 1 000 × 786 − 500 520 = 285 480 > 192 280 → d | OK |
| 14/12 Q6 (« marge bénéficiaire (résultat) … hors taxes ») | 568 000/2 500 000 = 22,72 % → b ; c) n'est plus défendable | OK |
| 14/15 Q6-Q9 (règle du prix minimum) | 98 496 (b), 432 000 (d), 310 100 (a), 840 596 (d) | OK |
| Fuites par explication | 11/07 Q3, 11/08 Q2, 11/09 Q1, 13/07 Q1, 13/09 Q4 (option 29 167), 14/11 Q3 (option 0,240), 14/12 Q1 (option 2,704), 13/08 Q3 → 14/21 Q3-Q4 | Toutes levées. |
| Passage en d3 boss ⭐⭐⭐ | 11/07, 13/05, 14/07, 14/11, 14/15, 14/17, 14/20 : `difficulty` 3, titres ⭐⭐⭐ | OK |
| ⭐⭐ | 14/09, 14/10, 14/13, 14/14, 14/16 | OK |
| 13/08 → `14-provocation-des-ventes/exercices/21-examen-2011-controle-ex2-segmentation-ciblage-pantalons.json` | 5 clés re-résolues (b, c, 76 % a, 30 % d, a) ; l'ancien 13/08 a disparu | OK (`CATALOGUE.md` à régénérer et committer : le gate `content:catalogue` le signalera) |
| 12/06 Q7 (plan 2×2) | Wilson N* = 6, 12 000 kg ; écart 146 880 − 142 800 = 4 080 en faveur de la remise (b) | OK |
| 13/12 Q1 et Q4 (plan 2×2, formule) | −1,62 point (d) ; 11,11 − 17,65 = −6,54 points en défaveur (a) | OK |
| 13/11 Q3 (CA TTC) et Q8 | 9 086 000 (c) ; cacao −3,33 % contre −4,58 % → d | OK |
| 14/16 Q6 (coût pour mille) | 13 770 + 3 230 + 83 000 = 100 000 (a) | OK |
| 11/07 Q1-Q2 remplacées | Q1 : (1 300 − 1 250) × 22 = 1 100 défavorable (d) ; Q2 : (21 − 22) × 1 300 = −1 300 favorable (d) | Clés justes, mais **vote** : voir B1 |

### B. À corriger

**B1. 11/07 Q1, Q2 — vote terme à terme (nouvelles questions).** Q1 : « 1 100 » ×2 et « défavorable » ×2 désignent d). Q2 : « 1 300 » ×2 et « favorable » ×3 désignent d).
- Q1 b) « −200 D, favorable » → « −1 050 D, favorable ». Le plan devient 1 050/1 100 × défavorable/favorable, sans indice. Dans l'explication, remplacer « prendre l'écart global (… −200 D) pour l'écart sur quantité » par « valoriser au taux réel et inverser le signe (−1 050 D) ».
- Q2 c) « −1,00 D, favorable » → « 1 250 D, défavorable ». Dans l'explication, remplacer « garder l'écart unitaire de −1 D » par « multiplier par la quantité préétablie et inverser le signe (1 250 D) ».

**B2. 11/07 Q4 — fuite en avant par explication (nouvelle).** L'explication de Q4 (d2, émise avant Q6) dit « (5 200 + 700 = 5 900 D) » : 700 est la clé de Q6.
- Q4 d) « 5 900 D, défavorable » → « 12 700 D, défavorable ».
- Dans l'explication, remplacer « ou compter deux fois l'effet du prix… (5 200 + 700 = 5 900 D) » par « ou oublier les 1,25 m par blouson (42 700 − 2 500 × 12 = 12 700 D) ».
- Dans l'explication de Q6, supprimer la phrase « Contrôle : 4 500 + 700 = 5 200 D… ».

**B3. 11/07 Q8 — reprise conservée par l'auteur.** L'énoncé montre 4 500, 700 et 2 800, clés de Q5, Q6 et Q7 : c'est une fuite.
- Énoncé → « Pour 2 500 blousons, le tissu présente un écart sur quantité et un écart sur coût, tous deux défavorables, le premier plus de six fois supérieur au second ; la main-d'œuvre présente un écart sur quantité défavorable et un écart sur coût nul. Le gérant veut diminuer son coût de production. Quelle décision est la mieux fondée ? »
- Explication : remplacer « (4 500 + 2 800 = 7 300 D) … (700 D) » par « l'écart sur quantité pèse bien plus que l'écart sur coût », et « alors qu'il ne représente que 700 D » par « alors qu'il est le plus faible ».
- La valeur « 1 300 heures machines » répétée en Q1-Q3 est une donnée du sujet : OK.

**B4. 11/08 Q7 — reprise conservée par l'auteur.** L'énoncé montre « charges fixes : 12 000 D par mois » (clé de Q1) et « soit 2 400 par an » (clé de Q6). Énoncé → « En pleine capacité, une société produit et vend 200 tables par mois, 12 mois par an. Prix de vente : 200 D ; coût variable : 100 D par table ; coût fixe : 60 D par table en pleine capacité. Quel est son résultat annuel, en D ? ». La clé reste 96 000 (2 400 × 40). Dans l'explication, remplacer « 12 000 × 12 = 144 000 » par « 60 × 2 400 = 144 000 ».
- 4 800 en Q3 et Q4 (valeur imposée) : **OK**. L'énoncé de Q4 ne désigne pas la clé de Q3 ; le résultat réel nul rend l'écart égal à −4 800 par construction.
- 11/08 Q6 laissée en d2 : **OK** (MINOR sans enjeu).

**B5. 14/11 Q9 — reprise conservée par l'auteur.** « La société vend 0,390 D HTVA (coût de revient 0,300 D majoré de 30 %). Le prix psychologique TTC retenu est de 0,590 D » montre les clés de Q5, Q4 et Q7.
- Remplacer par « La société vend aux distributeurs à son coût de revient majoré de 30 %. Le prix public retenu est de 0,590 D TTC, TVA de 18 %. »
- Ne plus écrire « psychologique », pour que la clé de Q7 ne soit pas désignée. 0,590 reste lisible comme prix du tableau, imposé par le sujet : OK.
- La clé reste 0,110 (b) : 0,500 − 0,300 × 1,3. Q9 devient un d3 plein.
- 0,590 dans les prix du tableau de Q6/Q8 (valeur imposée) : **OK**.

**B6. 14/17 Q4, Q5, Q6 — reprises conservées par l'auteur.**
- **Q4** : « Le prix psychologique TTC (TVA de 19 %) est de 89,250 D » → « Le prix public retenu par les magasins est de 89,250 D TTC (TVA de 19 %) ». 89,250 figure dans le tableau (imposé), mais n'est plus désigné comme réponse de Q3.
- **Q5** : « au prix psychologique de 75,000 D HTVA » (clé de Q4) → « au prix public de 89,250 D TTC (TVA de 19 %) ». La clé reste 45,00 (89,25/1,19 × 0,6). Le distracteur 53,55 (89,25 × 0,6) devient très plausible : bien.
- **Q6** : « Le prix de vente de l'entreprise est de 45 D HTVA et son coût de revient unitaire de 36,50 D » (clés de Q5 et Q1) → « Les magasins revendent 89,250 D TTC (TVA de 19 %) avec un taux de marque de 40 %. » Le coût de revient se tire des données communes (29 D + 90 000/12 000). La clé reste 23,29 % (b).

**B7. 13/05 — reprises du même motif** (mission retouchée : passage en d3).
- **Q6** : « Le prix psychologique … est de 0,850 D » (clé de Q5) → « Le prix public payé par le consommateur final est fixé à 0,850 D ».
- **Q7** : « coût de revient unitaire de 0,600 D » (clé de Q2) et « au prix de 0,730 D » (clé de Q6) → « Une entreprise qui prévoit un coût de revient global de 240 000 D pour 400 000 sachets vend à ses clients au prix public de 0,850 D diminué de la marge de 0,120 D qu'elle leur accorde. » La clé reste 21,67 % (a).
- **Q10** : 0,730 y est un niveau de prix du sujet (donnée) : OK.

**B8. 14/05 Q5.** « budget de 23 000 D » (clé de Q4) → « dont le budget, dépensé en une seule fois, ne dépend pas du nombre d'unités vendues ». 8 000 en Q1 et Q3 (valeur imposée) : **OK**.

**B9. Missions retouchées où le même motif subsiste.** Correctifs exacts :
- **14/07 Q3** : supprimer « (en 2011, environ 6,48 % contre 6,15 %) », qui montre la clé de Q2.
- **14/07 Q1** : sa clé (« 1 500 D contre 1 420 D ») est redite par les données de Q4-Q10. Reformuler Q1 : « De combien son prix unitaire de 2011 s'écarte-t-il du prix moyen de ses concurrents, en % de ce prix moyen ? ». Options : « +5,63 % » (clé), « −5,63 % », « +5,33 % », « −5,33 % » (plan 2×2 : base 1 420/1 500 × signe).
- **14/12 Q4, Q5** : « Le coût variable d'un pot est de 2,804 D et les charges fixes annuelles sont de 530 000 D » (clés de Q1 et Q3) → « La marge sur coût variable est de 2,196 D par pot. » Les charges fixes se tirent des données communes.
- **14/12 Q6** : « Le résultat pour 500 000 pots vendus à 5 D est de 568 000 D » (clé de Q5) → « Le résultat unitaire est de 1,136 D par pot vendu 5 D HTVA, pour 500 000 pots. » Clé inchangée (22,72 %).
- **14/15 Q5** : « l'écart sur prix est de +5 000 D et l'écart sur quantité de −64 500 D » (clés de Q3 et Q4) → « le prix réel dépasse de 0,100 D le prix prévu, mais 50 000 kg ont été vendus au lieu de 55 000 kg ».
- **14/15 Q9** : « résultats globaux prévus : 98 496 / 310 100 / 432 000 » (clés de Q6-Q8) → « Après actualisation, les prix retenus sont 9,500 D (fromage frais), 12 D (pâte cuite) et 15,600 D (pâte molle), pour 27 000, 70 000 et 120 000 kg, aux coûts de revient de 5,852, 7,570 et 12 D. » Clé d) inchangée.
- **14/20 Q5** : « son résultat de 398 440 D » (clé de Q4) → « sa marge sur coût variable de 1 118 440 D » (charges fixes +20 % dans les données). Clé 15,15 % inchangée.
- **14/20 Q7** : énoncé → « Alternative 1 : chiffre d'affaires 2 508 000 D, charges variables 1 654 000 D, charges fixes 600 000 D. Alternative 2 : chiffre d'affaires 2 630 000 D, marge sur coût variable 1 118 440 D, charges fixes 720 000 D. » Les deux objectifs et les 47 652 000 D restent. Ces nombres sont des données de l'annexe, pas des clés. Clé a) inchangée.
- **13/11 Q7** (montre 565 800 et 12,50 %, clés de Q4 et Q5) → « confiserie, 6 150 000 D de CA HT pour un coût de revient de 5 584 200 D ; tablette, 7 700 000 D pour un résultat de 962 500 D ; cacao, 1 450 000 D pour un résultat de 98 600 D ». Clé 10,63 % inchangée.
- **13/09 Q2, Q3** : « Le prix psychologique d'une boisson … est de 4,720 D » (clé de Q1) → « Le prix public d'une boisson … est de 4,720 D ». La valeur est dans le tableau du sujet, la désignation est retirée.
- **11/09 Q5** : « l'écart global est de 444 D défavorable : un écart sur coût de −156 D et un écart sur quantité de +600 D » (clés de Q1, Q3 et Q2) → « l'atelier a consommé 7 800 kg au lieu de 7 500 kg, mais a payé le kilo 1,98 D au lieu de 2 D ». Dans l'explication, remplacer « (600 − 156 = 444 D) » par « (300 kg à 2 D pèsent plus que 2 centimes économisés sur 7 800 kg) ».
- **11/09 Q1, Q2, Q3** (retouchées) — vote :
  - Q1 : « 444 » ×2 et « défavorable » ×3 désignent b). Correctif : c) → « 15 444, favorable ».
  - Q2 : « 600 » ×2 et « défavorable » ×3 désignent a). Correctif : c) → « 594, favorable ».
  - Q3 : « 156 » ×2 et « favorable » ×3 désignent c). Correctif : d) → « 150, défavorable ».
  - Explications : mettre à jour les pièges correspondants.

Même motif dans des missions **non retouchées** : je le signale sans bloquer ce lot, à traiter dans la même passe si le coordinateur retient la règle stricte.
- **11/05 Q8** : énoncé avec 1 520 (clé de Q5). Correctif : « le tissu, premier poste, présente un dépassement ».
- **11/06 Q7** : énoncé avec −288,75 / +1 155 / −1 443,75 (clés de Q3-Q5). Correctif : « le papier a été consommé en excès (59 850 kg au lieu de 56 700 kg) mais payé moins cher que prévu ». Je n'ai pas revérifié ces nombres.
- **14/06 Q5** : 872 505 (clé de Q4). Correctif : donner « une marge sur coût variable de 491 000 D » à la place.
- **14/19 Q7** : 25,63 % et 30,00 % (clés de Q6 et Q5). Correctif : ne donner que les taux des particuliers (32,00 % et 33,78 %) et laisser les deux autres à calculer.

### C. « Laissé ou fait autrement » — verdicts

| Point | Verdict |
|---|---|
| 11/08 Q6 en d2 | OK |
| 13/06 Q5 d) conservée | OK : option faible (nie la donnée), mais pas fausse ; l'objection de l'auteur (doublon avec b) tient |
| 14/13 Q5 d) conservée | OK : l'objection de l'auteur tient (base 25 000 non justifiable) |
| 14/08 Q4 non appliqué | OK : 5,900 est imposé par le sujet, l'énoncé de Q4 ne désigne pas la clé de Q3 ; l'ajout proposé était cosmétique |
| 11/07 heures machine, 14/08 5,900, 14/11 0,590 (tableau), 14/17 89,250 (tableau), 11/08 4 800, 14/05 8 000 | OK : valeurs imposées par le sujet, présentes comme données et non désignées comme réponses. **Sauf** là où un énoncé les désigne comme clé (« prix psychologique … est de ») : 14/11 Q9, 14/17 Q4-Q5, 13/05 Q6, 13/09 Q2-Q3 (voir B5-B9) |
| Reprises vers l'arrière conservées : 11/07, 11/08, 14/11, 14/17 | **À corriger** (B3, B4, B5, B6) |

### D. Question de règle à trancher au niveau du projet

Appliquée aux **explications** (montrées après la réponse, puis une autre question tirée ensuite), la règle stricte toucherait presque toute mission enchaînée : une explication refait naturellement les étapes, qui sont souvent les clés des questions voisines. Ici, j'ai jugé les **énoncés** selon la règle stricte, et les **explications** selon l'ordre d'émission (fuite en avant seulement). Si le coordinateur veut la règle stricte aussi pour les explications, il faut une décision de doctrine (par exemple « une explication ne cite pas le résultat chiffré d'une autre question ») avant toute passe de correction.

### Bilan de la revérification
- Questions re-résolues : 75 (toutes les questions modifiées, plus les missions retouchées relues en entier). Clés fausses : **0**.
- Les 5 BLOCKER sont **levés**.
- À corriger :
  - 2 constats nouveaux introduits par les corrections : B1 (vote 11/07 Q1-Q2) et B2 (fuite 11/07 Q4).
  - Les 4 reprises conservées : B3-B6.
  - Le même motif dans les missions retouchées : B7-B9 (13/05, 14/05, 14/07, 14/12, 14/15, 14/20, 13/11, 13/09, 11/09 avec votes).
