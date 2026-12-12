# ⚔️ الدائرة والبناءات الهندسيّة — ورشة البركار

> 💡 «بالبركار والمسطرة تبني ما يعجز عنه النظر: نقطةً على بعدٍ معلوم، وعموديًّا دون كوس، ومستطيلًا من قطره.»

في الفترة الأولى رسمتَ نظير شكلٍ على الشبكة. في هذه الورشة تترك الشبكة وتعمل على ورقة بيضاء
بأدوات المهندس: المسطرة، والكوس، و**البركار** (compas). تتعرّف الدائرة والقرص وأجزاءهما، ثمّ
تستعمل البركار لتعيين نقطة على مسافتين معلومتين، ولرسم الموسّط العموديّ والعموديّ والموازي،
وتنتهي ببناء المستطيل والمربّع انطلاقًا من قطريهما. الأطوال الواردة في الأمثلة قيم للتوضيح.

## ⭕ الدائرة والقرص الدائريّ

يريد العمّ مسك أن يغرس ورودًا حول عمود العلم في ساحة المدرسة، كلّ وردة على بعد 3 م من العمود
بالضبط. ثمّ يريد أن يزرع عشبًا في كلّ مكان لا يبعد عن العمود أكثر من 3 م. أين تقع الورود؟ وأين
يقع العشب؟

::: definition
نختار نقطة م ونسمّيها **المركز** (centre). **الدائرة** (cercle) التي مركزها م وشعاعها 3 صم هي كلّ
النقاط التي تبعد عن م **3 صم بالضبط**: خطّ منحنٍ مغلق نرسمه بالبركار، نثبّت إبرته في م ونفتحه 3 صم
وندير. و**القرص الدائريّ** (disque) هو الدائرة مع كلّ النقاط التي داخلها: النقاط التي تبعد عن م
3 صم **أو أقلّ**.
:::

::: figure الدائرة هي الخطّ المنحني حول المركز م، والقرص هو المنطقة الملوّنة مع حدّها: أ على الدائرة، ب داخلها، ج خارجها
<svg viewBox="0 0 340 260"><circle cx="170" cy="130" r="90" fill="#0f6e56" opacity="0.12"/><circle cx="170" cy="130" r="90" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M170 130 L247.9 85" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 4"/><circle cx="170" cy="130" r="3.6" fill="#0f172a"/><circle cx="247.9" cy="85" r="3.6" fill="#0f6e56"/><circle cx="113.6" cy="150.5" r="3.6" fill="#0f6e56"/><circle cx="305.9" cy="193.4" r="3.6" fill="#0f6e56"/><text x="166" y="150" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">م</text><text x="259.9" y="77" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="109.6" y="171.5" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="305.9" y="181.4" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ج</text></svg>
:::

الورود في الحكاية تقع على الدائرة، والعشب يغطّي القرص. في الشكل نقيس بعد كلّ نقطة عن م ونقارنه
بالشعاع، والقطعة المنقّطة [م أ] طولها الشعاع.

::: exemple دائرة شعاعها 3 صم

1. النقطة أ تبعد عن م 3 صم، أي الشعاع بالضبط — فهي **تنتمي إلى الدائرة**، وتنتمي أيضًا إلى القرص لأنّ الدائرة حدّه.
2. النقطة ب تبعد عن م 2 صم، أي أقلّ من الشعاع — فهي **تنتمي إلى القرص ولا تنتمي إلى الدائرة**.
3. النقطة ج تبعد عن م 5 صم، أي أكثر من الشعاع — فهي **لا تنتمي إلى الدائرة ولا إلى القرص**.

:::

> ⚠️ **الخطأ الشائع**: أن نقول إنّ ب «تنتمي إلى الدائرة» لأنّها داخلها. الدائرة خطّ فقط، ولا
> تحتوي النقاط التي في داخلها؛ تلك النقاط تنتمي إلى **القرص**. يغري الخطأ لأنّنا نقول في الكلام
> اليوميّ «داخل الدائرة»، والصواب في الرياضيّات: داخل الدائرة يعني في القرص.

::: propriete
نقارن بعد النقطة عن المركز بالشعاع:

- البعد يساوي الشعاع: النقطة تنتمي إلى الدائرة وإلى القرص؛
- البعد أصغر من الشعاع: تنتمي إلى القرص ولا تنتمي إلى الدائرة؛
- البعد أكبر من الشعاع: لا تنتمي إلى أيّ منهما.

حالة حدّية: المركز م نفسه يبعد عن م 0 صم، فهو ينتمي إلى القرص ولا ينتمي إلى الدائرة.
:::

::: verifie
دائرة مركزها م وشعاعها 4 صم. النقطة هـ تبعد عن م 4 صم، والنقطة ك تبعد عن م 6 صم. إلى ماذا تنتمي
كلّ منهما؟

---

هـ تنتمي إلى الدائرة وإلى القرص لأنّ بعدها عن م يساوي الشعاع 4 صم. أمّا ك فبعدها 6 صم أكبر من
الشعاع، فلا تنتمي إلى الدائرة ولا إلى القرص.
:::

