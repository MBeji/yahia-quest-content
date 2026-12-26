# Audit — 11-angles-orientes (3ème Sciences techniques, fiche § 2.11)

**Verdict : ne part pas** (0 BLOCKER, 6 MAJOR). Les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, calculs refaits en Python (sympy) : **0 clé fausse**, aucune double réponse juste, explications justes. Calculs, propriétés et hypothèses du cours vérifiés : justes. 9 figures rendues et contrôlées en coordonnées : tous les arcs et toutes les flèches tournent dans le sens annoncé ; deux figures ne montrent pas les mesures du texte (M5) et une a des noms illisibles (M6).
Contrôles du chapitre : `content:qa:strict` ne relève rien pour ce chapitre ; `content:tranche --strict-lessons` vert, clé strictement la plus longue 4/26, 0 paire proche.
Les questions de remplacement ont été recalculées et leurs longueurs mesurées (clé la plus longue ramenée à 3/26). Elles n'ont **pas** été passées dans les contrôles du moteur : à relancer après application.

## BLOCKER

Aucun.

## MAJOR

### M1 — `quiz.json` Q3 : rejoue l'exemple « Réduire une mesure »

Même tâche que 43π/8, −17π/3 et 23π/4 dans le cours (exemple et `::: verifie`), avec −41π/6. C'est aussi l'activité 6 du manuel (−179π/6). Côté Bac, aucune question ne réduit une mesure donnée ; −5π/6 y est seulement la réponse de deux formes exponentielles (tâche différente). Remplacer :

```json
{
  "prompt": "L'angle géométrique xOy^ mesure 2π/9. Lequel de ces réels peut être une mesure de l'angle orienté (ox⃗, oy⃗) ?",
  "options": [
    {
      "id": "a",
      "text": "11π/9",
      "misconceptionTag": "math.angle.demi-tour-et-tour-confondus"
    },
    {
      "id": "b",
      "text": "4π/9"
    },
    {
      "id": "c",
      "text": "7π/9",
      "misconceptionTag": "math.angle.demi-tour-et-tour-confondus"
    },
    {
      "id": "d",
      "text": "16π/9"
    }
  ],
  "correctOption": "d",
  "explanation": "La mesure principale est 2π/9 ou −2π/9, et 16π/9 = −2π/9 + 2π. Les autres réels ont pour mesures principales −7π/9, 4π/9 et 7π/9.",
  "difficulty": 2
}
```

### M2 — `01-pratique.json` Q5 : rejoue le piège sur la colinéarité

Le piège du cours donne la règle entière (« sens contraires… leur mesure est π ») ; il ne reste qu'à reconnaître 15π, et deux distracteurs sur trois n'exécutent aucune erreur. Remplacer :

```json
{
  "prompt": "Des vecteurs non nuls u⃗ et v⃗ vérifient (u⃗, v⃗)^ = −9π et ‖v⃗‖ = 3‖u⃗‖. Quelle égalité est vraie ?",
  "options": [
    {
      "id": "a",
      "text": "v⃗ = −3u⃗"
    },
    {
      "id": "b",
      "text": "v⃗ = 3u⃗",
      "misconceptionTag": "math.angle.demi-tour-et-tour-confondus"
    },
    {
      "id": "c",
      "text": "u⃗ = −3v⃗",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    },
    {
      "id": "d",
      "text": "u⃗ = 3v⃗"
    }
  ],
  "correctOption": "a",
  "explanation": "−9π = π − 5 × 2π : les vecteurs sont colinéaires et de sens contraires. Comme v⃗ est trois fois plus long que u⃗, on a v⃗ = −3u⃗.",
  "difficulty": 1
}
```

### M3 — `04-defi.json` Q3 : rejoue l'exemple « Placer le capteur »

Même disposition (A à gauche, B à droite) : le cours et sa figure disent que le demi-cercle du haut donne π/2, donc le signe de l'ordonnée suffit. Avec [AB] vertical et un cercle non centré en O, il faut trouver le cercle et refaire le sens :

