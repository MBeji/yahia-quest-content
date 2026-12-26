# AUDIT-02 — 02-conductibilite-resistance (physique 2ᵉ sec. Sciences, §T2)

**Bilan : 0 BLOCKER · 4 MAJOR · 12 MINOR. Clés fausses : 0/29.** Verdict : publiable après correction des 4 MAJOR.

## Contrôles faits
- **Clés** : 29 questions (18 QCM, 11 numériques) résolues sans voir clés ni explications, puis comparées par script : 29/29 concordent. Calculs des explications, des exemples et des `::: verifie` refaits : justes, sauf l'arrondi du constat m1.
- **Forme** : clé strictement la plus longue 0/18 ; strictement la plus courte 5/18 (voir m5). Positions a3 b5 c6 d4.
- **Figures** : 8 rendues en PNG et regardées. Points du graphique ρ(θ), sens des électrons et de I, polarité du générateur, centres des faces du cube : justes.
- **Gates** : `content:check`, `qa:strict`, `check-figures`, `overflow`, `content:tranche --chapters 02` verts.
- **Fidélité** : aucun ⛔ (ni loi d'Ohm, ni coefficient de température, ni σ chiffrée), aucun `[sic]` repris (54,7 Ω et non 35,8 ; germanium non chiffré ; ni foudre, ni −3 °C).
- **Doublons** : comparaison des énoncés aux chapitres de 1ʳᵉ, 2ᵉ et 3ᵉ sec. par similarité puis par mots-clés.

## MAJOR

### M1 — cours.md, « La résistance dépend des dimensions » : fil 3 dessiné et décrit avec le DIAMÈTRE doublé, étiqueté 2S et R/2
Le rectangle du fil 3 a une hauteur 20 contre 10 pour le fil 1, et le texte dit « deux fois plus épais ». Diamètre double = section × 4, donc R/4 : la figure enseigne l'erreur que le piège dénonce juste dessous.
- SVG : `<rect x="95" y="158" width="100" height="20" rx="10.0"` → `<rect x="95" y="161" width="100" height="14" rx="7.0"` (10 × √2 ≈ 14).
- Texte : « le fil 2 est deux fois plus long que le fil 1 et le fil 3 deux fois plus épais : la résistance suit ℓ/S. » → « le fil 2 est deux fois plus long que le fil 1 ; le fil 3 a une section deux fois plus grande (son diamètre n'est multiplié que par 1,4 environ) : la résistance suit ℓ/S. »

### M2 — 02-boss.json n° 2 : rejoue le `::: verifie` des dimensions
Même métal, même longueur, diamètres dans le rapport 3 : le cours donne déjà 1/9, la question demande 9. Remplacer :
- prompt : « Deux fils de même métal ont la même résistance. Le premier mesure 8 m et a un diamètre de 0,6 mm ; le second mesure 2 m. Quel est le diamètre du second ? »
- options : a « 0,15 mm » (`phys.res.diametre-pris-pour-section`) · b « 0,3 mm » · c « 1,2 mm » (`phys.res.section-effet-inverse`) · d « 2,4 mm » ; `correctOption` : b ; difficulté 3
- explication : « Même R et même ρ : ℓ/S est le même. La longueur est divisée par 4, donc la section aussi, et le diamètre par √4 = 2 : 0,6 / 2 = 0,3 mm ✓. Diviser le diamètre par 4 confond diamètre et section. »

### M3 — 03-revision.json n° 5 : réponse écrite telle quelle dans le cours
« Eau salée chauffée à la base d'un tube en U » est l'étape 4 de l'exemple du graphite, et le `::: verifie` de la même section repose la question. Remplacer :
- prompt : « À l'ohmmètre, un échantillon donne 820 Ω à 20 °C puis 310 Ω à 60 °C. Lequel de ces échantillons peut convenir ? »
- options : a « Un fil de fer » (`phys.res.temperature-sens-inverse`) · b « Un fil de nichrome » (`phys.res.temperature-sens-inverse`) · c « Un fil de constantan » · d « De l'eau salée » ; `correctOption` : d
- explication : « La résistance diminue nettement quand la température s'élève : c'est le comportement d'une solution conductrice ✓. Celle du fer augmente, celle du nichrome augmente peu, celle du constantan ne change presque pas. »

### M4 — quiz.json n° 4 : même question que deux chapitres frères
« Isoler hors tension avant l'ohmmètre » est déjà `physique-1ere-sec/05-dipole-resistor/02-boss` n° 1 et `03-recepteurs-passifs-loi-ohm/01-pratique` n° 6. Remplacer (activité p.27 du manuel) :
- prompt : « Un ohmmètre est branché entre la borne A et le curseur C d'un rhéostat isolé. On fait glisser C de A vers B. Comment évolue l'affichage ? »
- options : a « Il diminue peu à peu » (`phys.res.rheostat-longueur-inversee`) · b « Il augmente peu à peu » · c « Il garde la même valeur » · d « Il reste nul, faute de générateur » ; `correctOption` : b ; difficulté 2
- explication : « L'ohmmètre mesure le fil compris entre A et C. Quand C s'éloigne de A, cette longueur augmente, donc la résistance aussi ✓. L'ohmmètre n'a pas besoin d'un générateur extérieur. »

## MINOR
- **m1 — cours.md, exemple « Un fil de cuivre »** : dénominateur sans parenthèses, et 172/3,14 donne 54,8 et non 54,7 (54,7 vient de π non arrondi). Écrire « R = ρ × ℓ / S = 1,72 × 10⁻⁸ × 100 / (3,14 × 10⁻⁸) » puis « R ≈ 55 Ω ».
- **m2 — cours.md, données non annoncées** : `verifie` de la conductibilité (0,30 A ; 0,60 A) et de l'ohmmètre (0,047 MΩ), absentes de la fiche. Ajouter « (valeurs d'illustration) ».
- **m3 — cours.md, `verifie` de la résistance** : très proche du quiz n° 3 (ions en solution). Remplacer le `verifie` : « En l'absence de courant, les électrons libres d'un fil de cuivre sont-ils immobiles ? » / « Non : ils s'agitent de façon désordonnée, sans mouvement d'ensemble, donc I = 0. »
- **m4 — cours.md, figure ρ(θ)** : le point aluminium à 100 °C (y = 22,5) dépasse la pointe de l'axe (y = 24). `viewBox="0 -14 360 259"` ; axe `M60 200 V14` ; flèche `M60 10 L64.4 18 L55.6 18 Z` ; titre de l'axe en `x="50" y="2" text-anchor="start"`.
- **m5 — clé strictement la plus courte : 5/18 (28 %)** : quiz 4, pratique 1, boss 6, révision 5 et 6 ; M3 et M4 en règlent deux, m6, m7 et m8 les trois autres.
- **m6 — 02-boss n° 6** : option c → « Elle reste la même » (la clé n'est plus la plus courte).
- **m7 — 03-revision n° 6** : « Tout métal la devient » est incorrect en français. Options : a « Tout métal devient supraconducteur s'il est assez froid » · b « Au-dessous de θc, la résistivité devient nulle » · c « À 20 °C, le cuivre est supraconducteur » · d « Au-dessous de θc, la résistivité devient très grande ». Clé b inchangée ; définir θc dans l'énoncé : « (θc : température critique) ».
- **m8 — 01-pratique n° 1** : option d absurde (courant générateur coupé). → « Un courant qui s'arrête si l'on chauffe plus » (`phys.res.temperature-meme-sens-pour-tous`) ; clé b → « Un faible courant : le verre chauffé conduit ».
- **m9 — quiz n° 1** : option d peu crédible. → « La chaleur qu'elle dégage quand le courant passe ».
- **m10 — 03-revision n° 1, explication** : « Le tableau du fil de 1 m et 1 mm² » renvoie à un tableau absent du cours. → « Un fil de 1 m et de section 1 mm² a une résistance un million de fois plus grande. »
- **m11 — énoncés** : « Valeurs d'illustration » (pratique 5, boss 1 et 4, révision 4, défi 4) est inutile dans un exercice et alourdit la lecture : supprimer.
- **m12 — cours.md, sections dimensions et température** : la `propriete` précède l'exemple (patron : règle après l'exemple). Déplacer chaque bloc après l'exemple. Au passage, « La section d'un disque est π·d²/4 » → « L'aire d'un disque est π·d²/4 ».

## Vu et laissé
- Boss n° 6 reprend l'ex. 5 du manuel (p.34) : permis (corpus officiel).
- « On l'appelle aussi potentiomètre » : conforme à la Fig. 9a.

## Contre-vérification
Points corrigés seulement ; questions neuves re-résolues.
- **M1 réglé** : fil 3 de hauteur 14 (≈ 10√2), texte juste, rendu PNG vérifié.
- **M2 réglé** (boss 2) : ℓ/S égal, S divisée par 4, d = 0,6/2 = 0,3 mm, clé b.
- **M3 réglé** (révision 5, 820 → 460 Ω) : R diminue nettement, seule l'eau salée convient, clé d.
- **M4 réglé** (quiz 4) : AC s'allonge, l'affichage augmente, clé b.
- **m1 à m10, m12 réglés**. 172/3,14 ≈ 55 Ω ; clé strictement la plus courte 0/18, la plus longue 0/18.
- **m11 réglé, avec une coquille introduite** : deux énoncés commencent par une minuscule, `01-pratique` n° 5 (« un fil de 2 m… ») et `02-boss` n° 4 (« un fil de 3,0 m… »). Mettre « Un fil ». Valeurs et clés inchangées (7,5 ; 30).
- Gates verts : check, qa:strict, figures, overflow, tranche.

**Verdict : bon à livrer une fois ces deux majuscules mises.**