::: retenir
الدائرة: النقاط التي تبعد عن المركز الشعاعَ بالضبط؛ القرص: الدائرة وكلّ ما بداخلها.
:::

## 📏 الشعاع والحبل والقطر

ارسم دائرة مركزها م وشعاعها 4 صم، ثمّ صِل بالمسطرة بين نقطتين منها، ثمّ بين نقطتين أخريين. كلّ
قطعة تحصل عليها لها طول مختلف. ماذا نسمّي هذه القطع؟ وما أطول قطعة يمكن أن ترسمها؟

::: definition
في دائرة مركزها م:

- **الشعاع** (rayon) قطعة تصل المركز م بنقطة من الدائرة، مثل [م أ]؛ وطولها يسمّى الشعاع أيضًا؛
- **الحبل** (corde) قطعة تصل نقطتين من الدائرة، مثل [ب ج]؛
- **القطر** (diamètre) حبل يمرّ بالمركز، مثل [د هـ].

:::

::: figure ثلاث قطع في الدائرة نفسها: الشعاع [م أ] من المركز إلى الدائرة، والحبل [ب ج] بين نقطتين من الدائرة، والقطر [د هـ] حبل يمرّ بالمركز م
<svg viewBox="0 0 340 260"><circle cx="170" cy="128" r="95" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M170 128 L202.5 38.7" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><path d="M80.7 160.5 L259.3 95.5" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><path d="M98.7 190.8 L241.2 190.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="7 4"/><circle cx="170" cy="128" r="3.6" fill="#0f172a"/><circle cx="202.5" cy="38.7" r="3.6" fill="#0f6e56"/><circle cx="80.7" cy="160.5" r="3.6" fill="#0f172a"/><circle cx="259.3" cy="95.5" r="3.6" fill="#0f172a"/><circle cx="98.7" cy="190.8" r="3.6" fill="#0f6e56"/><circle cx="241.2" cy="190.8" r="3.6" fill="#0f6e56"/><text x="172" y="150" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">م</text><text x="208.5" y="28.7" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="66.7" y="166.5" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">د</text><text x="274.3" y="93.5" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">هـ</text><text x="86.7" y="204.8" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="253.2" y="204.8" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ج</text></svg>
:::

القطر [د هـ] في الشكل مكوّن من شعاعين متتاليين: [د م] و[م هـ]، والحبل [ب ج] لا يمرّ بالمركز
فهو أقصر من القطر.

::: exemple دائرة شعاعها 4 صم

1. كلّ قطر يمرّ بالمركز، فهو شعاعان على استقامة واحدة — لذلك طوله 4 + 4 = 8 صم، أي 2 × 4 = 8 صم.
2. نقيس الحبل [ب ج] فنجد مثلًا 6 صم — وهو أقصر من 8 صم لأنّه لا يمرّ بالمركز.
3. لا يمكن أن نرسم في هذه الدائرة حبلًا طوله 9 صم — لأنّ أطول حبل هو القطر، وطوله 8 صم.

:::

> ⚠️ **الخطأ الشائع**: طُلب رسم دائرة قطرها 6 صم، ففتح تلميذ البركار 6 صم. حصل على دائرة شعاعها
> 6 صم وقطرها 12 صم. يغري الخطأ لأنّ العدد 6 مكتوب في التعليمة، لكنّ فتحة البركار هي **الشعاع**
> دائمًا: نفتحه 6 ÷ 2 = 3 صم.

::: propriete
**القطر = 2 × الشعاع**، و**الشعاع = القطر ÷ 2**. للدائرة الواحدة أقطار كثيرة لا تحصى، كلّها
بالطول نفسه، والقطر أطول حبل فيها.

- شعاع 35 مم: القطر 2 × 35 = 70 مم؛
- قطر 10 صم: الشعاع 10 ÷ 2 = 5 صم؛
- حالة حدّية: قطر 5 صم، فالشعاع 5 ÷ 2 = 2,5 صم، ونفتح البركار 2,5 صم.

:::

::: verifie
نريد رسم دائرة قطرها 9 صم. كم نفتح البركار؟ وهل يمكن أن نرسم فيها حبلًا طوله 10 صم؟

---

نفتح البركار 9 ÷ 2 = 4,5 صم لأنّ فتحة البركار هي الشعاع. ولا يمكن رسم حبل طوله 10 صم لأنّ أطول
حبل هو القطر، وطوله 9 صم.
:::

::: retenir
الشعاع من المركز إلى الدائرة، والحبل بين نقطتين منها، والقطر حبل يمرّ بالمركز: القطر = 2 × الشعاع.
:::

## 🎯 تعيين نقطة على بعدين معلومين من نقطتين

رسمنا قطعة [أ ب] طولها 6 صم، ونبحث عن نقطة ن تبعد 4 صم عن أ و3 صم عن ب. المسطرة وحدها لا تكفي:
يمكن أن نجد نقاطًا كثيرة تبعد 4 صم عن أ، فأيّها تبعد أيضًا 3 صم عن ب؟