```json
{
  "prompt": "Dans un repère orthonormé direct, A(2 ; 6) et B(2 ; −4). Quel point M vérifie (MA⃗, MB⃗)^ = −π/2 + k.2π, k ∈ ℤ ?",
  "options": [
    {
      "id": "a",
      "text": "M(6 ; 4)",
      "misconceptionTag": "math.angle.sens-orientation-inverse"
    },
    {
      "id": "b",
      "text": "M(−2 ; 4)"
    },
    {
      "id": "c",
      "text": "M(2 ; 3)",
      "misconceptionTag": "math.angle.demi-tour-et-tour-confondus"
    },
    {
      "id": "d",
      "text": "M(−2 ; 5)"
    }
  ],
  "correctOption": "b",
  "explanation": "Le cercle de diamètre [AB] a pour centre (2 ; 1) et pour rayon 5 ; M(−2 ; 4) est dessus. De ce côté, MA⃗ monte vers la droite et MB⃗ descend : on tourne dans le sens indirect. M(6 ; 4) donne π/2, M(2 ; 3) donne π, et M(−2 ; 5) est hors du cercle.",
  "difficulty": 3
}
```

### M4 — `02-boss.json` Q6 et `04-defi.json` Q5 : Chasles déjà fait

Boss Q6 a la structure exacte de l'étape 2 de l'exemple de Chasles (deux mesures de même origine, on cherche la troisième), en plus gros nombres. Défi Q5 reprend le schéma du quiz Q4 ((ox⃗, oy⃗) et (oz⃗, oy⃗) donnés, on cherche x vers z). Garder le quiz Q4 et remplacer les deux autres.

Boss Q6 :

```json
{
  "prompt": "M et N sont sur un cercle de centre O passant par A, avec (OA⃗, OM⃗)^ = 47π/6 et (OA⃗, ON⃗)^ = −17π/2. Que peut-on dire du triangle OMN ?",
  "options": [
    {
      "id": "a",
      "text": "Équilatéral, et (OM⃗, ON⃗)^ = π/3",
      "misconceptionTag": "math.angle.ordre-du-couple-ignore"
    },
    {
      "id": "b",
      "text": "Rectangle isocèle, et (OM⃗, ON⃗)^ = π/2"
    },
    {
      "id": "c",
      "text": "Équilatéral, et (OM⃗, ON⃗)^ = −π/3"
    },
    {
      "id": "d",
      "text": "Rectangle isocèle, et (OM⃗, ON⃗)^ = −π/2",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    }
  ],
  "correctOption": "c",
  "explanation": "Mesures principales : −π/6 pour (OA⃗, OM⃗) et −π/2 pour (OA⃗, ON⃗). Chasles donne (OM⃗, ON⃗)^ = −π/2 + π/6 = −π/3. Comme OM = ON, le triangle OMN est équilatéral. −π/2 mesure (OA⃗, ON⃗), non (OM⃗, ON⃗).",
  "difficulty": 3
}
```

Défi Q5 :

```json
{
  "prompt": "[Ox), [Oy), [Oz) vérifient (ox⃗, oy⃗)^ = (oy⃗, oz⃗)^ + k.2π et (ox⃗, oz⃗)^ = −π/2 + k′.2π, avec k et k′ entiers. Quelles sont les mesures principales possibles de (ox⃗, oy⃗) ?",
  "options": [
    {
      "id": "a",
      "text": "−π/4 ou 3π/4"
    },
    {
      "id": "b",
      "text": "−π/4 seulement"
    },
    {
      "id": "c",
      "text": "−π/4 ou 7π/4",
      "misconceptionTag": "math.angle.mesure-principale-hors-intervalle"
    },
    {
      "id": "d",
      "text": "−π/4 ou π/4"
    }
  ],
  "correctOption": "a",
  "explanation": "Soit α une mesure de (ox⃗, oy⃗). Chasles donne 2α = −π/2 + n.2π, donc α = −π/4 + nπ, n ∈ ℤ. Dans ]−π, π], on trouve −π/4 et 3π/4. Avec 3π/4, la somme 3π/2 est bien une mesure de (ox⃗, oz⃗).",
  "difficulty": 3
}
```

### M5 — `cours.md`, figures « Les mesures » et « Chasles » : mesures différentes du texte

- Section « Les mesures » : le texte annonce π/3 et la figure trace [Oy) à 45° (π/4). Remplacer le SVG (60°, spirale de 420°, légende inchangée) :

