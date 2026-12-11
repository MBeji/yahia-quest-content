# ⚔️ إحداثيّات عقدة على الشبكة — خريطة الغابة المسحورة

> 💡 «عددان وحرفان يكفيان لتجد أيّ عقدة في الشبكة: كم خطوة يمينًا أو شمالًا، وكم خطوة أمامًا أو وراءً.»

تعرف من السنة الرابعة الشبكة وعقدها ومسالكها. في هذه البوّابة نتعلّم أن نحدّد موقع عقدة
انطلاقًا من **عقدة واحدة ثابتة** في وسط الشبكة، بعددين لا يخطئان، ثمّ نتنقّل ونرسم الأشكال
ونقيس مساحتها بتربيعة الشبكة.

## 🧭 الشبكة والأصل والاتّجاهات الأربعة

يروي العمّ مسك حكاية الأمير عليّ: غابة مرسومة على شبكة، وعليّ واقف في عقدة وسطها، والأميرة
تنتظره في عقدة أخرى. نريد أن نصف له الطريق بدقّة، دون أن نشير بالإصبع. من أين نبدأ العدّ،
وفي أيّ اتّجاه نعدّ؟

::: definition
**الشبكة** (quadrillage) خطوط أفقيّة وعموديّة متقاطعة، وكلّ نقطة تقاطع فيها **عقدة** (nœud).
نختار عقدة نسمّيها **الأصل** (origine) ونرمز إليها بالحرف ن، ونرسم منها محورين:

- **المحور الأفقيّ**: نحو **اليمين** (ي) ونحو **الشمال** (ش)؛
- **المحور العموديّ**: نحو **الأمام** (أ) ونحو **الوراء** (و).

وعلى كلّ محور نعدّ **الخطوات** 1، 2، 3، … انطلاقًا من الأصل.
:::

::: figure الأصل ن في وسط الشبكة، والمحور الأفقيّ يتّجه نحو ي ونحو ش، والمحور العموديّ نحو أ ونحو و، والأعداد تعدّ الخطوات انطلاقًا من ن
<svg viewBox="0 0 320 320"><path d="M30 30 V290 M30 290 H290 M56 30 V290 M30 264 H290 M82 30 V290 M30 238 H290 M108 30 V290 M30 212 H290 M134 30 V290 M30 186 H290 M160 30 V290 M30 160 H290 M186 30 V290 M30 134 H290 M212 30 V290 M30 108 H290 M238 30 V290 M30 82 H290 M264 30 V290 M30 56 H290 M290 30 V290 M30 30 H290" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M24 160 H296 M160 24 V296" fill="none" stroke="#0f172a" stroke-width="2"/><g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="305" y="164">ي</text><text x="15" y="164">ش</text><text x="160" y="20">أ</text><text x="160" y="309">و</text></g><g font-size="10" font-weight="700" fill="#475569" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="186" y="174">1</text><text x="134" y="174">1</text><text x="151" y="137">1</text><text x="151" y="189">1</text><text x="212" y="174">2</text><text x="108" y="174">2</text><text x="151" y="111">2</text><text x="151" y="215">2</text><text x="238" y="174">3</text><text x="82" y="174">3</text><text x="151" y="85">3</text><text x="151" y="241">3</text><text x="264" y="174">4</text><text x="56" y="174">4</text><text x="151" y="59">4</text><text x="151" y="267">4</text><text x="290" y="174">5</text><text x="30" y="174">5</text><text x="151" y="33">5</text><text x="151" y="293">5</text></g><circle cx="160" cy="160" r="3.2" fill="#0f172a"/><text x="169" y="155" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ن</text></svg>
:::

الحرف ي في الشكل هو جهة اليمين والحرف ش جهة الشمال، والحرف أ أعلى الورقة والحرف و أسفلها.
والعدد المكتوب قرب كلّ عقدة من المحور هو عدد الخطوات التي تفصلها عن ن.

::: exemple العقدة الرابعة نحو اليمين

1. نقف في ن — لأنّ كلّ عدّ يبدأ من الأصل.
2. نسير على المحور الأفقيّ نحو ي ونعدّ الخطوات: 1، 2، 3، 4 — لأنّ الخطوة هي المسافة بين عقدتين متجاورتين.
3. نقف عند العقدة المكتوب قربها 4: تبعد عن ن **4 خطوات نحو اليمين**، ولم نتحرّك أمامًا ولا وراءً.