::: figure القوس الذي مركزه أ وشعاعه 4 صم، والقوس الذي مركزه ب وشعاعه 3 صم، يتقاطعان في نقطتين ن وق، واحدة في كلّ جهة من [أ ب]
<svg viewBox="0 0 340 260"><path d="M198 118.4 A120 120 0 0 0 168.6 59.1" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M168.6 220.9 A120 120 0 0 0 198 161.6" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M210.1 65.1 A90 90 0 0 0 173.6 114.7" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M173.6 165.3 A90 90 0 0 0 210.1 214.9" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M80 140 L260 140" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><path d="M80 140 L187.5 86.7" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M260 140 L187.5 86.7" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="6 4"/><circle cx="80" cy="140" r="3.6" fill="#0f172a"/><circle cx="260" cy="140" r="3.6" fill="#0f172a"/><circle cx="187.5" cy="86.7" r="3.6" fill="#0f6e56"/><circle cx="187.5" cy="193.3" r="3.6" fill="#0f6e56"/><text x="66" y="146" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="274" y="146" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="187.5" y="72.7" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ن</text><text x="187.5" y="217.3" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ق</text><text x="117.8" y="105.3" font-size="13" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">4 صم</text><text x="241.8" y="105.3" font-size="13" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">3 صم</text><text x="170" y="160" font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">6 صم</text></svg>
:::

كلّ نقطة من القوس الذي مركزه أ تبعد 4 صم عن أ، وكلّ نقطة من القوس الذي مركزه ب تبعد 3 صم عن ب:
نقطة التقاطع تحقّق الشرطين معًا.

::: exemple نقطة تبعد 4 صم عن أ و3 صم عن ب

1. نفتح البركار 4 صم ونرسم قوسًا مركزه أ — لأنّ النقاط التي تبعد 4 صم عن أ تقع على الدائرة التي مركزها أ وشعاعها 4 صم.
2. نفتح البركار 3 صم ونرسم قوسًا مركزه ب — للسبب نفسه مع ب.
3. نسمّي ن نقطة تقاطع القوسين: ن أ = 4 صم و ن ب = 3 صم. وفي الجهة الأخرى من [أ ب] نقطة ثانية ق تحقّق الشرطين نفسيهما.

:::

> ⚠️ **الخطأ الشائع**: أن نرسم القوس الذي مركزه أ بفتحة 3 صم والقوس الذي مركزه ب بفتحة 4 صم.
> نحصل على نقطة تبعد 3 صم عن أ و4 صم عن ب، وهي ليست المطلوبة. القاعدة: القوس الذي مركزه أ
> فتحته هي البعد المطلوب **عن أ**.

::: propriete
القوسان قد يتقاطعان في نقطتين، أو يلتقيان في نقطة واحدة، أو لا يلتقيان فلا توجد النقطة:

- [أ ب] = 4 صم، والمطلوب 3 صم عن أ و3 صم عن ب: نقطتان، واحدة في كلّ جهة؛
- [أ ب] = 4 صم، والمطلوب 2 صم عن أ و2 صم عن ب: نقطة واحدة، هي منتصف [أ ب]؛
- [أ ب] = 4 صم، والمطلوب 1 صم عن أ و1 صم عن ب: لا توجد، لأنّ 1 + 1 = 2 أصغر من 4، والقوسان لا يلتقيان.

وفي الشكل أعلاه [أ ب] = 6 صم والفتحتان 4 صم و3 صم: مجموعهما 7 صم أكبر من 6 صم، وكلّ فتحة أصغر من
6 صم، فيتقاطع القوسان في نقطتين.
:::

::: methode
بهذه الطريقة **ننقل شكلًا** بالبركار والمسطرة غير المدرّجة: ننقل أوّلًا قطعة منه، ثمّ نعيّن كلّ
رأس آخر بقوسين، فتحة كلّ قوس تُؤخذ بالبركار من الشكل الأصليّ: بعد الرأس عن مركز القوس.
:::

::: verifie
[ج د] = 5 صم. نريد نقطة ك تبعد 2 صم عن ج و4 صم عن د. ما فتحة القوس الذي مركزه د؟

---

4 صم، لأنّ القوس الذي مركزه د يجمع النقاط التي تبعد 4 صم عن د. والقوس الآخر مركزه ج وفتحته 2 صم،
و2 + 4 = 6 أكبر من 5، وكلّ فتحة أصغر من 5 صم، فيتقاطع القوسان.
:::

::: retenir
نقطة على بعدين معلومين من أ ومن ب: نقطة تقاطع قوس مركزه أ وقوس مركزه ب، كلّ قوس بفتحة البعد عن مركزه.
:::

## ✂️ الموسّط العموديّ لقطعة مستقيم

في حصّة التربية البدنيّة وقف أحمد في النقطة أ ووقف سامي في النقطة ب، وطلب المعلّم من خمسة تلاميذ
أن يقف كلّ منهم على البعد نفسه من أحمد ومن سامي. أين يمكن أن يقفوا؟