```html
<svg viewBox="0 0 340 230"><title>Un tour de plus, et la demi-droite revient à la même place</title><line x1="170.0" y1="115.0" x2="270.0" y2="115.0" stroke="#0f172a" stroke-width="2"/><line x1="170.0" y1="115.0" x2="220.0" y2="28.4" stroke="#0f6e56" stroke-width="2.4"/><polyline points="202.0,115.0 202.0,114.2 202.0,113.3 201.9,112.5 201.8,111.7 201.7,110.8 201.6,110.0 201.5,109.2 201.3,108.3 201.1,107.5 200.9,106.7 200.7,105.9 200.4,105.1 200.2,104.3 199.9,103.5 199.6,102.8 199.2,102.0 198.9,101.2 198.5,100.5 198.1,99.7 197.7,99.0 197.3,98.3 196.8,97.6 196.4,96.9 195.9,96.2 195.4,95.5 194.9,94.9 194.3,94.2 193.8,93.6 193.2,93.0 192.6,92.4 192.0,91.8 191.4,91.2 190.8,90.7 190.1,90.1 189.5,89.6 188.8,89.1 188.1,88.6 187.4,88.2 186.7,87.7 186.0,87.3" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M186.0 87.3 L195.5 89.7 L190.6 96.0 z" fill="#0f6e56"/><polyline points="218.0,115.0 218.2,109.1 217.7,103.1 216.4,97.2 214.4,91.4 211.6,85.8 208.2,80.6 204.1,75.8 199.4,71.4 194.1,67.7 188.4,64.6 182.2,62.2 175.7,60.5 169.0,59.6 162.2,59.6 155.4,60.4 148.6,62.1 142.1,64.6 135.8,67.9 129.9,72.0 124.5,76.9 119.8,82.4 115.7,88.5 112.3,95.1 109.7,102.2 108.1,109.6 107.3,117.2 107.5,124.9 108.6,132.6 110.7,140.2 113.7,147.5 117.6,154.5 122.4,160.9 128.0,166.8 134.4,172.0 141.3,176.5 148.9,180.1 156.8,182.7 165.1,184.4 173.7,185.0 182.3,184.6 190.8,183.1 199.2,180.6 207.3,177.0 214.9,172.5 222.0,167.0 228.4,160.6 234.0,153.4 238.7,145.6 242.5,137.2 245.2,128.3 246.8,119.0 247.3,109.6 246.6,100.1 244.8,90.7 241.7,81.5 237.6,72.7 232.4,64.5 226.2,56.8 219.0,50.0 211.0,44.0" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M211.0 44.0 L220.6 46.2 L215.8 52.6 z" fill="#d97706"/><circle cx="170.0" cy="115.0" r="3.8" fill="#0f172a"/><text x="157.0" y="123.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="282.0" y="119.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="225.5" y="23.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
```

- Section « Chasles » : le texte annonce 3π/4 puis π/2 et la figure trace 36° puis 90°. Remplacer le SVG (135°, 90°, total 225° ; légende inchangée) :

```html
<svg viewBox="0 0 320 210"><title>Aller de ox à oy puis de oy à oz revient à aller de ox à oz</title><line x1="160.0" y1="105.0" x2="285.0" y2="105.0" stroke="#0f172a" stroke-width="2"/><line x1="160.0" y1="105.0" x2="78.7" y2="23.7" stroke="#0f6e56" stroke-width="2.4"/><line x1="160.0" y1="105.0" x2="78.7" y2="186.3" stroke="#0f172a" stroke-width="2"/><polyline points="205.0,105.0 204.9,102.4 204.7,99.7 204.3,97.1 203.8,94.5 203.1,91.9 202.2,89.4 201.2,87.0 200.1,84.6 198.8,82.2 197.4,80.0 195.9,77.8 194.2,75.8 192.4,73.8 190.5,72.0 188.5,70.2 186.5,68.6 184.3,67.1 182.0,65.7 179.6,64.5 177.2,63.4 174.7,62.5 172.2,61.7 169.6,61.0 167.0,60.6 164.4,60.2 161.8,60.0 159.1,60.0 156.5,60.1 153.8,60.4 151.2,60.9 148.6,61.5 146.1,62.2 143.6,63.1 141.2,64.1 138.8,65.3 136.5,66.6 134.3,68.1 132.1,69.7 130.1,71.4 128.2,73.2" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M128.2 73.2 L132.8 64.5 L137.7 70.7 z" fill="#0f6e56"/><polyline points="119.0,64.0 117.4,65.6 115.9,67.3 114.5,69.1 113.1,70.9 111.8,72.8 110.5,74.7 109.4,76.7 108.3,78.7 107.3,80.7 106.4,82.8 105.6,84.9 104.8,87.1 104.2,89.3 103.6,91.5 103.1,93.7 102.7,95.9 102.4,98.2 102.2,100.4 102.0,102.7 102.0,105.0 102.0,107.3 102.2,109.6 102.4,111.8 102.7,114.1 103.1,116.3 103.6,118.5 104.2,120.7 104.8,122.9 105.6,125.1 106.4,127.2 107.3,129.3 108.3,131.3 109.4,133.3 110.5,135.3 111.8,137.2 113.1,139.1 114.5,140.9 115.9,142.7 117.4,144.4 119.0,146.0" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M119.0 146.0 L110.1 141.8 L116.2 136.6 z" fill="#d97706"/><polyline points="245.0,105.0 244.6,96.7 243.4,88.4 241.3,80.3 238.5,72.5 235.0,64.9 230.7,57.8 225.7,51.1 220.1,44.9 213.9,39.3 207.2,34.3 200.1,30.0 192.5,26.5 184.7,23.7 176.6,21.6 168.3,20.4 160.0,20.0 151.7,20.4 143.4,21.6 135.3,23.7 127.5,26.5 119.9,30.0 112.8,34.3 106.1,39.3 99.9,44.9 94.3,51.1 89.3,57.8 85.0,64.9 81.5,72.5 78.7,80.3 76.6,88.4 75.4,96.7 75.0,105.0 75.4,113.3 76.6,121.6 78.7,129.7 81.5,137.5 85.0,145.1 89.3,152.2 94.3,158.9 99.9,165.1" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M99.9 165.1 L91.1 160.7 L97.3 155.6 z" fill="#0f172a"/><circle cx="160.0" cy="105.0" r="3.8" fill="#0f172a"/><text x="168.0" y="122.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="298.0" y="109.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="69.5" y="19.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="69.5" y="200.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z</text></svg>
```