:::

> ⚠️ **الخطأ الشائع**: أن نفهم «الشمال» أعلى الورقة كما في الخريطة الجغرافيّة. هنا **الشمال
> عكس اليمين**، أي جهة اليد اليسرى كما نقول «على شمالك»، وهو على المحور الأفقيّ. أعلى الورقة
> هو **الأمام**.

::: propriete
اتّجاهان على كلّ محور: يمين وشمال على المحور الأفقيّ، أمام ووراء على المحور العموديّ. والأصل
ن هو العقدة التي لا تبعد عن نفسها أيّ خطوة: عدده على المحورين 0.
:::

::: verifie
قال سامي: «العقدة الأولى نحو الأمام انطلاقًا من ن يكتب قربها العدد 2، لأنّ ن هي الأولى». هل
هو محقّ؟

---

لا. نحن نعدّ **الخطوات** لا العقد: ن نفسها عددها 0، والعقدة الأولى نحو الأمام تبعد عنها خطوة
واحدة فيكتب قربها 1.
:::

::: retenir
الأصل ن وسط الشبكة؛ يمين وشمال على المحور الأفقيّ، أمام ووراء على المحور العموديّ، ونعدّ الخطوات من ن.
:::

## 📍 قراءة إحداثيّات عقدة

الأميرة ليست على أيّ محور: لكي يصلها عليّ عليه أن يعرف أمرين معًا، كم خطوة يتحرّك أفقيًّا وكم
خطوة يتحرّك عموديًّا. كيف نكتب هذين الأمرين في كتابة قصيرة واحدة؟

::: definition
**إحداثيّات** (coordonnées) العقدة **زوج من الأعداد** يكتب بين قوسين:

- **الأوّل**: عدد الخطوات **الأفقيّة** من الأصل، ومعه حرف الاتّجاه ي أو ش؛
- **الثاني**: عدد الخطوات **العموديّة**، ومعه حرف الاتّجاه أ أو و.

نكتب مثلًا (3ش ، 2أ) ونقرأ «3 شمال، 2 أمام»، ويمكن أن نكتب الكلمات كاملة: (3 شمال، 2 أمام).
:::

::: figure من ن نسير 3 خطوات نحو ش ثمّ خطوتين نحو أ فنصل إلى م، وإحداثيّاتها (3ش ، 2أ)
<svg viewBox="0 0 320 320"><path d="M30 30 V290 M30 290 H290 M56 30 V290 M30 264 H290 M82 30 V290 M30 238 H290 M108 30 V290 M30 212 H290 M134 30 V290 M30 186 H290 M160 30 V290 M30 160 H290 M186 30 V290 M30 134 H290 M212 30 V290 M30 108 H290 M238 30 V290 M30 82 H290 M264 30 V290 M30 56 H290 M290 30 V290 M30 30 H290" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M24 160 H296 M160 24 V296" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M160 160 L82 160 L82 108" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><polygon points="82,112 77,121 87,121" fill="#0f6e56"/><g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="305" y="164">ي</text><text x="15" y="164">ش</text><text x="160" y="20">أ</text><text x="160" y="309">و</text></g><g font-size="10" font-weight="700" fill="#475569" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="186" y="174">1</text><text x="134" y="174">1</text><text x="151" y="137">1</text><text x="151" y="189">1</text><text x="212" y="174">2</text><text x="108" y="174">2</text><text x="151" y="111">2</text><text x="151" y="215">2</text><text x="238" y="174">3</text><text x="82" y="174">3</text><text x="151" y="85">3</text><text x="151" y="241">3</text><text x="264" y="174">4</text><text x="56" y="174">4</text><text x="151" y="59">4</text><text x="151" y="267">4</text><text x="290" y="174">5</text><text x="30" y="174">5</text><text x="151" y="33">5</text><text x="151" y="293">5</text></g><circle cx="160" cy="160" r="3.2" fill="#0f172a"/><text x="169" y="155" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ن</text><circle cx="82" cy="108" r="4" fill="#0f6e56"/><text x="70" y="101" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">م</text></svg>
:::

السهم الأفقيّ في الشكل هو العدد الأوّل 3ش، والسهم العموديّ هو العدد الثاني 2أ.

::: exemple قراءة إحداثيّات العقدة م

