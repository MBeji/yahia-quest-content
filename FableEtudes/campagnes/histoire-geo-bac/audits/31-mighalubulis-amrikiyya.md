# Audit — 31-mighalubulis-amrikiyya (G12, manuel 206422P02 p. 143-150 ; glossaire p. 313-317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 7 MAJOR, 6 MINOR.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant toute clé et avant d'ouvrir le chapitre ; 30 réponses sur 30 conformes. Une hésitation, que le cours tranche : pratique Q3 (seuils des niveaux).
Pages lues à l'image : tome 2, p. 143 à 150 et 314 à 316 ; tome 1, p. 33, 56, 104, 110 (bas), 111, 119, 139, 140 et 142. Dans la fiche seulement : le reste du glossaire. Aucun chiffre du chapitre ne diffère de la page de la leçon.
Chapitre livré : `content:check`, `qa:strict`, `figures:check` et `tranche` sans erreur ; clé la plus longue 3/23 (13 %), la plus courte 1/23.
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 1/23 (4 %), la plus courte 0/23 ; 8 notions de 45 à 60 lignes ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict` et le patron de leçon sans erreur ; 390 px sans débordement. Après application : `prettier` sur les JSON.

## Les vérifications demandées

- **Croquis** : 2 (doc 2), 3 (doc 3) et 4 (doc 11) conformes : positions, rayons, couleurs, longueurs de barres et classes d'épaisseur. 1 et 5 à corriger (M1).
- **Calculs refaits, justes** : 1 + 3 + 5 + 14 = 23 ; 75 000 à 150 000 km² ; 270 hab./km² ; 16 / 2 = 8 ; 21 / 16 = 1.3 ; 152 × 52 % = 79 ; 26 × 69 % = 18 ; aéroports 49.8, New York 2 fois plus ; Washington, un sixième ; 86 % à Baltimore.
- **Discordances** : réelles à l'image, sauf Baltimore (M2) ; 184 000 km² mal tranché (M3) ; densité, capitalisation, premier partenaire, universités mal situées et PIB par tête bien dites, à compléter (m2). Aucune n'est la réponse d'une question ; une seule est dans un retenir (M6).
- **Définitions « شرح منّا »** : aucune n'a d'entrée au glossaire ni dans la leçon ; « مطار محوري » est la même qu'au chapitre 30.
- **Groupes de population** : aucun propos sur des quartiers ; l'apport des migrants reprend le texte p. 150, sans généralisation. Le doc 8 reste à attribuer (M7).
- **390 px** : 5 SVG et 2 tableaux, aucun débordement ni étiquettes superposées.
- **Chapitres 19 à 30** : aucune question en double ; chiffres communs identiques (32 et 21.1 %, 47186, 45 et 58 %, 9.4 millions). Fiche G13 : pas d'empiètement.

**À ajouter aux « Anomalies » de `parts/G12.md`** : n° 2, 184 000 km² concorde avec 2 % de 9.4 millions (188 000, t. 1 p. 140), c'est 750 × 100 à 200 km qui donne trop peu ; n° 3, à corriger : Baltimore n'est pas contredite (classe 1 à 3 et niveau 2.5 à 5 se recoupent entre 2.5 et 3 millions), seule Boston manque au texte ; n° 6, la photo est bien celle du Capitole ; n° 7, le cinquième des brevets est attribué par le texte aux seuls universités et instituts, le doc 3 donne 18.5 % à toute la région ; n° 8, le texte p. 110-111 du tome 1 met aussi Canada et Mexique en tête (près du tiers) et l'Union européenne troisième ; 2 % et 16 % sont datés de 2005 par le doc 3, non les 50 millions ; 83 %, 85 %, 45 %, 40 %, le tiers des 500 sièges et le PIB par tête sont sans année ; doc 11 mesuré, quatre classes d'épaisseur ; doc 13, plusieurs centres sont hors de l'arc ; p. 150, les ports sont à la fois noyaux des villes et points de départ du peuplement (la « Synthèse » en fait deux étapes) ; t. 1 p. 142 cite comme aéroports pivots Atlanta, Chicago, Dallas et Boston, sans New York ; glossaire p. 315, « الطريق 28 » pour 128.

## BLOCKER

Aucun.

## MAJOR

### M1 — deux croquis placent mal des éléments de la carte. Croquis 1 (doc 1, p. 143) : Détroit est au sud du lac Érié, alors que la carte le met au nord-ouest, à l'extrémité du lac (y attendu 104, dessiné 142) ; la flèche « نحو أوروبا » est à sens unique, la légende imprime une flèche double (أدفاق تبادل). Croquis 5 (doc 13, p. 147) : l'arc est prolongé d'environ 6 km vers le sud-est, ce qui pose sur la route un centre qui en est loin ; 6 centres sur 26 manquent sans que ce soit dit ; titre et commentaire disent « عليه وداخله », alors que plusieurs centres sont hors de l'arc. Les coordonnées ci-dessous sont mesurées sur l'agrandissement (26 centres).

`cours.md` — remplacer :
```
<ellipse cx="30" cy="62" rx="14" ry="30"
```
par :
```
<ellipse cx="30" cy="44" rx="14" ry="26"
```

`cours.md` — remplacer :
```
<circle cx="34" cy="142" r="4" fill="#38bdf8"
```
par :
```
<circle cx="32" cy="104" r="4" fill="#38bdf8"
```

`cours.md` — remplacer :
```
<text x="40" y="160" text-anchor="middle"
```
par :
```
<text x="32" y="92" text-anchor="middle"
```

`cours.md` — remplacer :
```
<path d="M268 178 L330 178" fill="none" stroke="#0f172a" stroke-width="1.5"/>
```
par :
```
<path d="M272 178 L330 178" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M264 178 L273 173 L273 183 Z" fill="#0f172a" stroke="#0f172a" stroke-width="1"/>
```

`cours.md` — remplacer :
```
<path d="M211.0 8.2 L161.0 9.4 L101.0 16.5 L51.0 27.5 L26.0 55.0 L16.0 90.8 L16.0 129.2 L28.5 159.5 L53.5 173.2 L68.5 203.5 L101.0 222.8 L161.0 229.4 L188.5 217.3"
```
par :
```
<path d="M200.7 3.9 L182.4 9.5 L149.0 13.2 L139.0 8.6 L129.0 3.9 L120.7 11.3 L110.7 21.5 L89.0 21.5 L74.0 25.2 L62.4 32.6 L35.7 44.7 L28.2 53.0 L26.5 62.3 L27.0 84.5 L19.9 106.7 L20.7 117.8 L27.4 134.5 L37.4 144.7 L45.7 158.6 L55.7 169.7 L56.5 178.0 L52.4 188.2 L55.7 196.5 L67.4 205.8 L82.4 216.9 L95.7 223.4 L110.7 225.2 L130.7 221.5 L145.7 214.1 L154.9 200.2"
```

`cours.md` — remplacer :
```
<circle cx="64.5" cy="40.2" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="86.5" cy="36.3" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="130.0" cy="17.6" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="194.0" cy="44.6" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="46.5" cy="57.8" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="133.0" cy="52.3" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="108.5" cy="77.6" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="100.0" cy="96.3" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="41.5" cy="104.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="26.0" cy="123.8" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="36.0" cy="137.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="75.0" cy="134.8" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="94.0" cy="131.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="122.0" cy="137.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="13.5" cy="157.9" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="38.5" cy="167.8" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="132.0" cy="176.6" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="162.5" cy="190.9" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="184.0" cy="212.9" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="55.5" cy="226.1" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/>
```
par :
```
<circle cx="208.7" cy="8.9" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="130.0" cy="16.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="86.2" cy="35.8" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="64.2" cy="39.7" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="193.5" cy="43.4" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="133.2" cy="51.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="46.7" cy="56.9" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="108.4" cy="77.1" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="104.0" cy="86.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="99.9" cy="96.0" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="41.2" cy="104.9" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="29.7" cy="111.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="24.9" cy="121.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="31.0" cy="133.6" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="36.4" cy="138.9" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="74.5" cy="134.9" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="93.9" cy="131.5" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="121.7" cy="137.6" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="13.0" cy="157.1" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="9.9" cy="161.3" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="23.7" cy="161.7" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="38.2" cy="168.4" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="131.9" cy="177.1" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="162.2" cy="191.3" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="184.0" cy="213.6" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/><circle cx="55.2" cy="227.1" r="4" fill="#9ca3af" stroke="#0f172a" stroke-width="1"/>
```

`cours.md` — remplacer :
```
<text x="122" y="68" text-anchor="middle" font-size="12" fill="#0f172a"
```
par :
```
<text x="164" y="80" text-anchor="middle" font-size="12" fill="#0f172a"
```

`cours.md` — remplacer :
```
<path d="M84 226 L66 213" fill="none" stroke="#0f172a" stroke-width="1"/>
```
par : rien (supprimer cet élément).

`cours.md` — remplacer :
```
::: figure مراكز البحث والصناعات العالية على قوس الطريق 128 حول بسطن
```
par :
```
::: figure مراكز البحث والصناعات العالية حول قوس الطريق 128 ببسطن
```

`cours.md` — remplacer :
```
الطريق 128 قوس يحيط ببسطن، وعليه وداخله مراكز البحث والصناعات العالية ؛
```
par :
```
الطريق 128 قوس يحيط ببسطن، ومراكز البحث والصناعات العالية عليه وداخله، وبعضها خارجه على مقربة منه. وتضيف الخريطة مناطق صناعية قرب قلب المدينة وجنوبه ومنتزهات لم نرسمها ؛
```

### M2 — fausse discordance sur Baltimore. La carte (1 à 3 millions) et le texte (2.5 à 5) se recoupent entre 2.5 et 3 millions : ils ne se contredisent pas. Le cours apprend à l'élève une contradiction qui n'existe pas. Seule l'absence de Boston dans le texte est réelle (p. 143 et 148), et le cours ne dit pas quoi écrire. L'anomalie 3 de la fiche porte la même erreur.

`cours.md` — remplacer :
```
**الخريطة والنصّ يختلفان :** الخريطة تضع بسطن في فئة 4 إلى 6 ملايين ولا يذكرها النصّ في أيّ مستوى ؛ وتضع بلتيمور في فئة 1 إلى 3، والنصّ يعدّها في مستوى 2.5 إلى 5 ملايين. اذكر مصدرك، ولا تبن حكمك على ترتيب بلتيمور.
```
par :
```
**بسطن غائبة عن مستويات النصّ :** تضعها الخريطة في فئة 4 إلى 6 ملايين، ولا يذكرها النصّ مع واشنطن وبلتيمور وفيلادلفيا. اكتب : «بسطن من كبرى المناطق الحاضرية، من 4 إلى 6 ملايين سنة 2005 (الوثيقة 2)». أمّا بلتيمور فلا تناقض فيها : فئة الخريطة (من 1 إلى 3 ملايين) ومستوى النصّ (من 2.5 إلى 5) يلتقيان بين 2.5 و3 ملايين.
```

### M3 — 184 000 km² : discordance réelle, conclusion inversée. 2 % de 9.4 millions de km² (t. 1, p. 140) font 188 000 km² : 184 000 est donc cohérent avec la part de 2 % que le chapitre emploie partout. C'est 750 × 100 à 200 km qui donne trop peu (0.8 à 1.6 %). Le cours fait pourtant écarter 184 000 et garder longueur et largeur. Il tait aussi les 10 000 hab./km² (p. 148).

`cours.md` — remplacer :
```
**رقمان لا تعتمدهما معا :** تطبع ص 143 مساحة 184 ألف كم²، بينما طول 750 كم وعرض 100 إلى 200 كم يعطيان 75 ألفا إلى 150 ألف كم² (حسابنا). ويطبع النصّ كثافة معدّلها 2400 ساكن في الكم²، لكنّ 50 مليونا على 184 ألف كم² تعطي نحو 270 فقط. اكتب الطول والعرض والسكّان، وصف الكثافة بأنّها مرتفعة دون رقم.
```
par :
```
**المساحة والكثافة :** تطبع ص 143 مساحة 184 ألف كم²، وهي توافق 2% من مساحة البلاد (9.4 ملايين كم²، درس المجال الأمريكي، الجزء الأوّل، ص 140). أمّا طول 750 كم وعرض 100 إلى 200 كم فلا يعطيان سوى 75 ألفا إلى 150 ألف كم² (حسابنا). اكتب 2% أو 184 ألف كم²، ولا تحسب المساحة من الطول والعرض. ويطبع النصّ كثافة معدّلها 2400 ساكن في الكم²، وأكثر من 10000 في بعض المناطق ؛ لكنّ 50 مليونا على 184 ألف كم² تعطي نحو 270 فقط. صف الكثافة بأنّها مرتفعة، دون رقم.
```

### M4 — dates (règles 37 et 66). Le cours (I-1) et le résumé disent « دون ذكر السنة » pour 2 % et 16 %, que le doc 3 (p. 144) date de 2005 et que la notion II-1 date bien de 2005 : contradiction interne. À l'inverse, 83 %, 85 %, 40 % et le tiers des 500 sièges, sans année dans le manuel, figurent sans le dire dans les retenir, le résumé ou les énoncés. **Défi Q2** : raisonnement juste, clé unique ; les deux parts viennent de deux listes et le manuel les imprime ainsi (doc 3 et doc 5). L'explication doit ajouter l'argument décisif : la ville est dans la région. Défi Q5 : deux distracteurs absurdes (passagers, Washington).

`cours.md` — remplacer :
```
2% من مساحة البلاد، و50 مليون ساكن أي 16% من سكّانها (دون ذكر السنة).
```
par :
```
2% من مساحة البلاد و16% من سكّانها (سنة 2005، وثيقة 3)، أي 50 مليون ساكن حسب النصّ (دون ذكر السنة).
```

`cours.md` — remplacer :
```
بسطن ← واشنطن : 750 كم ؛ 2% من المساحة و16% من السكّان ؛ تحضّر 90% (2005) ؛ تسمية 1961.
```
par :
```
بسطن ← واشنطن : 750 كم ؛ سنة 2005 : 2% من المساحة و16% من السكّان وتحضّر 90% ؛ تسمية 1961.
```

`cours.md` — remplacer :
```
1 + 3 + 5 + 14 ؛ نيويورك قرابة 19 مليونا ؛ خدمات 83% من الشغل غير الفلاحي.
```
par :
```
1 + 3 + 5 + 14 ؛ نيويورك 19 مليونا (2005) ؛ خدمات 83% من الشغل غير الفلاحي (دون ذكر السنة).
```

`cours.md` — remplacer :
```
ثلث أكبر 500 شركة أمريكية ؛ 85% من رسملة البلاد (وثيقة 5) ؛
```
par :
```
وثيقة 5 (دون ذكر السنة) : ثلث مقرّات أكبر 500 شركة عبر قطرية أمريكية و85% من رسملة البلاد ؛
```

`cours.md` — remplacer :
```
صندوق النقد الدولي والبنك العالمي ؛ 40% من الشغل حكومي.
```
par :
```
صندوق النقد الدولي والبنك العالمي ؛ 40% من الشغل حكومي (دون ذكر السنة).
```

`resume.md` — remplacer :
```
على 750 كم ؛ 2% من المساحة و16% من السكّان (دون ذكر السنة) ؛ تحضّر 90% (2005).
```
par :
```
على 750 كم ؛ سنة 2005 : 2% من المساحة و16% من السكّان وتحضّر 90%.
```

`resume.md` — remplacer :
```
نيويورك قرابة 19 مليونا ؛ خدمات 83% من الشغل غير الفلاحي.
```
par :
```
نيويورك 19 مليونا (2005) ؛ خدمات 83% من الشغل غير الفلاحي (دون ذكر السنة).
```

`resume.md` — remplacer :
```
85% من رسملة البلاد (وثيقة 5) ؛
```
par :
```
85% من رسملة البلاد (وثيقة 5، دون ذكر السنة) ؛
```

`exercices/02-boss.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : سنة 2005 كانت للميغالوبوليس 2% من مساحة البلاد و16% من سكّانها. ماذا يُستنتج عن كثافتها السكّانية قياسا بمعدّل البلاد؟

