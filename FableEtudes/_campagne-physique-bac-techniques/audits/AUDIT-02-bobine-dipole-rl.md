# Audit — `physique-bac-techniques/02-bobine-dipole-rl` (campagne, étape 5)

Auditeur opus en contexte vierge (le chapitre n'a pas été écrit par lui). Méthode : `content-audit/SKILL.md`,
brief `BRIEF-AUDITEUR.md`. Fiche : `content/programmes-officiels/programme/bac-techniques/physique.md` § 2.2
(l. 715–1219). Rien n'a été modifié dans le chapitre.

## Bilan

| Périmètre | Questions re-résolues | BLOCKER | MAJOR | MINOR |
|---|---|---|---|---|
| quiz (8) + 4 exercices (24) + cours (7 exemples, 8 vérifie, 6 figures) | 32 / 32 | 0 | 1 | 6 |

- **Clés** : les 32 clés sont celles que donne la résolution à l'aveugle (script Python hors dépôt, fit
  exponentiel des polylignes des 6 figures). Les valeurs données dans les explications pour les distracteurs
  ont toutes été recalculées et sont justes.
- **Gates** : `content:qa --strict` donne 0 erreur (1 avertissement de matière, « un seul domaine », sans lien
  avec ce chapitre). `content:tranche --chapters 02` : 0/29 clé strictement la plus longue, positions
  24/28/24/24 %, 1 paire proche (défi #3 ↔ #4, tranchée au point 2 ci-dessous).
- **Verdict** : **le chapitre peut partir après correction du MAJOR** (quiz #8). Les MINOR sont recommandés.
  Ils ne bloquent pas.

## Les trois points demandés

### 1. Courbe de l'ex. 12 (défi #3 et #4) : I₀ = 50 mA, τ = 22 ms

**La fiche porte les deux valeurs.** Il n'est pas nécessaire de les annoncer comme valeurs d'illustration.
- I₀ = 50 mA est lu sur l'image de 223451 p.73 : « Courbe i (mA) décroissante depuis 50 mA (graduations
  20/40/60 mA ; t 0–50 ms par 10) » (fiche l. 1123).
- τ = 22 ms et L = 1,1 H figurent dans la fiche (l. 1125) comme corrigé de 223433. La fiche établit (l. 717–718)
  que 223451 reprend « mêmes données numériques, mêmes Fig., mêmes 14 exercices aux mêmes numéros ». La
  modification de l'ex. 12 ne porte que sur l'énoncé (r « très faible », R₀ = 50 Ω au lieu de R = 50 Ω). La
  courbe, elle, n'a pas changé.
- Le recalcul de la fiche (l. 1125–1126 et doute n° 2, l. 1209–1212) donne R ≈ R₀ = 50 Ω, L ≈ 1,1 H et
  e(0) = R I₀ ≈ 2,5 V. Ce sont exactement les clés du défi #3 (1,1 H) et #4 (+2,5 V). Le « 3,3 V » de 223433,
  inexpliqué, a été écarté à juste titre.
- La figure est vraie : le fit des 101 points de la polyligne donne I₀ = 50,0 mA, une asymptote de 0 et
  τ = 22,00 ms. Les échelles sont 5,4 px/ms et 2,6 px/mA, cohérentes avec les graduations.
- L'affirmation de l'auteur « valeurs prises dans 223433, PAS dans la fiche » est donc inexacte : il faut la
  corriger dans ses notes et dans la PR, pas dans le chapitre. Voir le MINOR m6 pour la traçabilité.

### 2. Paire proche défi #3 ↔ #4 (Jaccard 0,61) : **JUSTIFIER, ne pas réécrire**

Justification à reporter dans la PR : il s'agit d'un **exercice parallèle voulu**. Les deux items sont les
questions 3° et 4° du même ex. 12 du manuel, posées sur le même enregistrement. La similarité vient de l'énoncé
commun et de la figure, qui doivent être répétés parce que chaque question est servie seule, notamment au donjon.
Les deux items ne mesurent pas la même chose :
- **#3** demande L. Il faut lire τ (37 %) puis calculer L = R₀ τ. Ses distracteurs portent sur la règle des
  63 % appliquée à une décroissance, sur la lecture à 50 % et sur l'oubli de R.
- **#4** demande e(0⁺). On l'obtient par e = R I₀, sans passer par L. Ses distracteurs portent sur le signe,
  sur la confusion entre continuité de i et courant constant, et sur L I₀ sans division par τ.

Les clés sont différentes et aucune ne se recopie depuis l'autre. Une retouche est à faire, en MINOR (m5).

### 3. Réponses re-résolues des ex. 5, 7 et 12 (absentes de la p.261)

- **Ex. 5 → boss #4.** Sur [0 ; 5 ms], di/dt = −e/L = −0,24/0,040 = −6,0 A/s. Sur [5 ; 8 ms], +10 A/s.
  Ces valeurs concordent avec celles de 223433 rappelées par la fiche. Avec i(5 ms) = 0, on trouve
  i(0) = i(8 ms) = 30 mA, qui est le maximum. **Clé b (30 mA) juste.** Figure vérifiée : 17 px/ms et
  0,2 px/mV, créneaux à 5, 8, 13 et 16 ms.
- **Ex. 7 → quiz #2 et défi #1.** Montée : u_AB = 0,10 × 0,120/0,040 = +0,30 V (**quiz #2, clé c juste**).
  Descente, entre 40 et 50 ms : u_AB = 0,10 × (−12) = −1,2 V (**défi #1, clé a juste**). Ces valeurs
  concordent avec 223433 (0,3 V puis −1,2 V). Figure vérifiée : 0 → 120 mA en 40 ms, retour à 0 à 50 ms.
- **Ex. 12 → défi #3 et #4.** τ = 22 ms et R ≈ 50 Ω donnent L = 1,1 H. Puis e(0⁺) = L I₀/τ = R I₀ = +2,5 V.
  **Clés d et d justes.**

## Constats

### MAJOR

**M1 — `quiz.json` #8 révèle la clé de `exercices/03-revision.json` #5.** Les deux items utilisent le même
circuit, celui de l'ex. 11 : E = 6,0 V, résistor de 50 Ω, tension de 5,0 V en régime permanent. Le quiz
**donne L = 60 mH**, et la révision #5 demande justement L (clé « 60 mH ») sur ce même circuit. Celui qui a
fait le quiz connaît la réponse. Il faut garder la révision #5, qui exploite la figure de l'ex. 11, et
re-chiffrer le quiz #8 :
- prompt : « Dans un circuit série en régime permanent, une pile de f.e.m. 9,0 V débite dans une bobine
  (L = 0,25 H, r inconnue) et un résistor de 40 Ω, dont la tension est de 6,0 V. Quelle énergie magnétique la
  bobine emmagasine-t-elle ? »
- options : a « 2,8 mJ » (clé) ; b « 5,6 mJ » ; c « 6,3 mJ » ; d « 19 mJ »
- explication : « Le courant vaut I₀ = 6,0 / 40 = 0,15 A. L'énergie est E_L = ½ L I₀² = 0,5 × 0,25 ×
  (0,15)² ≈ 2,8 × 10⁻³ J = 2,8 mJ ✓. 6,3 mJ vient de I = 9,0 / 40 = 0,225 A, qui oublie la résistance de la
  bobine. 5,6 mJ oublie le facteur ½. 19 mJ oublie le carré de I₀. »
- Recalcul : 0,5 × 0,25 × 0,0225 = 2,81 mJ ; 0,5 × 0,25 × 0,050625 = 6,33 mJ ; 0,25 × 0,0225 = 5,63 mJ ;
  0,5 × 0,25 × 0,15 = 18,75 mJ.

### MINOR

**m1 — `exercices/01-pratique.json` #4 : notation R en conflit avec le cours.** Le cours pose R = R₀ + r, mais
l'item appelle le résistor « R = 200 Ω » et l'explication écrit « I₀ = E/(R + r) ». Remplacer dans le prompt
« résistor R = 200 Ω » par « résistor R₀ = 200 Ω ». Dans l'explication, remplacer « I₀ = E/(R + r) = 6,0 / 210 »
par « I₀ = E/(R₀ + r) = 6,0 / 210 » et « 5,71 V est la tension du résistor R I₀ » par « 5,71 V est la tension
du résistor R₀ I₀ ».

**m2 — `quiz.json` #6 : même conflit.** La résistance de la bobine y est notée « R = 8 Ω ». Remplacer
« Une bobine (L = 1,8 H, R = 8 Ω) » par « Une bobine (L = 1,8 H, r = 8,0 Ω) ».

**m3 — `exercices/01-pratique.json` #6 : énoncé elliptique.** « La résistance totale reste R = 210 Ω » renvoie
à un contexte absent, et le prompt ne dit ni « dipôle RL » ni « établissement du courant ». Remplacer le prompt
par : « Dans un dipôle RL dont la résistance totale R = 210 Ω reste constante, on remplace une bobine
d'inductance L₂ = 0,13 H par une bobine L₄ = 0,20 H. Par quel facteur est multipliée la durée nécessaire pour
que le courant atteigne une même fraction de I₀ ? »

**m4 — `exercices/04-defi.json` #6 : relation de travail non rappelée.** Le cours n'enseigne ni le travail du
poids ni le rendement. Le frère bac-info rappelle W = m g h dans son énoncé. Ajouter à la fin du prompt :
« (le travail utile est W = m g h) ».

**m5 — `exercices/04-defi.json` #4 : le distracteur « +55 mV » trahit la clé du #3.** 55 mV = L I₀ : un
élève qui voit le #4 avant le #3 (au donjon, par exemple) lit L = 55 mV / 50 mA = 1,1 H. Remplacer l'option
« +55 mV » par « +0,92 V ». Dans l'explication, remplacer « +55 mV est le produit L I₀ sans la division par τ »
par « +0,92 V calcule e à t = τ (i = 0,37 I₀ ≈ 18,4 mA, d'où 50 × 0,0184 ≈ 0,92 V) au lieu de t = 0⁺ ».
Supprimer aussi de l'explication la phrase de vérification qui cite « L ≈ 1,1 H » ou la reformuler sans valeur :
« Vérification avec la courbe : la pente à l'origine vaut −I₀/τ, et e = L I₀/τ = R I₀. »

**m6 — Traçabilité de τ = 22 ms (défi #3 et #4).** Aucune modification du chapitre n'est requise. Dans la PR
ou les notes de campagne, citer la source exacte : « I₀ = 50 mA lu sur 223451 p.73 (fiche l. 1123) ; τ = 22 ms,
corrigé 223433 rappelé par la fiche (l. 1125), même courbe (fiche l. 717–718) ; e = 2,5 V selon le recalcul
de la fiche (l. 1125–1126) ». Facultatif : ajouter à `chapter.json` `sources[]` la mention « valeurs de
l'ex. 12 (τ = 22 ms) issues du corrigé de 223433 rappelé par la fiche § 2.2 ».

## Contrôles passés sans constat

- **Cours** : 8 notions (pas plus que la limite de 8), chacune au patron (accroche + question, définition,
  exemple dont chaque étape porte son pourquoi, piège corrigé, propriété avec cas limite, vérifie, retenir).
  Les 7 exemples, les 7 pièges et les 8 vérifie ont été re-résolus, tous justes : −0,25 / +1,0 V ; +1,6 V ;
  3,06 V ; 20 mJ et 100 V ; 3,6 / 14,4 mJ ; 0,20 A, 5,0 ms, 2 000 V/s ; 0,074 A, −10 V, saut de −12 V ;
  0,027 A ; 5,7 V ; 2,5 ms et 0,10 A. Rendu correct : pas de `> -`, pas de `>` seul, pas de LaTeX.
  `resume.md` miroir : un point par section.
- **Figures du cours (6)** : coordonnées recalculées. i(τ) = 0,63 I₀ à 40 px ; rupture 0,37 I₀ ; u_AB
  6 px/V (+2,0 → −10 V) ; aimant, b⃗ et faces N/S cohérents avec l'exemple ; tangente à l'origine
  (50,190) → (90,50).
- **Figures des exercices (6)** : boss #5 (asymptote 4,0 V, τ = 4,00 ms), révision #5 (asymptote 5,0 V,
  τ = 1,00 ms), défi #1 et #3/#4 sont vraies. Aucune ne marque la clé.
- **Indices de forme** : aucune clé strictement la plus longue, aucune marque portée par la seule clé, aucune
  explication qui cite une option par son rang, aucun distracteur éliminable d'après l'énoncé. Difficultés non
  décroissantes, quiz en d1–2, modes et récompenses conformes (50/10, 120/30, 75/15, 300/60).
- **Fidélité** : rien de ⛔ n'est enseigné ou testé. Le fer doux (révision #1) reprend la phrase de
  L'essentiel du manuel (fiche l. 957–958), sans calcul sur bobine à noyau.
- **Doublons frères** (sciences-exp, math, info, même slug) : les reprises des ex. 5, 7, 12 et 13 portent
  chez les frères sur d'autres grandeurs ou d'autres données (par exemple i(9 ms) à partir de i(0) = 15 mA,
  contre i_max ici). Aucune question identique ou seulement re-chiffrée. Avec les ch. 01 et 03 de la tranche,
  aucune paire au-dessus de 0,45.

## Revérification (après les corrections de l'auteur)

Seules les questions réécrites ont été relues.

- **Quiz #8 (M1)**, re-résolu à l'aveugle : I₀ = 6,0/40 = 0,15 A, d'où E_L = ½ × 0,25 × 0,15² = 2,81 mJ.
  **La clé a (2,8 mJ) est juste.** Les distracteurs donnent 6,33 mJ (I = 9,0/40), 5,63 mJ (sans le ½) et
  18,75 mJ (sans le carré). Ils sont conformes, et l'explication les décrit correctement. Le quiz ne donne plus
  la valeur de L de la révision #5. ✓
- **Défi #4 (m5)**, re-résolu à l'aveugle : e(0⁺) = R I₀ = 50 × 0,050 = +2,5 V. **La clé d est juste.** Le
  nouveau distracteur vaut +0,92 V, soit 50 × 0,050 × e⁻¹ = 0,92 V : c'est bien la valeur à t = τ. L'explication
  ne cite plus aucune valeur de L. La paire #3/#4 reste à 0,62 au tranche : elle est justifiée au point 2. ✓
- **Quiz #6 (m2)** : la bobine est notée r = 8,0 Ω. ✓
- **Pratique #4 (m1)** : le résistor est noté R₀ dans le prompt et dans l'explication, qui écrit
  I₀ = E/(R₀ + r) et la tension du résistor R₀ I₀. ✓
- **Pratique #6 (m3)** : le prompt reprend la proposition du rapport. ✓
- **Défi #6 (m4)** : le prompt rappelle W = m g h. La clé (37 %) ne change pas. ✓
- **Gates** : `content:qa --strict` donne 0 erreur. Les avertissements viennent du corpus entier et ne
  concernent pas ce chapitre. `content:tranche --chapters 02` : 0 clé strictement la plus longue, positions
  24/28/24/24 %.

**Verdict : les corrections sont conformes, le chapitre peut partir.** Seul m6 reste ouvert : citer la source de
τ = 22 ms dans la PR, sans modifier le chapitre.
