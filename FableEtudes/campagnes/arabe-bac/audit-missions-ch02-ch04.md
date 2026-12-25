# Audit — arabe-bac, missions d'examen des chapitres 02 et 04

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : tous les points corrigés ; la contre-vérification a laissé 1 bloquant et 1 mineur, appliqués avec le texte exact de l'auditeur, sans troisième passage (il ne l'a pas demandé).

# Audit des 5 missions d'examen de `arabe-bac` : 30 questions, 0 divergence de clé, 5 BLOQUANTS

**Bilan**

| Fichier | Verdict | Résolues à l'aveugle | Divergences | BLOQUANT | MINEUR |
|---|---|---|---|---|---|
| 02/05 (2012 contrôle) | À CORRIGER | 6 | 0 | 2 | 4 |
| 02/06 (2014 principale) | À CORRIGER (mineurs seulement) | 6 | 0 | 0 | 5 |
| 02/07 (2018 contrôle) | À CORRIGER (mineurs seulement) | 7 | 0 | 0 | 6 |
| 04/05 (2009 contrôle) | À CORRIGER | 6 | 0 | 2 | 6 |
| 04/06 (2019 principale) | À CORRIGER | 5 | 0 | 1 | 4 |

**Vérifié**
- **Citations** : toutes les citations « … » et ”…“ des énoncés, options et explications ont été comparées par script à la transcription, lettres puis tashkeel. Aucun écart de lettres. Un seul écart de tashkeel réel (2014 Q5).
- **Images** : j'ai relu à 180 dpi les pages de texte des cinq sujets. Les passages dont dépend une clé sont conformes. Je n'ai pas relu les pages de questions sur image, sauf celle de 2009 ; pour les autres, je m'appuie sur la transcription.
- **Session et année** : exactes dans les cinq titres. Aucun titre ne livre de clé.
- **Hors QCM** : aucun avis personnel ni إنتاج كتابي déguisé en question.
- **`lot-lint`** : 0 point. Il faut le lancer avec `ENGINE=/home/user/engine node --experimental-strip-types`, sinon il plante ici.
- **`sources[]`** : la ligne des sujets est présente dans les deux chapitres.

Les BLOQUANTS sont des énoncés incomplets, ambigus ou faux. Aucune clé n'est à changer.

---

## 02/05-examen-2012-controle-ulum-handasiyya.json : À CORRIGER

