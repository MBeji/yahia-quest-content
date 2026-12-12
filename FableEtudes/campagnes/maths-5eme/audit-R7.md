# Audit R-7 — fiche `programme/5eme-base/maths.md` (5ᵉ × mathématiques)

> Auditeur R-7 indépendant (contexte vierge), 2026-12-11. Protocole : méthode § A5.2 / T-8 (partie
> critique à 100 %, échantillon ≥ 62 pages hors critique, escalade 1 SUBST ⇒ relecture de la section,
> 3 SUBST dans une section ⇒ L3 complète). Vérification **contre les PDF sources** (`502503` guide,
> 208 p. ; `102511` manuel élève, 168 p., 63 leçons ; `102509` cahier, 30 p.), à l'image (`pdftoppm`,
> 100 dpi, recadrages 200 dpi), jamais contre les notes des lecteurs. Le manuel imprime les
> expressions en ligne de droite à gauche (« 4 : 20,72 » = 20,72 ÷ 4) et la couche texte inverse
> souvent les nombres : **chaque nombre est vérifié à l'image**.
> Légende : **OK** = conforme ; **FORME** = écart de forme corrigé sans escalade ; **SUBST** =
> erreur substantielle (invention, contresens, omission d'items, donnée fausse), corrigée.

## 1. Partie 100 %

### 1.1 Les 63 titres et pages de début (§2) — manuel, 63 bandeaux + table p.168

- 63 bandeaux relus sur les pages de début données au §2 (4, 8, 11, 14, 17, 19, 23, 26, 30, 31, 33,
  35, 39, 42, 47, 48, 51, 54, 55, 57, 61, 63, 65, 66, 70, 75, 76, 80, 83, 84, 87, 90, 93, 95, 97, 98,
  102, 105, 108, 110, 114, 117, 118, 120, 124, 125, 127, 128, 131, 134, 136, 138, 141, 145, 147, 149,
  152, 154, 158, 162, 164, 165, 167) : **les 63 numéros tombent sur la page annoncée**, titres
  conformes au bandeau et à la table p.168. Réserve sans correction : L28, le bandeau n'imprime pas
  le « : » de la table. **OK.**

### 1.2 §0 — les six bornes et les deux dépassements

| borne | pages relues | verdict |
| --- | --- | --- |
| 1 | manuel p.131–134 | OK |
| 2 | manuel p.152–153 ; guide p.86–87 | OK pour la borne ; **SUBST** relevé dans L57 ex.8 (voir 1.5) |
| 3 | manuel p.5–7, 33 ; cahier p.5 | OK |
| 4 (temps) | manuel p.118–124, 162–163 | OK pour le × d'une durée (L60) ; voir 1.3 pour la vitesse |
| 5 | manuel p.76–78, 80, 82, 90–92 ; guide p.199 (juin) | OK |
| 6 (angles) | manuel p.84–89, 156 | OK |
| dépassement 1 (النسبة المائويّة) | guide p.69 ; manuel p.66–69 | OK : seulement dans la théorie du maître p.69 |
| dépassement 2 (fractions) | manuel p.70–74 (L25) | OK : aucune règle de comparaison ni de simplification imprimée |

### 1.3 §2 — bornes par thème

- **Thème temps — SUBST** : la fiche classait la vitesse ⛔ EXCLUE. Le manuel l'**évoque** : p.124
  (L45) « 80 كم في السّاعة » ; L43 ex.7 p.119. Aucune formule d = v × t n'est imprimée. Corrigé en
  ◐ ÉVOQUÉ, avec la précision « pas de formule ». Le cadran de L47 p.127 n'a pas d'aiguilles (ajouté).
  Section §2 relue en entier après ce SUBST : aucun autre écart substantiel.
- **Thème temps — FORME** : les horaires SNCFT au format « hh:mm » sont en **p.120** ; p.122 donne
  le tableau Tunis–Sfax en « السّاعة … و … دق ». Corrigé.

### 1.4 Chapitrage §4 et `manifest/5eme-base.json` (sujet `math-5eme`, 20 chapitres)

- Contrôle par script, chapitre par chapitre (leçons et pages §4 ↔ §2 ↔ manifeste), et vérification
  du plafond de 8 notions par chapitre : respecté partout.
- **FORME** : chapitre `06` — il manquait la leçon 9 (p.30), que le §2 y envoie : liste « 8, 9, 12,
  17, 18, 21 ».
- **FORME** : chapitre `08` — la leçon 21 était listée sans ses pages : pages « 39–41, 47, 61–62 ».
  Manifeste `08-mesure-grandeurs` aligné (`"39-41, 47, 61-62"`) ; JSON revalidé.
- **FORME** : sept leçons n'avaient pas de rattachement. Une note « Leçons transversales (R-7) »
  est ajoutée pour elles :
  - les évaluations 22, 34, 46, 55 et 62 ;
  - la leçon 54 (p.145–146), rattachée à `07`, `08`, `11` et `05` ;
  - la leçon 61 (p.164), rattachée à `07`, `19`, `10` et `09`.

  Désormais, chaque leçon est rattachée.

### 1.5 Verbatims — §7 (encadrés et exercices des pages critiques)

- **L57 ex.8 (p.153) — SUBST** : la fiche donnait « 29,35 t ». L'énoncé donne 27,5 + 3,85, soit
  **31,35 t** chargées. Il faut 9 voyages : 8 × 3,5 + 3,35. Corrigé. Relecture qui a suivi : la leçon
  L57 en entier (p.152–153), puis les pages de la période 5 vérifiées au titre de la partie critique
  et de l'échantillon (p.131–134, 136–139, 141–143, 145–150, 152–156, 158, 160, 162–165) : aucun
  autre écart substantiel. Le reste du §7 a été couvert par l'échantillon (§2 ci-dessous), sans
  autre SUBST.
- **L58 ex.5 — FORME** : le support est au **cahier p.28**, et non « probablement 5 cm / cahier
  p.25 ». À l'image, [ب ج] mesure environ 7,8 cm, plus que 4 + 3 : le triangle n'est pas constructible
  tel qu'imprimé [?]. La recommandation de 5 cm est maintenue comme choix de génération.
- **Renvoi L50 — FORME** : ce n'est pas une coquille, il renvoie au cahier p.23 (décalage +3).
- Encadrés des pages critiques : conformes.

### 1.6 Verbatims — §8 (théorie du maître)

- **C, guide p.67–72** : relu à l'image. Les coquilles « /3 » (pour 13) et « 75 × 0 » (pour 75 × 60)
  sont déjà signalées au §11.3. Le « 24 » ou « 254 » de p.72 ex.11 reste [?].
  - **FORME** : la fiche est alignée sur la graphie de la source, « النّسبة المائويّة ».
- **D, guide p.84–87** : OK.
- **E, guide p.91** : OK. La page est rognée dans le PDF lui-même, ce que la fiche signale déjà.
- **جذاذة 57, guide p.155–157** : OK.
- **خارطة, guide p.89 — FORME** : l'ajout entre crochets « [et, leçon 60, ضرب] » est remplacé par
  le verbatim :
  - P4 : « إنجاز عمليّات جمع وطرح في نطاق الأعداد الّتي تقيس الزّمن » ;
  - P5 : « …جمع وطرح وضرب… ».

  Le ضرب figure dans la خارطة elle-même.

### 1.7 §1 / §1 bis / §9 — les quatre épreuves (guide p.167–206)

- Index p.167, puis les épreuves (« الأداء المنتظر » et barèmes vérifiés pour chacune) :
  - **B1** p.167–176 : énoncés, barème et corrigés OK ;
  - **B2** p.177–184 : OK ;
  - **B3** p.185–197 : énoncés OK, barème p.190 OK, verbatims p.191–193 et 195 OK, corrigés
    p.193–194 OK ;
  - **B4** p.198–206 : énoncés OK, barème p.200 OK, p.201 OK, corrigés p.202–204 OK.
- Grilles vierges p.175, 176, 183, 184, 196, 197, 205 et 206 : OK. Index p.207 : OK.
- **§1 bis : conforme, aucune correction.**
- Les incohérences des corrigés officiels sont déjà listées au §11.3 et confirmées à l'image :
  - p.174 : « 100 م » pour 200 م ;
  - p.177 et 182 : 7 802 820 dans l'énoncé, 7 208 820 dans le corrigé ;
  - p.194 : 1/5 non exploité, et 6950 / 51150 كغ ;
  - p.202 : le 1/4 de la main-d'œuvre.

### 1.8 §10 / §11.3 — pagination du cahier (constat transversal)

- « ص N » au manuel = **page N+3 du cahier** (en-tête de 3 pages). Relevé sur L50, L58 et les renvois
  28/32 et 129/135.
- **FORME ×2** :
  - note « ⚠️ Pagination (R-7) » ajoutée en tête du §10 ;
  - puce du §11.3 qui classait ces renvois comme coquilles : barrée.

## 2. Échantillon — manuel élève (41 pages hors critique, 5 فترات)

| p. | verdict | détail |
| --- | --- | --- |
| 10 | OK | L2 ex.7–8 ✓ |
| 12 | OK | L3 ex.2–4 ✓ |
| 13 | OK | ✓ |
| 16 | OK | L4 ex.4 : exportations 866 700 000 / 739 000 000 / 790 100 000 / 816 200 000 ; importations 1 299 900 000 / 1 090 500 000 / 1 028 200 000 / 1 331 100 000 ✓ |
| 20 | OK | ✓ |
| 21 | OK | L6 ex.6–7, tournesols, axe rouge ✓ |
| 25 | OK | ex.7 : 236 600 000, 1 832 000 000, « 1 200 000 » ; ex.8 : 1250, 372 000, 150 × 650, 75 × 380 ✓ |
| 27 | OK | ✓ |
| 36 | OK | ✓ |
| 37 | OK | ex.7 : 7 880 650 ÷ 20, du 1ᵉʳ au 18ᵉ jour ; ex.8 : 2016 / 24 / 196 ; ex.9 : 56, 378, 70, 252 ✓ (nombres inversés dans la couche texte, lus à l'image) |
| 41 | OK | ✓ |
| 44 | OK | ✓ |
| 45 | OK | ex.8–12 : 5 صم, 35 مم, 4 / 3 / 4 / 1 / 2 صم ✓ |
| 50 | OK | ✓ |
| 52 | OK | ex.3 : 9 divisions ; ex.4 : tableau 227 500 / 1 300… ; ex.5 : 405 ouvriers, 115 425 د ; 110 techniciens, 55 880 د (recadrage 200 dpi) ; ex.6 : 1 202 … 14 424 ✓ |
| 53 | OK | ✓ |
| 58 | OK | ✓ |
| 59 | OK | ex.5–8 : 36 × 20 م, 4 م / 12 م, échelle 4 م → 1 صم ✓ |
| 64 | OK | ✓ |
| 68 | OK | ex.7 : 3 قناطير → 240 كغ, tableau 300 · 500 · 200 · . · 600 / 320 · 560 ; ex.8 : 300 غ, 5 personnes, 240 · 480 / 3 · 7 ✓ |
| 79 | OK | ex.8 : coupon 2 م 60 × 1 م 50 ; nappe 2 م × 1 م 20 ; 10 mouchoirs de 3 دسم ; 5 napperons 40 × 30 صم ✓ |
| 81 | OK | ex.3–7 : conversions d'aires (هم², دكم², كم²) ✓ |
| 94 | OK | ✓ |
| 96 | OK | ✓ |
| 100 | OK | ex.8–10 : décimaux en lettres, 2,45 / 0,245 / 0,0245, 14,53, 900,34, 5,010 / 50,10 ; planches 5 م 3 دسم 2 صم… ✓ |
| 101 | OK | ✓ |
| 104 | OK | ✓ |
| 106 | OK | ex.3–4 : comparaisons, encadrements, rangements (sens de lecture droite → gauche respecté) ✓ |
| 107 | OK | ✓ |
| 113 | OK | ✓ |
| 115 | OK | ex.4–7 : soustractions posées, nombres manquants, opérations à trous ; 10 هل, 45 دكل, 3,85 هل ✓ |
| 116 | OK | ✓ |
| 129 | OK | ✓ |
| 137 | OK | pb 2 : 3,5 هك, 60 غ/هك, 10 غ → 3500 plants, 5 كغ, 220,5 ط ✓ |
| 139 | OK | ✓ |
| 142 | OK | ✓ |
| 143 | OK | ex.7–12 : 70°, 7 صم ; tableau 30° · 60° · 85° · 90° ; incohérence [و…]/[م…] de la source déjà signalée ✓ |
| 148 | OK | ✓ |
| 150 | OK | ✓ |
| 155 | OK | ex.2 : 6 triangles détachés, « أمل » ✓ |
| 160 | OK | ex.5–8 : [ن كـ] = 5, hauteur 6 ; périmètre 12 ; triangle rectangle en أ ; renvois au cahier p.26 ✓ |

## 3. Échantillon — cahier d'exercices (10 pages hors critique)

| p. | verdict | détail |
| --- | --- | --- |
| 6 | OK | ✓ |
| 9 | OK | ✓ |
| 11 | OK | ✓ |
| 13 | OK | ✓ |
| 14 | OK | ✓ |
| 17 | FORME | L27 ex.3, ligne 4 : le cahier imprime « 385 م² », le manuel p.77 « 385 دسم² » ; l'écart entre les deux sources est ajouté au §10, à trancher [?] |
| 18 | OK | ✓ |
| 20 | OK | ✓ |
| 23 | OK | support de L50 (lève le [?] du renvoi, voir 1.5) |
| 24 | OK | ✓ |

## 4. Échantillon — guide (12 pages hors critique)

| p. | verdict | détail |
| --- | --- | --- |
| 95 | OK | ✓ |
| 97 | OK | ✓ |
| 140 | OK | ✓ |
| 147 | OK | ✓ |
| 159 | OK | deux cibles, lettres de ضياء et d'أمل, telles qu'imprimées ✓ |
| 160 | OK | valeurs des cercles 1 → 100.000.000.000 … extérieur → 1 ; totaux 10.000.011 / 1 000.010.010 ✓ |
| 161 | OK | cartes 4 · 7 · 6 · 9 · 3 → 280 ; essai de ريم (40 × 7 = 280) ; essai de صالح (somme 105) ; prénoms عليّ / صالح incohérents dans la source ✓ |
| 162 | FORME | la fiche disait « diagonales = côtés initiaux » ; dans la figure, ce sont les **demi-diagonales** du grand carré (ses côtés = diagonales initiales). Corrigé |
| 163 | OK | 36 carrés de 2 صم, 12 × 4 = 48, 12 × 12 = 144 ; tableau 24 · 6 / 72 · 2 / 36 · 4 / 18 · 8 ✓ |
| 164 | OK | tableau 9·1 / 8·2 / 7·3 / 6·4, périmètre 20, aires 9 · 16 · 21 · 24 ✓ |
| 165 | OK | ✓ |
| 166 | OK | 8 + 4 + 4 = 16 triangles ; quatre découpages d'un rectangle ✓ |

## 5. Questions ouvertes (non tranchées : la source elle-même)

- L58 ex.5 : triangle non constructible tel qu'imprimé (cahier p.28).
- L27 ex.3 : 385 دسم² (manuel p.77) ou 385 م² (cahier p.17).
- Guide p.72 ex.11 : « 24 » ou « 254 ».
- Corrigés officiels du guide : p.174 (100 م), p.194 (1/5, 6950 / 51150 كغ) et p.202 (1/4) —
  à ne pas reprendre tels quels.

## 6. Bilan

- **Pages vérifiées : 211.**
  - **Partie 100 % : 148 pages.**
    - Manuel, 90 pages : les 63 bandeaux, la table p.168 et les pages de bornes.
    - Guide, 56 pages : p.67–72, 84–89, 91, 155–157 et 167–207.
    - Cahier, 2 pages : p.5 et 28.
  - **Échantillon : 63 pages hors critique.**
    - Manuel, 41 pages, sur les cinq فترات.
    - Cahier, 10 pages.
    - Guide, 12 pages.
- **Corrections : 14.**
  - **2 substantielles**, dans deux sections distinctes ; le §2 a été relu en entier, le §7 sur la leçon L57 et la période 5 (voir 1.5) :
    - L57 ex.8 au §7 : 31,35 t ;
    - borne « vitesse » au §2 : ◐ évoquée, sans formule.
  - **12 de forme** :
    - pagination et renvois du cahier : 4 ;
    - chapitrage §4 et manifeste : 3 ;
    - verbatims §1 et §8 : 2 ;
    - page SNCFT : 1 ;
    - écart cahier / manuel : 1 ;
    - figure du guide p.162 : 1.
  - Le seuil d'escalade L3 (3 SUBST dans une section) n'est **pas atteint**.
- **Manifeste** : une seule ligne modifiée, `08-mesure-grandeurs` (`pages`). JSON valide.
- Aucun classement de scope du §0 n'est renversé. La borne « vitesse » passe de ⛔ à ◐ sans entrer
  dans le programme élève.

**Verdict : R-7 2026-12-11, sondage 211 pages, 14 corrections** (2 SUBST, 12 FORME) — fiche fidèle
aux sources après corrections : **validée R-7**.
