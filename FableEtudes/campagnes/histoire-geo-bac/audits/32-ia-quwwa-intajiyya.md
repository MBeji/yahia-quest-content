# Audit — 32-ia-quwwa-intajiyya (G13, manuel 206422P02 p. 151-163 ; glossaire p. 314-315)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 6 MAJOR, 5 MINOR.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant d'ouvrir les clés et avant de lire le cours (seuls son introduction et son dernier paragraphe avaient été affichés) ; 29 réponses sur 30 conformes, aucune clé fausse. Écart : pratique Q4, « الحليب المجفّف » laissé en hésitation ; c'est un rappel du tableau de la p. 157, que le cours donne.
Pages lues à l'image : tome 2, p. 151 à 163, 181, 189, 314 et 315 ; tome 1, p. 17 et 56. Lues dans la fiche seulement : G07 et G14 à G18. Les autres pages du glossaire (313, 316, 317) n'ont pas été ouvertes : le chapitre ne les cite pas. Aucun chiffre du chapitre ne diffère de la page.
Chapitre livré : `controle.py`, clé la plus longue 0/22, la plus courte 2/22 (9 %).
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 0/22, la plus courte 2/22 (9 %) ; 9 notions de 46 à 59 lignes ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict` et le patron de leçon sans erreur ; cours rendu à 390 px, 8 tableaux et 4 figures sans débordement. Après application : `prettier` sur les JSON.

## Points à trancher et vérifications

- **Croquis sans contour** : à remplacer, surtout parce que ses positions sont fausses (M2).
- **Flèche du Rhin (quiz Q5)** : la clé tenait, l'explication non (M2). **Boss Q6** : dernier maillon bon, un autre à retirer (m5).
- **Doutes dits à l'élève** : tiers des exportations, réel ; Bassin parisien, réel ; aérospatiale, faux ; bœuf, vrai pour le bœuf seul, le texte reste juste pour les viandes réunies ; Ruhr, faux (M2, M3).
- **Calculs refaits, justes** : 15.3 et 15.1 points ; 11.8 et 10.2 points ; valeur ajoutée par actif 100, 73, 52, 45, 40, 24, 20 ; 1.2 point ; 41 + 55 + 4 = 100.
- **Figures 1, 2 et 4** : valeurs et longueurs des barres conformes, aucun texte qui déborde ou se chevauche.
- **Ton** : politique agricole attribuée au document européen de 2004, élargissement réduit à la contribution moindre des membres de 2004 (p. 159), immigration absente. Aucun jugement ajouté.
- **Chapitres 27 à 31 et 19 à 25** : pas de question en double (comparaison automatique de tous les énoncés et options, puis lecture des plus proches). **G14 à G17** : pas d'empiètement ; 26 % des services en 2009 s'accorde avec 26.9 et 23.9 % en 2008 (p. 164).

**À ajouter aux « Anomalies » de `parts/G13.md`** : docs 1 et 7, le reste à 100 (services et industrie déduits) vaut 9.2, 5.5 et 5.7 % de l'emploi, et 6.7, 9.2 et 1.8 % du PIB en 1981, 1995 et 2007 : ne pas le présenter comme la part de l'agriculture ; p. 160, le « tiers » des exportations industrielles est impossible, 16.6 sur plus de 75 donne au plus 22 % ; l'anomalie 2 est à nuancer, bœuf et porc réunis donnent 105.5 % (30.6 Mt produits pour 29.0 consommés) ; l'anomalie 3 n'en est pas une, « المراتب العالمية الأولى » désigne les rangs de tête ; doc 14, deux flèches vers l'est partent de l'ovale du Rhin et la troisième de l'embouchure, et un port de Ligurie est aussi en bleu ; doc 19, les cultures variées sont au centre et au sud-ouest de l'Allemagne, la Bavière est en grandes cultures ; p. 163, autosuffisance et excédents découlent tous deux de la production, et la p. 189 date de 1970-1985 la hausse des dépenses due au rachat des excédents ; les docs 1, 7 et 9 ne disent pas sur combien de membres ils portent.

## BLOCKER

Aucun.

## MAJOR

### M1 — 10 notions, pour 9 au plus. Le manuel traite أ et ب dans une seule sous-partie (I-2) : les réunir. Le résumé suit, et reprend l'ordre du cours (il plaçait la structure des services avant leur poids mondial). La phrase « والكتاب يعدّه لعلّ أهمّ عرقلة » est corrigée au passage. Tout ce que les questions testent est gardé. Section nouvelle : 55 lignes.

`cours.md` — remplacer tout le passage qui va du titre « ## 🧩 I ـ 2 أ : خدمات متنوّعة » jusqu'à la ligne qui précède « ## ⚙️ II ـ 1 : » par :
```
## 🧩 I ـ 2 : خدمات متنوّعة، وسوق أوروبية ناقصة

بائع في مغازة وخبير استشارات لشركة يعملان كلاهما في الخدمات.
فهل يطلبان المؤهّلات نفسها ؟ ولماذا يصعب على الثاني أن يعمل في قطر عضو آخر ؟

