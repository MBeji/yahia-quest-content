# Consigne — auteur des missions d'histoire-géographie, Bac Lettres et Économie-gestion, sessions 2020-2026

Dépôt `/home/user/yahia-quest-content`. Lis d'abord : `FableEtudes/campagnes/histoire-geo-bac/brief-auteur.md` (« Ce qui se teste », « Défauts que l'audit rejettera » et les 32 leçons valent ici ;
ses chemins et ses formats, non) ; `.claude/skills/content-engine/references/lecons-des-audits.md` ; `.claude/skills/prof-histoire-geo-lycee/SKILL.md` ; `HG-ROUTAGE.md` (ce dossier : ton lot,
numéros réservés) ; puis, pour chaque chapitre du lot, `cours.md` en entier, `quiz.json` et ses exercices (ils ne se rejouent pas). Deux missions en ligne pour la forme :
`content/philosophie-bac-lettres/04-ilm-haqiqa-namdhaja/exercices/13-*.json` et `20-*.json`.

**Sujets** : `content/programmes-officiels/examens-nationaux/<bac-lettres|bac-eco-gestion>/histoire-geographie/<année>-<session>.md`. Lis aussi les « notes » du lecteur à la fin du fichier.

**Une mission par sujet**, 6 questions (7 si les documents sont riches) : `content/histoire-geo-bac/<chapitre>/exercices/NN-examen-<année>-<principale|controle>-<lettres|eco>-<h1|h2|g1|g2>-<slug>.json`,
`displayOrder` = `NN`. Titre : « 🏛️ بكالوريا 2024 آداب · المراقبة · التاريخ 1 ⭐⭐⭐: … » (ou « اقتصاد وتصرّف », « الرئيسية », « الجغرافيا 2 »). `difficulty` 3, `mode` `boss`, `xpReward` 120, `rewardCoins` 30.
Pas de `gradeSlugs` : les deux sections ont le même programme, chaque élève profite des deux. Le titre ne donne aucune réponse.

**Ce que la mission fait travailler : la copie.** L'épreuve est rédigée (barème imprimé : المعلومات 14، المنهجيّة 4، اللغة 2, sauf autre barème au sujet).
- **مقال** : délimiter le sujet (زمان، مجال، مفاهيم) et voir ce qu'il exclut ; إشكاليّة qui le couvre exactement ; plan qui suit les deux points imprimés ; l'information précise (date, chiffre, acteur, exemple)
  qui prouve une idée de la copie ; un lien cause → effet à placer ou à corriger ; la phrase de bilan ou de transition recevable.
- **دراسة وثائق / نصّ / إحصائيّات** : au moins 4 questions viennent des questions imprimées : الفكرة العامّة, تعريف d'un terme souligné, lecture et calcul sur le document, relation entre deux documents, ce que le document
  ne dit pas et que le cours ajoute, هدف ou وجهة نظر de l'auteur.
- **خريطة / رسم بيانيّ à tracer** : choix du type de graphique, échelle ou valeur à porter, ce que la légende doit contenir, localisation, lecture du résultat. Une valeur à calculer peut être `numeric`.
Au moins deux formats autres que le QCM simple par mission (`multi`, `matching`, `ordering`, `numeric`), jamais deux missions de même enchaînement.

**Règles dures.**
1. Chaque question **se lit seule** : elle redonne la phrase du document ou les lignes utiles du tableau (tableau Markdown court, ou phrase), avec source et année. Citation au mot près entre « ».
2. Un fait, une date, un chiffre vient du cours publié, de la fiche `content/programmes-officiels/programme/bac-lettres/histoire-geo.md` (cherche au `grep`) ou du document imprimé, jamais de ta mémoire.
   Un chiffre récent du sujet contredit souvent celui du manuel (plus ancien) : l'énoncé dit « حسب الجدول، سنة … ».
3. **Doutes de la source, jamais repris comme des faits** : Lettres 2022 contrôle H2 q. 3 « قرار التّقسيم (1948) » (c'est 1947) ; Lettres 2023 principale H1 « غادر السّجن سنة 1919 » ; Lettres 2024 contrôle H2
   (Afghanistan, Reykjavik : dates à recouper avec le cours) ; Lettres 2025 contrôle G2 tableau 3, mortalité infantile de la Chine 1,2 ‰ ; Lettres 2025 contrôle H2 doc 3 « أقلّ بكثير » ; Lettres 2026 principale H2 doc 4
   « بنك اللّوائح الدولية » ; Lettres 2026 contrôle G2 doc 1 (35 522 milliards) ; Éco 2026 contrôle G2 doc 1, part de l'UE 37 et total 67 (incohérent : ne fais rien calculer dessus) ; Éco 2022 contrôle H2, accord de juillet 1968 ;
   Éco 2022 principale G1 (Triade 20 % de la population en 2014, autre valeur au tableau) ; Éco 2023 principale H1 (dates de Hassan ben Saïd) ; et tout ce que signalent les notes du fichier.
4. Causalité : « أدّى إلى », « بسبب » seulement si le cours ou le document l'établit ; un effet ne précède pas sa cause. « الأهمّ » seulement si la source hiérarchise.
5. Sujets sensibles (colonisation, Palestine, partis, personnalités) : les mots du manuel et du sujet, l'opinion attribuée à son auteur.
6. **Aucune fuite** : l'élève voit toute la mission, et les quatre sujets de la session, ensemble (examen blanc). Cherche la clé de chaque question dans les autres énoncés, options, explications et titres.
7. Une seule réponse défendable ; leurres du même genre et de la même période, faux pour une raison qu'on sait nommer. Les « multi » ont 2, 3 ou 4 bonnes réponses, en variant. Un appariement ne se résout ni par le genre
   grammatical, ni par un mot repris, ni par une date. Une `ordering` a un seul ordre possible, sans date affichée.
8. Options mélangées à l'affichage : ni rang ni lettre dans un énoncé ou une explication. L'explication dit pourquoi la clé est juste et pourquoi le leurre tentant ne l'est pas.
9. Clé strictement la plus longue : 20 % des QCM au plus. Difficultés non décroissantes dans la mission (1 → 3), honnêtes : lire un chiffre, c'est 1.

Dans `chapter.json`, ajoute une seule fois à `sources` : « امتحانات البكالوريا الوطنية، وزارة التربية: التاريخ والجغرافيا، شعبتا الآداب والاقتصاد والتصرّف، دورات 2020-2026 ». Ne touche à rien d'autre : ni cours, ni exercice existant.

**Valider**, depuis `/home/user/engine` : `npm run -s content:check`, `npm run -s content:qa:strict 2>&1 | grep histoire-geo` ; depuis le corpus :
`ENGINE=/home/user/engine node --experimental-strip-types FableEtudes/36-gisement-examens-devoirs/outils/lot-lint.mjs <tes fichiers>` et
`npx --prefix ../engine prettier --config ../engine/.prettierrc --write <tes fichiers>`. Scripts : `/tmp/claude-0/s/754491651992/scratchpad/hg-<lot>/` seulement.
Ni git, ni sous-agent, ni corrigé trouvé en ligne. Rends en moins de 15 lignes : nombre de missions, contrôles, clés douteuses à vérifier, sujets ou items laissés.
