# Audit A4 — missions d'examen du Bac, gestion, chapitres 23 à 28

Auditeur indépendant, contexte vierge. Aucun fichier modifié. Re-résolution au script python (dossier `/tmp/claude-0/s/405687907607/scratchpad/gestion/audA4/`), clé lue seulement après. Le dossier de travail de l'auteur (`scratchpad/gestion/A4/`) n'a pas été ouvert.

## Chapitre 23 — besoins en fonds de roulement

### 23/05 — 2010-controle ex5 (Dossier 3, « La délicieuse »)
Sondage image : p. 3/4, liste des besoins et ressources en jours + CA HT 1 125 D/jour : transcription fidèle (et Annexe A même page, utile à 26/05 : ES 350 000, AC 148 000, TA 2 000 ; RS 360 000 dont DF 185 000, PC 98 000, TP 42 000).

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 80 j | c | OK |
| 2 | 40 j | a | OK |
| 3 | 40 j | d | OK |
| 4 | 45 000 D | b | OK |
| 5 | ressources durables | a | OK |

- MINOR (Q2/Q3) : la clé de Q2 (ressources 40 j) et celle de Q3 (BFR 40 j) sont la même valeur ; sans défaut de justesse, mais un élève qui confond « ressources » et « BFR » tombe juste en Q3. Correctif facultatif : aucun (c'est la donnée du sujet).
- MINOR (Q5, distracteurs c et d) : « sans aucun risque », « une seule fois … dès que les clients ont tous payé » s'éliminent par leur absolu. Correctif : c → « Le seul crédit fournisseurs, car ce délai est gratuit et la gérante peut négocier son allongement » ; d → « Un escompte d'effets, car il transforme rapidement les créances clients en liquidités ».
- Pas de doublon gênant avec 01-04 (gabarit générique besoins − ressources, données du sujet).

### 23/06 — 2013-principale ex5 (Dossier 3, « Le Jasmin »)
Sondage image : p. 6/6, Annexe 3 (lignes 1-3 du tableau d'amortissement, annuité **61 361,843**, CRD fin 3 = 109 424,353) et Annexe 4 (VR 100 000 en année 5) : transcription fidèle. Amortissement annuel 50 000 D : Dossier 2 du même sujet (transcription, ex. 4).

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 101 − 51 = 50 j | c | OK |
| 2 | 50 000 D | a | OK |
| 3 | 105 000 D | d | OK |
| 4 | 8 % | b | OK |
| 5 | 61 361,83 − 8 753,9 = 52 608 D | c | OK |
| 6 | −40 482 D | a | OK |
| 7 | −203 787 D (script : −203 787,27) | b | OK |
| 8 | 595/650 = 91,5 % | d | OK |
| 9 | 650 − 350 = 300 000 D | c | OK |

Tous les distracteurs recalculés (−82 242, −46 362, −55 482 ; −265 879, −218 266 ; 109,2 / 59,5 / 53,8 %) : ils exécutent l'erreur annoncée.
- MINOR (fidélité, Q5-Q7) : l'annuité du sujet est imprimée **61 361,843** ; la mission écrit 61 361,83 (valeur exacte recalculée). Aucune clé ne change. Correctif : écrire « 61 361,843 D » dans les énoncés Q5, Q6, Q7 et « −61 361,843 + 15 000 + 5 880 = −40 481,843 D » dans l'explication de Q6.
- MINOR (étage) : en-tête d4 (⭐⭐⭐⭐) mais aucune question n'est d4 (2 à 3). Correctif : passer Q7 (coût net de financement sur 6 époques, intérêts 4 et 5 à recalculer) en `difficulty: 4`.
- MINOR (autonomie / donjon) : l'énoncé de Q7 donne « prélèvement de 105 000 D » (clé de Q3) et ceux de Q5-Q6 donnent « 8 % » (clé de Q4). Pas de fuite en avant (Q3, Q4 d2 émises avant), mais en tirage aléatoire la clé est livrée. Correctif Q7 : « M. Mohamed finance un investissement de 350 000 D, dont 245 000 D par emprunt à 8 % sur 5 ans et le reste sur fonds propres ; … » ; Q5/Q6 : le taux est indispensable, à garder.
- Ratio d'endettement : défini DF/RP dans l'énoncé de Q8, conforme au sujet (« ratio d'endettement inférieur ou égal à 1 ») et au cours. OK.

### 23/07 — 2016-controle ex6 (Dossier 4, COSMETICA)
Sondage image : p. 4/6, Dossier 4 A et B (prix psychologique 29,500 ; TVA 18 % ; marque 20 % ; charges 50 000 / 12 500 / 25 000 / 43 750 / 6 250 ; CF 63 000 ; durées 15/30/2/60/40/11/8 ; 700 D/jour) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 25 × 0,8 = 20,000 D | a | OK |
| 2 | 200 500 / 12 500 = 16,040 D | d | OK |
| 3 | 118 − 48 = 70 j | b | OK |
| 4 | 49 000 D | c | OK |
| 5 | 250 000 − 200 500 = 49 500 D | b | OK |
| 6 | 63 000 / 9 = 7 000 flacons | a | OK |

Distracteurs recalculés (23,600 / 25,000 / 20,833 ; 11,000 / 15,540 / 12,040 ; 78 / 166 / 59 ; 54 600 / 82 600 / 41 300 ; 112 500 / 94 500 / 168 250 ; 3 150 / 15 909 / 4 500) : tous exécutent l'erreur nommée.
- MINOR (étage) : en-tête d4, questions d2-d3 seulement. Correctif : passer Q6 (seuil, qui enchaîne prix distributeur → coût variable unitaire → marge → seuil) en `difficulty: 4`, ou ramener l'en-tête à 3 (⭐⭐⭐).
- MINOR (doublon de gabarit entre missions du chapitre) : 23/05 Q3-Q4, 23/06 Q1-Q2 et 23/07 Q3-Q4 sont la même paire « BFR en jours → BFR en valeur » avec les mêmes trois distracteurs (fournisseurs seuls, ressources additionnées, autres besoins oubliés), seuls les nombres changent (les sujets eux-mêmes se recopient). Correctif pour 23/07 : fondre Q3 dans Q4 (garder la seule question en valeur) et remplacer Q3 par la question 5 du sujet, absente : « Résultat prévu 49 500 D et seuil de rentabilité de 7 000 flacons pour 12 500 flacons envisagés : la société doit-elle lancer la production ? » clé « Oui : le résultat est positif et la production prévue dépasse le seuil de 5 500 flacons » ; distracteurs « Non : le résultat est inférieur aux charges fixes de 63 000 D », « Non : le seuil dépasse la moitié de la production prévue », « Oui, mais seulement si le prix de vente atteint 25,000 D hors taxes ». (Ce texte donne 49 500 et 7 000, clés de Q5 et Q6 : à placer en d4 pour qu'elle soit émise après elles.)

## Chapitre 24 — financement de l'exploitation

### 24/05 — 2012-controle ex4 (Dossier 2, « LE CLIMATISEUR »)
Sondage image : p. 4/5, Dossier 2 (144 000 D, 3 effets, 02/01 → 21/02/2012, 9 %, 6 D HTVA par effet, TVA 18 % ; découvert 140 000 D, 10 %, 45 j, 0,1 %) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | n = 50 ; 1 800 D | a | OK |
| 2 | 1 750 + 165,20 = 1 915,20 D | d | OK |
| 3 | 1 800 + 21,24 = 1 821,24 D | b | OK |
| 4 | 142 178,76 D | c | OK |
| 5 | 1 915,20 − 1 821,24 = 93,96 D | a | OK |

- MAJOR (notion non enseignée, Q1, Q3, Q4, Q5) : la clé dépend de la convention de décompte des jours (jour de remise exclu, jour d'échéance inclus → n = 50 ; en comptant les deux bornes on aurait 51 → 1 836 D). Le cours du chapitre 24 ne donne que « n jours » déjà comptés (aucun cours de la série n'enseigne le décompte entre deux dates). Correctif : ajouter à l'énoncé de Q1, Q3, Q4 et Q5, après la date d'échéance : « (la durée se compte en jours restant à courir : le jour de la remise ne compte pas, le jour de l'échéance compte) ». Le piège « janvier entier » (1 872) et « mois de 30 jours » (1 764) restent vivants.
- MINOR (Q5) : la question demande l'économie, pas le choix ; une simple valeur absolue de l'écart donne la clé sans décider quelle source retenir, ce qui est la question 2 du sujet. Correctif : options libellées avec la source, de longueurs voisines : a « L'escompte, qui fait économiser 93,96 D » (clé) ; b « Le découvert, qui fait économiser 72,00 D » ; c « Le découvert, qui fait économiser 230,04 D » ; d « Le découvert, qui fait économiser 50,00 D » — puis, pour qu'« escompte » ne soit pas l'option unique, d → « L'escompte, qui fait économiser 72,00 D » et b → « Le découvert, qui fait économiser 93,96 D » (plan 2 × 2 source × montant : escompte/93,96 clé ; escompte/72 ; découvert/93,96 ; découvert/230,04).

### 24/06 — 2018-controle ex4 (Dossier 2, « ESPOIR »)
Sondage image : p. 3/8, Dossier 2 (capital 60 000, crédit 40 000 ; reste d'insuffisance 20 000, trésorerie minimale 10 000 ; effets 15 000/30 j, 14 000/45 j, 18 000/63 j ; 10 % ; 15 D HTVA de 19 % par effet) : transcription fidèle.

Script (agio TTC / net) : {1,2} 335,70 / 28 664,30 (ne couvre pas 30 000) ; {1,3} 475,70 / 32 524,30 ; {2,3} 525,70 / 31 474,30 ; {1,2,3} 668,55 / 46 331,45.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 30 000 D | a | OK |
| 2 | 475,70 D | c | OK |
| 3 | 32 524,30 D | b | OK |
| 4 | {1,3}, {2,3}, {1,2,3} | a | OK |
| 5 | {1,3} | b | OK |
| 6 | net > 30 000 de 2 524,30 D | c | OK |

- MAJOR (fuite en avant, Q2-Q3 → Q5) : Q2 et Q3 (d2, émises avant Q4-Q5 d3) posent « si l'entreprise remet à l'escompte les effets n° 1 et n° 3 » : la combinaison retenue (clé de Q5) est désignée d'avance, et Q6 la redonne en tirage de donjon. Correctif : dans Q2 et Q3, prendre les effets n° 2 et n° 3 ; Q2 : clé « 525,70 D », distracteurs « 520,00 D » (TVA oubliée : 490 + 30), « 618,80 D » (TVA sur tout l'agio : 520 × 1,19), « 507,85 D » (une seule commission : 490 + 17,85) ; Q3 : clé « 31 474,30 D », distracteurs « 32 525,70 D » (agio ajouté), « 31 480,00 D » (agio hors TVA), « 31 381,20 D » (32 000 − 618,80) ; explications à réécrire avec 175 + 315 = 490 D d'escompte. Q6 : remplacer « L'entreprise remet à l'escompte les effets n° 1 et n° 3 » par « L'entreprise remet à l'escompte la combinaison la moins coûteuse parmi celles qui couvrent la somme » (la question reste soluble seule).
- MINOR (Q5, marqueur de forme) : seule la clé énonce le bon critère (« la moins chère parmi celles qui couvrent le besoin ») ; a se réfute elle-même (« même si elle ne couvre pas »). On répond sans calcul. Correctif : même justification pour les quatre options, seul le choix change : a « Les effets n° 1 et 2, les moins coûteux de ceux qui couvrent le besoin » ; b « Les effets n° 1 et 3, les moins coûteux de ceux qui couvrent le besoin » (clé) ; c « Les effets n° 2 et 3, les moins coûteux de ceux qui couvrent le besoin » ; d « Les trois effets, les moins coûteux de ceux qui couvrent le besoin ».

## Chapitre 25 — bilan fonctionnel et équilibre

### 25/05 — 2009-controle ex2 (« Hèla »)
Sondage image : p. 2, tableau du bilan condensé (AC 49 %, TA 3 000, total 300 000 ; RS 60 %, PC 90 000) : transcription fidèle. (Même page : données du Dossier 1 utiles à 27/05 — stocks besoin 160 000, créances clients besoin 120 000, dettes fournisseurs dégagement 104 000.)

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 150 000 D | c | OK |
| 2 | 30 000 D | b | OK |
| 3 | 30 000 D | d | OK |
| 4 | 57 000 D | a | OK |
| 5 | −27 000 D | c | OK |
| 6 | FDR > 0 mais < BFR, TN < 0 | d | OK |

Distracteurs recalculés (153 000 / 147 000 / 180 000 ; 120 000 / 210 000 / 3 000 ; −30 000 / 33 000 / 60 000 ; 60 000 / 27 000 / 237 000 ; 27 000 / 33 000 / 87 000) : conformes.
- Le total des ressources (300 000) n'est pas imprimé dans le sujet (case « … ») : la mission le pose, déduction légitime (bilan équilibré). OK.
- MINOR : Q2 et Q3 ont la même clé (30 000 D, TP = FDR par coïncidence des données du sujet) ; rien à changer.
- Aucun défaut bloquant ni majeur.

### 25/06 — 2010-principale ex1 (« ERRIBAT », schéma du cycle)
Sondage image : p. 1/6, schéma (D1 = 10, D2 = 5, D3 = 15, D4 = 40 fournisseurs, D5 = 50 crédits clients ; 5 000 D/jour ; trésorerie 5 jours) : transcription fidèle. Figure SVG rendue dans Chromium : toutes les durées lisibles, rien ne désigne une clé ; la fin de D4 tombe sur la frontière production/stockage PF au lieu du milieu de D3 (schéma déclaré « pas à l'échelle » : sans effet).

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 10+5+15+50 = 80 j | a | OK |
| 2 | D4 = 40 j | d | OK |
| 3 | 80 − 40 = 40 j | b | OK |
| 4 | 200 000 D | c | OK |
| 5 | (40 + 5) × 5 000 = 225 000 D | a | OK |

Distracteurs recalculés (30/120/75 ; 50/30/120 ; 120/−10/35 ; 600 000/−50 000/175 000 ; 175 000/200 000/625 000) : conformes.
- MINOR (Q2, libellé) : « Quelle durée du schéma constitue les ressources d'exploitation, et quel est son nombre de jours ? » annonce deux réponses, les options n'en portent qu'une (un nombre). Correctif : « Quel est le total des ressources d'exploitation, en nombre de jours ? » (ou options « D4 = 40 jours », « D5 = 50 jours », « D1 + D2 + D3 = 30 jours », « D1 + … + D5 = 120 jours »).
- MINOR (fidélité, Q5) : le sujet dit « la trésorerie est estimée à 5 jours » ; la mission précise « trésorerie nette positive » — lecture raisonnable et nécessaire pour une clé unique ; à garder.
- MINOR : clé de Q2 (40 j) = clé de Q3 (40 j), coïncidence des données du sujet ; rien à changer.
- Doublon de gabarit avec 23/05, 23/06, 23/07 (besoins − ressources en jours puis × CA/jour) : la forme « schéma » distingue celle-ci, acceptable.

## Chapitre 26 — bilan fonctionnel, ratios

### 26/05 — 2010-controle ex3 (Dossier 1, « La délicieuse »)
Sondage image : p. 3/4, Annexe A (vue pour 23/05) : ES 350 000, AC 148 000, TA 2 000, RS 360 000 dont DF 185 000, PC 98 000, TP 42 000 : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 10 000 D | b | OK |
| 2 | 50 000 D | d | OK |
| 3 | −40 000 D | a | OK |
| 4 | 350/500 = 70 % | c | OK |
| 5 | 175/360 = 48,6 % | a | OK |
| 6 | baisse, < 0,50 et < secteur | c | OK |
| 7 | 10 000 − (−40 000) = 50 000 D | b | OK |

Distracteurs recalculés (−10 000/52 000/8 000 ; 52 000/106 000/8 000 ; +40 000/+60 000/+44 000 ; 97,2/142,9/236,5 % ; 51,4/35,0/105,7 % ; 40 000/60 000/30 000) : conformes.
- **MAJOR (fuite en avant, Q5 → Q6)** : l'explication de Q5 (d3, émise avant Q6 d3) se termine par « sous les 50 %, la capacité d'emprunt est considérée comme saturée » : c'est le verdict exact de la clé de Q6 (« passe sous 0,50 … capacité d'emprunt saturée »). Correctif : supprimer cette proposition ; écrire « Autonomie financière = 175 000 ÷ 360 000 ≈ 0,486, soit 48,6 % ✓. »
- MINOR (fidélité, Q4) : le sujet laisse en pointillés la formule du ratio d'investissement ; la mission la pose (emplois stables ÷ total des emplois), conforme au cours (03-revision) et cohérente avec les repères 2009 0,68 / secteur 0,65. OK, rien à changer.

### 26/06 — 2012-principale ex5 (Dossier 3, « Tunisie Aluminium »)
Sondage image : p. 4/6, Annexe A (ES 312 000, AC 588 000 dont TA 18 000, RS 500 000 dont DF 250 000, PC 400 000 dont TP 3 000) : transcription fidèle. (P. 5/6, vue au passage pour 28/06 : budget de trésorerie, TI juillet 10 000, août 20 000 ; encaissements 200 000 / 205 000 / 208 000 ; décaissements septembre 301 000 ; TF août 23 000 ; TVA sur ventes juillet 27 000.)

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 188 000 D | a | OK |
| 2 | 173 000 D | c | OK |
| 3 | 15 000 D | b | OK |
| 4 | 312/900 = 0,35 | d | OK |
| 5 | 250/500 = 0,50 | b | OK |
| 6 | invest. en hausse < secteur ; autonomie en hausse = secteur | a | OK |
| 7 | 250/580 = 0,43 | c | OK |
| 8 | 250 + x = 290 → 40 000 D | d | OK |

Distracteurs recalculés (−188 000/191 000/170 000 ; 188 000/170 000/191 000 ; −15 000/21 000/361 000 ; 0,62/0,53/2,88 ; 1,00/0,28/0,80 ; 0,50/0,57/0,26 ; 0/290 000/80 000) : conformes. Q6 : plan 2 × 2 propre.
- MINOR (étage) : en-tête d4, questions d2-d3. Correctif : Q8 (dimensionnement du financement mixte, mise en équation) en `difficulty: 4`.
- MAJOR (doublon de gabarit avec 26/05) : voir la section « Doublons entre les dix missions du chapitre 26 » plus bas.

### 26/07 — 2014-controle ex3 (Dossier 1, Société Tunisienne des Eaux Minérales)
Sondage image : p. 4/8, Annexe A (bilan : 1 250 000 / 1 242 500 / 7 500 ; 1 500 000 dont DF 600 000 / 917 500 / 82 500 ; durées 20/12, 70/60, 30/50 ; « Ratio d'endettement : Dettes financières / Ressources sables » [sic] 40 % / secteur 50 %) : transcription fidèle.
**Point « ratio d'endettement » (vérifié sur l'image)** : le sujet 2014-contrôle définit bien le ratio d'endettement comme **dettes financières ÷ ressources stables** (600 000 ÷ 1 500 000 = 40 %, valeur cohérente), et non DF ÷ ressources propres comme le cours (qui donnerait 600 000 ÷ 900 000 ≈ 66,7 %). La mission n'utilise pas ce ratio : aucun conflit à l'écran. La transcription a normalisé la coquille « Ressources sables » en « Ressources stables » ; signalement facultatif : ajouter « (imprimé « Ressources sables ») » dans la ligne du tableau.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 250 000 D | a | OK |
| 2 | 325 000 D | d | OK |
| 3 | −75 000 D | b | OK |
| 4 | les trois durées alourdissent le BFR | a | OK |
| 5 | rapprocher stockage/clients du secteur, allonger fournisseurs | c | OK |
| 6 | FDR 175 000 − BFR 325 000 = −150 000 D | b | OK |

- MINOR (Q2, explication) : « n'exclure aucune trésorerie du seul côté de l'actif (1 242 500 − 1 000 000 = 242 500 D) » ne décrit pas l'erreur exécutée (on a exclu la trésorerie de l'actif, gardé celle du passif). Correctif : « exclure la seule trésorerie de l'actif (1 242 500 − 1 000 000 = 242 500 D) ».
- MINOR (Q5) : a, b, d contiennent chacune une erreur de principe visible (découvert, payer plus tôt, crédit clients plus long) ; d2 assumé. Rien d'obligatoire.
- Q6 : « finance le solde par ses propres moyens » pour « le solde sera autofinancé » : fidèle et nécessaire à la clé unique (prélèvement sur la trésorerie). OK.
- MAJOR (doublon de gabarit Q1-Q3 avec 26/05, 26/06) : voir « Doublons du chapitre 26 ».

### 26/08 — 2017-controle ex3 (Dossier 1, STYLE CONFECTION)
Sondage image : p. 6/7, Annexes A et B (bilan 1 000 000 / 595 000 dont clients 300 000 / 5 000 ; 1 200 000 dont RP 607 400 / 245 000 dont fournisseurs 200 000 / 155 000 ; ratios 2015 et secteur 95/45, 32/35, 90/100, 60/50, 0,60/0,50 ; données 2016 150 000, 600 000, 100 000, 1 200 000, 800 000 TTC, 1 800 000 TTC) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 350 000 D | c | OK |
| 2 | −150 000 D | b | OK |
| 3 | 600/150 = 4 → 90 j | a | OK |
| 4 | 200/800 × 360 = 90 j | d | OK |
| 5 | 0,506 → 0,51 | b | OK |
| 6 | 607 400 / 1 350 000 = 0,45 | c | OK |
| 7 | MP +45 j (PF −5, F −10, C +10) | a | OK |
| 8 | √(540 000 × 0,096 / 360) = 12 | d | OK |
| 9 | 7 200 − 4 320 = 2 880 D | b | OK |
| 10 | 67 500 − 22 500 = 45 000 D | a | OK |

Distracteurs recalculés (355 000/195 000/550 000 ; +150 000/+160 000/+550 000 ; 45/60/1 440 ; 106/120/60 ; 0,38/0,98/0,61 ; 0,51/0,56/0,35 ; 144/17/24 ; 7 200/1 440/13 680 ; 90 000/67 500/2 880) : conformes, sauf un libellé.
- MINOR (Q9, explication) : « calculer le stock moyen sans le diviser par 2 (13 680 D) » — 13 680 D est le coût TOTAL de la politique actuelle sans la division par 2 (540 000 × 0,096 ÷ 4 + 720), pas une économie. Correctif : « donner le coût actuel calculé avec un stock moyen non divisé par 2 (540 000 × 0,096 ÷ 4 + 4 × 180 = 13 680 D) ».
- MINOR (étage) : en-tête d4, aucune question d4. Correctif : Q9 (coût total à deux politiques, N* à recalculer) en `difficulty: 4`.
- MINOR (donjon) : Q7 redonne 90 jours (clés de Q3 et Q4) dans son énoncé ; émise après elles, pas de fuite en avant. À garder (la comparaison exige les valeurs).
- MAJOR (doublon de gabarit Q1-Q2 avec 26/05, 26/06, 26/07) : voir « Doublons du chapitre 26 ».

### 26/09 — 2017-controle ex5 (Dossier 3, STYLE CONFECTION)
Sondage image : p. 5/7, liste des durées (11,4 / 23,6 / 70,8 / 10,2 / 40 / 9), trésorerie minimale 5 j, 5 350 D/j, 185 200 D : transcription fidèle. FDR actuel 200 000 D (= 1 200 000 − 1 000 000, Annexe A p. 6/7) : posé dans l'énoncé de Q6, fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | durée indépendante de l'activité, × CA/jour | a | OK |
| 2 | 116 − 49 = 67 j | c | OK |
| 3 | 67 + 5 = 72 j | d | OK |
| 4 | 72 × 5 350 = 385 200 D | b | OK |
| 5 | 70,8 j | c | OK |
| 6 | 385 200 − 200 000 = 185 200 D | a | OK |
| 7 | 0,5 × 1 385 200 − 607 400 = 85 200 D | d | OK |
| 8 | (27 000 − 2 000) × 4 = 100 000 D | b | OK |

Distracteurs recalculés (76/165/56,8 ; 62/67/121 ; 358 450/331 700/647 350 ; 67/45,2/0 ; 158 450/131 700/585 200 ; 92 600/185 200/285 200 ; 108 000/25 000/185 200) : conformes.
- MINOR (Q7 → Q8) : l'explication de Q7 (« le reste du besoin est emprunté ») et son énoncé (185 200) donnent l'emprunt de Q8 par une soustraction (185 200 − 85 200 = 100 000 D). Q8 reste soluble seule par le tableau ; correctif : dans l'explication de Q7, retirer « ; le reste du besoin est emprunté ».
- MINOR (Q8, distracteur d) : « 185 200 D » n'est pas tirable des données de Q8 (énoncé autonome : taux, durée, intérêts, annuité) ; c'est l'erreur « distracteur impossible à obtenir avec les données de l'énoncé ». Correctif : d → « 75 000 D » (3 amortissements seulement, oubli de la dernière période : 3 × 25 000) ; explication : « … ou compter trois amortissements au lieu de quatre (75 000 D) ».
- MAJOR (doublons) : Q2 (BFR en jours) = gabarit de 23/05-07 ; Q7 = gabarit de 26/06 Q8 (augmentation de capital pour une autonomie de 0,50 après financement mixte). Voir « Doublons du chapitre 26 ».

### 26/10 — 2018-principale ex5 (Dossier 3, TOP MODEL)
Sondage image : p. 6/10, Annexes D et E (200 000 HTVA 19 %, linéaire 5 ans, CAF 80 500, VR nulle, 10 % ; RP 559 000, DF 145 000, ES 444 000, PC 480 000, TP 20 000 pour 2017 ; table 10 %) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 120 000 D | b | OK |
| 2 | 40 000 D | a | OK |
| 3 | 260 000 − 80 000 = 180 000 D | a | OK |
| 4 | 559/704 = 79,4 % | c | OK |
| 5 | 200/480 = 41,7 % (sous l'hypothèse posée) | b | OK |
| 6 | 105 158 D | d | OK |
| 7 | 2,4845 ans → 2 ans 5 mois 24 j | a | OK |
| 8 | −10 800 + 2 700 + 10 000 = +1 900 D | c | OK |
| 9 | 1 900 − 120 000 = −118 100 D | d | OK |
| 10 | −80 000 + 1 900 × 3,169866 − 118 100 × 0,620921 = −147 308 D | a | OK |

Distracteurs recalculés (158 000/280 000/80 000 ; 47 600/24 000/32 000 ; 47,2/125,9/63,1 % ; 40,0/37,5/54,2 % ; 305 158/202 500/291 461 ; −8 100/+12 700/+7 300 ; −128 100/−120 800/−130 800 ; −195 451/−185 216/−190 500) : conformes.
- MINOR (en-tête) : titre « ⭐⭐⭐ » mais `difficulty: 4` ; et aucune question d4. Correctif : titre « ⭐⭐⭐⭐ » et Q10 (coût net actualisé) en `difficulty: 4`, ou `difficulty: 3` partout.
- MINOR (fidélité, Q5) : l'Annexe E range « Passifs courants 480 000 » et « Trésorerie du passif 20 000 » sur deux lignes sans dire si la première contient la seconde ; les deux lectures équilibrent le bilan (1 184 000 ou 1 204 000). La mission tranche par une hypothèse posée dans l'énoncé (« trésorerie du passif de 20 000 D comprise ») : clé unique sous l'énoncé ; mais l'autre lecture donne 200 000 ÷ 500 000 = 40,0 %, distracteur a, égal au secteur. Rien à changer si l'hypothèse reste écrite ; ajouter à l'explication : « (le sujet ne précise pas si les 480 000 D incluent la trésorerie du passif ; la question le pose). »
- MINOR (Q2, distracteur impossible à obtenir) : 32 000 D vient d'un « coût de financement de 160 000 D » absent de l'énoncé de Q2. Correctif : d → « 16 000 D » (n'amortir que la part autofinancée, 200 000 − 120 000 = 80 000 ; 80 000 ÷ 5) ; explication à l'avenant.
- MINOR (Q7, explication) : les mécanismes de b (4 mois 18 j) et c (5 mois 18 j) ne sont pas nommés (« lire les décimales comme des mois ou des jours » ne les produit pas). Correctif : c → « 2 ans, 5 mois et 25 jours » n'aide pas ; préférer c → « 2 ans, 5 mois et 29 jours » (0,81 mois lu 0,81 × 36 … non) — plus simple : c → « 2 ans et 6 mois » (arrondi au mois) et b → « 2 ans, 4 mois et 26 jours » (0,4845 lu « 4 mois et 84,5 % d'un mois » → 0,845 × 30 ≈ 25… ) ; à défaut d'un mécanisme net, garder les options et écrire l'explication : « Piège courant : arrondir aux mois (2 ans et 6 mois) ou convertir la décimale en jours avec un mois de 30 jours appliqué à 0,4845 au lieu de 0,8137. » — l'auteur choisira des valeurs qu'il sait produire ; aucun impact sur la clé.
- Doublon : Q8-Q10 (flux d'un financement par emprunt, économies d'impôt, coût net actualisé) = gabarit de 23/06 Q6-Q7 (annuités constantes là, in fine ici) : la différence de mode de remboursement suffit, acceptable.

### 26/11 — 2018-controle ex3 (Dossier 1, ESPOIR)
Sondage image : p. 5/8, Annexes B et C (620 000 HTVA 18 %, 230 100, 91 450, 600 000, 40 000, 60 000, 1 300 000 ; bilans 2016/2017) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 30 % | c | OK |
| 2 | 364/1 300 = 28 % | a | OK |
| 3 | 230 100/1 534 000 × 360 = 54 j | b | OK |
| 4 | 91 450/731 600 × 360 = 45 j | d | OK |
| 5 | 600/50 = 12 | a | OK |
| 6 | 30 j | c | OK |
| 7 | 80 000 − 200 000 = −120 000 D | b | OK |
| 8 | raccourcir clients, allonger fournisseurs | b | OK |

- MINOR (Q4, distracteur impossible à obtenir) : « 46,5 jours » (dettes rapportées au coût des matières consommées 600 000 × 1,18) — 600 000 n'est pas dans l'énoncé de Q4. Correctif : c → « 21,5 jours » (dettes rapportées aux ventes TTC : 91 450 ÷ 1 534 000 × 360), symétrique du piège 113,2 j de Q3 ; explication : « … ou rapporter les dettes aux ventes TTC (21,5 jours) ».
- MINOR (Q6, idem) : « 29 jours » (achats 620 000 pris pour consommations) — 620 000 absent de l'énoncé de Q6. Correctif : b → « 60 jours » (stock moyen non divisé par 2 : 360 ÷ (600 000 ÷ 100 000)) ; explication à l'avenant.
- MINOR (Q7, idem) : « −5 000 D » (variation annuelle 2016-2017) — l'énoncé ne donne pas 2016. Correctif : d → « −200 000 D » (oublier le FDR, TN = −BFR) ; explication : « … ou retrancher le seul BFR sans le FDR (−200 000 D) ».
- MINOR (Q8, étage) : les trois distracteurs se réfutent par leur seule justification (découvert accru, crédit clients allongé, immobilisations sur ressources stables) : question d2, pas d3. Correctif : `difficulty: 2`.
- MINOR (en-tête) : titre « ⭐⭐⭐ » mais `difficulty: 4`, et aucune question d4. Correctif : `difficulty: 3` (cohérent avec le contenu) ou titre ⭐⭐⭐⭐ + une question d4.

### 26/12 — 2019-principale ex3 (Dossier 1, ALUMATLAS)
Sondage image : p. 3/10 (tableau 2017 : 0,55 ; 45 j ; 60 j ; achats TTC 1 053 600 ; ventes TTC 3 610 800 ; tableau portes/fenêtres 217 500 / 116 250 / 45 000 / 6 000 / 3 000 et 1 340 000 / 628 000 / 240 000 / 40 000 / 20 000 ; objectifs 25 % et 30 %) et p. 4/10 (MCVU 127, prix 290, « **(arrondir le résultat à l'unité inférieure)** ») : transcription fidèle. Total du bilan 2017 recalculé : 1 300 000 + 158 000 + 451 350 + 101 000 + 90 650 = 2 101 000 D (valeur posée par Q5 : juste).

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 451 350 D | c | OK |
| 2 | 175 600 D | a | OK |
| 3 | +51 890 D | d | OK |
| 4 | 836 000 D | a | OK |
| 5 | 684 000 D | b | OK |
| 6 | +66 000 D | b | OK |
| 7 | 747 860 − 604 400 = 143 460 D | c | OK |
| 8 | 47 250/217 500 = 21,7 % | d | OK |
| 9 | 412 000/1 340 000 = 30,7 % | a | OK |
| 10 | q ≥ 48 000/54,5 = 880,7 → 881 | b | OK (voir point tranché) |

**Point signalé — Q10, 880 contre 881 (tranché) :** le sujet impose « arrondir à l'unité inférieure », soit 880 portes. Or 880 portes donnent 127 × 880 − 48 000 = 63 760 D pour 255 200 D de CA, soit 24,98 % : l'objectif « au moins 25 % » n'est pas atteint ; la consigne du sujet est un arrondi de correction, mathématiquement fautif. La mission pose « le plus petit nombre entier » atteignant « au moins 25 % » : 881 est la seule réponse juste à la question écrite, et 880 n'est pas parmi les options (aucune double clé). Fidélité acceptable. MINOR : ajouter à l'explication « Le sujet demandait d'arrondir à l'unité inférieure (880) ; on retient ici le plus petit entier qui atteint vraiment 25 %. »

- MINOR (distracteurs impossibles à obtenir, Q1, Q2, Q4, Q5) : l'auteur a scindé le tableau du sujet mais gardé des distracteurs qui exploitent les données retirées. Q1 : 131 700 (achats) et 601 800 (délai 60 j) absents de l'énoncé ; Q2 : 601 800 (ventes) et 131 700 (délai 45 j) absents ; Q4 : 1 155 550 (total du bilan) et 715 000 (emplois stables) absents ; Q5 : 805 000 (passe par 715 000, donc par les emplois stables) absent. Correctif : donner dans Q1 et Q2 le tableau complet du sujet (« ventes nettes TTC 3 610 800 D, achats nets TTC 1 053 600 D, délai clients 45 jours, délai fournisseurs 60 jours ») ; ajouter dans Q4 « Son total de bilan est de 2 101 000 D et ses emplois stables de 1 300 000 D » ; dans Q5 « ses emplois stables de 1 300 000 D ». Aucune clé ne change. Q1-Q2 : la TVA de 18 % n'est pas donnée (382 500 et 148 814 la supposent) : ajouter « (TVA 18 %) ».
- MINOR (donjon) : Q5 a pour option a « 836 000 D », clé de Q4 (émise avant, sans fuite en avant).
- MINOR (en-tête) : titre « ⭐⭐⭐ » mais `difficulty: 4`, aucune question d4. Correctif : Q10 en `difficulty: 4` et titre ⭐⭐⭐⭐.

### 26/13 — 2019-principale ex5 (Dossier 3, ALUMATLAS)
Sondage image : p. 9/10, Annexes 5 et 6 (intérêts A 12 600 / 9 450 / 6 300 / 3 150 ; économie 3 937,5 ; décaissements nets 41 812,5 / 39 450 / 37 087,5 / 34 725 / 32 362,5 ; coefficients 12 % ; B : amortissement 1 = 24 569,625, intérêts 12 543,038 / 9 840,379 / 6 867,454 / 3 597,254, économie 5 = 899,314, actualisés 31 981,803 … 21 942,579) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 58 666,01 × 1,08 = 63 359,29 → 63 360 D | a | OK |
| 2 | 30 000 D | b | OK |
| 3 | 1 736 000 − 1 550 000 = 186 000 D | a | OK |
| 4 | 951 600 / 1 736 000 = 54,8 % | b | OK |
| 5 | 30 000 + 6 300 − 1 575 = 34 725 D | a | OK |
| 6 | 39 569,63 D | c | OK |
| 7 | 39 569,625 − 3 750 = 35 819,63 D | d | OK |
| 8 | 135 612 D | c | OK |
| 9 | 187 500 D | a | OK |
| 10 | −115 782 D (flux an 5 = 151 954,69, conforme à l'Annexe 7) | d | OK |

Distracteurs recalculés au script (58 667/50 000/14 693 ; 37 500/45 750/41 812,5 ; 36 000/436 000/286 000 ; 60,0/63,5/49,1 % ; 36 300/41 812,5/37 087,5 ; 30 000/45 000/47 320,62 ; 39 569,63/29 677,22/20 819,63 ; 185 438/144 768/150 725 ; 62 500/237 500/200 000 ; −127 047/−222 174/−80 317) : conformes.

**Point signalé — hypothèse de Q4 (« les prélèvements pour l'investissement ne modifient pas les ressources propres du bilan ») — tranché : fidèle.** Le sujet appelle « prélèvements sur les fonds propres » la capitalisation des placements (63 360 D) et le retrait de 36 640 D de disponibilités : ce sont des emplois d'actifs détenus, pas une diminution des capitaux propres ; la lecture attendue (FDR après = 1 586 000 + 150 000 − 1 300 000 − 250 000 = 186 000 D ; autonomie = 951 600 ÷ 1 736 000 = 54,8 %) est celle de la mission. L'hypothèse ne fait qu'expliciter cette lecture ; sans elle, la lecture « RP − 100 000 » (49,1 %, distracteur d) renverserait le verdict. À garder. Réserve mineure : si les placements figuraient en immobilisations financières, leur réalisation réduirait aussi les emplois stables ; le sujet ne le dit pas, la mission non plus — rien à changer.

- MINOR (distracteurs impossibles à obtenir) : Q1 « 14 693 D » exige (1,08)⁵ = 1,469 328, absent de l'énoncé (qui ne donne que 5,866 601 et 1,08) ; Q6 « 47 320,62 D » exige le facteur 0,315 470 8, absent. Correctif : Q1, ajouter « et (1,08)⁵ = 1,469 328 » aux données ; Q6, ajouter « (pour n = 4 : 0,315 470 8) ».
- MINOR (en-tête) : titre « ⭐⭐⭐ » mais `difficulty: 4`, aucune question d4. Correctif : Q10 en `difficulty: 4` et titre ⭐⭐⭐⭐.
- MINOR (donjon) : Q7 et Q10 donnent l'annuité 39 569,625 (clé de Q6), Q8 donne 34 725 (clé de Q5) ; émises après, pas de fuite en avant ; données nécessaires, à garder.
- Le choix de banque (B3 du sujet : A 135 612 contre B 133 439 → banque B) n'est pas posé ; Q8 n'en calcule que la moitié. Suggestion facultative, pas un défaut.

### 26/14 — 2019-controle ex3 (Dossier 1, SOLTAN MEUBLE)
Sondage image : p. 9/10, Annexe 3 (2 442 000 / 2 408 000 ; secteur 30 525 000, 52 000 000, variations 7 100 000 et 14 375 000 ; parts 6,4 % et 4,5 % ; −1,6 point ; −68 000) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 3 000 D | a | OK |
| 2 | 358 344 D | b | OK |
| 3 | hausse du coût variable unitaire | a | OK |
| 4 | 882 000 D | b | OK |
| 5 | 282 000 D | d | OK |
| 6 | 8,0 % | c | OK |
| 7 | 6,4 → 4,5 : −1,9 point | a | OK |
| 8 | 882 000 − 961 404 = −79 404 D | c | OK |

- **MAJOR (placement / chapitre)** : aucune question ne mobilise le chapitre 26 (bilan fonctionnel, ratios de structure, de liquidité, de rotation) : prix unitaire, marge sur coût variable, résultat d'exploitation, part de marché relèvent des chapitres 09, 11 et 13. L'affectation « 26+11+09 » ne tient pas pour le 26. Correctif : déplacer la mission en `09-couts-partiels/exercices/07-examen-2019-controle-ex3-…` (le chapitre 09 n'en porte que deux), ou en 11.
- MAJOR (Q7, forme) : la question demande « de combien de points » ; une seule option est exprimée en points de part de marché (a), les trois autres parlent d'une autre grandeur (« % de part de marché », « % du chiffre d'affaires », « % pour le secteur ») : la clé se lit sans calcul. Correctif, options homogènes : a « −1,9 point » (clé) ; b « +1,9 point » (soustraction inversée) ; c « −29,7 points » (variation relative de la part lue en points) ; d « −2,8 points » (taux d'évolution du CA de l'entreprise, −68 000 ÷ 2 408 000, pris pour la variation de part) ; explication à l'avenant.
- MINOR (Q3, clé la plus courte) : a est la seule option sans « vendue » (« … sur chaque unité ») et la plus courte. Correctif : a → « Une hausse du coût variable unitaire, qui réduit la marge dégagée sur chaque unité vendue ».
- MINOR (distracteurs impossibles à obtenir) : Q1 « 2 700 D » (CA CCH 2016 absent), Q2 « 436 254 D » et « 564 480 D » (autres années/modèle absents), Q6 « 4,4 % » (CA CCH 2016 absent). Correctif : Q1 d → « 2 925 D » (CA total ÷ volume total : 2 340 000 ÷ 800) ; Q2 c → « 649 656 D » (recopier le coût variable) et d → « 64,4 % » non (unité) — plutôt d → « 368 344 D » non… Retenir : Q2 options « 358 344 D » (clé), « 1 657 656 D » (somme), « 649 656 D » (coût variable recopié), « −358 344 D » (soustraction inversée) ; Q6 b → « 7,4 % » (2 442 000 ÷ (30 525 000 + 2 442 000), entreprise ajoutée au secteur).
- MINOR (en-tête) : titre « ⭐⭐⭐ » mais `difficulty: 4`, aucune question d4 (et Q6, simple quotient, est étiquetée d3). Correctif : `difficulty: 3` ; Q6 en d2.

### Doublons entre les dix missions du chapitre 26 (et avec les chapitres 23-25)
- **MAJOR — chaîne « FDR → BFR → TN » répétée à l'identique** : 26/05 Q1-Q3, 26/06 Q1-Q3, 26/07 Q1-Q3, 26/08 Q1-Q2 (et 25/05 Q3-Q5, 26/11 Q7) posent les mêmes questions sur un bilan condensé, avec les mêmes trois distracteurs (signe inversé, trésorerie du passif oubliée « par le bas », trésorerie de l'actif rangée en emplois stables ; ou FDR + BFR, trésoreries additionnées). Seuls les nombres changent : six occurrences d'un même gabarit dans deux chapitres. Correctif : garder la chaîne complète dans 26/05 et 26/06 seulement ; dans 26/07, fondre Q1-Q3 en une seule question (« Quelle est la trésorerie nette ? », FDR et BFR à calculer en route) et dans 26/08 supprimer Q2 (TN) en gardant Q1 (BFR) ; libérer ainsi la place pour des questions propres au sujet (26/07 : comparaison du ratio d'endettement DF ÷ RS, 40 % contre 50 % — en donnant la formule du sujet dans l'énoncé ; 26/08 : comparaison 2015-2016 des durées de l'Annexe B).
- **MAJOR — « autonomie financière après un emprunt »** : 26/06 Q7 (80 000 D d'emprunt), 26/08 Q6 (emprunt = déficit de TN), 26/13 Q4 (150 000 D), et 23/06 Q8 en version endettement : même calcul (RP inchangées ÷ (RS + emprunt)), mêmes distracteurs (emprunt oublié, emprunt compté en RP, total du bilan). Correctif : garder 26/06 Q7 et 26/13 Q4 (la seconde porte l'hypothèse sur les prélèvements qui la distingue) ; dans 26/08, remplacer Q6 par la question 4 du sujet (moyens de financement à court terme proposables par la banque : escompte, découvert, crédit de campagne… — QCM de connaissance).
- **MAJOR — « augmentation de capital pour une autonomie de 0,50 après financement mixte »** : 26/06 Q8 (80 000 → 40 000 D) et 26/09 Q7 (185 200 → 85 200 D) : même mise en équation (RP + x = 0,5 × (RS + besoin)), mêmes distracteurs (« moitié du besoin », « tout en capital », « ratio appliqué au total »). Correctif : garder 26/09 Q7 (le sujet 2017 la pose explicitement) et remplacer 26/06 Q8 par sa forme « emprunt » : « Quel est alors le montant de l'emprunt ? » clé 40 000 D — encore trop proche ; mieux : « Le financement par emprunt seul est-il compatible avec une autonomie de 0,50 ? » (oui/non + motif ; clé « Non : l'autonomie tomberait à 0,43 ») — ce qui recoupe Q7 ; à défaut, supprimer 26/06 Q8.
- MINOR — « BFR en jours puis en valeur » (23/05, 23/06, 23/07, 25/06, 26/09 Q2-Q4) : voir 23/07.
- Pas de doublon entre ces missions et les exercices 01-04 du chapitre 26 (formules, seuils, délais génériques).

## Chapitre 27 — tableau de financement

### 27/05 — 2009-controle ex3 (Dossier 1, « Meubles modernes »)
Sondage image : p. 4, Annexe A (bilans 2008/2007, toutes lignes) et Annexe B (remboursement 50 000, capital 50 000, emprunt 150 000, dividendes 30 000, prix de cession 40 000 ; tableau des immobilisations 80/20/—/100, 400/300/100/600, 20/5/—/25) : transcription fidèle. CAF 190 000 : pré-imprimée dans l'Annexe II-A (transcription).

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 190 + 40 + 50 + 150 = 430 000 D | a | OK |
| 2 | 600 − 400 + 100 = 300 000 D | b | OK |
| 3 | 30 + 325 + 50 = 405 000 D | c | OK |
| 4 | 275 000 − 250 000 = +25 000 D | d | OK |
| 5 | 132 000 − 287 000 = −155 000 D | a | OK |
| 6 | −120 000 − 10 000 = −130 000 D | b | OK |
| 7 | BFR ↑ ≫ FDR ↑, écart en concours bancaires | a | OK |

Contrôle croisé : ΔFDR (+25 000) = ΔBFR (+155 000) + ΔTN (−130 000) ✓ ; 430 000 − 405 000 = 25 000 ✓. Distracteurs recalculés (390 000/490 000/280 000 ; 200 000/700 000/240 000 ; 355 000/375 000/725 000 ; −25 000/275 000/225 000 ; +155 000/−287 000/−165 000 ; +130 000/−123 000/−116 000) : conformes.
- MINOR (Q7, distracteur absurde) : d « L'augmentation du capital a été trop forte, ce qui a fait baisser les ressources stables » se contredit. Correctif : d → « Le remboursement de 50 000 D d'emprunt a fait baisser le fonds de roulement de l'exercice » (faux : le FDR a augmenté de 25 000 D).
- MINOR (en-tête) : titre « ⭐⭐⭐ » mais `difficulty: 4`, aucune question d4. Correctif : `difficulty: 3`.
- Pas de doublon gênant avec 01-04 (le gabarit « acquisitions = VO fin − VO début + cessions » existe dans 01 et 02, attendu pour le chapitre).

### 27/06 — 2015-controle ex3 (tableau de financement, équilibre, FDR nécessaire, capital)
Sondage image : p. 5, Annexe 1 et Annexe 3 (ratios de structure : investissement 0,6667 / 0,64 ; financement des ES 1,20 / 1,20 ; **endettement 0,50 / 0,50, sans formule imprimée**) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 476 000 D | a | OK |
| 2 | 446 000 D | d | OK |
| 3 | +30 000 D | a | OK |
| 4 | 244 000 D | b | OK |
| 5 | −106 000 D | c | OK |
| 6 | 1,16 | a | OK |
| 7 | −136 000 D | c | OK |
| 8 | 308 000 D | b | OK |
| 9 | 79 000 D | d | OK |

Contrôle croisé : ΔFR +30 000 = ΔBFR +136 000 + ΔTN −106 000 ✓.
- **Ratio d'endettement (point de l'auteur)** : 0,50 = DF ÷ RS (360 000 ÷ 720 000) ; DF ÷ RP donnerait 1,00. Le sujet 2015-contrôle suppose donc implicitement **DF ÷ RS**, comme 2014-contrôle qui l'écrit (vérifié sur image, p. 4). Sans conséquence ici : la mission ne demande pas ce ratio. Toute mission future qui l'utiliserait devra donner la formule du sujet dans l'énoncé.
- **MAJOR (doublon intra-chapitre)** : Q1, Q2, Q3, Q5 et Q7 reproduisent le gabarit de 27/05 Q1, Q3, Q4, Q6 et Q5 (total ressources → total emplois → ΔFR → ΔTN → ΔBFR), avec les mêmes mécanismes de distracteurs ; seuls les nombres changent. Correctif : garder Q4, Q6, Q8 et Q9 (propres au sujet : équilibre, FDR nécessaire, capital) et une seule question de la chaîne (Q3, ΔFR). Remplacer Q2 et Q5 par la lecture d'une ligne précise du tableau (cessions, remboursements, dividendes).
- **MAJOR (doublon inter-chapitres)** : Q9 (« augmentation de capital pour atteindre un seuil de ratio ») est la 3ᵉ occurrence du gabarit, après 26/06 Q8 et 26/09 Q7. La garder ici (posée par le sujet) et supprimer ou varier 26/06 Q8 (voir « Doublons du chapitre 26 »).
- MINOR : Q8 (FDR nécessaire) suit le gabarit de 26/09 Q4. Acceptable puisque c'est posé par le sujet ; à noter.
- MINOR (distracteur impossible) : Q8, « 458 000 D » repose sur un FR de 150 000 absent de l'énoncé. Correctif : construire ce distracteur sur l'oubli de la trésorerie minimale (BFR seul × CA/jour).
- MINOR (en-tête) : titre « ⭐⭐⭐ » mais `difficulty: 4`, aucune question d4. Correctif : `difficulty: 3`, ou étiqueter Q9 en d4.

## Chapitre 28 — plan, programmes et budgets

### 28/05 — 2009-principale ex4 (Dossier 2, « SARRA », budget de trésorerie)
Sondage image : p. 3, budget des ventes (25 000 / 30 000 / 35 000 × 0,780 = 19 500 / 23 400 / 27 300 ; 20 % comptant, 20 % à 30 j, 60 % à 60 j) et charges de distribution (1 125 / 1 350 / 1 575 ; fixes 1 000 dont 500 d'amortissement) : transcription fidèle. Achats, production et conditions du découvert vérifiés contre la transcription (Ex4).

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 0,60 × 19 500 = 11 700 | a | OK |
| 2 | 11 700 + 4 680 + 5 460 = 21 840 | d | OK |
| 3 | 3 000 + 3 600 + 5 600 = 12 200 | b | OK |
| 4 | 3 900 − 8 750 = −4 850 | c | OK |
| 5 | 3 000 + 4 800 + 1 350 + 500 + 3 750 + 1 400 = 14 800 | a | OK |
| 6 | 125 + 50 = 175 | b | OK |
| 7 | 200 + 50 = 250 | c | OK |
| 8 | 512,50 + 150 = 662,50 | a | OK |

Tous les distracteurs ont été recalculés (10 140 / 17 160 ; 9 200 ; −5 350 / −10 850 / −7 250 ; 15 300 / 15 800 / 13 400 ; 300 et 900 sur le plafond) : ils sont conformes aux mécanismes annoncés. Chaque question se lit seule : les données mensuelles sont redonnées dans chaque énoncé.
- MINOR (tâche répétée dans la mission) : Q6, Q7 et Q8 font trois fois le même calcul (intérêts au prorata + commission). Le sujet le demande mois par mois, mais il pose aussi la question 2 (variation du BFR = déficit + trésorerie minimale de 5 000 D) et la question 3 b (autres sources de financement à court terme), que la mission n'exploite pas. Correctif : remplacer Q6 par la question 2 du sujet (« Solde de janvier −4 850 D, trésorerie minimale 5 000 D : quel besoin à financer ? », clé 9 850 D, arrondi à 10 000 D par le sujet ; distracteurs 150 D, 4 850 D, 5 000 D) et Q7 par une question de connaissance 3 b (escompte, crédit de campagne, facilités de caisse).
- MINOR (en-tête) : titre « ⭐⭐⭐ » mais `difficulty: 4`, aucune question d4. Correctif : `difficulty: 3`.
- Pas de doublon avec 01-04 : ceux-ci ne traitent ni l'amortissement non décaissé ni le coût du découvert.

### 28/06 — 2012-principale ex2 (« LA FALAISE », gestion prévisionnelle)
Sondage image : p. 1 (TVA 18 % ; ventes 10 000 / 10 500 / 11 000 paquets) et p. 5-6 (annexe n° 1 : TVA ventes juillet 27 000 ; trésorerie initiale 10 000 / 20 000 ; encaissements 200 000 / 205 000 / 208 000 ; décaissements septembre 301 000 ; trésorerie finale août 23 000) : transcription fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 12 × 1,25 = 15 | a | OK |
| 2 | 10 500 × 15 = 157 500 | b | OK |
| 3 | 11 000 × 15 × 0,18 = 29 700 | c | OK |
| 4 | 180 000 × 1,18 = 212 400 | a | OK |
| 5 | 20 000 + 205 000 − 23 000 = 202 000 | b | OK |
| 6 | 23 000 + 208 000 − 301 000 = −70 000 | a | OK |
| 7 | 70 000 + 10 000 = 80 000 | d | OK |

- Fidélité de Q1 : le sujet dit seulement « taux de marge de 25 % ». La précision ajoutée (« marge = 25 % du coût d'achat ») est la définition du cours ; elle est fidèle et utile.
- MINOR (distracteurs impossibles à obtenir) : quatre distracteurs reposent sur des données absentes de l'énoncé, ce qui les rend inertes.
  - Q2 « 150 000 D » (10 000 paquets de juillet) ;
  - Q3 « 27 000 D » (TVA de juillet) ;
  - Q4 « 141 600 D » (achats d'août) ;
  - Q7 « 180 000 D » (terrain de 100 000 D, absent de l'énoncé).
  
  Correctifs :
  - Q2 d → « 1 575 000 D » (erreur de virgule) ou « 131 250 D » (15 ÷ 1,2 × 10 500, faux prix) ;
  - Q3 b → « 31 680 D » (TVA calculée sur le prix TTC 17,70 × 11 000 × … ; à recalculer) ou, plus simple, « 1 980 D » (11 000 × 0,18) ;
  - Q4 d → « 32 400 D » (TVA seule) ;
  - Q7 c → « 90 000 D » (minimum ajouté au déficit compté sans la trésorerie initiale : 93 000 − … ; à défaut, « 103 000 D » = 93 000 + 10 000, trésorerie initiale oubliée).
- MINOR (Q6/Q7, même donnée) : Q7 contient entièrement le calcul de Q6 ; la mission compte deux questions là où le sujet en pose une et demie. Le sujet pose aussi la question 5 (financer le besoin de septembre et l'achat du terrain de 100 000 D), qui n'est pas exploitée. Correctif : remplacer Q6 par cette question 5, sous forme de QCM de connaissance (clé : « Le terrain par un financement à long terme, emprunt ou apport, et le déficit de 80 000 D par un concours bancaire à court terme »). Le distracteur « 180 000 D » de Q7 y trouverait alors sa place.
- En-tête cohérent (⭐⭐⭐, difficulty 3, questions d2-d3). Pas de doublon avec 01-04, qui ont les mêmes types de calculs (TVA, TTC, trésorerie finale) mais avec des données distinctes ; c'est attendu pour le chapitre.

### 28/07 — 2013-controle ex5 (Dossier 3, « société moderne de confection »)
Sondage image : p. 7, Annexe 5 (autres encaissements 377 600 / 115 600 / – ; autres décaissements 389 400 / 194 700 / – ; trésorerie initiale de juin 1 600) : transcription fidèle.

Chaîne recalculée :
- trésorerie finale de juin = 1 600 + 424 800 − 448 400 = **−22 000** ;
- juillet = **−27 940** ;
- août = −27 940 + 214 760 − 306 800 = **−119 980**.

Les trois montants d'énoncé (−22 000, 119 980) sont donc fidèles au sujet.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 236 000 × 20 % = 47 200 | a | OK |
| 2 | 94 400 + 84 960 + 35 400 = 214 760 | c | OK |
| 3 | 236 000 + 70 800 = 306 800 | a | OK |
| 4 | −22 000 + 252 480 − 258 420 = −27 940 | b | OK |
| 5 | 220 + 40 = 260 | d | OK |
| 6 | 1 199,80 + 40 = 1 239,80 | a | OK |

Distracteurs recalculés : tous conformes à leur mécanisme (40 000 ; 182 000 / 120 360 ; 260 000 ; −5 940 / −49 940 ; 2 640 / 2 680 ; 14 437,60 / 1 279,80).
- MINOR (Q5 ≈ Q6, même calcul) : Q5 et Q6 appliquent la même formule à deux montants. La question 2 du sujet porte sur le **coût du découvert sur l'ensemble de la période** ; la mission ne la pose pas, et elle omet le mois de juillet.
  Correctif : remplacer Q6 par cette question.
  - Énoncé : « Découverts de 22 000 D, 27 940 D et 119 980 D, un mois chacun, 12 % l'an, 40 D par mois : coût total du découvert ? »
  - Clé : 1 819,20 D, soit (22 000 + 27 940 + 119 980) × 1 % + 3 × 40.
  - Distracteurs :
    - 1 699,20 (commissions oubliées) ;
    - 1 739,20 (une seule commission) ;
    - 1 239,80 (août seul).
- MINOR : la question 3 du sujet (autres sources de financement) n'est pas exploitée. Elle peut servir de QCM de connaissance si une place se libère.
- En-tête cohérent : ⭐⭐⭐, difficulty 3, questions d2 à d3.
- Doublon : Q5/Q6 reprennent le gabarit de 28/05 Q6-Q8 (coût du découvert = intérêts proratisés + commission). C'est acceptable entre deux sujets différents. En revanche, cinq questions de ce type sur deux missions, c'est trop : voir le correctif de 28/05.

### 28/08 — 2014-controle ex5 (Dossier 3, gestion budgétaire)
Sondage image :
- p. 6 : dettes au 31/12/2013 — fournisseurs 236 000, CNSS 125 000, impôts sur salaires 27 000, IS 80 000 en mars, TVA 56 520.
- p. 8 : Annexe 3 — « TVA à payer » **pré-imprimée** 189 000 / 228 600 / 238 500 ; emprunt 75 000 en janvier.

La transcription est fidèle. Les clés de Q1 et Q3 sont imprimées dans l'annexe du sujet, qui demande de les « justifier ». La mission les fait calculer, ce qui reste fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 324 000 − 135 000 = 189 000 | a | OK |
| 2 | en avril, hors trimestre | b | OK |
| 3 | 342 000 − 113 400 = 228 600 | a | OK |
| 4 | 224 200 + 550 000 = 774 200 | c | OK |
| 5 | 236 000 + 1 911 600 = 2 147 600 | a | OK |
| 6 | somme des 7 postes = 1 107 520 | d | OK |

Contrôle de complétude de Q6 contre l'Annexe C : rien ne manque pour janvier. Les impôts sur salaires de janvier sont payés en février, les achats à 60 jours, les charges sociales après le trimestre, et l'emprunt est un encaissement.

- MINOR (distracteurs impossibles à obtenir) :
  - Q3 « 238 500 D » (TVA de mars, absente de l'énoncé) ;
  - Q6 « 1 182 520 D » (charges sociales de janvier, 75 000 D, absentes de l'énoncé de Q6) ;
  - Q6 « 1 579 520 D » (achats TTC de janvier, 472 000 D, absents de l'énoncé).

  Correctifs :
  - Q6 : ajouter à l'énoncé « achats de janvier 472 000 D TTC ; charges sociales de janvier 75 000 D, payables le mois qui suit le trimestre ». Les deux distracteurs deviennent alors des pièges réels.
  - Q3 b → « 113 400 D » (total des TVA déductibles donné comme TVA à payer).
- MINOR (titre qui promet plus que la mission) : le titre annonce un « budget de trésorerie trimestriel », mais aucune question ne calcule un solde ni une trésorerie finale. Le cœur du sujet (synthèse avec trésorerie initiale −75 000, question 3 « conclusion ») n'est pas exploité.

  Correctif : ajouter Q7 « Trésorerie initiale −75 000 D ; encaissements de janvier 937 400 D (212 400 + 650 000 + 75 000) ; décaissements 1 107 520 D. Trésorerie finale de janvier ? »
  - clé : −245 120 D ;
  - distracteurs :
    - −170 120 (trésorerie initiale oubliée) ;
    - −95 120 (trésorerie initiale comptée en positif) ;
    - −320 120 (emprunt oublié).

  Si possible, l'étiqueter d4 pour justifier ⭐⭐⭐.
- MINOR (rédaction) : Q4, « (hors emprunt) » est inutile en février (l'emprunt est encaissé en janvier) et fait douter l'élève. Le supprimer.
- En-tête : ⭐⭐⭐ et difficulty 3 sont cohérents. Pas de doublon avec 01-04 ; 04 Q5 (TVA avec investissement et crédit antérieur) est voisin de Q1, mais les données diffèrent.

### 28/09 — 2016-principale ex4 (Dossier 2, « Meubles de la nouvelle époque », investissement et financement)
Sondage image :
- p. 6, Annexe A (tous les budgets) : fidèle ;
- p. 7, Annexe C (les deux tableaux de remboursement, dont l'intérêt de la période 5 imprimé 10 072,312) : fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 187 500 + 120 000 = 307 500 | a | OK |
| 2 | janvier → mars : 2 mois | b | OK |
| 3 | 700 000 − 420 000 = 280 000 | d | OK |
| 4 | 1 165 667 + 74 511 − 720 000 = 520 178 (520 177,52) | a | OK |
| 5 | 720 000 ÷ 307 500 = 2,3415 → 2 a 4 m 3 j | c | OK |
| 6 | 14 400 − 135 000 → crédit 120 600 | a | OK |
| 7 | 47 200 − 866 682 = −819 482 | d | OK |
| 8 | 106 200 − 54 782 = +51 418 | c | OK |
| 9 | 42 000 ÷ 420 000 = 10 % | b | OK |
| 10 | 126 000 | c | OK |

**Point de l'auteur — trésorerie initiale (tranché sur image p. 6 et sur le texte du dossier).** L'Annexe A ne donne aucune trésorerie initiale. Le sujet demande « le budget de trésorerie (variation de la trésorerie) » et précise seulement que le découvert autorisé est « entièrement utilisé », sans montant. Ne demander que des soldes mensuels (Q7, Q8) est donc **fidèle**. Aucune trésorerie finale ne pouvait être demandée.

- **MAJOR (placement)** : 6 questions sur 10 évaluent des notions d'autres chapitres :
  - Q1, Q4, Q5 : cash-flow, VAN, DRCI (cours du chapitre 21) ;
  - Q3, Q9, Q10 : financement par capital et emprunt, taux, intérêts (chapitre 22).

  Le cours du chapitre 28 ne mentionne ni VAN ni délai de récupération. Cela fausse la mesure de maîtrise du chapitre, comme en 26/14. Correctif : scinder.
  - Partie A (Q1, Q4, Q5) → mission du chapitre 21.
  - Partie B-b (Q3, Q9, Q10) → mission du chapitre 22.
  - Garder en 28/09 Q2, Q6, Q7, Q8, complétées par les questions B-a du sujet :
    - délai fournisseurs : 60 jours ;
    - pourquoi les amortissements ne sont pas décaissés ;
    - solde de février +34 218 D ;
    - variation trimestrielle −733 846 D.

  À défaut, déplacer la mission entière au chapitre 29 (cas de synthèse).
- MINOR (distracteurs impossibles à obtenir) :
  - Q7 « −829 482 D » et Q8 « +41 418 D » reposent sur l'amortissement de 10 000 D, dont l'énoncé ne donne pas le montant (« l'amortissement n'est pas décaissé »). Correctif : écrire « amortissement du matériel 10 000 D, non décaissé ».
  - Q9 « 26,4 % » vient de l'annuité constante de la 1ʳᵉ proposition (110 795 D), absente de l'énoncé. L'explication (« rapporter l'annuité au capital ») est fausse pour les données de la question : l'annuité de la période donnée est 126 000 D, soit 30 %. Correctif : d → « 30 % », explication « (42 000 + 84 000) ÷ 420 000 ».
  - Q10 « 133 975 D » (intérêts de la 1ʳᵉ proposition) est absent de l'énoncé.
- MINOR (Q10, difficulté et intérêt) : additionner cinq nombres donnés n'est pas d3 et ne traite pas le « choix du remboursement » du titre. Correctif : donner les deux séries d'intérêts (proposition 1 : 133 975 D au total ; proposition 2 : les cinq montants) et demander « Quelle proposition coûte le moins en intérêts, et de combien ? ». Clé : « La 2ᵉ, 7 975 D de moins ». C'est la question 4-5 du sujet ; le distracteur 133 975 y devient légitime.
- MINOR (en-tête) : titre ⭐⭐⭐ mais `difficulty: 4`, sans aucune question d4. Correctif : `difficulty: 3`.

### 28/10 — 2019-controle ex6 (Dossier 4, « SOLTAN MEUBLE »)
Sondage image : p. 10, annexes 5-7.
- Valeurs pré-imprimées : TVA 7 125 ×3 ; 38 000 ; crédit 17 575 ; autres charges 68 625 ×3 ; investissement 238 000 ; TVA décaissée 19 950 / – / 2 470 ; trésorerie initiale 180 000 ; décaissements de mars 237 695.
- Verdict : transcription fidèle.
- Les clés de Q1 (17 575), Q3 (2 470) et Q5 (237 695) sont imprimées dans les annexes. Le sujet les fait retrouver, ce qui est fidèle.

| Q | ma réponse | clé | verdict |
|---|---|---|---|
| 1 | 71 725 − 54 150 = crédit 17 575 | a | OK |
| 2 | 30 % × 339 150 = 101 745 | c | OK |
| 3 | 53 770 − 33 725 − 17 575 = 2 470 | b | OK |
| 4 | 81 634 + 118 702,50 + 101 031 = 301 367,50 | a | OK |
| 5 | 66 640 + 99 960 + 68 625 + 2 470 = 237 695 | d | OK |
| 6 | 180 000 + 265 013 − 448 655 = −3 642 | c | OK |
| 7 | découvert court puis placement | a | OK |

Suite recalculée pour Q7 : février 107 020,50, mars 207 285,50. « Légèrement négative puis nettement positive » est exact.

- MINOR (fuite entre questions) : l'énoncé de Q7 (« légèrement négative à la fin de janvier ») donne le signe du résultat de Q6. Le donjon tire au hasard ; si Q7 sort d'abord, Q6 se réduit à choisir entre −3 642 et rien. Correctif : Q7 → « Les trésoreries finales prévues sont −3 642 D en janvier, +107 020 D en février et +207 285 D en mars. Quel conseil… ? ». Ce chiffrage rend Q7 autonome, mais il donne la clé de Q6. Mieux vaut donc fusionner Q6 et Q7, ou donner à Q7 des profils sans montants qui ne correspondent pas exactement à Q6 (« déficit d'un mois de l'ordre de 1 % des décaissements… »). Correctif minimal : retirer le mot « légèrement négative » et écrire « tendue en janvier ».
- MINOR (distracteur absurde) : Q7 d « Réduire immédiatement les ventes à crédit **pour augmenter le déficit** » se réfute par son propre libellé. Correctif : d → « Augmenter le capital dès janvier pour couvrir l'ensemble du trimestre ».
- MINOR (distracteur impossible à obtenir) : Q2 « 85 500 D » repose sur le chiffre d'affaires HT (285 000 D) et le taux de TVA (19 %), absents de l'énoncé. Correctif : soit ajouter à l'énoncé « (285 000 D HT, TVA 19 %) », soit remplacer le distracteur par « 220 447,50 D » (65 % = comptant + 1 mois).
- MINOR (explication imprécise) : dans l'explication de Q6, « une autre sortie de caisse (+51 798 D) » doit nommer la sortie : « les dettes fournisseurs de 55 440 D ».
- MINOR (TVA 19 % absente) : Q1 et Q3 ne disent pas que le taux est de 19 % (et non 18 %, taux des autres sujets). C'est sans effet sur le calcul, puisque les montants sont donnés ; à mentionner seulement si la Q2 est complétée.
- En-tête cohérent : ⭐⭐⭐, difficulté 3, questions d2-d3.

### Doublons du chapitre 28 (missions 05-10 et exercices 01-04)
- MINOR — **TVA à payer ou crédit à reporter** : 28/08 Q1 et Q3, 28/09 Q6, 28/10 Q1 et Q3, avec les mêmes distracteurs (oublier la TVA sur l'investissement, oublier le crédit antérieur). S'y ajoutent 02 Q4 et 04 Q5 (TVA avec crédit antérieur). Cela fait sept occurrences d'un même gabarit dans le chapitre. Le thème l'appelle et les sujets diffèrent, mais 28/10 Q3 recoupe 02 Q4 presque mot pour mot (collectée − déductibles − crédit antérieur). Correctif : dans 28/10, garder Q1 (crédit né d'un investissement) et remplacer Q3 par l'encaissement de mars (101 388 + 117 869,50 + 118 702,50 = 337 960 D, qui égale les ventes TTC de mars : bonne question de compréhension).
- MINOR — **coût du découvert** : 28/05 Q6-Q8 et 28/07 Q5-Q6, soit cinq questions au même calcul. Correctifs : voir 28/05 et 28/07.
- Encaissements échelonnés (28/05, 07, 08, 10) : c'est le cœur du chapitre et les échéanciers diffèrent (30/30/40, 20/40/40, 10/90 à 60 jours, 30/35/35). Pas de doublon à signaler.

## Bilan

**Comptes par gravité** (constats distincts ; les renvois vers une section « Doublons » ne sont pas recomptés) :
- **BLOCKER : 0.**
- **MAJOR : 12.**
- **MINOR : environ 60.**

**Questions re-résolues à l'aveugle : 187 / 187**, sur 25 missions. **Clés fausses : 0.** Toutes les clés sont justes ; les écarts portent sur la forme, la fidélité de détail, le placement et les doublons.

**Liste des MAJOR :**
1. 24/05 — convention de décompte des jours de l'escompte non enseignée (Q1, Q3, Q4, Q5) : donner la règle dans l'énoncé.
2. 24/06 — fuite en avant : Q2-Q3 désignent les effets n° 1 et 3, réponse de Q5. Passer aux effets n° 2 et 3.
3. 26/05 — l'explication de Q5 livre le verdict de Q6.
4. 26/09 — doublons (Q2 = BFR en jours de 23/05-07 ; Q7 = 26/06 Q8).
5. 26/14 — placement : aucune question du chapitre 26. Déplacer.
6. 26/14 Q7 — options d'unités hétérogènes.
7. Chapitre 26 — chaîne FDR → BFR → TN répétée (26/05, 06, 07, 08, plus 25/05 et 26/11).
8. Chapitre 26 — « autonomie après emprunt » répétée (26/06 Q7, 26/08 Q6, 26/13 Q4, 23/06 Q8).
9. Chapitre 26 — « augmentation de capital pour une autonomie de 0,50 » (26/06 Q8, 26/09 Q7).
10. 27/06 — Q1-Q3, Q5, Q7 copient le gabarit de 27/05.
11. 27/06 Q9 — 3ᵉ occurrence du gabarit « capital pour un seuil de ratio ».
12. 28/09 — placement : 6 questions sur 10 relèvent des chapitres 21-22 (VAN, DRCI, emprunt).

**MINOR récurrents :**
- **En-têtes** : 13 missions sur 25 ont `difficulty: 4`, mais **aucune question d4 n'existe dans les 25 missions**.
  - 9 d'entre elles affichent ⭐⭐⭐ : 26/10 à 14, 27/05, 27/06, 28/05, 28/09.
  - 4 affichent ⭐⭐⭐⭐ : 23/06, 23/07, 26/06, 26/08.

  Correctif : soit étiqueter d4 la question la plus dure, soit ramener l'en-tête à 3.
- **Distracteurs impossibles à obtenir** (données absentes de l'énoncé), dans une quinzaine de missions. Exemples : 26/12, 26/14, 28/06, 28/08, 28/09.
- Distracteurs absurdes : 23/05, 27/05, 28/10.
- Mécanismes de distracteurs mal décrits : 26/07, 26/08, 26/10, 28/09 Q9.
- Calculs répétés dans une même mission : 28/05, 28/07.

**Points de l'auteur tranchés :**
- *Réordonnancement* : chaque question se lit seule, sauf les fuites signalées : 24/06 Q2-Q3, 26/05 Q5, 28/10 Q7 (signe de Q6).
- *26/12 Q10* : 881 retenu. 880 ne donne que 24,98 % : l'arrondi « à l'unité inférieure » du sujet est mathématiquement faux, et 880 ne figure pas parmi les options. Ajouter une note dans l'explication.
- *26/13* : l'hypothèse sur les prélèvements sur fonds propres est fidèle (emploi d'actifs existants ; réponses standard : FDR 186 000, autonomie 54,8 %).
- *28/09* : vérifié sur image (p. 6) et dans le texte. Le sujet ne donne **aucune trésorerie initiale**, demande la « variation de la trésorerie » et dit le découvert « entièrement utilisé » sans montant. Se limiter aux soldes mensuels est **fidèle**.
- *Ratio d'endettement* :
  - 2014-contrôle, p. 4 : vérifié sur image, le sujet imprime « Dettes financières / Ressources sables » [sic], soit **DF ÷ RS**, seuils 40 % et 50 %.
  - 2015-contrôle, p. 5 : vérifié sur image, l'Annexe 3 imprime 0,50, sans formule. 0,50 = 360 000 ÷ 720 000 = **DF ÷ RS** ; DF ÷ RP donnerait 1,00.

  Les deux sujets s'écartent donc du cours (DF ÷ RP). Aucune mission A4 ne fait calculer ce ratio sous cette forme sans redonner la formule. Toute mission future devra écrire la formule du sujet dans l'énoncé.

**Transcriptions à corriger** : aucune correction obligatoire. 28 pages ont été sondées sur image (au moins une par mission), toutes fidèles.
- Facultatif : 2014-contrôle, p. 4, « Ressources sables » (imprimé) → transcrit « Ressources stables ». La normalisation est juste, mais ajouter « [sic : « sables » dans l'original] » si la règle R de transcription l'exige.
- Pour mémoire : 2013-principale, p. 6, l'annuité est imprimée 61 361,843 ; la transcription est fidèle, mais 23/06 utilise 61 361,83 (MINOR consigné en 23/06).

## Revérification après corrections de l'auteur (2026-12-11)

Méthode :
- Re-dump de chaque mission listée, puis re-résolution à l'aveugle de toute question nouvelle ou modifiée.
- Script de fuite `audA4/leak.py` : clé numérique d'une question retrouvée dans l'énoncé ou les options d'une autre, ou dans l'explication d'une question antérieure. Les faux positifs par sous-chaîne (« 30 000 » dans « 300 000 ») ont été écartés à la main.
- Contrôle manuel des clés courtes (%, jours, prix unitaires), que le script ne voit pas.
- Contrôle du décompte des termes communs aux options.
- Les 25 en-têtes sont désormais cohérents : `difficulty: 3` et ⭐⭐⭐, sauf 23/05, 25/05 et 25/06 (2 et ⭐⭐). Aucune question n'est d4.

### MAJOR — tous levés
1. **24/05 levé.** La convention de décompte des jours figure dans Q1, Q3, Q4 et Q5. Re-résolution : n = 50 ; 1 800 ; 1 915,20 ; 1 821,24 ; 142 178,76 ; 93,96. Toutes les clés sont justes.
2. **24/06 levé.** Q2-Q3 portent sur les effets n° 2 et 3 (525,70 et 31 474,30 ✓). Q4 donne la clé « 1 et 3 / 2 et 3 / trois » ✓, Q5 la clé « 1 et 3 » ✓, Q6 « dépasse un peu » ✓. Aucun énoncé ne donne 30 000.
3. **26/05 levé.** L'explication de Q5 ne contient plus le verdict de Q6.
4. **26/09 levé.** Q2 porte désormais sur le FDR nécessaire en jours (72 ✓). L'augmentation de capital (85 200 ✓) n'est plus dupliquée en 26/06, où l'ancienne Q8 a été supprimée.
5. et 6. **26/14 → 09/12, levés.** La mission porte sur les coûts partiels. Q7 est entièrement exprimée en points (−1,9 ✓ ; −29,7 et −2,8 sont recalculés). Q3 n'a plus de clé courte.
7. **Chaîne FDR → BFR → TN, levé.** La chaîne complète ne reste qu'en 26/05 et 26/06. 26/07 ne garde que la TN, 26/08 que le BFR.
8. **« Autonomie après emprunt », levé.** L'occurrence de 26/08 est supprimée ; restent 26/06 Q7 et 26/13 Q4.
9. **« Capital pour une autonomie de 0,50 », levé.** Restent 26/09 Q6 et 27/06 Q5, posées par les deux sujets.
10. et 11. **27/06 levés.** La mission passe à 5 questions : ΔFR, BFR, financement des emplois stables, FDR nécessaire, capital. Re-résolution : +30 000 ; 244 000 ; 1,16 ; 308 000 ; 79 000. Toutes justes. Le distracteur 458 000 a disparu.
12. **28/09 → 29/05, levé.** La ligne de source figure dans le `chapter.json` du chapitre 29. Les montants d'amortissement (10 000 D) sont dans Q7-Q8. Q9 d = 30 % ✓. Q10 porte sur la comparaison, clé 7 975 ✓.

Nouvelles questions re-résolues, toutes justes :
- 23/06 : Q1 45 j ; Q2 105 000 ; annuité 61 361,843 dans Q4, Q5 et Q6.
- 23/07 : Q3 49 000, Q4 49 500, Q5 7 000.
- 26/07 Q5 : 40 %.
- 26/13 : Q6 35 819,63 ; Q7 135 612 ; Q9 −115 782.
- 28/05 Q7 : 9 850.
- 28/06 : Q7 80 000, avec les distracteurs 93 000, 103 000 et 60 000.
- 28/07 Q6 : 119 980, avec les distracteurs 123 980, 9 998,33 et 115 980.
- 28/08 Q7 : −245 120, avec les distracteurs −170 120, −95 120 et −320 120.
- 28/10 Q6 : conseil a.
- 26/12 Q10 : la note « 880 → 24,98 % » est ajoutée.

**Clés fausses : 0.**

### Règle de pilotage (tirage aléatoire) — à corriger
1. **23/06, Q3 → Q4, Q5, Q6.** La clé « 8 % » (taux de l'emprunt, que le sujet demande de déterminer) figure dans les énoncés de Q4, Q5 et Q6.
   Correctif : remplacer Q3 par « Emprunt de 245 000 D à 8 %, annuités constantes de 61 361,843 D : quel est le capital restant dû à la fin de la 1ʳᵉ période ? ».
   - Clé : **203 238 D**.
   - Distracteurs : 225 400 D (intérêts retranchés au lieu de l'amortissement), 183 638 D (annuité entière retranchée), 196 000 D (amortissement constant 49 000 D).
   - 203 238 n'apparaît nulle part ailleurs.
2. **25/05, Q2 et Q3.** Même clé « 30 000 D » : trésorerie du passif et FDR, deux résultats calculés et non des données du sujet. Les options de chacune contiennent la clé de l'autre.
   Correctif : Q2 → « Quelle part du total des ressources représente la trésorerie du passif ? ». Clé **10 %** ; distracteurs 40 %, 70 % et 1 %.
   **25/05, Q4 → Q5.** Le distracteur « 27 000 D » de Q4, et son explication, donnent la valeur absolue de la clé de Q5 (−27 000).
   Correctif : Q4 c → « 54 000 D » (trésorerie de l'actif retranchée : 147 000 − 90 000 − 3 000), avec l'explication correspondante.
3. **26/05, Q2 et Q7.** Même clé « 50 000 D » (BFR, augmentation de capital), et l'explication de Q2 cite 50 000.
   Correctif : Q7 → « Quelles seront les ressources stables après l'augmentation de capital ? ». Clé **410 000 D** ; distracteurs 400 000 (trésorerie nette nulle visée), 420 000 (+60 000) et 390 000 (+30 000).
4. **26/07, Q1 → Q3.** L'énoncé de Q1 (« l'origine de la **trésorerie négative** ») et son explication (« donc la trésorerie négative ») donnent le signe de la clé de Q3 (−75 000).
   Correctif :
   - énoncé de Q1 → « Que montrent ces durées sur le besoin en fonds de roulement ? » ;
   - explication de Q1 → fin « … expliquent un besoin en fonds de roulement plus lourd que celui du secteur ».
5. **26/08, Q2 et Q3.** Même clé « 90 jours » : stockage des matières premières et crédit fournisseurs, deux résultats calculés.
   Correctif : fusionner Q2 et Q3 en une question, « Quelles sont la durée de stockage des matières premières et la durée du crédit fournisseurs ? ». Clé « 90 jours et 90 jours » ; distracteurs « 90 j et 106 j » (achats HT), « 45 j et 90 j », « 90 j et 120 j ».
   **26/08, Q9, explication fausse.** Elle annonce le piège « 2 880 D », mais l'option d est « 1 440 D ».
   Correctif : « … ou confondre la baisse du stock avec l'écart de coût de passation (1 440 D) ».
6. **28/06, Q1 → Q2, Q3.** La clé « 15 D » (prix de vente HT, que le sujet demande de calculer) figure dans les énoncés de Q2 et Q3.
   Correctif : dans Q2 et Q3, remplacer « vend sa lessive 15 D hors TVA le paquet » par « achète sa lessive 12 D le paquet et la revend avec un taux de marge de 25 % du coût d'achat ». Le distracteur 168 000 D (prix de 16 D) devient ainsi obtenable.
7. **29/05, Q9 → Q10.** La clé « 10 % » (taux de l'emprunt, demandé par le sujet) figure dans l'énoncé de Q10 (« emprunt de 420 000 D à 10 % »).
   Correctif : supprimer « à 10 % » de Q10, qui donne déjà les intérêts.
   **29/05, Q10, décompte des termes.** « amortissements constants » apparaît en a et c, « 7 975 D » en a et b : le vote désigne a, la clé.
   Correctif : d → « Les annuités constantes, 126 000 D de moins », ce qui donne deux occurrences de chaque terme.
8. **28/10, Q4, explication devenue inexacte.** « Dettes fournisseurs de 55 440 D déjà soldées en **janvier** » : le sujet les paie 55 440 D en janvier et 55 440 D en février.
   Correctif : « … déjà soldées en février (55 440 D en janvier, 55 440 D en février) ».
   **28/10, Q6 (facultatif).** « redevient nettement excédentaire » laisse entendre un mois de janvier déficitaire (signe de Q5).
   Correctif : « puis nettement excédentaire en février et en mars ».

### Transcription
**2014-controle.md — [sic] mal placé.** Vérifié sur l'image p. 4 :
- le bilan imprime « Ressources stables (1) », correctement ;
- la coquille « Ressources sables » se trouve au dénominateur de la ligne « Ratio d'endettement ».

Correctif :
- ligne 107 : « Ressources sables [sic] (1) » → « Ressources stables (1) » ;
- ligne du ratio : « Dettes financières / Ressources stables » → « Dettes financières / Ressources sables [sic] ».

### OK sans réserve
23/05, 23/07, 24/05, 24/06, 25/06, 26/06, 26/09, 26/10, 26/11, 26/12, 26/13, 27/05, 27/06, 28/07, 28/08, 09/12.

Remarques non bloquantes :
- 25/06 : clé « 40 jours » en Q2 et Q3, mais D4 = 40 jours est une donnée du schéma : accepté par la règle.
- 28/05 : Q7 donne « encaissements 3 900 / décaissements 8 750 », d'où Q5 se déduit par une soustraction. Ce n'est pas la clé littérale ; à surveiller.
- 28/08 Q2 : la clé b est l'option la plus courte (47 caractères contre 56 à 65). Facultatif : allonger b, par exemple « En avril 2014, en une seule fois, donc hors du budget du trimestre ».
- 09/12 Q2 : virgule manquante dans l'explication (« (1 657 656 D) recopier »).
- `content/CATALOGUE.md` est à régénérer (`content:catalogue`) après le déplacement 26/14 → 09/12 et 28/09 → 29/05.
