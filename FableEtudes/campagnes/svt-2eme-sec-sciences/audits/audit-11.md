# Audit à l'aveugle — 11-developpement-durable (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (1 BLOCKER, 9 MAJOR). Toutes les corrections sont prêtes à appliquer.

- Questions re-résolues avant lecture de la clé : **29 / 29** (5 quiz, 6 pratique, 6 boss, 6 révision, 6 défi). **Clés fausses : 0.** Une question à deux ordres défendables (B1).
- `verifier-chapitre.sh 11` : check, qa, figures, patron à 0 ; clé strictement la plus longue 0/22 ; paires proches 0.
- 9 figures rendues et regardées (`/tmp/claude-0/s/213134801821/scratchpad/svt/audit-11/`) : toutes vraies ; un chevauchement de textes (m1).
- Bilan : 1 BLOCKER, 9 MAJOR, 12 MINOR.

Longueurs des options proposées mesurées : la clé n'est jamais strictement la plus longue. Dans les options ci-dessous, **[clé]** marque la bonne réponse. Garder les lettres de clé actuelles.

## BLOCKER

**B1. `exercices/03-revision.json` q1 : deux ordres défendables.** « La matière organique s'accumule dans le lac » peut venir en premier (clé), mais aussi après la chute de l'oxygène : le manuel dit que, si le rejet est trop important, « la dégradation de la matière organique est très lente », donc la matière s'accumule *parce que* l'oxygène manque. L'explication dit d'ailleurs « arrive », pas « s'accumule ».
→ Énoncé : « Voici ce qui se passe dans un lac situé près d'une ville. Remets les évènements dans l'ordre. »
→ Option b : « Des égouts y déversent beaucoup de matière organique ». Ordre inchangé : b, d, a, c.
→ Explication : « Les égouts apportent de la matière organique ; des bactéries aérobies s'en nourrissent, se multiplient et consomment l'oxygène ; privés d'oxygène, la plupart des animaux disparaissent. Des algues peuvent alors prendre la place : le lac est eutrophisé. »

## MAJOR

**M1. `cours.md`, pollution de l'eau : l'eutrophisation est ramenée à la matière organique et à la perte d'oxygène.** Sa cause principale, l'excès de nitrates et de phosphates, n'est dite nulle part ; le tableau cite ces engrais sans aucun effet, et rien n'explique d'où viennent les algues. Le « À retenir » pose « en excès, c'est l'eutrophisation ». La fiche (§6) demande de ne pas exclure ces causes.
→ Définition : « **Eutrophisation** — dégradation d'une eau trop chargée en matière organique ou en engrais (nitrates, phosphates) : l'oxygène devient très faible ; la plupart des animaux et des herbes aquatiques disparaissent au profit d'algues responsables d'odeurs nauséabondes. »
→ Après l'exemple « Exploiter les deux courbes », ajouter : « Les nitrates et les phosphates nourrissent les algues, qui prolifèrent. Quand elles meurent, les bactéries dégradent aussi cette matière et consomment encore de l'oxygène. »
→ À retenir : « La matière organique rejetée fait proliférer des bactéries qui consomment l'oxygène ; un excès de cette matière ou d'engrais mène à l'eutrophisation. »
→ `resume.md` : « … consomment l'oxygène ; un excès de matière organique ou d'engrais mène à l'eutrophisation. »

**M2. `cours.md`, salinisation : l'étape qui concentre le sel manque.** Le cours passe de « l'eau n'est pas évacuée » à « le sel s'accumule » sans l'évaporation. De plus, la phrase sous la figure dit que le sel « reste en haut », le « À retenir » que « les sels montent ». L'évaporation est déjà enseignée au chapitre 04.
→ Phrase sous la figure : « Le sel arrive avec l'eau d'arrosage. L'eau s'évapore ou est absorbée par les plantes ; le sel, lui, reste en haut du sol, là où sont les racines. »
→ Exemple, étape 2 : « **Condition** : sans drainage, rien n'emporte ce sel ; l'eau s'évapore et le sel s'accumule en surface, arrosage après arrosage. »
→ À retenir : « Eau saumâtre et absence de drainage : les sels s'accumulent en surface et les plantes souffrent comme d'une sécheresse. »