1. ننزل من م عموديًّا إلى المحور الأفقيّ فنقع على العدد 3 جهة الشمال — لأنّ العدد الأوّل يقيس التحرّك الأفقيّ: **3ش**.
2. نعدّ الخطوات من المحور الأفقيّ إلى م: خطوتان نحو الأمام — لأنّ العدد الثاني يقيس التحرّك العموديّ: **2أ**.
3. نكتب الأفقيّ أوّلًا ثمّ العموديّ: إحداثيّات م هي **(3ش ، 2أ)**.

:::

> ⚠️ **الخطأ الشائع**: أن نبدأ بعدّ الخطوات العموديّة فنكتب (2ش ، 3أ). هذه عقدة أخرى: خطوتان
> نحو الشمال و3 خطوات نحو الأمام. يغري الخطأ لأنّ الرقمين هما نفسهما، لكنّ مكان كلّ رقم يحدّد
> اتّجاهه: **الأفقيّ أوّلًا دائمًا**.

::: propriete
الترتيب ثابت: العدد الأفقيّ (ي أو ش) أوّلًا ثمّ العدد العموديّ (أ أو و). وإذا كانت العقدة على
محور، فأحد العددين 0 بلا حرف:

- العقدة (4ي ، 0) على المحور الأفقيّ، 4 خطوات يمين ن؛
- العقدة (0 ، 3و) على المحور العموديّ، 3 خطوات وراء ن.
  :::

::: verifie
عقدة ب نصل إليها من ن بأربع خطوات نحو اليمين ثمّ خطوة واحدة نحو الوراء. ما إحداثيّاتها؟

---

(4ي ، 1و): العدد الأوّل يقيس التحرّك الأفقيّ (4 خطوات نحو اليمين، أي 4ي)، والعدد الثاني يقيس
التحرّك العموديّ (خطوة نحو الوراء، أي 1و).
:::

::: retenir
إحداثيّات عقدة: (عدد الخطوات الأفقيّة مع ي أو ش ، عدد الخطوات العموديّة مع أ أو و) بهذا الترتيب.
:::

## 📌 تعيين عقدة انطلاقًا من إحداثيّاتها

يريد عليّ أن يختبئ من التنّين في ملجأ إحداثيّاته (2ي ، 3و). معه الإحداثيّات فقط، والشبكة أمامه
بلا حروف. كيف يجد العقدة الصحيحة؟

::: figure خطوتان نحو ي على المحور الأفقيّ، ثمّ 3 خطوات نحو و، فنصل إلى ل وإحداثيّاتها (2ي ، 3و)
<svg viewBox="0 0 320 320"><path d="M30 30 V290 M30 290 H290 M56 30 V290 M30 264 H290 M82 30 V290 M30 238 H290 M108 30 V290 M30 212 H290 M134 30 V290 M30 186 H290 M160 30 V290 M30 160 H290 M186 30 V290 M30 134 H290 M212 30 V290 M30 108 H290 M238 30 V290 M30 82 H290 M264 30 V290 M30 56 H290 M290 30 V290 M30 30 H290" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M24 160 H296 M160 24 V296" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M160 160 L212 160 L212 238" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><polygon points="212,234 217,225 207,225" fill="#0f6e56"/><g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="305" y="164">ي</text><text x="15" y="164">ش</text><text x="160" y="20">أ</text><text x="160" y="309">و</text></g><g font-size="10" font-weight="700" fill="#475569" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="186" y="174">1</text><text x="134" y="174">1</text><text x="151" y="137">1</text><text x="151" y="189">1</text><text x="212" y="174">2</text><text x="108" y="174">2</text><text x="151" y="111">2</text><text x="151" y="215">2</text><text x="238" y="174">3</text><text x="82" y="174">3</text><text x="151" y="85">3</text><text x="151" y="241">3</text><text x="264" y="174">4</text><text x="56" y="174">4</text><text x="151" y="59">4</text><text x="151" y="267">4</text><text x="290" y="174">5</text><text x="30" y="174">5</text><text x="151" y="33">5</text><text x="151" y="293">5</text></g><circle cx="160" cy="160" r="3.2" fill="#0f172a"/><text x="169" y="155" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ن</text><circle cx="212" cy="238" r="4" fill="#0f6e56"/><text x="224" y="252" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ل</text></svg>
:::

في الشكل يقرأ السهم الأوّل العدد 2ي ويقرأ السهم الثاني العدد 3و.

::: exemple تعيين العقدة (2ي ، 3و)

