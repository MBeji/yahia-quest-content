# Audit — 37-mighalubulis-urubbiyya (G18, manuel 206422P02 p. 207-217 ; glossaire p. 313 à 316)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 7 MAJOR, 13 MINOR ; tous les remplacements sont prêts.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant d'ouvrir le cours, les clés et les explications ; 30 réponses sur 30 conformes. Une hésitation : boss Q5, faute de données dans l'énoncé (M5).
Pages lues à l'image : tome 2, p. 187, 206 à 217 et 313 à 316. PDF vectoriel : p. 207, 208, 209, 212 et 213. Chapitres 19 à 35 : recherche par mots dans les énoncés, pas de relecture entière ; le 36 n'a pas été lu.
Chapitre livré (`controle.py`) : clé la plus longue 0/25, la plus courte 4/25 (16 %).
Remplacements appliqués ensemble sur une copie hors dépôt : clé la plus longue 0/25, la plus courte 2/25 (8 %) ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons` et `prettier --check` sans erreur ; à 390 px, page et sept tableaux sans débordement, cinq figures relues à l'image. `check-overflow.mjs` n'a pas été lancé (il ne démarre pas ici).

## Les vérifications demandées

- **Carte 1** (p. 207) : les neuf villes tombent à 0.1 unité près sur le vectoriel ; ruban, côtes et frontières conformes, comparés à l'image agrandie. Pays-Bas, Luxembourg et Suisse portent leur nom sur leur territoire ; la Belgique non (m1).
- **Carte 2** (p. 208) : huit groupes, villes et ruban conformes à l'image, contrôle à l'œil. **À garder** : c'est la seule figure qui montre les huit régions urbaines que le cours fait apprendre ; elle devient lisible avec les noms de pays (m2). Les côtes de la carte 1 ne peuvent pas y être ajoutées : les deux cartes n'ont pas la même projection (écarts jusqu'à 9 unités après ajustement).
- **Carte 3** (p. 209) : zones, charbon, lignite et étoiles conformes à l'image ; défauts en M2.
- **Croquis 4** (p. 212) : contours, cercles et symboles conformes ; défauts en M1.
- **Carte 5** (p. 213) : les 44 villes du vectoriel sont en place, avec la bonne couleur. Anvers et Hambourg ont exactement le diamètre de la classe 100. Le cercle 322 est trop petit pour sa valeur (surface 2.4 fois celle du cercle 100, au lieu de 3.2) : aucun rapport à en tirer (règle 90).
- **Tableaux** : docs 5, 8, 9 et 18 conformes, valeur par valeur ; citations conformes à l'image, sauf l'orthographe « الأروبي » normalisée.
- **Calculs refaits** : 5650 et 6354 ; 12.4 % et 19.4 % ; 27.9, 22.9, 21.1 et 11 ; 2.39 et 1.53 ; 3655 et 4236. Cohérence : 40 % de 490 millions sur un peu plus du dixième de l'Union donnent environ 435 hab./km², dans la fourchette 200-500 ; deux tiers du produit de l'Union et un cinquième du monde donnent 30 %, proche des 31 % du chapitre 34.
- **Suisse et Royaume-Uni** : Suisse toujours hors de l'Union ; Royaume-Uni membre, annoncé comme tel dès l'ouverture du cours.
- **Doublons** : aucun énoncé repris des chapitres 19 à 35 parmi ceux qui portent les mots-clés de la leçon.
- **Neuf notions** pour un plafond de huit, comme aux chapitres 33 à 35 : pas de correction demandée.

## Les points à trancher

| Point | Avis |
| --- | --- |
| Poids | oui, réductible sans perte : 184 307 octets, 169 177 après tous les remplacements (m13). Aller plus loin demanderait de simplifier les côtes de la carte 1 (environ 60 Ko) : non testé, pas nécessaire, aucun contrôle n'impose de plafond |
| « مجلس أوروبا » | juste ; formule à raffermir (M7) |
| Milan et Francfort | différence de classes, pas contradiction (m6) |
| Francfort 1995 ou 1955 | pas d'arbitre dans le manuel. De mémoire, non vérifié ici, la valeur de fin 2004 est proche de 1195 milliards : les deux nombres seraient fautifs. Donner le rang, qui tient dans les trois cas |
| City, 3 % | inexpliqué, à retirer (m5) |
| Plus de 80 % | pas de discordance (m4) |

**À ajouter aux « Anomalies » de `parts/G18.md`** : (audit 37) n° 9, doc 9 daté : la p. 187 donne les mêmes nombres, même source, pour 2004 ; Francfort 1995 ici et 1955 p. 187, sans arbitre dans le manuel ; n° 2, la p. 206 a une classe intermédiaire « وطنية ذات إشعاع أوروبي » absente de la p. 215, d'où l'écart sur Francfort ; n° 7 et 8, « لندن الكبرى » a deux périmètres, 12.6 millions d'habitants au doc 5 et environ 7.4 millions au doc 10 (229.6 / 31000) ; n° 13, « تتعدى 80 % » est un seuil dans les deux leçons, pas une contradiction ; doc 2, le gris foncé correspond à l'Union avant l'entrée de la Roumanie et de la Bulgarie, plus la Suisse ; doc 6, le rose de la légende « منطقة صناعية » est plus clair que celui des zones de la carte ; doc 17, Anvers et Hambourg ont le diamètre de la classe 100, et le cercle 322 est trop petit pour sa valeur ; p. 216, « أسبقية انتمائها إلى الأقطار المؤسسة » ne vaut pas pour Londres (1973) ni pour la Suisse.

**Hors de ce chapitre** : le chapitre 35 conseille d'écrire « قرابة 2000 مليار » pour Francfort ; même remarque qu'en M3, à reprendre au prochain passage.

## BLOCKER

Aucun.

## MAJOR

### M1 — figure « مراحل تشكّل الميغالوبوليس » (doc 14, p. 212) : aucune des quatorze pointes de flèche n'est dessinée (elles sont des tracés à part dans le PDF vectoriel), alors que le cours fait lire « أسهم » et leur sens ; « هولندا » est écrite au milieu de l'Europe, hors de son cercle ; « إيطاليا الشمالية » manque. Pointes reprises du vectoriel, à l'échelle de chaque panneau ; Londres, Paris et la Méditerranée nommées.

`cours.md` — remplacer :

```
</g><text x="284" y="12"
```

par :

```
<path d="M187 95 212 96 202 104 199 116ZM340 53 318 64 322 52 318 40ZM555 476 579 471 571 481 571 494ZM451 362 436 343 448 345 459 339ZM358 204 382 210 371 216 366 228Z" fill="#231f20"/></g><text x="284" y="12"
```

`cours.md` — remplacer :

```
</g><text x="56" y="12"
```

par :

```
<path d="M552 161 531 174 535 162 530 150ZM188 107 173 89 185 91 196 84ZM624 321 602 333 607 321 602 309ZM596 419 575 431 579 419 575 407ZM561 526 544 508 557 510 567 503ZM516 536 499 519 511 520 522 512ZM418 469 395 478 401 466 398 454ZM349 472 337 450 349 454 361 450ZM230 527 246 508 246 521 255 531Z" fill="#231f20"/></g><text x="130" y="41" text-anchor="middle" font-size="8" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">لندن</text><text x="154" y="74" text-anchor="middle" font-size="8" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">باريس</text><text x="180" y="128" text-anchor="middle" font-size="8.5" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">المتوسّط</text><text x="66" y="128" text-anchor="middle" font-size="8.5" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">المتوسّط</text><text x="56" y="12"
```

`cours.md` — remplacer :

```
<text x="289" y="69" text-anchor="middle" font-size="8.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">هولندا</text>
```

par :

```
<text x="274" y="46" text-anchor="middle" font-size="8.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">هولندا</text><text x="304" y="88" text-anchor="middle" font-size="8" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">إيطاليا</text><text x="304" y="97" text-anchor="middle" font-size="8" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">الشمالية</text><text x="292" y="128" text-anchor="middle" font-size="8.5" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">المتوسّط</text>
```

### M2 — carte industrielle (doc 6, p. 209) : les deux ports noirs sont posés à côté de leur emplacement, dont le contour vide reste visible ; le contour de la mine de fer, tracé à l'œil, n'entoure pas le bassin lorrain comme au manuel ; la couleur « منطقة صناعية » de la légende n'est pas celle des zones dessinées (le manuel a le même défaut) ; « بحر الشمال » et « الراين » sont des restes de lettres illisibles ; échelle sans valeur, flèche du nord sans pointe. Ports et mine repris du vectoriel.

`cours.md` — remplacer :

```
<path d="M31 614 174 614M624 83 624 37M142 65 123 65 116 52 149 52ZM118 117 98 117 92 104 124 104Z" fill="none" stroke="#231f20" stroke-width="2"/>
```

par :

```
<path d="M31 614 174 614M624 83 624 44" fill="none" stroke="#231f20" stroke-width="2"/><path d="M624 34 618 47 630 47Z" fill="#231f20"/><path d="M142 65 123 65 116 52 149 52ZM118 117 98 117 92 104 124 104Z" fill="#231f20"/>
```

`cours.md` — supprimer :

```
<path d="M402 248 404 250 401 252 400 249 397 249 393 245 393 242 395 240 401 239 396 241 395 244 399 248 403 244 405 245ZM405 242 403 241 404 239 406 240ZM407 258 405 259 401 251 404 250ZM410 266 408 267 405 259 407 258ZM405 269 408 271 407 274 404 271ZM410 265 412 269 414 267 417 268 414 270 410 271 408 266ZM411 274 422 269 426 270 416 274ZM417 281 419 284 416 285 415 282 410 282 408 279 410 277 411 280 415 281 417 278 419 279ZM431 286 429 286 418 289 416 285 418 284 420 288 429 282 432 283ZM419 294 431 288 434 289 424 294Z" fill="#00abeb"/>
```

`cours.md` — supprimer :

```
<path d="M22 7 21 17 16 18 15 16 16 12 16 17 20 16 20 7 20 5ZM27 15 24 15 24 7 25 5 25 13 27 14ZM36 14 36 15 33 17 29 14 27 15 27 14 29 14 32 11 34 11 34 14ZM33 15 33 12 30 13ZM49 14 51 14 51 15 36 15 36 14 41 14 41 10 42 14 45 14 45 10 46 14 48 14 48 10ZM46 8 43 8ZM56 7 54 15 51 15 51 14 54 14 53 7 54 5ZM57 16 57 7 58 5ZM67 14 69 14 69 15 67 15 65 18 63 19 62 17 64 17 66 15 65 13 66 12ZM79 13 78 13 81 14 81 15 77 15 76 14 69 15 69 14 74 13 71 12 72 10ZM80 14 83 14 84 10 84 15 80 15Z" fill="#00aeef"/>
```

`cours.md` — remplacer :

```
<path d="M404 487 397 483 389 487 390 478 384 472 393 471 397 463 401 471 409 472 403 478Z" fill="#ec0b8d"/>
```

par :

```
<path d="M404 487 397 483 389 487 390 478 384 472 393 471 397 463 401 471 409 472 403 478Z" fill="#ec0b8d" stroke="#231f20" stroke-width="2"/>
```

`cours.md` — supprimer :

```
<path d="M63 35 l18 0 -4 7 -10 0Z" fill="#231f20"/><path d="M50 61 l18 0 -4 7 -10 0Z" fill="#231f20"/>
```

`cours.md` — remplacer :

```
<path d="M125 181 L142 179 L152 190 L144 217 L144 245 L132 247 L131 220 L135 205 L123 190Z" fill="none" stroke="#0f172a" stroke-width="2" stroke-dasharray="2 2"/>
```

par :

```
<path d="M126 235C130 238 140 243 140 235C140 225 141 220 143 211C144 204 143 199 146 192C150 182 148 179 138 174C133 172 124 167 121 174C116 183 126 186 129 190C137 205 128 221 126 235Z" fill="none" stroke="#0f172a" stroke-width="2" stroke-dasharray="2 2"/><text x="26" y="16" text-anchor="middle" font-size="9" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بحر الشمال</text><text x="187" y="142" text-anchor="middle" font-size="9" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">الراين</text><text x="51" y="302" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">150 كم</text><text x="310" y="14" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">الشمال</text>
```

`cours.md` — remplacer :

```
<text x="49" y="28" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">روتردام</text>
```

par :

```
<text x="39" y="31" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">روتردام</text>
```

`cours.md` — remplacer :

```
<text x="137" y="28" text-anchor="middle" font-size="10.5" fill="#334155" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">هولندا</text>
```

par :

```
<text x="150" y="20" text-anchor="middle" font-size="10.5" fill="#334155" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">هولندا</text>
```

`cours.md` — remplacer :

```
<text x="102" y="102" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بروكسل</text>
```

par :

```
<text x="102" y="102" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بروكسال</text>
```

`cours.md` — remplacer :

```
<rect x="318" y="340" width="14" height="10" fill="#fcdfec"
```

par :

```
<rect x="318" y="340" width="14" height="10" fill="#f8bfd8"
```

`cours.md` — remplacer :

```
<path d="M318 582 298 602 298 611 305 611 308 620 317 620 329 606 330 598 328 598 328 588ZM342 574 356 571 363 571 371 581 362 586 351 588 349 581 342 578ZM370 603 366 613 368 621 377 621 382 629 390 615 387 606 382 599 378 599Z" fill="#fcdfec"/>
```

par :

```
<path d="M318 582 298 602 298 611 305 611 308 620 317 620 329 606 330 598 328 598 328 588ZM342 574 356 571 363 571 371 581 362 586 351 588 349 581 342 578ZM370 603 366 613 368 621 377 621 382 629 390 615 387 606 382 599 378 599Z" fill="#f8bfd8"/>
```

### M3 — bourses (doc 9, p. 210) : le cours dit l'année inconnue, et trois questions (pratique Q3, boss Q1, boss Q2) donnent ces chiffres sans année. La p. 187 porte les mêmes nombres, même revue n° 2888, sous le titre « سنة 2004 » (règles 37 et 136). Boss Q1 calcule en outre avec 1995, valeur contredite p. 187 (1955) (règle 40), et « قرابة 2000 مليار » suppose que l'une des deux est juste. Francfort sort du calcul, la conclusion reste. Pratique Q3 est remplacée en M4.

`cours.md` — remplacer :

```
ديسمبر 2005 ؛ السنة المقيسة غير مذكورة) :
```

par :

```
ديسمبر 2005 ؛ والأرقام لسنة **2004** حسب جدول ص 187، من المصدر نفسه وبالأعداد نفسها إلا رقما واحدا) :
```

`cours.md` — remplacer :

```
من المصدر نفسه. اكتب «قرابة 2000 مليار دولار».
```

par :

```
من المصدر نفسه : أحدهما على الأقلّ خطأ طباعة. ورتبتها هنا لا تتغيّر بالرقمين (الثالثة بين البورصات الأربع) : اكتب الرتبة، لا الرقم.
```

`exercices/02-boss.json` — remplacer :

```
"prompt": "الشركات الأجنبية من المدرجة: لندن
```

par :

```
"prompt": "سنة 2004، الشركات الأجنبية من المدرجة: لندن
```

`exercices/02-boss.json` — Q1, remplacer l'objet entier par :

```json
{
  "prompt": "رسملة البورصة سنة 2004 (مليار دولار): لندن 2865، ميلانو 790، نيويورك 12708. يقول تلميذ: «لندن وميلانو مجتمعتين تفوقان نيويورك». ما الحكم؟",
  "options": [
    {
      "id": "a",
      "text": "صحيح، فبورصتان تفوقان بورصة واحدة حتما",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "b",
      "text": "صحيح، فعدد شركاتهما المدرجة مجتمعتين أكبر",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "خاطئ، فرسملة لندن وحدها تفوق رسملة نيويورك",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "خاطئ، فمجموعهما أقلّ من ثلث رسملة نيويورك"
    }
  ],
  "correctOption": "d",
  "explanation": "2865 + 790 = 3655 مليارا، وثلث 12708 هو 4236. وكثرة البورصات أو الشركات المدرجة لا تعني رسملة أكبر.",
  "difficulty": 3
}
```

### M4 — quatre questions rejouent le cours. Pratique Q3 refait le pas 2 de l'exemple des bourses. Boss Q4 reprend le `::: piege` de II ـ 2 (« عزّزت ولم تنشئه »), une option suffit à le voir. Défi Q3 reprend le `::: piege` et le `::: verifie` de I ـ 5 (institutions de La Haye). Défi Q5 : la clé redit l'énoncé (« بلا نهاية » / « تواصل ») (règles 7, 9, 22, 55). Quatre questions neuves.

`exercices/01-pratique.json` — Q3, remplacer l'objet entier par :

```json
{
  "prompt": "سنة 2003، ساوى عدد المعارض المقامة في سبع مدن ألمانية مجموع معارض لندن وباريس. أيّ استنتاج يسنده هذا المعطى؟",
  "options": [
    {
      "id": "a",
      "text": "كلّ مدينة من السبع تقيم معارض أكثر من لندن",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "b",
      "text": "نشاط المعارض موزّع على عدّة حواضر في ألمانيا"
    },
    {
      "id": "c",
      "text": "معارض ألمانيا أوسع مساحة وأكثر زوّارا من غيرها",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "d",
      "text": "لندن وباريس لا وزن لهما في تنظيم المعارض",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "b",
  "explanation": "المجموع موزّع على سبع مدن، فلا نعرف نصيب كلّ واحدة ولا يصحّ أنّها تفوق لندن. والعدد لا يقيس المساحة ولا الزوّار، ومدينتان تعادلان سبعا لهما وزن كبير.",
  "difficulty": 1
}
```

`exercices/02-boss.json` — Q4, remplacer l'objet entier par :

```json
{
  "prompt": "أطروحة: «البناء الأوروبي عزّز مكانة الإقليم ولم ينشئها». أيّ زوج من المعطيات يثبت شطريها معا؟",
  "options": [
    {
      "id": "a",
      "text": "نشأة بورصة أمستردام سنة 1606، ونموّ أدفاق السلع مع السوق الموحّدة"
    },
    {
      "id": "b",
      "text": "تأهيل المدن بمبادرة أوربان، وربط الحواضر بالشبكة عبر الأوروبية للنقل",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "c",
      "text": "بروز بروج والبندقية في العصر الوسيط، وتراكم ثروات الاكتشافات الكبرى",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "d",
      "text": "نشأة بورصة لندن سنة 1773، وبقاء سويسرا خارج الاتحاد الأوروبي",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "a",
  "explanation": "يلزم معطى يسبق البناء الأوروبي (بورصة 1606) ومعطى يبيّن أثره (السوق الموحّدة). أوربان والشبكة كلاهما من البناء الأوروبي، والتجارة الوسيطة والاكتشافات كلتاهما قبله، وبقاء سويسرا خارجه لا يبيّن تعزيزا.",
  "difficulty": 3
}
```

`exercices/04-defi.json` — Q3, remplacer l'objet entier par :

```json
{
  "prompt": "تمكّن مشاريع النقل غرب–شرق الإقليم من بسط نفوذه على أطراف أوروبا الوسطى والشرقية. يقول تلميذ: «تكفي هذه المشاريع لتحقيق مجال متعدّد المراكز». ما أدقّ نقد؟",
  "options": [
    {
      "id": "a",
      "text": "لا تكفي، لأنّ الاتحاد تخلّى عن هدف المجال متعدّد المراكز",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "b",
      "text": "تكفي، لأنّ كلّ ربط جديد ينقل وظائف القرار إلى الأطراف",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "c",
      "text": "تكفي، لأنّ قوّة الإقليم تتراجع كلّما ترابطت الأطراف به",
      "misconceptionTag": "hist.causalite.cause-consequence-inversees"
    },
    {
      "id": "d",
      "text": "لا تكفي، فالربط قد يقوّي المركز ما لم تنم مراكز أخرى"
    }
  ],
  "correctOption": "d",
  "explanation": "الدرس يقول إنّ هذه المحاور تبسط نفوذ الإقليم على الأطراف: فهي قد تزيد ثقله. وتعدّد المراكز يستلزم تنمية حواضر أخرى، وهو هدف تسعى إليه سياسة تنظيم المجال، لا نتيجة آلية للنقل.",
  "difficulty": 3
}
```

`exercices/04-defi.json` — Q5, remplacer l'objet entier par :

```json
{
  "prompt": "يضمّ الإقليم قرابة 40% من سكّان الاتحاد، ويوفّر قرابة ثلثي ناتجه الداخلي الخام (النصّ لا يذكر السنة). يقول تلميذ: «ثقله الاقتصادي نتيجة كثرة سكّانه فحسب». ما أدقّ نقد؟",
  "options": [
    {
      "id": "a",
      "text": "خاطئ، لأنّ حصّته من السكّان تفوق حصّته من الناتج",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "خاطئ، لأنّ حصّته من الناتج تفوق كثيرا حصّته من السكّان"
    },
    {
      "id": "c",
      "text": "صحيح، لأنّ الحصّتين متقاربتان جدّا في هذا الإقليم",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "صحيح، لأنّ الإقليم الأكثر سكّانا هو دائما الأعلى ناتجا للفرد",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    }
  ],
  "correctOption": "b",
  "explanation": "لو كان عدد السكّان وحده يفسّر الثقل لاقتربت حصّة الناتج من 40%. وهي قرابة 67%: ناتج الفرد فيه أعلى من معدّل الاتحاد، بفضل الصناعة المتجدّدة وخدمات القرار والمال.",
  "difficulty": 3
}
```

### M5 — deux questions sans leurs données. Boss Q5 fait restituer de mémoire le contenu de deux croquis (seule hésitation à l'aveugle). Défi Q2 repose sur une phrase de Brunet (« مجالات أقل منها كثافة ») que ni l'énoncé ni le cours ne donnent ; c'est aussi le mot de la clé (règle 147).

`exercices/02-boss.json` — Q5, remplacer l'objet entier par :

```json
{
  "type": "multi",
  "prompt": "رسم 1880: حدود من إنقلترا إلى الروهر، وبداخلها أقاليم سوداء. رسم «الميغالوبوليس الحالية»: الحدود تبلغ شمال إيطاليا، والأقاليم السوداء باقية، ومعها حواضر قيادية وأسهم توسّع نحو الخارج. وباريس خارج الحدود في الرسمين. اختر كلّ استنتاج يسنده الرسمان.",
  "options": [
    {
      "id": "a",
      "text": "امتدّ الإقليم جنوبا انطلاقا من نواة في الشمال الغربي"
    },
    {
      "id": "b",
      "text": "اتّجاه الإقليم إلى التوسّع لم ينته بعد"
    },
    {
      "id": "c",
      "text": "نشأ الإقليم في شمال إيطاليا ثمّ بلغ إنقلترا"
    },
    {
      "id": "d",
      "text": "محت الوظائف القيادية الأقاليم الصناعية القديمة"
    },
    {
      "id": "e",
      "text": "ضمّ الإقليم باريس عندما توسّع جنوبا"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "b"
    ]
  },
  "explanation": "الحدود انتقلت من الشمال الغربي إلى شمال إيطاليا، والأسهم تدلّ على توسّع متواصل. أمّا الأقاليم السوداء فباقية إلى جانب الحواضر القيادية، وباريس خارج الحدود في الرسمين.",
  "difficulty": 3
}
```

`exercices/04-defi.json` — Q2, remplacer l'objet entier par :

```json
{
  "prompt": "يقول بروني (2002) إنّ مجالات أقلّ كثافة تحيط بالظهرية الأوروبية. ويصوّر رسم كاريكاتوري (الفايننشيال تايمس، 1991) موزة ضخمة تعلوها المباني، تسير نحوها جموع تحمل حقائب. أيّ قراءة تجمع الوثيقتين؟",
  "options": [
    {
      "id": "a",
      "text": "سكّان الإقليم يهجرونه نحو الأطراف المحيطة به",
      "misconceptionTag": "hist.causalite.cause-consequence-inversees"
    },
    {
      "id": "b",
      "text": "كثافة التعمير واحدة في أوروبا الغربية كلّها",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "c",
      "text": "الإقليم يستقطب السكّان من المجالات المحيطة به"
    },
    {
      "id": "d",
      "text": "الإقليم مكتظّ إلى حدّ أنّه أغلق أبوابه أمام الوافدين",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "c",
  "explanation": "الجموع تتّجه نحو الموزة قادمة من حولها، وبروني يصف ما حولها بأنّه أقلّ كثافة. فالرسم لا يظهر مغادرة ولا غلقا، ونصّ بروني ينفي تساوي الكثافة.",
  "difficulty": 3
}
```

### M6 — boss Q3 : l'explication cite les options par leur rang (« الأوّل », « الثاني », « الثالث ») (règle 53).

`exercices/02-boss.json` — remplacer :

```
التصميم الأوّل يصف المظاهر، والثاني يقف عند 1914، والثالث يهمل العراقة ويضيف نتيجة.
```

par :

```
أمّا تصميم الموقع والحواضر فيصف المظاهر، وتصميم التجارة والتوسّع الاستعماري يقف عند 1914، وتصميم الاختلال المجالي يهمل العراقة ويضيف نتيجة.
```

### M7 — Strasbourg (doc 8, p. 210) : la correction est juste, mais « على الأرجح » laisse un doute qui n'existe pas, et l'élève ne sait ni ce qu'est alors « المجلس الأوروبي », que la p. 175 définit, ni quoi écrire (règles 109 et 154).

`cours.md` — remplacer :

```
**تصحيح منّا :** تضع الوثيقة في ستراسبورغ «المجلس الأوروبي» ضمن مؤسّسات الاتحاد ؛ والمقصود على الأرجح **مجلس أوروبا**، وهو منظّمة غير الاتحاد (الكتاب لا يقول ذلك). فلا تعدّه من مؤسّسات الاتحاد.
```

par :

```
**تصحيح منّا :** تضع الوثيقة في ستراسبورغ «المجلس الأوروبي» ضمن مؤسّسات الاتحاد، والكتاب لا ينبّه إلى ذلك. فالمجلس الأوروبي قمّة رؤساء الدول والحكومات في الاتحاد (ص 175)، أمّا الذي مقرّه ستراسبورغ فهو **مجلس أوروبا**، وهو منظّمة أخرى مستقلّة عن الاتحاد. اكتب : ستراسبورغ مقرّ البرلمان الأوروبي (من الاتحاد) ومقرّ مجلس أوروبا (خارجه).
```

## MINOR

### m1 — carte 1 (p. 207) : « بلجيكا » tombe sur le détroit et la Flandre française, « الشمال » touche « المملكة المتحدة ».

`cours.md` — remplacer :

```
<text x="121" y="124" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بلجيكا</text>
```

par :

```
<text x="134" y="121" text-anchor="middle" font-size="8.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بلجيكا</text>
```

`cours.md` — remplacer :

```
<text x="124" y="64" text-anchor="middle" font-size="10" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بحر</text>
```

par :

```
<text x="134" y="64" text-anchor="middle" font-size="10" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بحر</text>
```

`cours.md` — remplacer :

```
<text x="124" y="76" text-anchor="middle" font-size="10" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">الشمال</text>
```

par :

```
<text x="134" y="76" text-anchor="middle" font-size="10" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">الشمال</text>
```

### m2 — carte 2 (p. 208) : « ليل » est caché par le numéro 4, « فرنكفورت » touche le 6, aucun pays n'est nommé (règle 110). « بروكسل » et « سترازبورغ » sont écrits autrement dans le texte.

`cours.md` — remplacer :

```
<text x="85" y="124" text-anchor="middle" font-size="9.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">ليل</text>
```

par :

```
<text x="97" y="138" text-anchor="middle" font-size="9.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">ليل</text><text x="105" y="225" text-anchor="middle" font-size="9" fill="#64748b" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">فرنسا</text><text x="300" y="80" text-anchor="middle" font-size="9" fill="#64748b" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">ألمانيا</text><text x="232" y="256" text-anchor="middle" font-size="9" fill="#64748b" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">سويسرا</text><text x="174" y="110" text-anchor="middle" font-size="9" fill="#64748b" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بلجيكا</text><text x="172" y="63" text-anchor="middle" font-size="9" fill="#64748b" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">هولندا</text><text x="312" y="316" text-anchor="middle" font-size="9" fill="#64748b" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">إيطاليا</text>
```

`cours.md` — remplacer :

```
<circle cx="78" cy="125" r="7" fill="#be185d"/><text x="78" y="128.4"
```

par :

```
<circle cx="71" cy="122" r="7" fill="#be185d"/><text x="71" y="125.4"
```

`cours.md` — remplacer :

```
<circle cx="282" cy="127" r="7" fill="#be185d"/><text x="282" y="130.4"
```

par :

```
<circle cx="288" cy="134" r="7" fill="#be185d"/><text x="288" y="137.4"
```

`cours.md` — remplacer :

```
<text x="142" y="121" text-anchor="middle" font-size="9.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بروكسل</text>
```

par :

```
<text x="139" y="121" text-anchor="middle" font-size="9.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بروكسال</text>
```

`cours.md` — remplacer :

```
<text x="204" y="186" text-anchor="middle" font-size="9.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">سترازبورغ</text>
```

par :

```
<text x="211" y="186" text-anchor="middle" font-size="9.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">ستراسبورغ</text>
```

### m3 — carte 5 (p. 213) : restes de lettres illisibles pour les fleuves, cinq étiquettes qui couvrent un symbole ou s'en éloignent, grand blanc non expliqué.

`cours.md` — supprimer :

```
<path d="M311 272 311 276 307 274 303 269 309 266 305 270 309 273 313 270ZM312 274 314 277 318 275 313 279 311 275ZM314 281 325 276ZM319 286 319 289 312 285 313 283 318 286 319 283 321 284ZM330 288 321 292 319 289 321 288 322 291 329 286 331 286ZM322 296 333 290ZM33 378 38 384 33 388 29 382 32 386 35 385 36 382ZM42 378 38 380 33 370 38 377ZM53 368 56 369 41 378 40 377 45 373 43 370 46 372 49 371 47 368 52 369 50 365ZM55 357 59 366 56 369 55 367 58 365 52 359ZM62 365 57 354ZM539 59 539 65 528 56 531 53 531 57 537 61ZM549 59 542 67 538 64 540 63 543 65 546 57 548 57ZM544 69 552 59ZM69 81 67 92 62 93 62 87 63 92 67 90 66 82ZM73 90 70 89 71 80 71 88ZM83 88 80 91 73 90 79 85ZM95 88 98 90 82 90 82 88 87 88 87 85 89 88 91 88 91 85 94 88 95 85ZM102 81 101 90 97 90 100 88 100 81ZM104 91 105 80ZM113 88 115 90 110 93 108 92 113 90 111 87ZM125 87 127 90 115 90 115 88 121 88 117 86 119 85Z" fill="#00aeef"/>
```

`cours.md` — supprimer :

```
<path d="M499 339 496 346 491 345 494 338 492 342 494 344 497 344ZM503 347 500 344 506 335 502 343ZM503 346 511 343 513 346 510 351Z" fill="#00abeb"/>
```

`cours.md` — supprimer :

```
<path d="M315 512 318 510 319 514 317 521 311 518 317 518 317 514 312 512ZM320 505 309 499ZM320 497 323 496 324 503 322 504 321 498 318 499 317 497ZM315 487 324 492 322 496 320 495 322 492 314 490 312 489ZM325 489 314 484Z" fill="#00aeef"/>
```

`cours.md` — remplacer :

```
<text x="57" y="73" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">روتردام</text>
```

par :

```
<text x="45" y="74" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">روتردام</text>
```

`cours.md` — remplacer :

```
<text x="89" y="115" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">أنفارس</text>
```

par :

```
<text x="89" y="128" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">أنفارس</text>
```

`cours.md` — remplacer :

```
<text x="22" y="117" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">دنكارك</text>
```

par :

```
<text x="18" y="132" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">دنكارك</text>
```

`cours.md` — remplacer :

```
<text x="155" y="236" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">سترازبورغ</text>
```

par :

```
<text x="138" y="235" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">ستراسبورغ</text>
```

`cours.md` — remplacer :

```
<text x="130" y="222" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">ماتز</text>
```

par :

```
<text x="136" y="222" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">ماتز</text><text x="173" y="139" text-anchor="middle" font-size="9" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">الراين</text><text x="256" y="170" text-anchor="middle" font-size="9" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">الماين</text><text x="17" y="183" text-anchor="middle" font-size="9" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">السان</text><text x="279" y="29" text-anchor="middle" font-size="9" fill="#0369a1" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">الإلب</text><text x="58" y="272" text-anchor="middle" font-size="9" fill="#64748b" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">موضع مفتاح الكتاب</text>
```

### m4 — urbanisation : pas de discordance. « تتعدّى 80 % » est un seuil dans les deux leçons, et la p. 214 dit seulement que la mégalopole est la plus urbanisée (règle 134). « لا تقارنها » interdit une comparaison que le manuel fait.

`cours.md` — remplacer :

```
**لا تقارنها** بنسبة الاتحاد : درس «دعائم القوّة (3)» (ص 206) يعطي للاتحاد كلّه أيضا «تتعدى 80%».
```

par :

```
ويقول درس «دعائم القوّة (3)» (ص 206) عن الاتحاد كلّه أيضا إنّها «تتعدى 80 %» : لا تناقض، فكلاهما حدّ أدنى لا رقم مضبوط. اكتب أنّ الإقليم هو الأكثر تحضّرا، ولا تحسب الفارق.
```

### m5 — City : 13 % de 229.6 milliards font 29.8, soit 2.1 % du produit national (23657 euros × environ 59.5 millions) ; en partant du sixième, 2.2 %. Aucune année ni aucun périmètre de la leçon n'explique 3 % : la donnée ne sert pas l'élève, elle sort du cours. L'écart utile est ailleurs : « لندن الكبرى » compte 12.6 millions d'habitants au doc 5, mais 229.6 milliards / 31000 euros = 7.4 millions au doc 10 (règle 76).

`cours.md` — remplacer :

```
 (13% من ناتج الإقليم و3% من ناتج البلاد حسب النصّ، وحسابنا يعطي نحو 2.2%)
```

par :

```
 (13% من ناتج الإقليم)
```

`cours.md` — remplacer :

```
- **بروكسال** (الوثيقة 11،
```

par :

```
- **انتبه للمجال** : ناتج الإقليم مقسوما على ناتج الفرد يعطي نحو 7.4 ملايين ساكن (حسابنا)، لا 12.6 مليونا كما في الوثيقة 5 : الاسم «لندن الكبرى» يغطّي هنا مجالا أضيق. فلا تجمع أرقام الوثيقتين في حساب واحد.
- **بروكسال** (الوثيقة 11،
```

### m6 — Milan et Francfort (p. 206 et 215) : l'écart s'explique. La typologie de la p. 206 a une classe intermédiaire (« وطنية ذات إشعاع أوروبي »), absente de la p. 215.

`cours.md` — remplacer :

```
**تنبيه :** درس «دعائم القوّة (3)» (ص 206) يعدّ ميلانو **أوروبية** وفرنكفورت **وطنية ذات إشعاع أوروبي** ؛ والوثيقة 12 هنا تعنون ميلانو «قطرية» ويقول نصّها إنّها «تحولت إلى حاضرة أوروبية». في هذا الدرس اتّبع ترتيبه واذكر أنّه ترتيبه.
```

par :

```
**تنبيه :** التصنيف يتغيّر بتغيّر أصنافه. درس «دعائم القوّة (3)» (ص 206) له صنف وسيط لا يوجد هنا، «حواضر وطنية ذات إشعاع أوروبي»، ويضع فيه فرنكفورت ؛ ويعدّ ميلانو أوروبية، كما يقول نصّ الوثيقة 12 («تحولت إلى حاضرة أوروبية»). في هذا الدرس اتّبع ترتيبه واذكر أنّه ترتيبه.
```

### m7 — un même auteur sous deux noms, « بروني » et « برونيه » ; le manuel imprime « بروني » (p. 208). Phrase utile de la p. 207 ajoutée. Quiz Q1 : « دراسة بروني هي التي أطلقت الإعلام » est incorrect.

`cours.md` — remplacer :

```
- **برونيه** (2002) : «لقد وجدت دائما – بين بحر الشمال وشمال إيطاليا– ولا تزال تركزات استثنائية للمبادلات والثروات والسكان والأنشطة».
```

par :

```
- **بروني** (2002) : «لقد وجدت دائما – بين بحر الشمال وشمال إيطاليا– ولا تزال تركزات استثنائية للمبادلات والثروات والسكان والأنشطة»، «وتحيط بهذه الظهرية مجالات أقل منها كثافة على جميع الأصعدة».
```

`cours.md` — remplacer :

```
**برونيه** (ص 212)
```

par :

```
**بروني** (ص 212)
```

`quiz.json` — remplacer :

```
أمّا دراسة بروني (1989) فهي التي أطلقت الإعلام على إثرها اسم «الموزة» على شكل الإقليم، لا لونه.
```

par :

```
أمّا اسم «الموزة» فأطلقته وسائل الإعلام على شكل الإقليم إثر دراسة بروني (1989).
```

### m8 — « أسبقية انتمائها إلى الأقطار المؤسّسة » ne vaut ni pour Londres (1973, p. 174) ni pour les villes suisses ; l'élargissement cité n'est ni daté ni expliqué, alors que révision Q2 l'interroge.

`cours.md` — remplacer :

```
استفادت حواضر الإقليم من أسبقية انتمائها إلى الأقطار المؤسّسة.
```

par :

```
استفادت حواضر الإقليم من أسبقية انتمائها إلى الأقطار المؤسّسة (إلا لندن، فالمملكة المتحدة انضمّت سنة 1973، والمدن السويسرية خارج الاتحاد).
```

`cours.md` — remplacer :

```
مستفيدا من **التوسيع الخامس**، من همبورغ
```

par :

```
مستفيدا من **التوسيع الخامس** (2004 و2007 : أقطار من أوروبا الوسطى والشرقية)، من همبورغ
```

### m9 — doc 18 : Stansted et Düsseldorf ont la même valeur 1990 (11.9), sans que l'élève soit prévenu. Aucune question n'en dépend.

`cours.md` — remplacer :

```
| بروكسال | 7 | 16.7 |
```

par :

```
| بروكسال | 7 | 16.7 |

قيمة 1990 واحدة لستانستيد ودسلدورف (11.9) : قد يكون أحد الرقمين منقولا خطأ، فلا تبن عليهما مقارنة.
```

### m10 — statistiques sans date ou sans mention (règles 37 et 66) : deux puces du résumé, pratique Q2, révision Q1.

`resume.md` — remplacer :

```
تحضّر يتعدّى 80% ؛ 23 مدينة مليونية ؛ ثماني مناطق حضرية كبرى.
```

par :

```
تحضّر يتعدّى 80% ؛ 23 مدينة مليونية ؛ ثماني مناطق حضرية كبرى (دون ذكر السنة).
```

`resume.md` — remplacer :

```
قرابة ثلثي ناتج الاتحاد وخُمس ناتج العالم ؛
```

par :

```
قرابة ثلثي ناتج الاتحاد وخُمس ناتج العالم (دون ذكر السنة) ؛
```

`exercices/01-pratique.json` — remplacer :

```
تأوي ميلانو ثلثي شركات المساهمة في إيطاليا حسب الوثيقة 12.
```

par :

```
تأوي ميلانو ثلثي شركات المساهمة في إيطاليا حسب الوثيقة 12 (مصدرها سنة 1990).
```

`exercices/03-revision.json` — remplacer :

```
وظيفة أوروبية توفّر 15% من الشغل
```

par :

```
وظيفة أوروبية توفّر 15% من الشغل (2003)
```

### m11 — espace avant une virgule, « ميونيخ » et « مونيخ » dans le même paragraphe ; les 200 congrès du doc 7 manquent, alors que le `::: retenir` cite « مؤتمرات ».

`cours.md` — remplacer :

```
مع أسبقية نسبية للندن ، تليهما أمستردام وميونيخ وبروكسال
```

par :

```
مع أسبقية نسبية للندن، تليهما أمستردام ومونيخ وبروكسال
```

`cours.md` — remplacer :

```
تساوي عددا معارض لندن وباريس مجتمعتين.
```

par :

```
تساوي عددا معارض لندن وباريس مجتمعتين ؛ وتستضيف لندن وبروكسال قرابة 200 مؤتمر في السنة لكلّ منهما.
```

### m12 — lecture des cartes : le gris foncé de la carte 1 n'est pas commenté (règle 63), ni les points sans nom de la carte 2, ni Hambourg, sans nom sur la carte 5 ; « لم ننقل اسم… » parle du choix de l'auteur (règle 93).

`cours.md` — remplacer :

```
؛ ومدريد معلّمة بمفردها.
```

par :

```
؛ ومدريد معلّمة بمفردها. والرمادي الداكن يوافق أقطار الاتحاد قبل انضمام رومانيا وبلغاريا (2007)، ومعها سويسرا التي ليست عضوا (قراءتنا، فالكتاب لا يشرح اللون).
```

`cours.md` — remplacer :

```
؛ وسمّينا من المدن بعضها.
```

par :

```
؛ والنقاط دون اسم مدن أخرى على خريطة الكتاب ؛ وأسماء الأقطار أضفناها لتتبيّن المواقع.
```

`cours.md` — remplacer :

```
ثم موانئ أصغر منها أنفارس وأخرى على الإلب ؛
```

par :

```
ثم أنفارس وميناء على الإلب لا تسمّيه الخريطة (همبورغ)، ودائرتاهما بحجم دائرة 100 مليون طنّ في المفتاح ؛
```

`cours.md` — remplacer :

```
لم ننقل اسم لكسمبورغ لأنّ الخريطة تكتبه في غير موضعه.
```

par :

```
تكتب خريطة الكتاب اسم لكسمبورغ في غير موضعه (شمال شرقي بلجيكا)، فلم نضعه.
```

### m13 — poids : beaucoup de tracés sont écrits deux fois de suite, une fois pour le fond, une fois pour le bord. Les réunir ne change pas le dessin. À lancer sur `cours.md` **après** tous les autres remplacements :

```python
import re
p = "content/histoire-geo-bac/37-mighalubulis-urubbiyya/cours.md"
s = open(p, encoding="utf-8").read()
s = re.sub(r'<path d="([^"]*)" fill="([^"]*)"/><path d="\1" fill="none" (stroke[^>]*)/>', r'<path d="\1" fill="\2" \3/>', s)
open(p, "w", encoding="utf-8").write(s)
```

## Règles nouvelles

- (audit 37) Dans un PDF vectoriel, la pointe d'une flèche est souvent un tracé séparé de sa tige : après extraction, compter les pointes sur l'image et sur le croquis.
- (audit 37) Les lettres d'une carte vectorielle deviennent des tracés : les retirer à l'extraction et réécrire le mot en texte, sinon il reste des signes illisibles.
- (audit 37) Une couleur de légende se compare à celle des surfaces dessinées, dans le croquis comme dans le manuel.
- (audit 37) Une même ville peut couvrir deux périmètres dans la même leçon : diviser le produit total par le produit par habitant donne la population visée, à comparer avec celle du tableau.
- (audit 37) Un fond et un bord au même tracé s'écrivent dans une seule balise `path` : le dessin est identique et le cours plus léger.