::: definition
**الموسّط العموديّ** (médiatrice) لقطعة [أ ب] هو المستقيم الذي **يمرّ بمنتصفها** م و**يكون
عموديًّا عليها**. كلّ نقطة منه تبعد البعد نفسه عن أ وعن ب، وكلّ نقطة تبعد البعد نفسه عن أ وعن ب
تقع عليه.
:::

::: figure المستقيم (س) يمرّ بمنتصف [أ ب] ويعامدها، والنقطة ن منه تبعد البعد نفسه عن أ وعن ب
<svg viewBox="0 0 340 260"><path d="M170 22 L170 248" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><path d="M70 160 L270 160" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><path d="M70 160 L170 62" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M270 160 L170 62" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M115.8 106.7 L124.2 115.3" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M215.8 115.3 L224.2 106.7" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M117.5 154 L117.5 166" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M122.5 154 L122.5 166" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M217.5 154 L217.5 166" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M222.5 154 L222.5 166" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M181 160 L181 149 L170 149" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="70" cy="160" r="3.6" fill="#0f172a"/><circle cx="270" cy="160" r="3.6" fill="#0f172a"/><circle cx="170" cy="160" r="3.6" fill="#0f172a"/><circle cx="170" cy="62" r="3.6" fill="#0f6e56"/><text x="56" y="166" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="284" y="166" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="158" y="182" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">م</text><text x="184" y="56" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ن</text><text x="192" y="36" font-size="14" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">(س)</text></svg>
:::

التلاميذ الخمسة في الحكاية يقفون كلّهم على (س). في الشكل، الشرطتان المتماثلتان على [ن أ] و[ن ب]
تعنيان ن أ = ن ب، والشرطتان المزدوجتان تعنيان أ م = م ب.

::: exemple رسم الموسّط العموديّ لقطعة طولها 6 صم بالبركار

1. نفتح البركار 4 صم، أي أكثر من نصف أ ب (3 صم) — لكي يتقاطع القوسان.
2. نرسم قوسين مركزهما أ، واحدًا فوق [أ ب] وآخر تحتها.
3. بالفتحة نفسها نرسم قوسين مركزهما ب، فيقطعان القوسين الأوّلين في ن وق — كلّ منهما تبعد 4 صم عن أ وعن ب، فهما على الموسّط العموديّ.
4. نرسم المستقيم (ن ق): إنّه الموسّط العموديّ، يقطع [أ ب] في منتصفها م بزاوية قائمة، و أ م = م ب = 3 صم.

:::

::: figure الموسّط العموديّ بالبركار: قوسان من أ وقوسان من ب بالفتحة نفسها يتقاطعان في ن وق، والمستقيم (ن ق) يقطع [أ ب] في منتصفها م بزاوية قائمة
<svg viewBox="0 0 340 260"><path d="M186.5 84.8 A120 120 0 0 0 148.1 41.2" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M148.1 238.8 A120 120 0 0 0 186.5 195.2" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M191.9 41.2 A120 120 0 0 0 153.5 84.8" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M153.5 195.2 A120 120 0 0 0 191.9 238.8" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M170 28 L170 252" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round"/><path d="M80 140 L260 140" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><path d="M181 140 L181 129 L170 129" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M122.5 134 L122.5 146" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M127.5 134 L127.5 146" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M212.5 134 L212.5 146" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M217.5 134 L217.5 146" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><circle cx="80" cy="140" r="3.6" fill="#0f172a"/><circle cx="260" cy="140" r="3.6" fill="#0f172a"/><circle cx="170" cy="140" r="3.6" fill="#0f172a"/><circle cx="170" cy="60.6" r="3.6" fill="#0f6e56"/><circle cx="170" cy="219.4" r="3.6" fill="#0f6e56"/><text x="66" y="146" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="274" y="146" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="158" y="162" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">م</text><text x="184" y="54.6" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ن</text><text x="184" y="235.4" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ق</text></svg>
:::

> ⚠️ **الخطأ الشائع**: أن نعدّ موسّطًا عموديًّا مستقيمًا يمرّ بالمنتصف لكنّه مائل، أو مستقيمًا
> عموديًّا على [أ ب] لكنّه لا يمرّ بمنتصفها. كلّ منهما يحقّق شرطًا واحدًا، والموسّط العموديّ يحتاج
> **الشرطين معًا**: المنتصف والتعامد.

::: propriete
فتحة البركار يجب أن تكون أكبر من نصف طول القطعة، وكلّ فتحة أكبر من النصف تعطي المستقيم نفسه.
حالة حدّية: إذا ساوت الفتحة النصف بالضبط التقى القوسان في نقطة واحدة هي المنتصف، ونقطة واحدة لا
تكفي لرسم مستقيم. ودون بركار نعيّن المنتصف بالمسطرة المدرّجة ثمّ نرسم العموديّ بالكوس.
:::