1. ننطلق من ن — لأنّ الإحداثيّات تعدّ الخطوات انطلاقًا من الأصل.
2. نقرأ العدد الأوّل 2ي: نسير خطوتين على المحور الأفقيّ نحو اليمين — لأنّ العدد الأوّل أفقيّ دائمًا.
3. نقرأ العدد الثاني 3و: نسير من هناك 3 خطوات عموديًّا نحو الوراء — لأنّ العدد الثاني عموديّ.
4. نعلّم العقدة التي وصلنا إليها ونسمّيها ل.

:::

> ⚠️ **الخطأ الشائع**: أن نعدّ ن نفسها «1» فنقف قبل العقدة بخطوة في كلّ اتّجاه، فنصل إلى
> (1ي ، 2و) بدل (2ي ، 3و). العدد يقيس الخطوات، والخطوة الأولى تنتهي عند العقدة المجاورة لـ ن.

::: methode
لتعيين عقدة من إحداثيّاتها: ننطلق من ن، نتحرّك أفقيًّا بقدر العدد الأوّل في جهة حرفه، ثمّ
عموديًّا بقدر العدد الثاني في جهة حرفه. لو بدأنا بالتحرّك العموديّ لوصلنا إلى العقدة نفسها،
لكنّ الكتابة تبقى: الأفقيّ أوّلًا. وإذا كان أحد العددين 0 فلا نتحرّك في ذلك الاتّجاه.
:::

::: verifie
أين تقع العقدة (5ش ، 0)؟

---

على المحور الأفقيّ، 5 خطوات شمال ن: نتحرّك 5 خطوات نحو الشمال، ولا نتحرّك عموديًّا لأنّ
العدد الثاني 0.
:::

::: retenir
من ن: أفقيًّا بقدر العدد الأوّل، ثمّ عموديًّا بقدر العدد الثاني، ونعدّ الخطوات لا العقد.
:::

## 🚶 التنقّل على الشبكة

العفريت في العقدة س (2ش ، 1أ) ويتقدّم 5 خطوات نحو اليمين. سيعبر المحور العموديّ في الطريق.
ما إحداثيّات العقدة التي يصل إليها؟

::: figure من س نسير 5 خطوات نحو ي: خطوتان توصلان إلى المحور العموديّ و3 خطوات بعده، فنصل إلى ص
<svg viewBox="0 0 320 320"><path d="M30 30 V290 M30 290 H290 M56 30 V290 M30 264 H290 M82 30 V290 M30 238 H290 M108 30 V290 M30 212 H290 M134 30 V290 M30 186 H290 M160 30 V290 M30 160 H290 M186 30 V290 M30 134 H290 M212 30 V290 M30 108 H290 M238 30 V290 M30 82 H290 M264 30 V290 M30 56 H290 M290 30 V290 M30 30 H290" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M24 160 H296 M160 24 V296" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M108 134 L238 134" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><polygon points="234,134 225,129 225,139" fill="#0f6e56"/><g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="305" y="164">ي</text><text x="15" y="164">ش</text><text x="160" y="20">أ</text><text x="160" y="309">و</text></g><g font-size="10" font-weight="700" fill="#475569" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="186" y="174">1</text><text x="134" y="174">1</text><text x="151" y="137">1</text><text x="151" y="189">1</text><text x="212" y="174">2</text><text x="108" y="174">2</text><text x="151" y="111">2</text><text x="151" y="215">2</text><text x="238" y="174">3</text><text x="82" y="174">3</text><text x="151" y="85">3</text><text x="151" y="241">3</text><text x="264" y="174">4</text><text x="56" y="174">4</text><text x="151" y="59">4</text><text x="151" y="267">4</text><text x="290" y="174">5</text><text x="30" y="174">5</text><text x="151" y="33">5</text><text x="151" y="293">5</text></g><circle cx="160" cy="160" r="3.2" fill="#0f172a"/><text x="169" y="155" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ن</text><circle cx="108" cy="134" r="4" fill="#0f6e56"/><text x="96" y="127" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">س</text><circle cx="238" cy="134" r="4" fill="#0f6e56"/><text x="249" y="126" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ص</text></svg>
:::

في الشكل يقطع السهم المحور العموديّ بعد خطوتين: هناك يصير العدد الأفقيّ 0، ثمّ يكبر من جديد
في جهة اليمين.

::: exemple من س إلى ص