### M6 — `cours.md`, figure « Repère direct ou indirect » : i⃗ et j⃗ s'affichent « i□ » et « j□ »

Constaté au rendu Chromium. Le caractère U+20D7 n'est pas dans la plage déclarée de la police de l'application (`src/styles.css`, Space Grotesk) : l'affichage dépend des polices de l'appareil. Les autres sujets de maths et de physique écrivent leurs vecteurs de la même façon dans leurs SVG (`<text>i⃗</text>`) : ils ont la même faiblesse, à traiter à part. Forme qui s'affiche partout : la lettre seule dans `<text>`, la flèche tracée en `<path>`. SVG complet, rendu et regardé :

```html
<svg viewBox="0 0 340 185"><title>À gauche un repère direct, à droite un repère indirect</title><line x1="45.0" y1="120.0" x2="120.0" y2="120.0" stroke="#0f172a" stroke-width="2"/><path d="M120.0 120.0 L111.0 124.0 L111.0 116.0 z" fill="#0f172a"/><line x1="45.0" y1="120.0" x2="45.0" y2="45.0" stroke="#0f6e56" stroke-width="2"/><path d="M45.0 45.0 L49.0 54.0 L41.0 54.0 z" fill="#0f6e56"/><polyline points="71.0,120.0 71.0,119.5 71.0,119.0 71.0,118.5 70.9,118.0 70.9,117.5 70.8,116.9 70.8,116.4 70.7,115.9 70.6,115.4 70.5,114.9 70.4,114.4 70.3,113.9 70.2,113.4 70.0,112.9 69.9,112.5 69.7,112.0 69.6,111.5 69.4,111.0 69.2,110.5 69.0,110.1 68.8,109.6 68.6,109.1 68.4,108.7 68.2,108.2 67.9,107.7 67.7,107.3 67.4,106.9 67.2,106.4 66.9,106.0 66.6,105.6 66.3,105.1 66.0,104.7 65.7,104.3 65.4,103.9 65.1,103.5 64.8,103.1 64.4,102.7 64.1,102.4 63.7,102.0 63.4,101.6 63.0,101.3 62.6,100.9 62.3,100.6 61.9,100.2 61.5,99.9 61.1,99.6 60.7,99.3 60.3,99.0 59.9,98.7 59.4,98.4 59.0,98.1 58.6,97.8 58.1,97.6 57.7,97.3 57.3,97.1 56.8,96.8 56.3,96.6 55.9,96.4 55.4,96.2 54.9,96.0 54.5,95.8 54.0,95.6 53.5,95.4 53.0,95.3 52.5,95.1 52.1,95.0 51.6,94.8 51.1,94.7 50.6,94.6 50.1,94.5 49.6,94.4 49.1,94.3 48.6,94.2 48.1,94.2 47.5,94.1 47.0,94.1 46.5,94.0 46.0,94.0 45.5,94.0 45.0,94.0" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M45.0 94.0 L54.1 90.3 L53.9 98.3 z" fill="#d97706"/><circle cx="45.0" cy="120.0" r="3.8" fill="#0f172a"/><text x="120.0" y="143.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><path d="M114.0 129.5 H125.0 M122.0 126.5 L126.0 129.5 L122.0 132.5" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="60.0" y="55.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text><path d="M54.0 41.5 H65.0 M62.0 38.5 L66.0 41.5 L62.0 44.5" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="35.0" y="139.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="45.0" y="169.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">direct</text><line x1="295.0" y1="120.0" x2="220.0" y2="120.0" stroke="#0f172a" stroke-width="2"/><path d="M220.0 120.0 L229.0 116.0 L229.0 124.0 z" fill="#0f172a"/><line x1="295.0" y1="120.0" x2="295.0" y2="45.0" stroke="#0f6e56" stroke-width="2"/><path d="M295.0 45.0 L299.0 54.0 L291.0 54.0 z" fill="#0f6e56"/><polyline points="269.0,120.0 269.0,119.5 269.0,119.0 269.0,118.5 269.1,118.0 269.1,117.5 269.2,116.9 269.2,116.4 269.3,115.9 269.4,115.4 269.5,114.9 269.6,114.4 269.7,113.9 269.8,113.4 270.0,112.9 270.1,112.5 270.3,112.0 270.4,111.5 270.6,111.0 270.8,110.5 271.0,110.1 271.2,109.6 271.4,109.1 271.6,108.7 271.8,108.2 272.1,107.7 272.3,107.3 272.6,106.9 272.8,106.4 273.1,106.0 273.4,105.6 273.7,105.1 274.0,104.7 274.3,104.3 274.6,103.9 274.9,103.5 275.2,103.1 275.6,102.7 275.9,102.4 276.3,102.0 276.6,101.6 277.0,101.3 277.4,100.9 277.7,100.6 278.1,100.2 278.5,99.9 278.9,99.6 279.3,99.3 279.7,99.0 280.1,98.7 280.6,98.4 281.0,98.1 281.4,97.8 281.9,97.6 282.3,97.3 282.7,97.1 283.2,96.8 283.7,96.6 284.1,96.4 284.6,96.2 285.1,96.0 285.5,95.8 286.0,95.6 286.5,95.4 287.0,95.3 287.5,95.1 287.9,95.0 288.4,94.8 288.9,94.7 289.4,94.6 289.9,94.5 290.4,94.4 290.9,94.3 291.4,94.2 291.9,94.2 292.5,94.1 293.0,94.1 293.5,94.0 294.0,94.0 294.5,94.0 295.0,94.0" fill="none" stroke="#d97706" stroke-width="2.2"/><path d="M295.0 94.0 L286.1 98.3 L285.9 90.3 z" fill="#d97706"/><circle cx="295.0" cy="120.0" r="3.8" fill="#0f172a"/><text x="220.0" y="143.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><path d="M214.0 129.5 H225.0 M222.0 126.5 L226.0 129.5 L222.0 132.5" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="280.0" y="55.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text><path d="M274.0 41.5 H285.0 M282.0 38.5 L286.0 41.5 L282.0 44.5" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="305.0" y="139.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="295.0" y="169.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">indirect</text></svg>
```