::: verifie
[ج د] = 8 صم. فتح تلميذ البركار 3 صم ليرسم الموسّط العموديّ. ماذا يحدث؟ وما الفتحة المناسبة؟

---

لا يلتقي القوسان، لأنّ 3 + 3 = 6 أصغر من 8. يجب أن تكون الفتحة أكبر من نصف ج د، أي أكبر من 4 صم،
مثلًا 5 صم.
:::

::: retenir
الموسّط العموديّ لـ[أ ب] يمرّ بمنتصفها ويعامدها، وكلّ نقطة منه تبعد البعد نفسه عن أ وعن ب.
:::

## 📐 رسم مستقيم عموديّ بالبركار والمسطرة

أضاع ضياء الكوس، وعليه أن يرسم المستقيم المارّ بالنقطة ج والعموديّ على المستقيم (ع)، والنقطة ج
خارج (ع). يملك المسطرة غير المدرّجة والبركار فقط. كيف يفعل؟

::: figure قوس مركزه ج يقطع (ع) في أ وب، فتكون ج على الموسّط العموديّ لـ[أ ب]؛ وقوسان من أ ومن ب يعيّنان ن، والمستقيم (ج ن) عموديّ على (ع)
<svg viewBox="0 0 340 280"><path d="M64.2 156.3 A150 150 0 0 0 275.8 156.3" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M152 253.1 A110 110 0 0 0 182.6 209.6" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M157.4 209.6 A110 110 0 0 0 188 253.1" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M20 170 L320 170" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><path d="M170 26 L170 262" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round"/><path d="M181 170 L181 159 L170 159" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="170" cy="50" r="3.6" fill="#0f6e56"/><circle cx="80" cy="170" r="3.6" fill="#0f172a"/><circle cx="260" cy="170" r="3.6" fill="#0f172a"/><circle cx="170" cy="233.2" r="3.6" fill="#0f6e56"/><text x="184" y="46" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ج</text><text x="76" y="192" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="264" y="192" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="184" y="249.2" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ن</text><text x="300" y="158" font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">(ع)</text></svg>
:::

الفكرة في الشكل: نصنع على (ع) قطعة [أ ب] تكون ج على موسّطها العموديّ، ثمّ نرسم ذلك الموسّط.

::: exemple العموديّ على (ع) المارّ بالنقطة ج

1. نرسم قوسًا مركزه ج يقطع (ع) في نقطتين أ وب — فيكون ج أ = ج ب لأنّهما بفتحة البركار نفسها.
2. لأنّ ج تبعد البعد نفسه عن أ وعن ب، فهي على الموسّط العموديّ لـ[أ ب].
3. نرسم من أ ومن ب قوسين بفتحة واحدة أكبر من نصف أ ب، في الجهة الأخرى من (ع)، فيتقاطعان في ن — ن أيضًا على الموسّط العموديّ.
4. نرسم (ج ن): إنّه الموسّط العموديّ لـ[أ ب]، فهو عموديّ على (ع). نتحقّق بالكوس.

:::

> ⚠️ **الخطأ الشائع**: أن نرسم أيّ مستقيم يمرّ بـ ج ويقطع (ع) ونقول إنّه عموديّ عليه. التقاطع
> وحده لا يكفي: المستقيمان متعامدان فقط إذا كانت الزاوية بينهما **قائمة**، ونتحقّق من ذلك بالكوس.

::: methode
لرسم العموديّ على (ع) المارّ بنقطة ج دون كوس: قوس مركزه ج يقطع (ع) في أ وب (إن لم يبلغ القوس
(ع) نكبّر فتحة البركار)، ثمّ نرسم الموسّط
العموديّ لـ[أ ب]. وإذا كانت ج على (ع) نفسه، فالقوس الذي مركزه ج يقطع (ع) في نقطتين تكون ج
منتصف القطعة بينهما، ونرسم موسّطها العموديّ بالطريقة نفسها.
:::

::: verifie
في الطريقة السابقة، لماذا تقع النقطة ج على الموسّط العموديّ لـ[أ ب]؟

---

لأنّ أ وب نقطتان من القوس الذي مركزه ج، فـ ج أ = ج ب؛ وكلّ نقطة تبعد البعد نفسه عن أ وعن ب
تقع على الموسّط العموديّ لـ[أ ب].
:::

::: retenir
العموديّ على (ع) المارّ بـ ج هو الموسّط العموديّ لقطعة [أ ب] من (ع) طرفاها على بعد واحد من ج.
:::

## 🛤️ رسم مستقيم موازٍ بالبركار والمسطرة

تريد أمل أن تقتطع شريطًا من ورقة. رسمت حافّته الأولى (س)، وعلّمت النقطة أ من حافّته الثانية.
عليها أن ترسم الحافّة الثانية موازية لـ(س) بالمسطرة والبركار فقط. كيف تفعل؟

::: propriete
إذا كان مستقيمان **عموديّين على المستقيم نفسه** فهما **متوازيان** (parallèles): إذا كان (س) ⊥ (ع)
و(ص) ⊥ (ع) فإنّ (ص) ∥ (س).
:::