1. التحرّك أفقيّ، فالعدد الثاني 1أ لا يتغيّر — لأنّنا لم نصعد ولم ننزل.
2. خطوتان من الخمس توصلان من 2ش إلى المحور العموديّ — لأنّ س تبعد عنه خطوتين.
3. تبقى 5 − 2 = 3 خطوات بعد المحور، في جهة اليمين — فالعدد الأوّل يصير 3ي.
4. نصل إلى ص (3ي ، 1أ).

:::

> ⚠️ **الخطأ الشائع**: أن نجمع 2 + 5 = 7 فنكتب (7ش ، 1أ) أو (7ي ، 1أ). يغري الجمع لأنّنا
> «تقدّمنا»، لكنّ الخطوتين الأوليين أعادتا العفريت إلى المحور قبل أن يبتعد عنه في الجهة الأخرى.

::: propriete
التحرّك الأفقيّ يغيّر العدد الأوّل وحده، والتحرّك العموديّ يغيّر العدد الثاني وحده.

- في جهة الحرف نفسه نجمع: من 2ي، 3 خطوات نحو اليمين توصل إلى 5ي؛
- عكس جهة الحرف نطرح: من 5ي، 3 خطوات نحو الشمال توصل إلى 2ي؛
- وإذا كانت الخطوات أكثر من العدد عبرنا المحور: من 2ي، 3 خطوات نحو الشمال توصل إلى 1ش.
  :::

::: verifie
من العقدة (1ش ، 3أ) نسير 4 خطوات نحو اليمين. إلى أيّ عقدة نصل؟

---

(3ي ، 3أ): التحرّك أفقيّ فيبقى 3أ؛ خطوة واحدة توصل إلى المحور العموديّ، وتبقى 4 − 1 = 3
خطوات في جهة اليمين.
:::

::: retenir
أفقيًّا يتغيّر العدد الأوّل وعموديًّا الثاني؛ نجمع في جهة الحرف، ونطرح عكسها، ونعبر المحور إذا لزم.
:::

## 🛤️ أقصر مسلك بين عقدتين

عليّ في العقدة م (3ش ، 2أ)، والأميرة في العقدة ت (4ي ، 1و)، وكلّ خطوة في الغابة متعبة. كم خطوة على
الأقلّ يحتاج إليها ليصل؟

::: figure أقصر مسلك من م إلى ت: 7 خطوات أفقيّة نحو ي ثمّ 3 خطوات عموديّة نحو و، أي 10 خطوات
<svg viewBox="0 0 320 320"><path d="M30 30 V290 M30 290 H290 M56 30 V290 M30 264 H290 M82 30 V290 M30 238 H290 M108 30 V290 M30 212 H290 M134 30 V290 M30 186 H290 M160 30 V290 M30 160 H290 M186 30 V290 M30 134 H290 M212 30 V290 M30 108 H290 M238 30 V290 M30 82 H290 M264 30 V290 M30 56 H290 M290 30 V290 M30 30 H290" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M24 160 H296 M160 24 V296" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M82 108 L264 108 L264 186" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><polygon points="264,182 269,173 259,173" fill="#0f6e56"/><g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="305" y="164">ي</text><text x="15" y="164">ش</text><text x="160" y="20">أ</text><text x="160" y="309">و</text></g><g font-size="10" font-weight="700" fill="#475569" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="186" y="174">1</text><text x="134" y="174">1</text><text x="151" y="137">1</text><text x="151" y="189">1</text><text x="212" y="174">2</text><text x="108" y="174">2</text><text x="151" y="111">2</text><text x="151" y="215">2</text><text x="238" y="174">3</text><text x="82" y="174">3</text><text x="151" y="85">3</text><text x="151" y="241">3</text><text x="264" y="174">4</text><text x="56" y="174">4</text><text x="151" y="59">4</text><text x="151" y="267">4</text><text x="290" y="174">5</text><text x="30" y="174">5</text><text x="151" y="33">5</text><text x="151" y="293">5</text></g><circle cx="160" cy="160" r="3.2" fill="#0f172a"/><text x="169" y="155" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ن</text><circle cx="82" cy="108" r="4" fill="#0f6e56"/><text x="70" y="101" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">م</text><circle cx="264" cy="186" r="4" fill="#0f6e56"/><text x="276" y="200" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ت</text></svg>
:::

الجزء الأفقيّ من السهم يعبر المحور العموديّ، والجزء العموديّ يعبر المحور الأفقيّ: لذلك نجمع
في الاتّجاهين.