| الفرع (2006) | مؤسّسات (مليون) | نشيطون (مليون) | قيمة مضافة (مليار يورو) |
| --- | --- | --- | --- |
| تجارة الجملة | 1.7 | 10 | 519 |
| تجارة التفصيل | 3.8 | 17.5 | 418.5 |
| خدمات سياحية | 1.7 | 9.2 | 182 |
| نقل | 1.1 | 8.8 | 400 |
| خدمات مالية | – | 5.9 | 588 |
| اتصال وإعلام | 0.3 | 4.8 | 349.5 |
| خدمات الأعمال | 4.3 | 22.2 | 892 |

- **الخدمات التجارية** تستوعب أكثر من نصف نشيطي الخدمات ؛ فعدد من أنشطتها (النقل والاتصالات والفندقة والمطعمية والتوزيع وبعض الخدمات الإدارية) يتطلّب مؤهّلات بسيطة ويرتكز على الشغل الوقتي. وضمنها تتميّز **خدمات الأعمال** بيد عاملة عالية التأهيل.
- **الخدمات غير التجارية** (التعليم والرعاية الصحية) تستقطب النسبة المتبقّية.

**لماذا تنوّعت ونمت ؟** حاجات متزايدة وترابط القطاعات وعولمة الاقتصاد ؛ وتحويل المؤسّسات الصناعية أنشطة (النقل والتسويق والصيانة والحراسة والتنظيف) إلى مؤسّسات خدمية مختصّة ؛ وإقبال على الاستهلاك يسّره ارتفاع الدخل الفردي وكثرة سكّان المدن ؛ وأنشطة ومهن جديدة ترتبط بالتحوّلات الديمغرافية وبالثورة المعلوماتية والاتصالية.

**ما الذي يعيقها ؟** أرسى الأوروبيون منذ سبعينات القرن العشرين سوقا **للسلع**، ولم ينجحوا في إقامة سوق **للخدمات**. ويرجّح الكتاب أنّ هذا الغياب أهمّ عرقلة لنموّ القطاع. **وجردت المفوضية الأوروبية أسبابه** (مسائل اقتصادية، أوت 2006، بتصرّف) :

1. احتكار القطاع العمومي لبعض الخدمات، مثل أغلب الخدمات البريدية.
2. تحديد عدد مزوّدي الخدمات، فيُفضَّل المحليّون على الأجانب.
3. تباين النظم الجبائية للشركات، فترتفع الكلفة خاصّة على الشركات الصغرى والمتوسّطة.
4. تعقّد قواعد المؤهّلات المهنية، وأحيانا اشتراط شهائد، فيحدّ من تركّز بعض الأجانب.
5. تباين المعايير الفنية الوطنية، خاصّة في الاتصالات والنقل الجوي الداخلي.
6. اعتماد مبدأ الضرورة الاقتصادية عند تركيز الأنشطة الخدمية.

**الردّ :** عملت المفوضية منذ 2002 على تهيئة السوق، وصدر في **أكتوبر 2006** قانون منظّم لها. وحسب الكتاب أعطى دفعا قويّا للقطاع، ورفع قدرته على التشغيل وخلق الثروة، وحسّن الخدمات، وعزّز الاندماج الأوروبي ومكانة الاتحاد في السوق العالمية.

::: exemple هل أكبر الفروع تشغيلا هو أعلاها قيمة لكلّ نشيط ؟

1. حسابنا التقريبي (القيمة المضافة على عدد النشيطين، بألف يورو) : المالية 100 ؛ الاتصال والإعلام 73 ؛ الجملة 52 ؛ النقل 45 ؛ الأعمال 40 ؛ التفصيل 24 ؛ السياحة 20.
2. خدمات الأعمال أولى تشغيلا (22.2 مليونا) وقيمة (892 مليارا)، لكنّها ليست الأولى لكلّ نشيط.
3. **فالجواب** لا، **لأنّ** الخدمات المالية تحقّق 588 مليارا بـ5.9 ملايين نشيط فقط. ولا يقيس هذا الحساب الأجور.

:::

::: piege
وثيقة العراقيل مؤرّخة في أوت 2006، أي **قبل** قانون أكتوبر 2006.
:::

::: verifie
لماذا يستفيد القطاع الخدمي من تخلّي المؤسّسات الصناعية عن بعض أنشطتها ؟

---

لأنّ النقل أو الصيانة أو التنظيف تصير عمل مؤسّسات خدمية مختصّة، فتنمو هذه المؤسّسات.
:::

::: retenir
2006 : خدمات الأعمال أولى الفروع المذكورة (22.2 مليون نشيط) ؛ سوق خدمات غائبة تعيق النموّ، ثم قانون أكتوبر.
:::


```

`resume.md` — remplacer :
```
- **بنية الخدمات (2006) :** تجارية تتقدّمها خدمات الأعمال (22.2 مليون نشيط)، وغير تجارية ؛ تنوّعها مرتبط بالحاجات والعولمة والدخل والثورة المعلوماتية.
- **الخدمات في العالم (2009) :** 26% من المبادلات (المرتبة 1) ؛ رصيد 86.2 مليار يورو (المرتبة 2) ؛ شركات عبر قطرية.
- **سوق الخدمات :** سوق للسلع منذ السبعينات ؛ عراقيل للخدمات ؛ قانون أكتوبر 2006.

```
par :
```
- **الخدمات في العالم (2009) :** 26% من المبادلات (المرتبة 1) ؛ رصيد 86.2 مليار يورو (المرتبة 2) ؛ شركات عبر قطرية.
- **تنوّع الخدمات وسوقها :** خدمات الأعمال أولى الفروع المذكورة (22.2 مليون نشيط، 2006) ؛ نموّ مرتبط بالحاجات والعولمة والدخل والثورة المعلوماتية ؛ سوق للسلع منذ السبعينات، وعراقيل للخدمات حتّى قانون أكتوبر 2006.