Pour une lettre centrée en (x ; y) : `<path d="M(x−6) (y−14) H(x+5) M(x+2) (y−17) L(x+6) (y−14) L(x+2) (y−11)" fill="none" stroke="…" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>`.

## MINOR

- **m1 — `04-defi.json` Q2, b et c** : « rectangle en A » contredit π/5 donné en A, « isocèle en C » contredit les deux angles inégaux ; il ne reste que a et d. Remplacer :

```json
{ "id": "b", "text": "Son angle en C est obtus et (CA⃗, CB⃗) est direct" },
{ "id": "c", "text": "Son angle en C est obtus et (CA⃗, CB⃗) est indirect", "misconceptionTag": "math.angle.sens-orientation-inverse" }
```

  Remplacer aussi la fin de l'explication, « Les angles en A et B diffèrent, le triangle n'est pas isocèle en C. », par « Le signe + de π/2 donne le sens direct. »
- **m2 — `cours.md`, section 1, notation ^** : AOM^, AON^ et xOy^ paraissent avant que le signe soit expliqué (section 2), et la 2ème écrit AÔB. Ajouter à la fin de la définition : « L'angle géométrique est noté xOy^ : le signe ^ remplace ici le chapeau posé sur les lettres. » Ensuite la notation est régulière : avec ^ pour une mesure, sans ^ pour l'angle orienté, comme dans le manuel.
- **m3 — `cours.md`, section 1** : (OA⃗, OM⃗) est employé sans la notation de la p.196. Ajouter : « Si M est sur [Ox) et N sur [Oy), distincts de O, on écrit aussi (OM⃗, ON⃗). »
- **m4 — `cours.md`, figure de la symétrie** : l'axe est étiqueté D, le texte dit S_Δ. Écrire Δ dans le `<text>` et « La symétrie d’axe Δ… » dans le `<title>`.
- **m5 — `cours.md`, ensembles de points** : « un seul des deux demi-cercles » ne dit pas lequel. Écrire : « (MA⃗, MB⃗)^ = π/2 + k.2π : M est sur le demi-cercle d'où l'on tourne de MA⃗ vers MB⃗ dans le sens direct ; avec −π/2 + k.2π, sur l'autre. »
- **m6 — `resume.md`** : les ensembles de points manquent. Ajouter après « Colinéaires » : « - **Ensembles de points** (M distinct de A et de B) : (MA⃗, MB⃗)^ = π + k.2π sur [AB], k.2π sur (AB) hors de [AB], π/2 + kπ sur le cercle de diamètre [AB], k ∈ ℤ. »
- **m7 — `01-pratique.json` Q3, c (« En A′ »)** : confondre tour et demi-tour mène à B, pas à A′. Retirer l'étiquette de c.
- **m8 — `03-revision.json` Q3, c (−π/3)** : l'erreur d'ordre du couple mène aussi à cette option (π/6 + π/3 = π/2). Ajouter `"misconceptionTag": "math.angle.ordre-du-couple-ignore"`.