**M3. `cours.md`, chaînes alimentaires : le `::: verifie` « les nitrates » introduit une notion nouvelle.** Les nitrates dans les nappes et le danger pour le nourrisson n'apparaissent que dans cette question et sa réponse, et ils sont sans rapport avec la concentration le long d'une chaîne.
→ Dans la section « pollution de l'eau », avant le piège : « Les **nitrates** des engrais atteignent aussi les nappes des régions de forte production agricole et se retrouvent dans l'eau potable. À forte dose, ils provoquent chez le nourrisson une asphyxie et de nombreux troubles. »
→ Nouveau `verifie`, titre « À toi : le premier saut ». Question : « Le zooplancton contient 20 fois plus de pesticide que le phytoplancton, alors qu'ils vivent dans la même eau. Pourquoi ? » Réponse : « Le zooplancton mange de grandes quantités de phytoplancton. Le pesticide n'est pas dégradé : celui de chaque repas s'ajoute au précédent. »

**M4. `exercices/04-defi.json` q6 double `quiz.json` q3.** Même clé (ozone formé à partir de gaz sous la lumière) et mêmes leurres (rejeté par les véhicules, descendu d'altitude) ; le tableau n'est pas nécessaire pour répondre.
→ Garder le tableau. Question : « La ville veut abaisser le pic d'ozone de 14 h. Quelle mesure agit sur sa cause ? »
 a « Arrêter les véhicules à 14 h, car ils rejettent l'ozone à cette heure »
 b « Arroser les rues le soir, car l'ozone se forme après le coucher du soleil »
 c « Ne rien changer, car cet ozone protège la ville contre les ultraviolets »
 d **[clé]** « Réduire la circulation du matin, car ses gaz servent à former l'ozone »
→ Explication : « L'ozone nocif n'est pas rejeté tel quel : il se forme sous la lumière à partir de gaz émis plus tôt, surtout par la circulation. On agit donc le matin, sur ces gaz. L'ozone qui protège des ultraviolets est celui d'altitude, pas celui que l'on respire. » Étiquettes a, b, c : `ozone-confondu` (inchangées).

**M5. `exercices/04-defi.json` q3 : redite du cours et leurres absurdes.** La question reprend le piège « le polluant se dilue » et l'exemple des cormorans. « Se multiplie tout seul », « changent en un autre gaz » (un pesticide n'est pas un gaz) s'éliminent sans la notion.
→ Énoncé : « Un pesticide non dégradable pollue une baie. Lequel de ces êtres vivants en contiendra la plus forte concentration ? »
 a **[clé]** « Un oiseau qui mange des poissons prédateurs »
 b « Une algue, baignée toute la journée dans l'eau polluée »
 c « Un gros poisson qui se nourrit seulement d'algues »
 d « Un petit poisson qui se nourrit de zooplancton »
→ Explication : « La concentration augmente à chaque niveau trophique. L'oiseau est au bout de la chaîne la plus longue. Ni la taille ni le contact avec l'eau ne comptent autant que la place dans la chaîne. » Étiquette b, c, d : `concentration-chaine-mal-comprise`.

**M6. `exercices/02-boss.json` q3 : réponse évidente sans la notion.** Doubler le troupeau, arracher les dernières touffes ou bâtir un lotissement : le bon sens suffit à un boss.
→ Énoncé : « Une oasis est menacée par le sable, et le pâturage voisin est surpâturé. Quel plan répond aux deux problèmes ? »
 a « Fixer les dunes par des barrières et garder le même nombre de bêtes »
 b **[clé]** « Fixer les dunes par des barrières et limiter le nombre de bêtes »
 c « Réintroduire une espèce menacée et réglementer la chasse autour de l'oasis »
 d « Arroser le pâturage à l'eau saumâtre pour y nourrir tout le troupeau »
→ Explication : « Les barrières freinent le sable ; une charge plus faible laisse la végétation repousser. Garder le même troupeau laisse agir le surpâturage ; l'eau saumâtre ajouterait la salinisation ; la réintroduction et la chasse réglementée protègent la faune, pas le sol. » Étiquettes : `action-mal-choisie`.

**M7. `quiz.json` q5 rejoue l'exemple corrigé du cours.** Même forêt, même décision, et les deux leurres principaux sont les deux villageois que le cours réfute.
→ Énoncé : « Une nappe d'eau alimente les cultures d'un village. Quelle décision relève du développement durable ? »
 a « Cesser tout pompage et abandonner les cultures » (`notion-reduite`)
 b **[clé]** « Pomper au plus ce que les pluies lui rendent »
 c « Pomper davantage tant que la récolte rapporte bien » (`notion-reduite`)
 d « Creuser des puits plus profonds quand l'eau baisse » (`action-mal-choisie`)
→ Explication : « Le développement durable vise une utilisation durable des ressources en équilibre avec un développement économique : on continue d'irriguer, sans dépasser ce qui se renouvelle. »