`exercices/04-defi.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `explanation` : هذه النسبة (دون ذكر السنة) تخصّ حواضر الإقليم والشغل غير الفلاحي. أمّا 40% فمدينة واحدة، و12% حصّة من صناعة البلاد لا من الشغل، والمقرّات عدد شركات.

`exercices/04-defi.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : الإقليم: 30% من مقرّات أكبر 250 شركة أمريكية (2005). نيويورك: ثلث مقرّات أكبر 500 شركة عبر قطرية أمريكية (دون ذكر السنة). يقول تلميذ: «المدينة وحدها تفوق الإقليم كلّه». ما الخلل؟
- `explanation` : إحداهما من أكبر 250 شركة والأخرى من أكبر 500 شركة عبر قطرية، فالأساس مختلف. ونيويورك جزء من الإقليم: داخل القائمة الواحدة لا يمكن أن تفوقه. والمقيس مقرّات، والثلث أكبر من 30%.

`exercices/04-defi.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : تمثّل بورصة نيويورك 85% من رسملة البورصة بالولايات المتحدة (دون ذكر السنة). يستنتج تلميذ: «85% من شركات البلاد مقرّها نيويورك». ما الخلل؟
- option `a` : النسبة تجمع بورصتي نيويورك ونزداك معا — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `b` : النسبة محسوبة من رسملة بورصات العالم كلّها — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `c` (clé) : النسبة حصّة من قيمة الأسهم لا من عدد الشركات
- option `d` : النسبة حصّة من الناتج الداخلي الخام للبلاد بأسرها — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- `explanation` : الرسملة قيمة أسهم الشركات المدرجة بالبورصة، لا عدد الشركات ولا مقرّاتها، وهي غير الناتج الداخلي الخام. وتخصّ النسبة بورصة نيويورك وحدها، فنزداك بورصة أخرى، وأساسها رسملة البلاد لا رسملة العالم.

### M5 — quiz Q3 attribue au manuel un ordre qu'il ne donne pas. P. 150, les ports sont **à la fois** « النواتات الأولى لأكبر مدن الميغالوبوليس ونقاط انطلاق تعمير البلاد » : deux rôles parallèles, non deux étapes ; le peuplement part des ports, non des villes. L'enchaînement proposé est daté par les pages 145, 148 et 150.

`quiz.json` Q3 — remplacer l'objet entier par :
```json
{
  "type": "ordering",
  "prompt": "رتّب مراحل تشكّل الميغالوبوليس، من العامل الطبيعي إلى الإقليم المكتمل.",
  "options": [
    {
      "id": "a",
      "text": "نشأة موانئ على الساحل"
    },
    {
      "id": "b",
      "text": "اكتمال مجرّة حضرية شبه متّصلة"
    },
    {
      "id": "c",
      "text": "تعدّد الخلجان والأجوان"
    },
    {
      "id": "d",
      "text": "تطوّر مدن كبرى حول الموانئ"
    }
  ],
  "answerKey": {
    "order": [
      "c",
      "a",
      "d",
      "b"
    ]
  },
  "explanation": "يسّرت الخلجان والأجوان نشأة الموانئ، وحولها تطوّرت مدن كبرى منذ القرن الثامن عشر، ثمّ اكتملت خصوصية المجرّة الحضرية مع بداية ستّينات القرن العشرين.",
  "difficulty": 2
}
```

### M6 — « قرابة خمس البراءات » est dans un retenir alors que le cours le signale comme contredit (règle 64) : le texte (p. 150) l'attribue aux seuls universités et instituts, le doc 3 donne 18.5 % à toute la région. Et le cours ne dit pas quoi écrire (règle 109).

`cours.md` — remplacer :
```
(والوثيقة 3 تعطي 18.5% للإقليم كلّه سنة 2005)، ويحصل عديد خرّيجيها على جوائز نوبل في العلوم.
```
par :
```
ويحصل عديد خرّيجيها على جوائز نوبل في العلوم. لكنّ الوثيقة 3 تعطي 18.5% للإقليم كلّه سنة 2005، لا لهذه المؤسّسات وحدها : اكتب «18.5% من البراءات للميغالوبوليس سنة 2005».
```

`cours.md` — remplacer :
```
الطريق 128 ثاني قطب ؛ قرابة خمس البراءات.
```
par :
```
الطريق 128 ثاني قطب بعد سيليكون فالي ؛ جامعات ومعاهد بحث.
```

### M7 — consigne 1 p. 147 (rôle des facteurs historiques et humains) servie à moitié : le « العامل الرّوحي » du doc 8 est cité sans être expliqué, sans auteur ni date. Le texte proposé l'attribue sans jugement. Deux définitions : celle du glossaire (p. 316) est coupée de « أغلبهم حضّر » sans le dire ; « المجرّة الحضرية », titre de I-1 et de III, n'est définie nulle part (règle 15).

`cours.md` — remplacer :
```
تقول الوثيقة 8 إنّ تحضّر
```
par :
```
تقول الوثيقة 8 (مانووالا سميداي، 1963) إنّ تحضّر
```

`cours.md` — remplacer :
```
ويرى صاحبها أنّ العنصر الرئيسي «قد يكون العامل الرّوحي».
```
par :
```
وترى الوثيقة أنّ العنصر الرئيسي «قد يكون العامل الرّوحي» : فالمهاجرون الكاثوليك والبروتستان، حسب قولها، «كانوا يرغبون في تغيير الطبيعة والمجتمع قصد إرساء نظام اجتماعيّ جديد». هذا رأي الوثيقة ؛ أمّا النصّ التأليفي فلا يذكر إلا «روحهم الريادية».
```

`cours.md` — remplacer :
```
يعدّ ملايين السكّان ويمتدّ في شكل شريط
```
par :
```
يعدّ ملايين السكّان أغلبهم حضر ويمتدّ في شكل شريط
```

`cours.md` — remplacer :
```
**الظهير** (شرح منّا) :
```
par :
```
**المجرّة الحضرية** (شرح منّا) : مجموعة حواضر ومدن متقاربة تترابط بشبكة نقل كثيفة. **الظهير** (شرح منّا) :
```

## MINOR

### m1 — cartes lues en partie (règle 63) : autres villes de l'arrière-pays, routes, voies ferrées, aéroport pivot, échanges avec le Canada (doc 1) ; Wilmington citée mais non nommée sur le croquis 2, petites villes omises sans le dire ; « ثاني أكبر مدن العالم » (p. 148) oublié. Doc 11 mesuré au pixel : quatre classes (9.5 ; 5 à 6 ; 4 ; 2), bien rendues par le croquis, mais le cours en annonce trois.

`cours.md` — remplacer :
```
والزرقاء من **مدن الظهير** (ديترويت، بيتسبورغ).
```
par :
```
والزرقاء من **مدن الظهير** (ديترويت، بيتسبورغ ؛ وتضيف الخريطة كليفلاند وبفالو وآلباني وطورنتو ومونتريال). وترسم الخريطة أيضا مطارا محوريا بنيويورك، ومحاور طرقية وسككا تربط الشريط بالبحيرات، وأدفاق تبادل مع أوروبا ومع كندا.
```

`cours.md` — remplacer :
```
وبعض المدن الصغرى (أطلانتيك سيتي، ولمنغتون) في أسرع فئة نموّ (50% وأكثر).
```
par :
```
ومدينتان صغيرتان في أسرع فئة نموّ (50% وأكثر) : أطلانتيك سيتي، وولمنغتون التي تقع دائرتها داخل دائرة فيلادلفيا. ولم نرسم كلّ المدن الصغرى. ويعدّ النصّ منطقة نيويورك «ثاني أكبر مدن العالم» (دون ذكر السنة).
```

`cours.md` — remplacer :
```
الدرجات الثلاث من تقديرنا، وحُذفت أغلب الخطوط بين المدن الأخرى
```
par :
```
الدرجات الأربع من تقديرنا، وحُذفت أغلب الخطوط بين المدن الأخرى، ومنها خطّ متوسّط بين واشنطن ولندن
```

### m2 — discordances bien dites, sans la conduite à tenir : capitalisation 45 / 58 / « قرابة نصف » ; Union européenne, où le texte p. 111 (troisième) confirme le tableau p. 104 ; PIB par tête, que le doc 3 permet de situer au-dessus de la moyenne.

`cours.md` — remplacer :
```
فاذكر الرقم مع مصدره.
```
par :
```
اكتب «قرابة نصف رسملة العالم»، أو الرقم مع مصدره وسنته، ولا تستنتج من الأرقام الثلاثة تراجعا.
```

`cours.md` — remplacer :
```
يعطي كندا والمكسيك معا 32% من الصادرات مقابل 21.1% للاتحاد. اكتب
```
par :
```
يعطي كندا والمكسيك معا 32% من الصادرات مقابل 21.1% للاتحاد، ويضع نصّ ذلك الدرس (ص 111) الاتحاد في المرتبة الثالثة. اكتب
```

`cours.md` — remplacer :
```
فلا تقارن بينهما، واكتب «ناتج للفرد مرتفع».
```
par :
```
فلا تقارن بينهما، واكتب «ناتج للفرد فوق المعدّل الوطني» : تؤيّده الوثيقة 3 (21% من الناتج مقابل 16% من السكّان سنة 2005).
```

### m3 — Washington (doc 7) : la phrase fait recevoir les touristes par « الأنشطة العمومية » ; « وتولّد باقي مواطن الشغل » manque ; la photo légendée « البيت الأبيض » montre le Capitole (visible à l'image), l'élève doit le savoir s'il décrit la page.

`cours.md` — remplacer :
```
التي توفّر 40% من الشغل، وتستقبل عدّة ملايين من السيّاح سنويا (دون ذكر السنة) ؛
```
par :
```
التي توفّر 40% من الشغل «وتولّد باقي مواطن الشغل» (دون ذكر السنة) ؛ وتستقبل المدينة عدّة ملايين من السيّاح سنويا ؛
```

`cours.md` — remplacer :
```
وتطوّرها الصناعي حديث تغلب عليه التكنولوجيا العالية.
```
par :
```
وتطوّرها الصناعي حديث تغلب عليه التكنولوجيا العالية. **انتبه :** الصورة المعنونة «البيت الأبيض بواشنطن» (ص 145) تُظهر مبنى الكونغرس ذا القبّة ؛ إن وصفتها فسمّه الكونغرس.
```

### m4 — « اليوم » pour des chiffres de 2000-2005 ; « مرتفعة الدخل », alors que le manuel parle de produit intérieur par tête.

`cours.md` — remplacer :
```
لماذا تعدّ الهجرة اليوم في الدرس عاملا
```
par :
```
لماذا يعدّ الدرس الهجرة بين 2000 و2005 عاملا
```

`cours.md` — remplacer :
```
تعوّض حاصلا داخليا سلبيا ؛ سوق مرتفعة الدخل.
```
par :
```
تعوّض حاصلا داخليا سلبيا ؛ سوق استهلاكية هامّة.
```

`resume.md` — remplacer :
```
نحو 1.5 مليون وافد (2000–2005) ؛ سوق مرتفعة الدخل.
```
par :
```
نحو 1.5 مليون وافد (2000–2005) ؛ سوق استهلاكية هامّة.
```

### m5 — consigne 2 p. 147 (facteurs « الهيكليّة والتنظيميّة ») : traitée mais jamais nommée, alors que révision Q5 emploie « تنظيمي ». Notion III-1 à 61 lignes ; liste collée à un `:::`.

`cours.md` — remplacer :
```
ثم **مقوّمات** موقعية وبشرية وتنظيمية (III).
```
par :
```
ثم **مقوّمات** (III) : جغرافية (الواجهتان)، وبشرية (الهجرة)، وهيكلية (موانئ ومطارات وطرقات وسكك)، وتنظيمية (مقرّات وجامعات وأقطاب). توزيع الأمثلة منّا.
```

`cours.md` — remplacer :
```
أنّ الحصّة الأعلى لا تعني الحجم الأكبر.
:::
```
par :
```
أنّ الحصّة الأعلى لا تعني الحجم الأكبر.