```

### M2 — croquis industriel faux dans ses positions, sans côte, et flèche mal attribuée (règles 110, 131, 138). Les ovales sont placés à une échelle et les villes à une autre : mesurés sur le tracé vectoriel de la p. 156, Barcelone est décalée d'environ 38 unités sur 340, Madrid de 22, Berlin de 16, Londres de 15. Barcelone y est à l'est de Londres, alors que la carte la met à l'ouest. Sans côte, l'idée même de la partie (la littoralisation) ne se voit pas. Le SVG proposé reprend le trait de côte du manuel, simplifié, et toutes les positions à une échelle unique ; il ajoute les ports de Pologne, d'Adriatique, de Ligurie et du nord de l'Espagne. Quiz Q5 : sur la carte, deux flèches partent de l'ovale du Rhin, la troisième de son embouchure ; l'explication disait « الثلاثة من إقليم الراين ». Le doute sur la Ruhr n'est pas réel (titre p. 162 : « متأزمة تشهد تحوّلا »). Troisième transformation du manuel (rôle renforcé des métropoles, p. 161) absente du cours.

`cours.md` — remplacer tout le SVG qui commence par `<svg viewBox="0 0 340 500">` et finit au premier `</svg>` suivant par :
```
<svg viewBox="0 0 340 412"><text x="170" y="15" text-anchor="middle" font-size="12" fill="#0f172a">المجال الصناعي : سواحل مبسّطة، دون حدود الأقطار</text><rect x="2" y="24" width="336" height="275" fill="#e0f2fe"/><path d="M337 24 157 25 160 28 158 31 160 36 168 30 162 40 158 41 157 44 164 41 157 51 168 59 175 57 183 47 187 48 190 38 193 56 198 56 196 61 205 75 201 79 205 89 208 89 214 89 217 79 224 80 229 52 225 51 230 51 238 43 224 42 230 38 236 41 240 37 228 24 253 24 264 28 264 33 281 24 301 24 295 27 294 32 279 32 269 39 273 49 276 47 278 61 272 64 266 56 260 60 258 69 262 88 260 89 260 82 251 99 252 95 245 97 243 94 247 95 242 92 219 104 218 109 204 99 191 105 193 98 184 100 182 91 187 79 192 78 186 71 180 71 180 74 173 75 172 87 175 88 175 102 182 109 175 106 173 111 170 108 164 112 155 111 151 114 155 121 152 123 146 115 140 126 142 129 138 128 141 131 121 136 120 144 108 148 110 152 97 150 92 145 94 158 84 158 80 153 69 155 70 164 87 172 85 178 92 185 95 200 91 195 86 214 83 217 62 214 33 203 21 206 18 209 21 217 17 231 4 254 8 253 6 258 11 260 4 275 26 278 35 293 47 287 68 290 72 285 83 283 83 278 93 271 89 260 101 251 102 246 114 245 123 239 123 227 127 223 133 221 152 227 172 213 184 217 194 236 208 246 238 261 243 274 240 284 243 284 252 272 250 266 245 263 248 255 256 256 262 262 263 256 239 244 240 239 228 239 220 232 217 223 206 215 204 209 205 200 212 197 216 198 218 208 221 202 226 205 232 214 230 215 237 222 245 222 252 227 248 227 270 237 270 254 281 265 289 267 286 268 291 275 303 271 310 274 308 277 297 274 291 279 298 290 302 288 305 293 308 290 313 293 307 282 310 284 314 281 309 277 319 276 316 271 304 267 305 261 309 262 300 249 303 247 310 254 309 250 314 253 312 248 317 249 311 244 321 239 330 240 337 241 333 247 337 242ZM84 55 85 60 80 62 82 65 86 63 77 78 85 70 87 72 81 83 82 87 95 86 91 89 92 95 95 95 94 105 83 103 79 107 84 109 81 114 73 117 73 121 91 124 87 128 79 126 65 136 71 136 117 135 120 133 117 126 122 123 124 115 115 114 109 103 114 103 107 91 106 81 99 74 94 74 101 73 98 70 107 63 109 57 94 55 104 46 92 43 84 55ZM46 115 61 110 65 111 70 104 71 92 78 86 75 79 68 77 60 77 57 82 60 83 53 86 48 82 45 84 47 88 43 91 44 94 51 96 42 102 49 103 36 109 40 114 46 115ZM182 253 178 249 169 253 171 266 171 274 181 272 182 253ZM177 247 180 229 172 234 173 245 177 247ZM233 282 210 283 211 290 217 291 235 298 237 280 233 282ZM192 85 193 91 199 93 202 84 199 81 197 85 192 85ZM337 244 335 254 337 253ZMZM307 266 321 274 323 272 317 267 307 266ZM243 58 238 62 238 69 240 67 243 58Z" fill="#fefce8" stroke="#94a3b8" stroke-width="0.8"/><ellipse cx="95.3" cy="85.4" rx="10.6" ry="17.6" fill="none" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="4 3"/><ellipse cx="164.3" cy="155.6" rx="21.6" ry="26.4" fill="none" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="4 3"/><ellipse cx="98.0" cy="110.3" rx="9.2" ry="7.9" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-dasharray="4 3"/><ellipse cx="145.4" cy="127.8" rx="10.6" ry="8.8" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-dasharray="4 3"/><ellipse cx="178.8" cy="108.5" rx="7.5" ry="7.5" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-dasharray="4 3"/><ellipse cx="255.4" cy="180.2" rx="7.0" ry="7.9" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-dasharray="4 3"/><path d="M195 132 200 122 233 119 247 124 279 122 291 127 289 146 281 149 249 138 203 140Z" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M158.6 122.2 L205.9 109.1" stroke="#be185d" stroke-width="2" fill="none"/><path d="M212.7 107.2 L206.9 112.5 L205.0 105.7 Z" fill="#be185d"/><path d="M185.2 150.5 L235.3 144.4" stroke="#be185d" stroke-width="2" fill="none"/><path d="M242.2 143.6 L235.7 147.9 L234.9 141.0 Z" fill="#be185d"/><path d="M185.0 176.0 L207.4 179.1" stroke="#be185d" stroke-width="2" fill="none"/><path d="M214.4 180.0 L206.9 182.5 L207.9 175.6 Z" fill="#be185d"/><path d="M116.3 186.0 L84.9 215.9" stroke="#be185d" stroke-width="2" fill="none"/><path d="M79.8 220.7 L82.5 213.3 L87.3 218.4 Z" fill="#be185d"/><path d="M135.0 204.4 L103.9 235.8" stroke="#be185d" stroke-width="2" fill="none"/><path d="M99.0 240.7 L101.4 233.3 L106.4 238.2 Z" fill="#be185d"/><circle cx="243.1" cy="96.5" r="3" fill="#0284c7"/><circle cx="201.7" cy="205.3" r="3" fill="#0284c7"/><circle cx="171.8" cy="214.1" r="3" fill="#0284c7"/><circle cx="70.8" cy="216.5" r="3" fill="#0284c7"/><circle cx="238.9" cy="38.0" r="3" fill="#0f172a"/><circle cx="117.7" cy="128.0" r="3" fill="#0f172a"/><circle cx="127.4" cy="162.0" r="3" fill="#0f172a"/><circle cx="106.6" cy="151.6" r="3" fill="#0284c7"/><circle cx="141.0" cy="130.5" r="3" fill="#0284c7"/><circle cx="178.5" cy="108.6" r="3" fill="#0284c7"/><circle cx="202.6" cy="123.8" r="3" fill="#0f172a"/><circle cx="270.8" cy="113.6" r="3" fill="#0f172a"/><circle cx="252.6" cy="169.9" r="3" fill="#0f172a"/><circle cx="142.6" cy="199.1" r="3" fill="#0f172a"/><circle cx="179.2" cy="200.4" r="3" fill="#0f172a"/><circle cx="140.3" cy="219.7" r="3" fill="#0284c7"/><circle cx="95.8" cy="251.6" r="3" fill="#0284c7"/><circle cx="60.4" cy="248.1" r="3" fill="#0f172a"/><circle cx="213.6" cy="245.8" r="3" fill="#0f172a"/><circle cx="316.3" cy="277.0" r="3" fill="#0f172a"/><text x="212.9" y="48.0" text-anchor="middle" font-size="11" fill="#0f172a">ستوكهولم</text><text x="104.7" y="141.0" text-anchor="middle" font-size="11" fill="#0f172a">لندن</text><text x="121.4" y="176.0" text-anchor="middle" font-size="11" fill="#0f172a">باريس</text><text x="86.6" y="153.6" text-anchor="middle" font-size="11" fill="#0f172a">لوهافر</text><text x="138.0" y="117.5" text-anchor="middle" font-size="11" fill="#0f172a">روتردام</text><text x="175.5" y="98.6" text-anchor="middle" font-size="11" fill="#0f172a">همبورغ</text><text x="209.6" y="135.8" text-anchor="middle" font-size="11" fill="#0f172a">برلين</text><text x="279.8" y="106.6" text-anchor="middle" font-size="11" fill="#0f172a">فرصوفيا</text><text x="278.6" y="170.9" text-anchor="middle" font-size="11" fill="#0f172a">بودابست</text><text x="156.6" y="204.1" text-anchor="middle" font-size="11" fill="#0f172a">ليون</text><text x="181.2" y="194.4" text-anchor="middle" font-size="11" fill="#0f172a">ميلانو</text><text x="144.3" y="233.7" text-anchor="middle" font-size="11" fill="#0f172a">مرسيليا</text><text x="120.8" y="259.6" text-anchor="middle" font-size="11" fill="#0f172a">برشلونة</text><text x="56.4" y="262.1" text-anchor="middle" font-size="11" fill="#0f172a">مدريد</text><text x="199.6" y="255.8" text-anchor="middle" font-size="11" fill="#0f172a">روما</text><text x="316.3" y="270.0" text-anchor="middle" font-size="11" fill="#0f172a">أثينا</text><text x="32.7" y="152.5" text-anchor="middle" font-size="11" fill="#475569">المحيط</text><text x="32.7" y="165.7" text-anchor="middle" font-size="11" fill="#475569">الأطلنطي</text><text x="143.6" y="76.8" text-anchor="middle" font-size="11" fill="#475569">بحر الشمال</text><text x="152.4" y="288.0" text-anchor="middle" font-size="11" fill="#475569">البحر المتوسّط</text><text x="164.7" y="157.8" text-anchor="middle" font-size="11" fill="#0369a1">الراين</text><ellipse cx="315" cy="316" rx="13" ry="7" fill="none" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="4 3"/><text x="170" y="320" text-anchor="middle" font-size="11" fill="#0f172a">إقليم صناعي في تحوّل</text><ellipse cx="315" cy="337" rx="13" ry="7" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-dasharray="4 3"/><text x="170" y="341" text-anchor="middle" font-size="11" fill="#0f172a">إقليم صناعي متأزّم</text><path d="M328 358 L310 358" stroke="#be185d" stroke-width="2" fill="none"/><path d="M302 358 L310 354 L310 362 Z" fill="#be185d"/><text x="170" y="362" text-anchor="middle" font-size="11" fill="#0f172a">إعادة توطين الصناعة</text><circle cx="315" cy="379" r="3.5" fill="#0284c7"/><text x="170" y="383" text-anchor="middle" font-size="11" fill="#0f172a">ميناء أو منطقة صناعية مينائية</text><circle cx="315" cy="400" r="3.5" fill="#0f172a"/><text x="170" y="404" text-anchor="middle" font-size="11" fill="#0f172a">مدينة صناعية</text></svg>
```

`cours.md` — remplacer :
```
يقرأ الرسم : **في تحوّل** شمال بريطانيا وإقليم واسع حول الراين ؛ **متأزّمة** وسط إنقلترا ومصبّ الراين وجوار همبورغ وشرق برلين وجوار بودابست ؛ وأسهم إعادة التوطين من إقليم الراين نحو الشرق ومن فرنسا نحو إسبانيا. ولوهافر وروتردام على الرسم من النصّ. ولم نرسم المناطق الحاضرية والأشرطة النهرية والمراكز الثانوية، ولا موانئ منها شمال بولونيا وشمال الأدرياتيك وشمال إسبانيا.