**M8. `exercices/01-pratique.json` q5 : leurres absurdes.** N₂, H₂O et O₂ ne sont pas des poisons, et aucun ne porte d'erreur du chapitre.
→ Options : a « SO₂ », b **[clé]** « CO », c « O₃ », d « NO₂ » ; étiquette `polluants-confondus` sur a et d, `ozone-confondu` sur c.
→ Explication : « Le monoxyde de carbone (CO), rejeté par les moteurs à essence, est un poison respiratoire qui peut asphyxier. SO₂ et NO₂ irritent les voies respiratoires ; l'ozone n'est pas rejeté par le moteur. »

**M9. `exercices/04-defi.json` q5, option d absurde** (« a pris la pluie destinée à B »), dans une question d3 du défi.
→ d : « C'est la pluie, et non le troupeau, qui règle le couvert » (étiquette `cause-consequence-confondues`, inchangée). Ajouter à l'explication : « La pluie est la même : elle ne peut pas expliquer l'écart. »

## MINOR

**m1. `cours.md`, figure salinisation : « irrigation à l'eau saumâtre » chevauche « plante qui se fane ».** → remplacer `x="86" y="36"` par `x="20" y="20"` sur le premier texte. Rendu vérifié : `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-11/fix/salinisation.png`.

**m2. `cours.md` et `02-boss.json` q4 : la limite de 350 ppb est donnée comme actuelle**, et « par heure » se lit comme une vitesse.
→ Cours : « La limite tunisienne citée par le manuel, 350 ppb en moyenne sur une heure, n'est pas atteinte sur ce document. »
→ Boss q4, option c : « La limite de 350 ppb est dépassée le lundi à 8 h » ; explication : « … et 170 est sous la limite de 350 ppb citée par le manuel. »

**m3. `02-boss.json` q4 : la clé est la seule option nuancée** (« surtout » contre « seule », « plus de »). → b : « Le pic du lundi est dû surtout aux usines ».

**m4. `02-boss.json` q2.** L'ozone monte jusqu'en avril, puis baisse légèrement en mai ; aucune unité n'est annoncée ; « une même année » n'est pas dans la source.
→ Explication : « De janvier à avril, … ». Énoncé : « Voici les concentrations mensuelles de deux gaz (valeurs approchées, unité non précisée). Que montre la comparaison des deux courbes ? »

**m5. `01-pratique.json` q4 : la clé est la seule option sans « dès » ni « seulement ».** → c : « Quand on peut la sentir ou la voir dans l'air » ; d : « Quand elle vient de la fumée d'une usine ou d'un véhicule ».

**m6. `01-pratique.json` q2 : « la récolte du liège » et « la pêche en mer » ne prennent pas de terres agricoles.** → a « Le surpâturage des parcours », b « La coupe des forêts », c **[clé]** « L'extension des villes », d « La salinisation des sols ». Énoncé : « Autour des villes, des champs deviennent des quartiers et des usines. À l'époque du manuel, quelle activité faisait perdre environ 4000 ha de terres agricoles par an ? »

**m7. `01-pratique.json` q1 : appariement par répétition de mots** (versant/versant, chasse/chasse). → l1 « La pluie creuse des ravines sur une pente nue », r1 « reboiser » ; l4 « Des tirs trop nombreux font disparaître les perdrix ».

**m8. `02-boss.json` q1, option e : « se régénère mieux » est absurde.** → « Les sels de la pluie s'accumulent sur la pente ». Fin de l'explication : « … La salinisation vient d'une irrigation à l'eau saumâtre sans drainage, pas d'un déboisement. »

**m9. Calibration et ordre.**
- `03-revision.json` q2 (reboisement), q3 (parcs urbains) et q6 (cerf) se lisent dans le tableau des actions : d1, pas d2. Ordre à écrire : q2, q3, q6, puis q1, q4, q5.
- `02-boss.json` q5 : options numériques non triées → 5, 8, 40, 600 (clé en b).

**m10. `cours.md`, formulations trop absolues ou imprécises.**
- Métaux : tous ne se concentrent pas ainsi. → « les pesticides non dégradables et des métaux comme le mercure sont de plus en plus concentrés à chaque niveau trophique ».
- « le dernier consommateur en reçoit le plus » → « le dernier consommateur est le plus contaminé ».
- Parcs urbains : « la photosynthèse contribue à diminuer le CO₂ de l'air » ; même verbe dans l'explication de `03-revision.json` q3 (« contribuent à en abaisser la teneur »).
- Déforestation : « coupe du bois » contredit la section 8, où l'on coupe sans détruire. → « coupe excessive du bois ».
- « Vers 1957 » → « En 1957 ».
- Introduction : ajouter la phrase du BILAN absente du cours : « L'explosion démographique et industrielle accentue cette pression. »