## Points demandés

- **[sic] du manuel** (p.197 deux fois, p.199, p.203) : aucun repris ; le repère indirect est bien défini avec k2π.
- **Doublons** : comparaison avec 09-rotations, 14-trigonometrie et 20-geometrie-du-triangle de 2ème, avec les complexes du Bac technique (chapitres 10 et 11, missions comprises) et avec les fonctions circulaires de 3ème : aucun doublon de tâche. La seule parenté du quiz Q3 est décrite en M1.
- **Bornes** : rien hors programme, aucune notation [2π]. L'écriture k2π pour le repère, k.2π ailleurs, est celle du manuel.

## Revérification

**Verdict : peut partir** (0 BLOCKER, 0 MAJOR, 0 MINOR restant). Jugé sur les fichiers tels qu'ils sont, points corrigés et questions réécrites seulement. L'auteur a réordonné `02-boss.json` ; l'ancienne Q6 y est restée en Q6.

- **M1 à M4** : les cinq questions de remplacement (quiz Q3, pratique Q5, boss Q6, défi Q3 et Q5) sont en place. Clés et distracteurs recalculés en sympy : une seule réponse juste à chaque fois, explications justes.
- **Rejeu du cours** : chacune a été mise face aux exemples, pièges et `::: verifie` de sa section, aucune n'en rejoue un.
  - Quiz Q3 part de l'angle géométrique et demande une mesure possible.
  - Pratique Q5 demande la relation entre les vecteurs.
  - Défi Q3 demande de trouver un cercle non centré en O, avec [AB] vertical.
  - Boss Q6 se sert de Chasles comme étape, pour conclure sur la nature d'un triangle.
  - Défi Q5 pose le problème inverse de la vérification « deux rotations égales », avec deux solutions.
- **M5, M6, m4** : quatre figures touchées, rendues et regardées. « Les mesures » : 60° et spirale de 420°. « Chasles » : 135°, 90° et 225°. Symétrie : axe Δ, dessin et titre. Repère : flèches de i⃗ et j⃗ visibles. Sens justes, légendes fidèles, aucun chevauchement. Les cinq autres figures sont inchangées.
- **m1, m2, m3, m5 à m8** : appliqués. La phrase sur ^ précède désormais le premier emploi de AOM^.
- **Contrôles** : `content:check`, `content:qa:strict`, `content:figures:check`, `content:tranche --strict-lessons` et Prettier (JSON) verts ; clé strictement la plus longue 3/26, 0 paire proche.