::: exemple عدد خطوات أقصر مسلك من م إلى ت

1. الخطوات الأفقيّة: م في جهة الشمال (3ش) وت في جهة اليمين (4ي)، أي في جهتين متقابلتين — فنجمع 3 + 4 = 7.
2. الخطوات العموديّة: م في جهة الأمام (2أ) وت في جهة الوراء (1و) — فنجمع أيضًا 2 + 1 = 3.
3. أقصر مسلك = 7 + 3 = **10 خطوات** — لأنّه لا يتحرّك أبدًا في اتّجاه يبعده عن ت.

:::

> ⚠️ **الخطأ الشائع**: أن نطرح دائمًا، 4 − 3 = 1 و2 − 1 = 1، فنجد خطوتين فقط. الطرح يصلح حين
> تكون العقدتان في الجهة نفسها من المحور، أمّا هنا فبينهما المحور.

::: propriete
أقصر مسلك = عدد الخطوات الأفقيّة + عدد الخطوات العموديّة. لكلّ اتّجاه: نطرح العددين إذا كان
لهما الحرف نفسه، ونجمعهما إذا كان حرفاهما متقابلين. مثال: من (1ي ، 1أ) إلى (4ي ، 3أ)، الحرفان
متماثلان في الاتّجاهين: (4 − 1) + (3 − 1) = 3 + 2 = 5 خطوات. وإذا كانت العقدتان على المستقيم
الأفقيّ نفسه فالخطوات العموديّة 0.
:::

::: verifie
كم خطوة في أقصر مسلك من (2ي ، 4أ) إلى (5ي ، 1و)؟

---

8 خطوات: أفقيًّا الحرف نفسه ي فنطرح 5 − 2 = 3، وعموديًّا الحرفان متقابلان (أ ثمّ و) فنجمع
4 + 1 = 5، و3 + 5 = 8.
:::

::: retenir
أقصر مسلك = الخطوات الأفقيّة + الخطوات العموديّة؛ نطرح في الجهة نفسها ونجمع بين جهتين متقابلتين.
:::

## 🔷 رسم مضلّع انطلاقًا من إحداثيّات رؤوسه

رسم فلّاح حقل كروم مستطيل الشكل ب ج د هـ على شبكة، لكنّه لم يكتب إلّا ثلاثة رؤوس:
ب (4ي ، 3أ) وج (2ش ، 3أ) ود (2ش ، 1و). أين الرأس الرابع هـ؟ وما طول كلّ ضلع؟

::: figure المستطيل ب ج د هـ: الضلع [ب ج] أفقيّ طوله 6 خطوات، والضلع [ج د] عموديّ طوله 4 خطوات
<svg viewBox="0 0 320 320"><path d="M30 30 V290 M30 290 H290 M56 30 V290 M30 264 H290 M82 30 V290 M30 238 H290 M108 30 V290 M30 212 H290 M134 30 V290 M30 186 H290 M160 30 V290 M30 160 H290 M186 30 V290 M30 134 H290 M212 30 V290 M30 108 H290 M238 30 V290 M30 82 H290 M264 30 V290 M30 56 H290 M290 30 V290 M30 30 H290" fill="none" stroke="#94a3b8" stroke-width="1"/><polygon points="264,82 108,82 108,186 264,186" fill="#0f6e56" opacity="0.14"/><polygon points="264,82 108,82 108,186 264,186" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><path d="M24 160 H296 M160 24 V296" fill="none" stroke="#0f172a" stroke-width="2"/><g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="305" y="164">ي</text><text x="15" y="164">ش</text><text x="160" y="20">أ</text><text x="160" y="309">و</text></g><g font-size="10" font-weight="700" fill="#475569" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="186" y="174">1</text><text x="134" y="174">1</text><text x="151" y="137">1</text><text x="151" y="189">1</text><text x="212" y="174">2</text><text x="108" y="174">2</text><text x="151" y="111">2</text><text x="151" y="215">2</text><text x="238" y="174">3</text><text x="82" y="174">3</text><text x="151" y="85">3</text><text x="151" y="241">3</text><text x="264" y="174">4</text><text x="56" y="174">4</text><text x="151" y="59">4</text><text x="151" y="267">4</text><text x="290" y="174">5</text><text x="30" y="174">5</text><text x="151" y="33">5</text><text x="151" y="293">5</text></g><circle cx="160" cy="160" r="3.2" fill="#0f172a"/><text x="169" y="155" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ن</text><circle cx="264" cy="82" r="4" fill="#0f172a"/><text x="275" y="74" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ب</text><circle cx="108" cy="82" r="4" fill="#0f172a"/><text x="96" y="74" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ج</text><circle cx="108" cy="186" r="4" fill="#0f172a"/><text x="96" y="201" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">د</text><circle cx="264" cy="186" r="4" fill="#0f172a"/><text x="277" y="201" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">هـ</text></svg>
:::