**انتبه :** النصّ يعدّ الروهر وشمال فرنسا من الأقاليم المتأزّمة التي تشهد تحوّلا، والخريطة ترسم إقليم الراين «في تحوّل» ولا تحيط شمال فرنسا بخطّ. اذكر «حسب النصّ» أو «حسب الخريطة».


```
par :
```
يقرأ الرسم : **في تحوّل** شمال بريطانيا وإقليم واسع حول الراين ؛ **متأزّمة** وسط إنقلترا ومصبّ الراين وجوار همبورغ وشرق برلين وجوار بودابست. ومن أسهم إعادة التوطين الخمسة ثلاثة تتّجه شرقا، سهمان من إقليم الراين وواحد من جوار مصبّه، واثنان من فرنسا نحو إسبانيا. أضفنا لوهافر وروتردام من النصّ، ولم نرسم المناطق الحاضرية والأشرطة النهرية والمراكز الثانوية.

**النصّ والخريطة :** لا تناقض في الروهر، فعنوان النصّ «أقاليم صناعية متأزّمة تشهد تحوّلا» يجمع الوصفين، والخريطة تضعه «في تحوّل». أمّا أحواض الشمال الفرنسي فيذكرها النصّ (ص 162) ولا تميّزها الخريطة بخطّ خاصّ : انسبها إلى النصّ.