**m11. `cours.md`, deux `::: verifie` de simple rappel** (salinisation : citer deux régions ; air : citer deux origines).
→ Salinisation : « Un agriculteur installe un drainage mais garde son eau saumâtre. Que devient le sel ? » / « Une grande partie part avec l'eau évacuée : il s'accumule beaucoup moins en surface. »
→ Air : « Vers 4 h, Bab Saadoun est à environ 23 ppb. Pourquoi si peu ? » / « La circulation est très faible la nuit : la principale source d'oxydes d'azote est presque à l'arrêt. »
→ Exemple « Juger une station » : ajouter le pourquoi à l'étape 2 : « … dans des bassins d'aération, car ces bactéries ont besoin d'oxygène ».

**m12. Étiquettes qui ne disent pas l'erreur.** `quiz.json` q2 option a : retirer `cause-consequence-confondues` (l'élève confond deux atteintes). `quiz.json` q1 option b et `01-pratique.json` q3 options a, b, c : → `salinisation-mal-expliquee`.

## Points demandés

- **Ozone** : ozone nocif, ozone d'altitude et effet de serre ne sont jamais confondus ; l'ozone nocif est partout formé, jamais rejeté. Précurseurs justes (NOx, CO, COV) ; l'erreur du manuel (CO₂, SO₂) n'est pas reprise.
- **Conversions** : 16 km² = 1600 ha, 80 km² = 8000 ha, 264 km² par an, ppb = partie par milliard : justes.
- **Pesticides** : définition élargie juste (insectes, champignons, mauvaises herbes).
- **Salinisation** : étape manquante, M2. **Eutrophisation** : M1 et B1.
- **Concentration** : ×20, ×2,5, ×6, ×5, soit ×1500 ; boss ×15, ×5, ×8, ×40, ×600 : justes. Partage net avec 10-relations-trophiques, qui ne parle ni de polluant ni de concentration ; seuls les niveaux trophiques sont réutilisés.
- **Données datées** : forêts, 4000 ha, 16 km², courbes 2003, 264 000 ha sont datées. Seule la limite de 350 ppb ne l'est pas (m2).
- **Opinion, morale** : aucune question d'opinion ; une réponse évidente, boss q3 (M6).
- **Questions proches du cours** : quiz q4 acceptable (cas transposé à une fromagerie, ne rejoue aucun `verifie`) ; remise en ordre à corriger (B1), puis acceptable ; reboisement et parcs urbains sont du rappel, à classer d1 (m9). L'auteur n'a pas signalé quiz q5, la plus proche de toutes (M7).
- **Doublons avec 05 et 06** : aucun. 05 porte sur le phosphogypse et la comparaison à un témoin, 06 sur le CO₂ et la marée noire ; 04 ne recoupe rien non plus.

## Axes du cours

- **Clarté** : bonne ; 8 notions, une par section (limite atteinte, non dépassée).
- **Compréhension** : patron présent et dans l'ordre dans les 8 sections ; exemples, pièges et vérifications recalculés, justes ; réserves M2, M3, m11.
- **Exhaustivité** : BILAN couvert sauf l'explosion démographique (m10) ; rien hors programme.
- **Expérience** : résumé en 8 puces, une par section.
- **Illustration** : 7 figures de cours et 2 de questions, vraies ; m1 seul défaut.

---

# Contre-audit (commit bcbeaa1d)

**Verdict : PEUT PARTIR.** B1, M1 à M9 et m1 à m12 sont réglés ; 0 BLOCKER, 0 MAJOR. Les questions réécrites ont été re-résolues : clés justes, une seule réponse défendable, clé strictement la plus longue 0/22. m6 : l'ancien énoncé est préférable au mien, qui donnait la réponse.

Restes, MINOR, non bloquants :
- `cours.md`, pollution de l'eau : « On évalue d'ailleurs la pollution organique… » est séparé de l'exemple par le paragraphe sur les algues, et « cette matière » y perd son référent. → Replacer cette phrase juste après l'exemple « Exploiter les deux courbes », avant « Les nitrates et les phosphates nourrissent les algues… ».
- `exercices/04-defi.json` q5, option a : « La pâture est sans effet : même départ » est elliptique. → « Sans effet : A et B partaient du même couvert » (45 caractères, clé 50, leurre le plus long 59).
