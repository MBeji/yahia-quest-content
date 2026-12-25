# Brief — auteur des missions d'examen (Bac philosophie, cinq sections)

Consignes de rôle : `.claude/skills/content-ingest/references/gisement-auteur-examen.md` (les pièges de
géométrie et d'algèbre ne te concernent pas), skill `prof-philo-lycee`. Modèles de ton et de forme : les
missions publiées de `content/philosophie-bac-lettres/*/exercices/*-examen-*.json` (autre couple :
**lecture seule**, et aucune question n'y est reprise).

**Sources** : le `cours.md` de ton chapitre, la section de la fiche
`content/programmes-officiels/programme/bac-math/philosophie.md` qui le porte, les sujets de
`content/programmes-officiels/examens-nationaux/bac-math/philosophie/`, et
`routage-examens.md` (dossier de ce brief). Lis d'abord les exercices et le quiz déjà en place du
chapitre : tes questions ne les rejouent pas. Aucun corrigé n'est disponible : l'explication est la tienne.

**Missions** : une par texte (6 à 7 questions), une par محاولة (5 questions), et les exercices courts
groupés par deux ou trois en deux missions (« التمارين القصيرة », 5 à 6 questions, au moins deux par
exercice, chaque énoncé cite sa session). Fichiers `NN-examen-<session>-<texte|muhawala1|muhawala2>-<slug>.json`
et `NN-examen-tamarin-qasira-<slug>.json` ; `displayOrder` à la suite. Titre : « 🏛️ بكالوريا 2015 · التمرين
الثالث ⭐⭐⭐: … » (ou « السؤال الأوّل »). `boss`, difficulté 3, 120 XP, 30 pièces, avec au moins une
question réellement de difficulté 3.

**Ne tester que ce qui se teste honnêtement.** L'épreuve demande de rédiger ; une question fermée peut porter sur :
le sens d'une notion **dans ce contexte**, la thèse, ce qu'un mot du sujet présuppose, une ضمنيّة, une تبعة, la
différence entre une حجّة de l'auteur et une position qu'il rapporte, la صياغة de l'إشكاليّة, l'argument qui sert ou
dessert une thèse, le contresens, l'ordre d'un raisonnement, la pertinence d'une référence du cours. Jamais « la bonne
réponse » d'une question ouverte : demande **quelle réponse est recevable et pourquoi les autres sortent du sujet**.

**Règles dures**
1. Les citations des sujets sont exactes, au caractère près (elles seront comparées par script), nommées avec auteur et
   titre tels qu'imprimés. Chaque énoncé se lit seul : il redonne la phrase utile.
2. **Aucune citation ni thèse n'est attribuée à un philosophe si elle ne figure pas dans le cours, la fiche ou le
   sujet.** Un sujet « قيل » reste anonyme, même si tu en reconnais l'auteur.
3. Une seule option défendable. Relis chaque distracteur en avocat : s'il se soutient, il change. Il doit être une
   erreur plausible d'élève (contresens, hors-sujet, généralisation, objection prise pour la thèse), jamais une absurdité.
4. Clé : ni la plus longue, ni la plus nuancée, ni seule sans mot absolu (دائما، أبدا، فقط…), ni reprise des mots de
   l'énoncé. Répartis les lettres. Quatre options de longueur voisine et de même patron.
5. Explication : justifie la clé et dit pourquoi chaque erreur en est une, sans citer de lettre ni de rang. Elle ne
   donne pas la clé d'une autre question.
6. Pas d'étiquette inventée ; `misconceptionTag` seulement si le registre en porte une exacte.
7. Varie les tâches : au plus deux missions de même enchaînement, formats `multi`, appariement et ordre admis quand
   ils servent (schéma : skill `content-interactif`).
8. Tout énoncé hors du cours du chapitre donne ce qu'il faut pour répondre.

`chapter.json` : ajoute une seule ligne à `sources[]` :
« المواضيع الرسميّة لامتحان البكالوريا — الشعب العلميّة والاقتصاد والتصرّف، اختبار الفلسفة، وزارة التربية (مدوّنة رسميّة،
إعادة استعمال مع ذكر المصدر) — النسخ: programmes-officiels/examens-nationaux/bac-math/philosophie/ ».

**Valider** depuis `/home/user/engine` : `npm run -s content:check`, `npm run -s content:qa:strict 2>&1 | grep
philosophie-bac/`, puis `node FableEtudes/36-gisement-examens-devoirs/outils/lot-lint.mjs <fichiers>` depuis le corpus.
Écris fichier par fichier (une coupure ne doit rien perdre). Ne touche ni à git, ni à un autre chapitre ; aucun sous-agent.
Rends en moins de 20 lignes : fichiers, nombre de questions, points douteux.