:::
```

`cours.md` — remplacer :
```
ثم تتوزّع منه.

**الواجهة الأطلنطية**
```
par :
```
ثم تتوزّع منه. **الواجهة الأطلنطية**
```

### m6 — questions. Quiz Q4 : « إحدى حاضرتي الميغالوبوليس », or la région en compte bien plus de deux. Quiz Q6 : « حضر » dans l'énoncé donne « تحضّر », seule option datée. Pratique Q6 : suite de M1. Révision Q3 : trois options financières contre le jazz, et « في العالم » ajouté au doc 12. Défi Q1 : distracteurs absurdes. Défi Q3 : « الفئة الثانية » se lit aussi comme classe de croissance. Défi Q6 : clé la plus longue, « من الناس » de remplissage.

`quiz.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : حكومة افتراضية تفاوض مؤسّسة مالية دولية على قرض بشروط، ومقرّ المؤسّسة بنيويورك أو بواشنطن. أيّ مؤسّسة ومدينة تطابقان ذلك حسب الدرس؟

`quiz.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : أيّ معطى لسنة 2005 يقيس درجة تحضّر الميغالوبوليس؟
- option `a` : تمتدّ على 2% من مساحة البلاد — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- option `b` (clé) : يقيم 90% من سكّانها بالمدن
- option `c` : تضمّ 16% من سكّان البلاد — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- option `d` : توفّر 21% من الناتج الداخلي الخام — `misconceptionTag` : `hist.notions.notions-voisines-confondues`

`exercices/01-pratique.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `b` (clé) : على قوس الطريق 128 وداخله وقربه
- `explanation` : ترسم الخريطة الرموز الرمادية على القوس وداخله، وبعضها خارجه على مقربة منه. أمّا المطار وقلب المدينة فلا يجمعانها وحدهما، والقوس نفسه محور طرقي داخل المجال الحضري.

