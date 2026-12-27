# Brief commun des auteurs : `gestion-3eme-sec-eco-gestion` (procédure `campagne`, étape 4)

Tu es l'auteur d'UN chapitre de `content/gestion-3eme-sec-eco-gestion/` (Gestion, 3ᵉ année secondaire, section Économie et gestion,
langue `fr`). D'autres auteurs écrivent en parallèle dans le même arbre : **aucun fichier hors de ton dossier de chapitre** (et de ton
fichier d'étiquettes), pas de git, pas de sous-agent.

## Source

La partie de ton chapitre : `FableEtudes/campagnes/gestion-3eme-sec-eco-gestion/parts/NN.md` (ou, après publication de la fiche, la
section 2.NN de `content/programmes-officiels/programme/3eme-sec-eco-gestion/gestion.md`). On ne rouvre pas le PDF. **Vocabulaire,
définitions, numéros et intitulés de comptes, modèles de documents : ceux du manuel.** Une erreur imprimée (`[sic]`) ne se recopie pas ;
un « complément du lecteur » se re-calcule. Une notion testée est enseignée dans `cours.md` ; une notion ⛔ n'est ni enseignée ni testée
(le programme du Bac ne s'anticipe pas). Les énoncés du manuel sont une matière première : reformule, change l'entreprise et les
données, recalcule. Une valeur choisie par toi n'est pas attribuée au manuel ; un taux ou un montant daté (TVA, CNSS, SMIG, impôt) est
donné dans l'énoncé et annoncé comme donnée de l'exercice.

## À lire avant d'écrire

- `.claude/skills/content-engine/SKILL.md`, puis dans `references/` : `content-schema.md`, `quality-bar.md`, `course-explanation.md`
  (patron de notion), `course-figures.md`, `rewards-and-modes.md`, `expert-exercises.md`, `interactive-formats.md`
  (types `numeric`, `multi`, `matching`, `ordering`, `dropdown`…) ;
- modèle de FORME (fichiers, en-têtes, blocs `:::`) : `content/gestion-bac-eco-gestion/08-couts-complets/` ; puis, en diagonale, le
  chapitre du Bac le plus proche du tien (nommé dans ta consigne) et les chapitres voisins déjà écrits de ce sujet, pour ne poser aucune
  question identique ni simplement re-chiffrée. Le Bac n'est ni modifié ni anticipé.

## Fichiers à écrire dans `content/gestion-3eme-sec-eco-gestion/<slug>/`

`chapter.json` (`title` court sans « Chapitre N », `description`, `displayOrder`, `manuel` {`code`: "229364P00", `pages`}, `sources[]`),
`cours.md`, `resume.md`, `quiz.json` (6 questions, d1-2), `exercices/01-pratique.json` (d1, 50/10), `02-boss.json` (d3, 120/30),
`03-revision.json` (d2, 75/15), `04-defi.json` (d4, 300/60) : 6 questions chacun, en-têtes comme le modèle. Au moins 8 questions
hors QCM sur le chapitre (`numeric` dès qu'il y a un calcul) ; les QCM ont 4 options (`a` à `d`), clés réparties.

- **Cours** : 4 à 8 notions, chacune au patron : ancrer (situation d'une entreprise tunisienne fictive et question) → nommer
  (`::: definition`) → voir (tableau, document commercial en tableau Markdown, ou figure SVG vraie) → `::: exemple` résolu → `::: piege`
  → `::: verifie` → `::: retenir`. Couvre 100 % de l'encadré « À retenir » et de la Synthèse du manuel. Au moins un schéma SVG quand la
  notion est un circuit, un cycle ou une structure.
- **Étiquettes d'erreur** (`misconceptionTag` sur les distracteurs) : aucune n'existe en gestion. Crée-en **4 à 6** pour ton chapitre,
  sans toucher `content/misconceptions.json`, dans `FableEtudes/campagnes/gestion-3eme-sec-eco-gestion/etiquettes/NN.json` :
  `{"gestion.<domaine>.<erreur-en-kebab>": {"subject": "gestion", "labels": {"fr": "Tu …", "en": "You …", "ar": "…"}}}` ; regarde d'abord
  celles des chapitres frères pour les réutiliser. Une étiquette = une erreur précise, en une phrase, avec la bonne règle. Applique
  l'erreur décrite : elle doit mener à CE distracteur. En attendant la fusion, « not declared » sur tes ids n'est pas une erreur.

## Longueur des options, dès l'écriture

Une bonne réponse ne se devine pas à sa longueur : **au plus 20 % des QCM du chapitre ont leur clé strictement la plus longue** (vise
0 à 10 %), et la clé n'est pas non plus systématiquement la plus courte. Écris les 4 options sur la même structure et presque la même
longueur ; ne rallonge pas la clé avec une condition ou un « donc ». Mesure avant de rendre (`python3 extraire.py <slug> --mesure`, même dossier que ce brief) et donne le taux.

## Défauts récurrents à éviter

Cours qui se contredit (tableau, exemple, piège, résumé) ; règle énoncée en absolu ; distracteur absurde, contredit par l'énoncé, aussi
vrai que la clé, ou synonyme d'un autre ; clé seule à porter une marque ; option « consensus » ; explication qui cite une option par sa
lettre ou son rang ; question qui en révèle une autre, ou qui rejoue un `::: verifie` ou un exemple avec la même suite d'étapes ;
difficulté 3-4 sur du rappel (d3 = au moins deux étapes ou un document à interpréter) ; notion testée non enseignée ; plus de 8 notions ;
légende qui cite un repère absent du dessin. Chaque énoncé se lit SEUL (le donjon tire les questions au hasard) : redis l'entreprise, le
document, les données, la méthode et l'arrondi demandé. En gestion, une définition « de cours » a souvent deux réponses défendables :
l'énoncé doit rendre une seule réponse vraie.
Calculs : HT / TTC dits, chaque réduction en cascade dans son ordre, écritures équilibrées, montants à 3 décimales au plus.
Rendu : pas de liste dans une citation (`> - …`), pas de `>` seul, pas de gras sur deux lignes, ligne vide entre un tableau et un `:::`.
Français simple, phrases courtes, tutoiement comme le modèle.

## Valider avant de rendre (depuis `/home/user/engine`)

```bash
npm run -s content:check
npm run -s content:qa:strict 2>&1 | grep -A3 "gestion-3eme-sec-eco-gestion/<ton slug>"
npm run -s content:figures:check 2>&1 | grep "<ton slug>"
npm run -s content:tranche -- --changed --fresh --strict-lessons
```

0 erreur imputable à TON chapitre. Regarde le rendu de tes SVG (`npm run content:figures:preview`, PNG lu avec Read). Calcule chaque clé
deux fois : à la main, puis par un script Python jetable (scratchpad de la session, sous-dossier `auteur-NN/`). Écris les fichiers au
fil de l'eau. Réponse finale : 10 lignes au plus (fichiers, nombre de questions par type, taux de clé la plus longue, doutes).

## Leçons des audits (à appliquer dès l'écriture)

Chapitre 01 (audit du 2026-12-25) :

1. **Compare chaque question à chaque `::: piege`, `::: verifie` et `::: exemple`.** Même situation et même raisonnement avec un autre nom
   ou un autre chiffre : réécris-la. Change la notion mobilisée, l'inconnue ou le sens de la question.
2. **Tableau notion → questions** : chaque notion du cours a au moins une question ; une notion vue dans un seul exercice du manuel n'en
   prend pas cinq.
3. **L'énoncé donne des faits, pas leur nom.** S'il dit « précises, fiables et à jour », il élimine ces options : décris le document,
   laisse l'élève nommer la qualité, le compte ou la nature.
4. **Un mot du cours garde un seul sens** dans le chapitre ; s'il en a deux, définis les deux avant de les tester.
5. **Un `multi` a au moins deux distracteurs plausibles.** Évite les distracteurs trahis par « toujours », « jamais », « se limite à »,
   et la clé seule à reprendre le mot de la définition.
6. **Une figure dit la même chose que le texte** (sens des flèches) ; aucun texte ne touche un bord. Légende obligatoire :
   `::: figure <texte>`, sans « Figure N ».
7. **Une étiquette** se pose seulement si l'erreur décrite mène à CETTE option ; chaque `::: piege` devrait avoir un distracteur étiqueté.
8. **Difficulté 3** = deux étapes ou un document à interpréter ; une définition reconnue vaut 1 ou 2. L'énoncé ne renvoie jamais au
   « manuel », que l'élève n'a pas sous les yeux.

Chapitres 03 et 04 (audits du 2026-12-25) : **le défaut dominant reste la question qui rejoue le cours** (17 MAJOR sur 22). D'où :

9. **Plan avant rédaction.** Écris d'abord, dans ton scratchpad, un tableau de 30 lignes : question → notion → situation → inconnue →
   exemple, piège ou `verifie` du cours le plus proche → ce qui change **en plus** des noms et des nombres (inconnue inversée, document à
   lire, erreur à trouver, cas limite, deux notions combinées). Si la dernière colonne est vide, change la question avant de l'écrire.
   Donne ce tableau dans ton compte rendu.
10. **Entre fichiers du chapitre** : pas deux questions sur le même cas, et aucune question dont l'énoncé donne la réponse d'une autre.
11. **Avec la terminale** : ouvre les questions des chapitres voisins de `content/gestion-bac-eco-gestion/` (lecture seule) ; pas la même
    question rechiffrée.
12. **Rien n'est testé qui ne soit montré** : chaque opération, taux inversé (TTC → HT) ou cas (facture à deux taux) demandé a son exemple
    dans le cours, avec une autre inconnue.
13. **Une seule lecture par énoncé** : précise qui, combien, et comptant ou à crédit. « Chèque reçu d'un client » ne dit pas si la vente est
    d'aujourd'hui.
14. **Varie** le nombre de réponses justes des `multi`, et répartis les clés sur a, b, c, d.
15. **Critères et définitions** : vérifie qu'un critère du cours n'exclut pas un cas que le cours classe dedans. Reprends toute la partie
    « À retenir » de la fiche.

Chapitres 05 à 07 (audits du 2026-12-26), 31 MAJOR dont une vingtaine de rejeux malgré la leçon 9. D'où :

16. **Passe anti-rejeu APRÈS la rédaction, avant de rendre.** Relis les 30 questions une à une, cours ouvert. Pour chacune, écris le bloc du
    cours (phrase, tableau, liste, figure, exemple, piège, `verifie`, résumé) où un élève trouverait la réponse telle quelle ou la même
    suite d'étapes. S'il existe, réécris la question. Une liste ou une figure du cours ne se redonne ni en `ordering` ni en `matching`.
17. **La donnée piège doit servir** : un seuil de remise est atteint dans un cas et manqué dans un autre ; un délai change la décision.
    Sinon, retire-la.
18. **Dans un défi, aucune question de difficulté 1 ou 2.** Boss et défi : deux étapes au moins.
19. **Les options se ressemblent** : si trois options ont un « car », la quatrième aussi.
20. **Tout terme employé dans une question est défini dans le cours**, même si le manuel l'emploie sans le définir (définition donnée comme
    usuelle, jamais attribuée au manuel). Chaque élément de « À retenir » est coché un par un dans le tableau-plan.
21. **Applique l'erreur attendue aux données** : si elle redonne la bonne réponse (même arrondi, seuil non franchi), change les données.
22. **Espace des milliers partout dans le texte lu par l'élève** (« 3 000 D », jamais « 3000 D »). L'avertissement `qa:strict`
    « canonical value not echoed » qui en résulte est un faux positif : ne le contourne pas (ni « 3 000 D, soit 3000 D »).
23. **`multi` : bonnes réponses dispersées** (jamais toutes en tête ; le moteur ne mélange pas les options), une au plus par chapitre dans
    l'ordre a, b, c. **Tableau, figure et texte d'un même exemple portent les mêmes nombres** : relis-les ensemble.
24. **Aucun tableau Markdown dans un énoncé, une option ou une explication** : le moteur l'affiche avec ses barres. Donne les données en
    lignes « • … » séparées par un saut de ligne. Les tableaux restent permis dans `cours.md`.
25. **Un taux défini « × 100 » s'emploie en décimal dans une formule** : écris « 12 % = 0,12 » avant tout « ventes ÷ part » ou « 1 + taux », dans le
    cours ET le résumé. **Toute relation inverse testée est énoncée et montrée** dans un exemple du cours. Au plus 5 ou 6 questions sur 30 pour
    un même calcul.
26. **Un nom de marque inventé peut exister** : prends un mot composé peu probable, ou « une marque », et évite les prénoms seuls et les mots courants
    (Nakhla est une vraie marque de tabac). **La réponse ne doit pas se trouver sans le cours** : si le bon sens ou un mot de l'énoncé suffit, refais.
27. **Test du voisin** (13 majeurs au 20) : pour chaque question, demande-toi si une personne qui n'a pas lu le cours trouve la réponse avec l'énoncé
    seul (mot répété dans la clé, distracteurs absurdes, situation qui se nomme elle-même). Si oui, refais-la : chaque distracteur est une
    erreur qu'un élève fait vraiment. Relis aussi les ⛔ de la fiche avant d'écrire un calcul.
28. **Chapitre qualitatif (RH, commerce, finance)** : l'audit du 23 a rendu 23 majeurs, presque tous sur les questions. Une bonne question y part
    d'une situation neuve et demande un **diagnostic** (quel objectif est manqué, quelle étape a sauté, quelle conséquence suit), jamais « quel est le
    nom de… ». Un calcul n'y a sa place que si la source calcule ; une division sans notion ne compte pas comme question.
29. **Une date, un mot (« convenu », « conclu ») peut ouvrir une seconde réponse** : après rédaction, défends chaque distracteur à voix haute ;
    s'il tient, change l'énoncé. Tout énoncé de prix dit HT ou TTC et la base du taux.
30. **Tout mot technique d'une question est défini dans le cours** du chapitre (ou rappelé d'un mot s'il vient d'un chapitre précédent). Chapitre 27 : « solde » et « soldé » portaient onze questions et n'étaient définis nulle part. Avant de rendre : liste les mots techniques des énoncés et cherche chacun dans `cours.md`.