::: figure (ع) عموديّ على (س) ويمرّ بـ أ، و(ص) عموديّ على (ع) في أ: المستقيمان (س) و(ص) عموديّان على (ع) نفسه، فهما متوازيان
<svg viewBox="0 0 340 260"><path d="M24 210 L316 210" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><path d="M170 26 L170 244" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><path d="M24 80 L316 80" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round"/><path d="M181 210 L181 199 L170 199" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M181 80 L181 91 L170 91" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M99.8 216 L105.8 210 L99.8 204" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M99.8 86 L105.8 80 L99.8 74" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="170" cy="80" r="3.6" fill="#0f6e56"/><text x="184" y="70" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="296" y="198" font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">(س)</text><text x="296" y="68" font-size="14" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">(ص)</text><text x="192" y="40" font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">(ع)</text></svg>
:::

الإشارة ⊥ تعني «عموديّ على»، والإشارة ∥ تعني «يوازي». في الشكل علامتا الزاوية القائمة على
(ع)، والسهمان المتماثلان على (س) و(ص) يدلّان على التوازي.

::: exemple الحافّة الثانية للشريط

1. نرسم بالبركار المستقيم (ع) المارّ بـ أ والعموديّ على (س) — بطريقة الفقرة السابقة.
2. نرسم بالبركار المستقيم (ص) المارّ بـ أ والعموديّ على (ع) — بالطريقة نفسها، والنقطة أ هذه المرّة على (ع).
3. (س) و(ص) عموديّان كلاهما على (ع) — فهما متوازيان، و(ص) هي الحافّة الثانية.

:::

> ⚠️ **الخطأ الشائع**: أن نقول إنّ (س) و(ص) متعامدان لأنّ كلًّا منهما «عموديّ». كلّ منهما
> عموديّ على (ع)، لا على الآخر؛ ومستقيمان عموديّان على المستقيم نفسه **متوازيان**.

::: methode
لرسم الموازي لـ(س) المارّ بـ أ: عموديّ على (س) يمرّ بـ أ، ثمّ عموديّ على هذا العموديّ في أ. ولرسم
موازٍ لـ(س) على بعد 3 صم منه: نرسم عموديًّا على (س)، ونعيّن عليه بالبركار نقطة تبعد 3 صم عن (س)،
ثمّ نرسم في تلك النقطة العموديّ على العموديّ.
:::

::: verifie
(د1) ⊥ (د) و(د2) ⊥ (د). ما وضعيّة (د1) بالنسبة إلى (د2)؟

---

(د1) ∥ (د2): كلاهما عموديّ على المستقيم نفسه (د)، ومستقيمان عموديّان على مستقيم واحد متوازيان.
:::

::: retenir
مستقيمان عموديّان على المستقيم نفسه متوازيان: الموازي يُرسم بعموديّين متتاليين.
:::

## 🟩 قطرا المستطيل وقطرا المربّع

ارسم مستطيلًا أ ب ج د بعداه 8 صم و6 صم، وارسم **قطريه** [أ ج] و[ب د]، أي القطعتين اللتين تصلان
رأسين متقابلين. ماذا تلاحظ على طوليهما وعلى نقطة تقاطعهما؟ وهل توجد دائرة تمرّ برؤوسه الأربعة؟

::: figure قطرا المستطيل أ ب ج د وقطرا المربّع س ص ع ق متقايسان ويتقاطعان في منتصفيهما، فتمرّ برؤوس كلّ منهما دائرة؛ وقطرا المربّع وحده متعامدان
<svg viewBox="0 0 340 260"><circle cx="90" cy="130" r="80" fill="none" stroke="#94a3b8" stroke-width="1.6"/><circle cx="255" cy="130" r="80" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M26 82 L154 82 L154 178 L26 178 Z" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><path d="M198.4 73.4 L311.6 73.4 L311.6 186.6 L198.4 186.6 Z" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><path d="M26 82 L154 178" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><path d="M154 82 L26 178" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><path d="M198.4 73.4 L311.6 186.6" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><path d="M311.6 73.4 L198.4 186.6" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><path d="M262.1 122.9 L269.1 130 L262.1 137.1" fill="none" stroke="#0f6e56" stroke-width="1.6"/><path d="M54.4 110.8 L61.6 101.2" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M118.4 101.2 L125.6 110.8" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M125.6 149.2 L118.4 158.8" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M61.6 158.8 L54.4 149.2" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M222.5 106 L231 97.5" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M279 97.5 L287.5 106" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M287.5 154 L279 162.5" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M231 162.5 L222.5 154" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><circle cx="26" cy="82" r="3.6" fill="#0f172a"/><circle cx="154" cy="82" r="3.6" fill="#0f172a"/><circle cx="154" cy="178" r="3.6" fill="#0f172a"/><circle cx="26" cy="178" r="3.6" fill="#0f172a"/><circle cx="198.4" cy="73.4" r="3.6" fill="#0f172a"/><circle cx="311.6" cy="73.4" r="3.6" fill="#0f172a"/><circle cx="311.6" cy="186.6" r="3.6" fill="#0f172a"/><circle cx="198.4" cy="186.6" r="3.6" fill="#0f172a"/><circle cx="90" cy="130" r="3.6" fill="#0f6e56"/><circle cx="255" cy="130" r="3.6" fill="#0f6e56"/><text x="17" y="74" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="163" y="74" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="163" y="198" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ج</text><text x="17" y="198" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">د</text><text x="90" y="118" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">م</text><text x="189.4" y="65.4" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">س</text><text x="320.6" y="65.4" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ص</text><text x="320.6" y="206.6" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ع</text><text x="189.4" y="206.6" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ق</text><text x="271" y="135" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">و</text></svg>
:::