`exercices/03-revision.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : أيّ معطى عن نيويورك يدلّ على إشعاعها الثقافي، لا على نفوذها المالي أو السياسي؟
- option `b` (clé) : موسيقى الجاز التي تستقطب الفنّانين
- option `c` : احتضان مجلس الأمن الدولي منذ 1951 — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- `explanation` : تقول الوثيقة 12 إنّها أكبر معاقل موسيقى الجاز، تستقطب الفنّانين والمثقّفين من العالم بأسره. أمّا البورصة فمال، ومقرّات الشركات تسيير اقتصادي، ومجلس الأمن قرار سياسي.

`exercices/04-defi.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `c` : دائرة ريشموند على الخريطة أكبر من دائرة واشنطن — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `d` : ريشموند من مدن الظهير الملوّنة بالأزرق على الخريطة — `misconceptionTag` : `hist.donnees.lecture-erronee`
- `explanation` : هي خارج الحدود لكنّ الخريطة ترسم توسّعا جنوبيا نحوها، والنصّ يذكر جبهة تحضّر تقترب منها. أمّا الشريط فيقف عند واشنطن، ودائرة ريشموند أصغر من دائرة واشنطن، ولونها وردي كالمدن الكبيرة لا أزرق.

`exercices/04-defi.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `b` : منطقتا بسطن وفيلادلفيا من فئة 4 إلى 6 ملايين — `misconceptionTag` : `hist.document.hors-document`

`exercices/04-defi.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `c` : سكّانها يمثّلون نحو 6% من سكّان البلاد — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- option `d` : بها مقرّات أربع أكبر شبكات للبثّ التلفزي — `misconceptionTag` : `hist.notions.notions-voisines-confondues`

## Règles nouvelles

- Deux fourchettes ne se contredisent que si elles n'ont aucune valeur commune : chercher le recoupement avant d'annoncer une discordance à l'élève.
- Quand deux chiffres se contredisent, en chercher un troisième (part, total d'une autre leçon) qui départage, avant de dire lequel écarter.
- « دون ذكر السنة » se vérifie sur tous les documents de la leçon : un graphique peut dater le chiffre que le texte laisse sans année.
- Une question d'ordre exige des étapes successives dans le manuel ; deux rôles donnés ensemble à un même élément ne sont pas deux étapes.
- Croquis tiré d'une carte : calculer l'échelle sur trois points, puis contrôler chaque autre point et chaque extrémité de ligne avec elle.