لطرفي الضلع الأفقيّ [ب ج] العدد العموديّ نفسه 3أ، ولطرفي الضلع العموديّ [ج د] العدد الأفقيّ
نفسه 2ش.

::: exemple الرأس الرابع وأطوال الأضلاع

1. ب وج لهما 3أ: [ب ج] أفقيّ، وطرفاه في جهتين متقابلتين (4ي و2ش) — فطوله 4 + 2 = 6 خطوات.
2. ج ود لهما 2ش: [ج د] عموديّ، وطرفاه في جهتين متقابلتين (3أ و1و) — فطوله 3 + 1 = 4 خطوات.
3. هـ يقابل ج: يأخذ العدد الأفقيّ من ب (4ي) والعدد العموديّ من د (1و) — فهـ (4ي ، 1و).
4. ضلعان متجاوران طولهما 6 و4 خطوات: مستطيل ليس مربّعًا.

:::

> ⚠️ **الخطأ الشائع**: أن نقيس [ب ج] بطرح 4 − 2 = 2 خطوتين، كأنّ الرأسين في الجهة نفسها. الحرفان
> ي وش متقابلان: بين ب وج المحور العموديّ كلّه، فنجمع.

::: methode
الضلع الأفقيّ: لطرفيه العدد العموديّ نفسه؛ الضلع العموديّ: لطرفيه العدد الأفقيّ نفسه. في مستطيل
أضلاعه على خطوط الشبكة، يأخذ الرأس الرابع العدد الأفقيّ من أحد جاريه والعدد العموديّ من الجار
الآخر. وإذا تساوى طولا ضلعين متجاورين فالمستطيل **مربّع**: الرؤوس (3ي ، 6و) و(3ي ، 9و)
و(6ي ، 6و) و(6ي ، 9و) ترسم مربّعًا ضلعه 3 خطوات. وإذا علمنا ما تمثّله الخطوة في الواقع
حسبنا الطول الحقيقيّ: إذا مثّلت كلّ خطوة 10 م (قيمة للتوضيح)، فالضلع [ب ج] يمثّل 6 × 10 = 60 م.
:::

::: verifie
مربّع ثلاثة من رؤوسه (1ش ، 1أ) و(4ي ، 1أ) و(4ي ، 4و). ما إحداثيّات الرأس الرابع؟

---

(1ش ، 4و): الضلع الأفقيّ طوله 1 + 4 = 5 والضلع العموديّ طوله 1 + 4 = 5 فهو مربّع؛ والرأس
الرابع يأخذ العدد الأفقيّ 1ش من الرأس الأوّل والعدد العموديّ 4و من الرأس الثالث.
:::

::: retenir
الضلع الأفقيّ يحفظ العدد العموديّ والضلع العموديّ يحفظ الأفقيّ؛ الرأس الرابع يأخذ عددًا من كلّ جار.
:::

## 📐 المساحة بتربيعة الشبكة

كم تربيعة يغطّي حقل الكروم ب ج د هـ؟ وإذا قسمه الفلّاح بممرّ مستقيم من ب إلى د، فكم تربيعة
في الجزء ب ج د؟

::: definition
**التربيعة** هي المربّع الصغير المحصور بين أربع عقد متجاورة. نتّخذها **وحدة قيس** للمساحة،
فنقول: مساحة هذا الشكل كذا تربيعة.
:::