الشرطات المتماثلة على أجزاء القطرين تعني أنّ الأجزاء الأربعة متقايسة، ومركز الدائرة هو نقطة
تقاطع القطرين.

::: exemple مستطيل بعداه 8 صم و6 صم

1. نقيس القطرين فنجد أ ج = ب د = 10 صم — قطرا المستطيل **متقايسان** (لهما الطول نفسه).
2. نقيس من نقطة التقاطع م فنجد م أ = م ج = 5 صم و م ب = م د = 5 صم — القطران **متقاطعان في منتصفيهما**.
3. الرؤوس الأربعة تبعد 5 صم عن م — فهي على الدائرة التي مركزها م وشعاعها 5 صم، وقطر هذه الدائرة هو قطر المستطيل.

:::

> ⚠️ **الخطأ الشائع**: أن نظنّ أنّ قطري كلّ مستطيل متعامدان، أو أنّهما محورا تناظر فيه. في
> مستطيل بعداه 8 صم و6 صم لا يتقاطع القطران بزاوية قائمة، وطيّ الورقة على قطر لا يطبّق نصفي
> المستطيل. هاتان الخاصّيّتان للمربّع وحده.

::: propriete
| الخاصّيّة | المستطيل | المربّع |
| --- | --- | --- |
| القطران متقايسان | نعم | نعم |
| القطران متقاطعان في منتصفيهما | نعم | نعم |
| القطران متعامدان | لا | نعم |
| عدد محاور التناظر | 2 | 4 |

محورا تناظر المستطيل هما الموسّطان العموديّان لضلعيه المتجاورين؛ وللمربّع أربعة محاور: هذان
الموسّطان وقطراه. حالة حدّية: المستطيل الذي قطراه متعامدان هو مربّع.
:::

::: verifie
مربّع قطره 6 صم. ما شعاع الدائرة التي تمرّ برؤوسه الأربعة، وأين مركزها؟

---

شعاعها 6 ÷ 2 = 3 صم ومركزها نقطة تقاطع القطرين: القطران متقايسان ومتقاطعان في منتصفيهما، فكلّ رأس
يبعد عن نقطة التقاطع نصف القطر.
:::

::: retenir
قطرا المستطيل متقايسان ومتقاطعان في منتصفيهما، وقطرا المربّع كذلك ومتعامدان أيضًا.
:::

## 🧭 بناء مستطيل أو مربّع انطلاقًا من قطره

رسمنا قطعة [أ ج] طولها 6 صم، ونريد أن نتمّ رسم مستطيل أ ب ج د يكون [أ ج] أحد قطريه. أين نضع
الرأسين ب ود؟ وماذا نغيّر لنحصل على مربّع؟

::: figure الدائرة التي قطرها [أ ج]، والقطر [ب د] قطر آخر منها: الرباعيّ أ ب ج د مستطيل
<svg viewBox="0 0 340 260"><circle cx="170" cy="130" r="100" fill="none" stroke="#94a3b8" stroke-width="1.8"/><path d="M70 130 L270 130" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round"/><path d="M220 43.4 L120 216.6" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M70 130 L220 43.4 L270 130 L120 216.6 Z" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><path d="M211.3 48.4 L216.3 57.1 L225 52.1" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="70" cy="130" r="3.6" fill="#0f172a"/><circle cx="220" cy="43.4" r="3.6" fill="#0f172a"/><circle cx="270" cy="130" r="3.6" fill="#0f172a"/><circle cx="120" cy="216.6" r="3.6" fill="#0f172a"/><circle cx="170" cy="130" r="3.6" fill="#0f6e56"/><text x="56" y="136" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="228" y="33.4" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="284" y="136" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ج</text><text x="112" y="238.6" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">د</text><text x="174" y="152" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">م</text></svg>
:::

القطر الثاني [ب د] في الشكل له الطول نفسه والمنتصف نفسه م، لأنّه قطر آخر من الدائرة نفسها.

::: exemple مستطيل قطره [أ ج] = 6 صم