```

`cours.md` — remplacer :
```
وبقيت الصناعات الاستهلاكية في المدن الكبرى (لندن، باريس، ميلانو…).
```
par :
```
وبقيت الصناعات الاستهلاكية في المدن الكبرى (لندن، باريس، ميلانو…)، وتدعّم دور الحواضر الكبرى مراكز صناعية رئيسية (ص 161).
```

`quiz.json` Q5 — remplacer l'objet entier par :
```json
{
  "prompt": "على خريطة المجال الصناعي ثلاثة أسهم لإعادة التوطين تتّجه شرقا. من أين تنطلق؟",
  "options": [
    {
      "id": "a",
      "text": "من وسط بريطانيا ومن شمالها",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "من إقليم الراين وجوار مصبّه"
    },
    {
      "id": "c",
      "text": "من سهل البو حول ميلانو",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "من مدريد وسواحل إسبانيا",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "b",
  "explanation": "سهمان ينطلقان من إقليم الراين والثالث من جوار مصبّه. أمّا إسبانيا فوجهة لا منطلق: يبلغها السهمان الآخران من فرنسا.",
  "difficulty": 1
}
```

### M3 — discordances fausses ou incomplètes (règles 54, 109, 134). (a) Le tiers des exportations industrielles est une vraie erreur : 16.6 / 75 donne au plus 22 % ; le calcul manque. (b) Aérospatiale : « المراتب العالميّة الأولى » désigne les rangs de tête, le rang 2 en fait partie ; pas de contradiction. (c) Viandes : 8 Mt à 98 % et 22.6 Mt à 108.5 % donnent 30.6 produits pour 29.0 consommés, soit 105.5 % ; le texte est juste pour les viandes réunies, et le bœuf seul reste à 98 %.

`cours.md` — remplacer :
```
**رقمان لا يستقيمان :** النصّ (ص 160) يجعل هذه المنتجات قرابة ثلث صادرات الاتحاد **الصناعية**. ومع أنّ المنتجات الصناعية أكثر من ثلاثة أرباع الصادرات، لا يمكن أن يبلغ 16.6% من المجموع ثلث الصناعية. فاكتب «أكثر من 16% من صادرات الاتحاد (2006)». والنصّ يذكر الجوفضائية ضمن المراتب الأولى، لكنّ جدول 2007 يضعها **ثانية**.


```
par :
```
**رقم لا يستقيم :** يجعلها النصّ (ص 160) قرابة ثلث صادرات الاتحاد **الصناعية**. لكنّ المنتجات الصناعية أكثر من ثلاثة أرباع الصادرات (ص 161)، فنصيبها منها لا يتجاوز نحو 22% (حسابنا : 16.6 على 75). اكتب «16.6% من مجموع صادرات الاتحاد سنة 2006»، ولا تكتب «الثلث».

**المراتب :** يقول النصّ إنّ الكيمياويات والأدوية والمعدّات العلمية والجوفضائية تستأثر بـ«المراتب العالمية الأولى»، أي المراتب المتقدّمة. والجدول يدقّق : الثلاث الأولى في المرتبة 1، والجوفضائية في المرتبة 2.


```

`cours.md` — remplacer :
```
فقول الكتاب إنّ الاكتفاء فاق 100% في اللحوم لا يصحّ على لحم البقر : اذكر الحبوب والقمح والخمور ولحم الخنزير.
```
par :
```
ويقول النصّ (ص 163) إنّ الاكتفاء فاق 100% في مجمل المنتجات الأساسية، ومنها اللحوم : يصحّ ذلك على لحمي البقر والخنزير مجتمعين (نحو 105.5%، حسابنا من الإنتاج ونسبتي الاكتفاء)، لا على لحم البقر وحده. اكتب «اللحوم مجتمعة»، أو اذكر كلّ نوع بنسبته.
```

### M4 — phrase fausse dans un retenir et dans le résumé : « الأدوية 44% من صادرات العالم لمنتجات التكنولوجيا العالية » dit que les médicaments font 44 % du commerce mondial de haute technologie. Le doc 11 (p. 155) donne la part de l'UE dans les exportations mondiales de médicaments.

`cours.md` — remplacer :
```
الأدوية 44% من صادرات العالم لمنتجات التكنولوجيا العالية (2007، المرتبة 1).
```
par :
```
للاتحاد 44% من صادرات الأدوية في العالم (2007، المرتبة 1).
```

`cours.md` — remplacer :
```
| المنتج (2007) | من صادرات العالم | المرتبة |
```
par :
```
| المنتج (2007) | حصّة الاتحاد من صادراته في العالم | المرتبة |
```

`resume.md` — remplacer :
```
الأدوية 44% من صادرات العالم (2007).
```
par :
```
للاتحاد 44% من صادرات الأدوية في العالم (2007).
```

### M5 — doublons avec le chapitre 26 (règle 27). Pratique Q2 reprend l'énoncé de sa pratique Q4 (« صِل كلّ شركة ذكرها الدرس بنشاطها ») ; révision Q5 pose la même question que sa révision Q6, avec la même réponse (voitures et chimie) ; boss Q3 a le cadre de son boss Q6 ; quiz Q1 reprend la paire « ثولثة الاقتصاد / تزايد وزن الخدمات » de son quiz Q1. Quiz Q1 et pratique Q2 avaient en outre la même grille de réponses.

`quiz.json` Q1 — remplacer l'objet entier par :
```json
{
  "type": "matching",
  "prompt": "أربعة أوضاع متخيّلة من الصناعة والخدمات الأوروبية: أيّ مفهوم من الدرس يسمّي كلّا منها؟",
  "options": [
    {
      "id": "l1",
      "text": "قطر يلغي رخصا كانت تقيّد نشاط النقل"
    },
    {
      "id": "l2",
      "text": "مخبر ومصنع يطوّران معا نسيجا لم يكن موجودا"
    },
    {
      "id": "l3",
      "text": "مصنع يحتفظ بحرفائه أمام منافس أجنبي"
    },
    {
      "id": "l4",
      "text": "منطقة مهيّأة قرب جامعة تضمّ صناعات دقيقة ومحاضن"
    },
    {
      "id": "r1",
      "text": "القطب التكنولوجي"
    },
    {
      "id": "r2",
      "text": "القدرة التنافسية"
    },
    {
      "id": "r3",
      "text": "فكّ التقنين"
    },
    {
      "id": "r4",
      "text": "التجديد التكنولوجي"
    }
  ],
  "answerKey": {
    "pairs": [
      [
        "l1",
        "r3"
      ],
      [
        "l2",
        "r4"
      ],
      [
        "l3",
        "r2"
      ],
      [
        "l4",
        "r1"
      ]
    ]
  },
  "explanation": "إلغاء الرخص يخفّف الضوابط، والنسيج الجديد ابتكار يوظّف البحث، والاحتفاظ بالحرفاء صمود أمام المنافسة. أمّا المنطقة التي تجمع الجامعة والصناعة والمحاضن فهي القطب.",
  "difficulty": 1
}
```

`exercices/01-pratique.json` Q2 — remplacer l'objet entier par :
```json
{
  "type": "multi",
  "prompt": "تبحث عن شركات تثبت قوّة الاتحاد في الخدمات لا في الصناعة. اختر كلّ شركة تصلح لذلك.",
  "options": [
    {
      "id": "a",
      "text": "أكسا"
    },
    {
      "id": "b",
      "text": "فلكسفاغن"
    },
    {
      "id": "c",
      "text": "كارفور"
    },
    {
      "id": "d",
      "text": "باير"
    },
    {
      "id": "e",
      "text": "أكور"
    },
    {
      "id": "f",
      "text": "أرسيلور–ميتال"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "c",
      "e"
    ]
  },
  "explanation": "أكسا في التأمين وكارفور في التوزيع وأكور في الفندقة، وكلّها خدمات. أمّا فلكسفاغن فصناعة سيارات، وباير صناعة كيمياوية، وأرسيلور–ميتال فولاذ.",
  "difficulty": 1
}
```

`exercices/03-revision.json` Q5 — remplacer l'objet entier par :
```json
{
  "prompt": "سنة 2009 أنتج الاتحاد 139 مليون طنّ من الفولاذ (11.5% من العالم) و15.2 مليون سيارة (24.6% من العالم). أيّ قراءة صحيحة؟",
  "options": [
    {
      "id": "a",
      "text": "وزنه في الفولاذ أكبر من السيارات لأنّ 139 أكبر من 15.2",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "ينتج نحو ربع فولاذ العالم وعُشر سياراته",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "وزنه في السوق العالمية متساو في الفرعين",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "وزنه العالمي في السيارات أكبر منه في الفولاذ"
    }
  ],
  "correctOption": "d",
  "explanation": "الحصّة من إنتاج العالم هي التي تقيس الوزن: 24.6% أكبر من 11.5%. أمّا 139 و15.2 فوحدتاهما مختلفتان (طنّ وسيارة)، فلا تجوز المقارنة بينهما.",
  "difficulty": 1
}
```

`exercices/02-boss.json` Q3 — remplacer l'objet entier par :
```json
{
  "prompt": "موضوع: «المجال الصناعي الأوروبي: تحوّلاته وعواملها». اقترح تلميذ قسمين: أزمة الأحواض القديمة، ثم وصف التركّز الساحلي. ما الذي ينقص تخطيطه؟",
  "options": [
    {
      "id": "a",
      "text": "تفسير هذه التحوّلات، كالارتباط بالخارج"
    },
    {
      "id": "b",
      "text": "ترتيب الشركات الصناعية حسب رقم معاملاتها",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "c",
      "text": "تراجع دور الحواضر الكبرى في الصناعة",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "مقارنة قيمة الإنتاج الصناعي بالفلاحي",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    }
  ],
  "correctOption": "a",
  "explanation": "للموضوع طرفان: التحوّلات وعواملها، والقسمان يصفان الأوّل فقط. وترتيب الشركات ومقارنة القطاعين خارج المجال، أمّا الحواضر الكبرى فيقول الكتاب إنّ دورها تدعّم.",
  "difficulty": 3
}
```

### M6 — boss Q4 : le reste à 100 n'est pas l'agriculture de façon fiable (règles 40 et 64). Avec les mêmes docs 1 et 7, il vaut 6.7 % du PIB en 1981, 9.2 % en 1995 et 1.8 % en 2007, alors que le texte (p. 159) dit la part agricole en recul ; dans l'emploi, 5.5 % en 1995 et 5.7 % en 2007 ; et le doc 15 imprime 1.2 % du PIB en 2008. La question n'est de plus qu'une soustraction classée d3. Remplacée par un raisonnement sur le doc 17.

`exercices/02-boss.json` Q4 — remplacer l'objet entier par :
```json
{
  "prompt": "سنة 2008 للاتحاد 44.6% من إنتاج الأجبان في العالم و13.1% من صادراتها. ماذا يُستنتج؟",
  "options": [
    {
      "id": "a",
      "text": "يصدّر إلى العالم 13.1% من الأجبان التي ينتجها",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "b",
      "text": "يصدّر من أجبانه نسبة دون المعدّل العالمي"
    },
    {
      "id": "c",
      "text": "إنتاجه من الأجبان لا يكفي حاجة سكّانه",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "هو أوّل مصدّر للأجبان لأنّه أوّل منتج",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    }
  ],
  "correctOption": "b",
  "explanation": "لو صدّر بالمعدّل العالمي لبلغت حصّته من الصادرات حصّته من الإنتاج، وهي أقلّ منها بكثير. و13.1% نصيب من صادرات العالم لا من إنتاجه، والرقمان لا يقيسان حاجته ولا مرتبته في التصدير.",
  "difficulty": 3
}
```

## MINOR

### m1 — ensemble nommé : le cours laisse croire que toutes les séries portent sur 27 pays ; les docs 1, 7 et 9 ne disent pas le nombre de membres. Auteur de la citation d'ouverture omis.

`cours.md` — remplacer :
```
وأرقام الدرس أرقام السنوات المذكورة معها، وليست وضع اليوم.
```
par :
```
وأرقام الدرس أرقام السنوات المذكورة معها، وليست وضع اليوم. ولا تحدّد الوثائق عدد الأقطار المحسوبة في كلّ سنة (1981 أو 1995 مثلا)، وقد تزايد عدد الأعضاء بينها : اكتب «الاتحاد الأوروبي حسب الكتاب» دون أن تضيف عددا.
```

`cours.md` — remplacer :
```
نقلا عن «حالة العالم» (2005)،
```
par :
```
نقلا عن ماريو ديهوف في «حالة العالم» (2005)،
```

### m2 — piège des fromages : il oppose les fromages (UE) au lait (États-Unis), deux produits différents ; il n'y a pas de rang à concilier.

`cours.md` — remplacer :
```
 ؛ ودرس القوّة الإنتاجية الأمريكية يجعل الولايات المتحدة أولى في الألبان سنة 2008 : هي أولى بلد منفرد.
```
par :
```
، لا قطرا واحدا منه. والأجبان غير الألبان : مرتبة الولايات المتحدة الأولى سنة 2008 في درس القوّة الإنتاجية الأمريكية تخصّ الألبان.
```

### m3 — carte agricole : les cultures variées sont au centre et au sud-ouest de l'Allemagne, la Bavière est en grandes cultures ; l'Aquitaine et l'élevage extensif ibérique manquent.

`cours.md` — remplacer :
```
؛ **تربية ممتدّة** (واسعة قليلة التكثيف) بغرب المملكة المتحدة وشمالها ووسط فرنسا ؛ **زراعات كبرى** بشرق إنقلترا وألمانيا وبولونيا وتشيكيا وشمال إيطاليا ؛ **متعدّدة** بشمال فرنسا وجنوب ألمانيا ووسط إسبانيا ؛ **غراسات متوسّطية** على سواحل المتوسّط.


```
par :
```
؛ **تربية ممتدّة** (واسعة قليلة التكثيف) بغرب المملكة المتحدة وشمالها ووسط فرنسا وأقسام من إسبانيا والبرتغال ؛ **زراعات كبرى** بشرق إنقلترا وجنوب غرب فرنسا وألمانيا وبولونيا وتشيكيا وشمال إيطاليا ؛ **متعدّدة** بشمال فرنسا ووسط ألمانيا وجنوبها الغربي ووسط إسبانيا ؛ **غراسات متوسّطية** على سواحل المتوسّط.


```

### m4 — dernière notion sans exemple résolu ni piège (patron). Le désaccord sur le Bassin parisien est réel (texte p. 163, carte p. 158) et bien dit ; l'accord sur l'Aquitaine et le Pô manquait.

`cours.md` — remplacer :
```
اذكر مصدرك.

::: verifie
بماذا ارتبط
```
par :
```
اذكر مصدرك. وفي أكيتان والبو يتّفق النصّ والخريطة.

::: exemple هل الفوائض علامة قوّة أم ضعف ؟

1. إنتاج يفوق الحاجة، مثل الحبوب (113.5% سنة 2008) : هذا وجه القوّة.
2. ثم خزن وتحويل وإتلاف تموّله الدول : هذا وجه الكلفة.
3. **فالجواب** هو الوجهان معا، **لأنّ** الكتاب يرى في ضخامة الإنتاج استجابة لحاجات السكّان، وسببا في تكدّس الفوائض أيضا.

:::

::: piege
تربية **ممتدّة** (مراع واسعة) ليست تربية **جاهدة** (مكثّفة) : الأولى بوسط فرنسا، والثانية بغربها.
:::

::: verifie
بماذا ارتبط
```

### m5 — boss Q6 : le dernier maillon est bon (texte p. 163, doc 18). Le maillon faible est « الاكتفاء » avant « الفوائض » : le manuel fait des deux une suite de la hausse de production, et la p. 189 date de 1970-1985 la hausse des dépenses due au rachat des excédents. Quatre maillons suffisent. Défi Q2 : rang sans année dans l'énoncé (règle 37).

`exercices/02-boss.json` Q6 — remplacer l'objet entier par :
```json
{
  "type": "ordering",
  "prompt": "رتّب حلقات تطوّر الفلاحة الأوروبية كما يربطها الدرس.",
  "options": [
    {
      "id": "a",
      "text": "ثقل كلفة الخزن والإتلاف"
    },
    {
      "id": "b",
      "text": "قفزة المردود الفلاحي"
    },
    {
      "id": "c",
      "text": "تكدّس فوائض مرتفعة"
    },
    {
      "id": "d",
      "text": "إقرار السياسة الفلاحية المشتركة"
    }
  ],
  "answerKey": {
    "order": [
      "d",
      "b",
      "c",
      "a"
    ]
  },
  "explanation": "أُقرّت السياسة سنة 1962، ثم قفز المردود منذ السبعينات، فنما الإنتاج حتّى تكدّست الفوائض، وأثقلت كلفة خزنها وإتلافها كاهل الدول.",
  "difficulty": 2
}
```

`exercices/04-defi.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : يقول تلميذ: «الاتحاد ثاني مصدّر فلاحي في العالم سنة 2008، فلا يحتاج إلى استيراد غذائه». أيّ ردّ أدقّ؟

## Règles nouvelles

- Un reste à 100 n'est nommé (« الفلاحة ») que s'il est cohérent sur toutes les années du document et avec la valeur imprimée ailleurs.
- « المراتب الأولى » au pluriel veut dire les rangs de tête : un rang 2 ne le contredit pas.
- Un taux de groupe (viandes) se recalcule avec les effectifs de ses composantes avant d'être dit faux à cause d'une seule d'entre elles.
- Une phrase courte « produit, x % des exportations du monde » nomme toujours le vendeur : « للاتحاد 44% من صادرات الأدوية ».
- Une carte du manuel est vectorielle dans le PDF (`pdftocairo -svg`) : côtes, symboles et flèches s'y mesurent exactement.