- **Q3, BLOQUANT (l'énoncé ne se lit pas seul).** L'option d (clé) dit « تعليلٌ يسند الفائدة المذكورة », mais aucune فائدة n'est citée. L'option a, « مثالٌ جزئيٌّ على ما سبق ذكره », ne se réfute que si l'on sait que la phrase ouvre le texte.
  - d : « واستقامةً في فكره، لأنّ براهينَها كلّها بَيّنةُ الانتظامِ » (conforme au texte), le reste inchangé.
  - Énoncé : ajouter que « هذا العلمُ هو النّظرُ في المقادير » est la première phrase du texte.
- **Q4, BLOQUANT (clé non prouvée par le passage cité).** La clé parle de « ببراهينَ نظريّةٍ » et l'explication réfute d par « علمٌ يقوم على البراهين ». Or les براهين ne figurent pas dans l'extrait. Aucune autre option n'est pour autant défendable.
  - Énoncé : citer d'abord « ويُبرهن على ما يعرض لذلك من العوارض ببراهينَ هندسيّةٍ ».
  - Clé : « علمٌ ذو براهينَ هندسيّةٍ يُنتفَع به في أعمالٍ ملموسة » (45 caractères ; d en a 48, elle n'est donc pas la plus longue).
- **Q2, MINEUR.** Les titres reprennent les mots des مطالع (« صاحبَها » / « صاحبه », « فروع » / « فرع ») : l'appariement se fait sans lire. Passer en d1 ou reformuler r1 et r2. Langue : « تقوم ثلاث وحداتٍ من النّصّ على هذه المطالع » → « يقوم النّصّ على ثلاث وحداتٍ، هذه مطالعها بالتّرتيب ».
- **Q5, MINEUR.** L'option a, « ليردّهما في ما يلي من الفقرة », et sa réfutation par « ويعقّب بأنّ… » dépendent d'une suite absente de l'énoncé ; « زعموا » la rend même tentante.
  - a : « رأيان يخالفان ما قرّره، يوردهما الكاتب ليردّهما » (44).
- **Q5, MINEUR.** La citation du savon s'arrête en pleine phrase sans `(...)`. La compléter : « الّذي يغسل منه الأقذارَ ويُنقّيه من الأدران ».
- **Q6, MINEUR.**
  - La comparaison avec le savon n'est pas citée, alors que c et d en dépendent. Citer la phrase des شيوخ.
  - La clé est la seule option à reprendre « ترتيب وانتظام », les mots du passage. c : « يضيف التّرتيبَ والانتظامَ سببًا ثانيًا إلى سببٍ ذكره شيوخه » (52, clé 51).

## 02/06-examen-2014-principale-manhaj-tarikh.json : À CORRIGER (mineurs)

- **Q2, MINEUR.** La coupure retire l'antécédent de « ذلك التمحيصُ ». Rétablir « ، ناظرٌ فاحصٌ ومدقّقٌ » (trois mots) à la place de `(...)`.
- **Q3, MINEUR.** « من الأسباب الّتي ذكرها النّصّ » ne dit pas de quoi ce sont les causes. Écrire « من الأسباب الّتي تحجب الحقيقة التّاريخيّة في النّصّ ». L'application à des cas inventés est bien annoncée.
- **Q4, MINEUR (fidélité).** « وذلك التمحيصُ يؤدّي به » n'est pas un مطلع : la phrase est au milieu du 2ᵉ paragraphe. Utiliser « هذا هو رأيُ ابنِ خلدونَ. فهو محلّلٌ ومعلّلٌ ».
  - Réserve : « خلاصة: » dans l'option b donne la dernière place. Je le garderais, car sans ce mot b et c se confondent.
- **Q5, MINEUR.** Explication, tashkeel : « الثقة بالناقلين » → « الثقةَ بالناقلين ».
- **Q5, MINEUR.** d3 généreux : on y repère la fonction d'outils visibles, d2 serait plus honnête. Q6 suffit à justifier le boss.

## 02/07-examen-2018-controle-masar-ilm-arabi.json : À CORRIGER (mineurs)

- **Q1, MINEUR.** Mots donnés sans contexte. Écrire « الشكُّ المنهجيُّ » plutôt que « الشكُّ », car le doute seul n'est pas forcément de la critique.
- **Q3, MINEUR.** « ما مظهرا التّأليف » : le duel annonce deux réponses dans un `multi`. Écrire « بِمَ تميّز التّأليف في تلك المرحلة؟ ».
- **Q4, MINEUR.**
  - « بعد أن أعلن «بخصائصَ ثلاثٍ» » est bancal, et « أعلن » fait écho à « المُعلَن » de la clé. Écrire : بعد أن ذكر أنّ المرحلة «تميّزت بخصائصَ ثلاثٍ» وعرض الأولى والثّانية.
  - Clé : retirer « المُعلَن من قبل ».
- **Q4 et Q6, MINEUR.** Les parenthèses internes aux citations sont le repérage du sujet pour sa question 5. Sans explication elles intriguent ; les retirer ne change aucun mot.
- **Q5, MINEUR.**
  - « أخْذَ مُسَلِّمٍ » se lit facilement « مُسْلِم ». Gloser : (مُسَلِّم: من يقبل القول بلا فحص).
  - La clé est strictement la plus courte (37 contre 40, 43, 43). Raccourcir c : « طبيبٌ يأخذ بالوصف لشهرة قائله ».
- **Q6, MINEUR.** Explication : « إلى «سِمةَ» » → « إلى سمةٍ », sans guillemets.

## 04/05-examen-2009-controle-ilm-islami-yunani.json : À CORRIGER

- **Q5, BLOQUANT (deux défauts, même énoncé).**
  - « تسليمه **المتحفّظ** » : « بقدر غير قليل » (c, dans la clé) est une concession appuyée, pas réservée. Répondre {a, d} est donc défendable. Supprimer « المتحفّظ ».
  - « ذلك الرّأي » n'est jamais énoncé. Commencer par : « يردّ الكاتب القولَ بأنّ العلم الإسلاميّ مجرّدُ امتدادٍ للعلم اليونانيّ، دون أن يبخسه حقَّه. أيُّ القرائن تدلّ على تسليمه بشيءٍ من ذلك القول؟ »
  - Rétablir aussi le sujet du verbe : « الإطار الفكريّ لهذه المؤلّفات كان يحتفظ بقدر… ».
- **Q4, BLOQUANT (explication inexacte).** « إنّ إطارهم احتفظ بقدرٍ من مفهوم اليونانيّين » attribue aux philosophes ce que le texte dit des « المؤلّفات العلميّة الإسلاميّة », et ce passage n'est pas dans l'énoncé. Remplacer par « ورفضُ إرث اليونان لا يذكره المقطع عن الفلاسفة ». La question elle-même est saine.
- **Q1, MINEUR.** Seule r4 est au génitif (« دائرةِ النّفوذ »), ce qui la relie à « عن فلك ». Retirer les voyelles finales des options de droite.
- **Q2, MINEUR.** « يقتضي «ملاحظات… ومن تسجيل» » est agrammatical, le premier « من » ayant été coupé. Écrire : وضُحت أصول المنهج التّجريبيّ «بما يقتضيه من ملاحظات دقيقة دائبة ومن تسجيل منظّم…». Option c inachevée : « وضعُ فرضيّاتٍ للتّفسير ».
- **Q3, MINEUR.** « بعض العذْر » (énoncé) et « التماسُ عذرٍ » (r1) s'apparient par le mot. r1 : « تسليمٌ جزئيٌّ لأصحاب الرّأي ».
- **Q6, MINEUR.** Clé : « وأضاف إليهم » est inexact, le texte dit que l'ajout porte sur la notion de science. Écrire : « علمُ المسلمين تأثّر باليونان، وأضاف إلى معنى العلم التّطبيقَ والتّجريب » (64 ; b en a 65).
- **Q6, MINEUR.** Énoncé : « وأنّ على أيديهم وضحت أصول… » → « وأنّ أصول المنهج التّجريبيّ وضُحت على أيديهم ».
- **Q6, MINEUR (doublon à arbitrer).** Même idée de clé que `04-defi` Q6 du même chapitre (« أخذَ العربُ عمّن سبقَهم ثمّ محّصوا وأضافوا »), avec deux distracteurs de même nature, et que 2018 Q7. Les textes diffèrent et les deux missions suivent leur question officielle. S'il faut en changer une, c'est `04-defi` Q6.

## 04/06-examen-2019-principale-ulama-wa-ilm.json : À CORRIGER

- **Q5, BLOQUANT (énoncé faux).** « بقول الجاحظ **في الروم**: «وهؤلاء ناس من أمّة قد بادت…» » : « هؤلاء » désigne les **Grecs**, la nation disparue dont les الروم ont repris le savoir. L'énoncé fait dire au texte que les الروم ont disparu, et contredit sa propre explication (« بقيت بعد أهلها وأخذها قومٌ يخالفونهم »).
  - Remplacer par : « استشهد الكاتب بقول الجاحظ: «وهؤلاء [أي اليونان] ناس من أمّة قد بادت…» ». La suite de l'énoncé et la clé restent.
- **Q2, MINEUR.**
  - L'étiquette `arabe.hijaj.sigha-ghayr-amina` sur d est douteuse : l'option inverse « خارج » en « داخل », elle ne change pas la portée. La retirer.
  - a (« مقطوعًا عمّا سبقه ») est surtout réfutée par la phrase suivante du texte. La citer : « أنَّ تيَّارَ الفكْرِ الَّذي ينتظمهَا مُتَّصِلٌ غيرُ منقَطِعٍ ».
- **Q3, MINEUR.** L'explication écarte b par « بعيدًا عن الانتماء », absent de l'énoncé. S'appuyer sur « إلَّا بالبُرْهَانِ », qui y est.
- **Q4, MINEUR.** l1 : « يبعث إليه » n'a pas de référent, alors que l'explication parle d'un « المسلم ». Ajouter « [أي إلى أبي إسحاق إبراهيم] ».
- **Q4, MINEUR.** « أعراقهم » / « الأعراق » et « يهوديّ » / « الدّين » s'apparient par le mot : d2 plutôt que d3. Q5 garde le boss justifié.

---

## Réserves transversales (rien d'obligatoire)
- 2018 Q2 et 2009 Q3 ont le même gabarit (indices de la خطّة → fonctions) avec des libellés voisins. Les deux sont des questions officielles, dans deux chapitres différents : acceptable, mais varier les libellés de l'une.
- « تسليم » (2018 Q2) n'est enseigné qu'au chapitre 04. Le libellé r3 se comprend seul, je ne le compte pas comme défaut.
- L'omission de la question 3 de 2019 (النفي) est justifiée : la notion relève du chapitre 15, et la transcription signale un doute sur les outils.

Les corrections proposées ont été contrôlées à la main, et leur longueur mesurée là où un chiffre est donné. Elles n'ont pas été rendues dans Chromium. Aucun fichier du dépôt n'a été modifié.
## Contre-vérification

# Contre-audit des 5 missions corrigées : 4 PASSE, 1 À CORRIGER (1 BLOQUANT, 1 MINEUR)

`git diff` est vide : les corrections sont déjà committées. J'ai donc comparé `15e233cbc` à `e3d669589`, puis relu les fichiers actuels.

- **Clés** : 24 questions modifiées, résolues à l'aveugle, 0 divergence.
- **Citations** : comparées par script aux transcriptions, lettres et tashkeel. Aucun écart ; les seuls signalements portent sur les noms d'outils « أمّا... فَـ » et « إلّا », qui ne sont pas des citations.
- **`lot-lint`** : 0 point.
- **Points de mon rapport** : tous levés, dont les cinq BLOQUANTS. Je n'ai pas relu les images cette fois.

| Mission | Verdict | Reste |
|---|---|---|
| 02/05 (2012 contrôle) | PASSE | 1 MINEUR |
| 02/06 (2014 principale) | PASSE | rien |
| 02/07 (2018 contrôle) | PASSE | rien |
| 04/05 (2009 contrôle) | **À CORRIGER** | 1 BLOQUANT |
| 04/06 (2019 principale) | PASSE | rien |

## 04/05, Q6 : BLOQUANT, introduit par la correction

Il y a bien une seconde lecture défendable. L'option a, « تردّدُ اسمَيْ أرسطو وجالينوس في مؤلّفاتهم », est classée comme simple détail. Or c'est l'argument de la concession du texte (« بعض العذْر »), et le chapitre enseigne que la concession fait partie du plan. Aucune autre option ne la porte : un élève peut donc cocher {a, c, d, e} avec raison. L'explication ne parle pas non plus de cette concession.

L'option doit porter sur les noms eux-mêmes, pas sur l'influence grecque. La clé c, d, e ne change pas.

- Option a, remplacer par :
  `ذكرُ أرسطو وجالينوس بالاسم دون سواهما من اليونانيّين`
- Explication, remplacer par :
  `التّلخيص يحفظ مفاصل الحجاج: الرّأي المناقَش، وما ردّ به الكاتب من إضافةٍ في معنى العلم، وما أثبته من وضوح المنهج التّجريبيّ. ويمكن أن يُشار إلى أثر اليونان بعبارةٍ عامّة، أمّا تعيين أرسطو وجالينوس وجابر بن حيّان بالاسم فأمثلةٌ توضّح الفكرة، وتسقط عند الاختصار دون أن تنقص.`

## 02/05, Q2 : MINEUR, introduit par la correction

r3 dit « وبأشهر مصنَّف فيه ». Le texte ne dit pas que le livre d'Euclide est le plus célèbre ; il dit « أبسطُ ما وُضع فيها للمتعلّمين وأوّلُ ما تُرجم ».

- r3, remplacer par :
  `التّعريفُ به وبكتابٍ يونانيٍّ فيه`

Les deux textes proposés ont été relus contre la transcription. Une fois le BLOQUANT appliqué tel quel, 04/05 passe et ne demande pas de nouvel audit. Aucun fichier du dépôt n'a été modifié.