1. نعيّن م منتصف [أ ج] — لأنّ القطرين يتقاطعان في منتصفيهما.
2. نرسم الدائرة التي مركزها م وشعاعها 3 صم، فتمرّ بـ أ وج — لأنّ الرؤوس الأربعة تبعد عن م نصف القطر.
3. نرسم قطرًا آخر [ب د] لهذه الدائرة، لا يقع على المستقيم (أ ج) — فيكون للقطرين الطول نفسه والمنتصف نفسه.
4. نصل أ ب ج د بالترتيب: نحصل على مستطيل.

:::

::: figure لبناء المربّع نختار القطر الثاني [ب د] على الموسّط العموديّ لـ[أ ج]: القطران متقايسان ومتعامدان في منتصفهما م
<svg viewBox="0 0 340 260"><circle cx="170" cy="130" r="100" fill="none" stroke="#94a3b8" stroke-width="1.8"/><path d="M70 130 L270 130" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round"/><path d="M170 30 L170 230" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 4"/><path d="M70 130 L170 30 L270 130 L170 230 Z" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><path d="M180 130 L180 120 L170 120" fill="none" stroke="#0f6e56" stroke-width="1.6"/><circle cx="70" cy="130" r="3.6" fill="#0f172a"/><circle cx="170" cy="30" r="3.6" fill="#0f172a"/><circle cx="270" cy="130" r="3.6" fill="#0f172a"/><circle cx="170" cy="230" r="3.6" fill="#0f172a"/><circle cx="170" cy="130" r="3.6" fill="#0f6e56"/><text x="56" y="136" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="184" y="32" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="284" y="136" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ج</text><text x="184" y="240" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">د</text><text x="184" y="152" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">م</text></svg>
:::

> ⚠️ **الخطأ الشائع**: أن نرسم [ب د] على الموسّط العموديّ لـ[أ ج] لكن **أقصر منها**، مثلًا
> 4 صم بدل 6 صم، ونظنّ أنّنا رسمنا مربّعًا. القطران متعامدان ومتقاطعان في منتصفيهما، فالأضلاع
> الأربعة متقايسة، لكنّهما غير متقايسين، فالزوايا ليست قائمة والشكل ليس مربّعًا.

::: figure قطران متعامدان في منتصفيهما طولاهما 6 صم و4 صم: الأضلاع الأربعة متقايسة، لكنّ الزوايا ليست قائمة، فالرباعيّ أ ب ج د ليس مربّعًا
<svg viewBox="0 0 340 260"><path d="M80 130 L260 130" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><path d="M170 70 L170 190" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><path d="M80 130 L170 70 L260 130 L170 190 Z" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><path d="M180 130 L180 120 L170 120" fill="none" stroke="#0f6e56" stroke-width="1.6"/><path d="M121.7 95 L128.3 105" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M218.3 95 L211.7 105" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M218.3 165 L211.7 155" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M121.7 165 L128.3 155" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><circle cx="80" cy="130" r="3.6" fill="#0f172a"/><circle cx="170" cy="70" r="3.6" fill="#0f172a"/><circle cx="260" cy="130" r="3.6" fill="#0f172a"/><circle cx="170" cy="190" r="3.6" fill="#0f172a"/><circle cx="170" cy="130" r="3.6" fill="#0f6e56"/><text x="66" y="136" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">أ</text><text x="170" y="58" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ب</text><text x="274" y="136" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">ج</text><text x="170" y="214" font-size="15" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">د</text><text x="184" y="152" font-size="15" font-weight="700" fill="#0f6e56" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">م</text></svg>
:::

::: methode
لبناء مستطيل قطره [أ ج]: الدائرة التي قطرها [أ ج]، ثمّ أيّ قطر آخر [ب د] منها. ولبناء مربّع: نختار
[ب د] على الموسّط العموديّ لـ[أ ج]، أي على الدائرة نفسها وعموديًّا على [أ ج]. لقطر واحد معلوم
مستطيلات كثيرة، لكن مربّع واحد فقط. ولأنّ زوايا المستطيل قائمة، فإذا كان [أ ج] قطرًا لدائرة و ب نقطة
أخرى منها، فالزاوية التي رأسها ب وضلعاها [ب أ] و[ب ج] قائمة: هكذا نرسم زاوية قائمة بالبركار
والمسطرة وحدهما.
:::

::: verifie
أ ج = 8 صم. أين نضع ب ود ليكون أ ب ج د مربّعًا؟

---

على الموسّط العموديّ لـ[أ ج]، كلّ منهما على بعد 4 صم من منتصفها م، واحدة في كلّ جهة: هكذا يكون
القطران متقايسين ومتقاطعين في منتصفيهما ومتعامدين.
:::

::: retenir
مستطيل من قطره: قطر آخر للدائرة التي قطرها القطر المعلوم؛ مربّع: هذا القطر الآخر على الموسّط العموديّ.
:::

> 🏆 أحسنتَ أيّها البطل! صرتَ تميّز الدائرة من القرص، والشعاع من الحبل والقطر، وتعيّن نقطة
> بقوسين، وترسم بالبركار الموسّط العموديّ والعموديّ والموازي، وتبني المستطيل والمربّع من قطريهما.
> المغامرة التالية: **التناسب الطرديّ** وجداوله. 🏆