::: figure الممرّ [ب د] يقسم المستطيل ب ج د هـ إلى مثلّثين ينطبق أحدهما على الآخر، والمثلّث الملوّن ب ج د قائم الزاوية في ج ويغطّي نصف المستطيل
<svg viewBox="0 0 320 320"><path d="M30 30 V290 M30 290 H290 M56 30 V290 M30 264 H290 M82 30 V290 M30 238 H290 M108 30 V290 M30 212 H290 M134 30 V290 M30 186 H290 M160 30 V290 M30 160 H290 M186 30 V290 M30 134 H290 M212 30 V290 M30 108 H290 M238 30 V290 M30 82 H290 M264 30 V290 M30 56 H290 M290 30 V290 M30 30 H290" fill="none" stroke="#94a3b8" stroke-width="1"/><polygon points="264,82 108,82 108,186" fill="#0f6e56" opacity="0.14"/><polygon points="264,82 108,82 108,186" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><path d="M24 160 H296 M160 24 V296" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M264 82 L264 186" fill="none" stroke="#0f172a" stroke-width="2" stroke-dasharray="5 4"/><path d="M264 186 L108 186" fill="none" stroke="#0f172a" stroke-width="2" stroke-dasharray="5 4"/><g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="305" y="164">ي</text><text x="15" y="164">ش</text><text x="160" y="20">أ</text><text x="160" y="309">و</text></g><g font-size="10" font-weight="700" fill="#475569" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="186" y="174">1</text><text x="134" y="174">1</text><text x="151" y="137">1</text><text x="151" y="189">1</text><text x="212" y="174">2</text><text x="108" y="174">2</text><text x="151" y="111">2</text><text x="151" y="215">2</text><text x="238" y="174">3</text><text x="82" y="174">3</text><text x="151" y="85">3</text><text x="151" y="241">3</text><text x="264" y="174">4</text><text x="56" y="174">4</text><text x="151" y="59">4</text><text x="151" y="267">4</text><text x="290" y="174">5</text><text x="30" y="174">5</text><text x="151" y="33">5</text><text x="151" y="293">5</text></g><circle cx="160" cy="160" r="3.2" fill="#0f172a"/><text x="169" y="155" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ن</text><circle cx="264" cy="82" r="4" fill="#0f172a"/><text x="275" y="74" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ب</text><circle cx="108" cy="82" r="4" fill="#0f172a"/><text x="96" y="74" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ج</text><circle cx="108" cy="186" r="4" fill="#0f172a"/><text x="96" y="201" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">د</text><circle cx="264" cy="186" r="4" fill="#0f172a"/><text x="277" y="201" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">هـ</text></svg>
:::

المستطيل في الشكل 4 صفوف في كلّ منها 6 تربيعات، والمثلّث الملوّن نصفه بالضبط.

::: exemple مساحة المستطيل ثمّ المثلّث

1. [ب ج] طوله 6 خطوات و[ج د] طوله 4 خطوات — فالمستطيل 4 صفوف من 6 تربيعات.
2. مساحة المستطيل 4 × 6 = **24 تربيعة** — لأنّ الصفوف متساوية.
3. الممرّ [ب د] يقسمه إلى مثلّثين ينطبق أحدهما على الآخر — فمساحة المثلّث ب ج د نصف 24، أي **12 تربيعة**.

:::

> ⚠️ **الخطأ الشائع**: أن نعدّ **العقد** بدل التربيعات. في المستطيل 7 عقد في كلّ سطر و5 سطور،
> فنجد 35 بدل 24. العقدة نقطة لا مساحة لها، والتربيعة مربّع: المساحة تعدّ المربّعات.

::: propriete
مساحة مستطيل أضلاعه على خطوط الشبكة = عدد التربيعات في صفّ × عدد الصفوف. ومساحة مثلّث قائم
الزاوية ضلعاه القائمان على خطوط الشبكة نصف مساحة المستطيل الذي يكمّله. مثال: ضلعان قائمان
طولهما خطوة وخطوتان: المستطيل تربيعتان والمثلّث تربيعة واحدة.
:::

::: verifie
مثلّث قائم الزاوية ضلعاه القائمان على خطوط الشبكة، طولهما 4 خطوات وخطوتان. ما مساحته؟

---

4 تربيعات: المستطيل الذي يكمّله صفّان من 4 تربيعات، أي 2 × 4 = 8 تربيعات، والمثلّث نصفه.
:::

::: retenir
مساحة المستطيل = تربيعات الصفّ × عدد الصفوف؛ والمثلّث القائم على الخطوط نصف مستطيله.
:::

> 🏆 أحسنت أيّها البطل! صرت تقرأ إحداثيّات أيّ عقدة وتعيّنها، وتتنقّل عبر المحورين، وتحسب أقصر
> مسلك، وترسم المضلّعات من رؤوسها وتقيس مساحتها بالتربيعة. البوّابة القادمة تنتظرك مع **العمليّات
> على الأعداد الكبيرة**.
