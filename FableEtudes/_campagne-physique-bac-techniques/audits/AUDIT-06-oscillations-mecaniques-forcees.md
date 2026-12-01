# Audit — `physique-bac-techniques/06-oscillations-mecaniques-forcees` (campagne, étape 5)

Auditeur opus en contexte vierge : il n'a pas écrit ce chapitre. Méthode : `content-audit/SKILL.md`, brief
`BRIEF-AUDITEUR.md`, avec en plus les « Leçons des audits de la tranche 1 » de `BRIEF-AUTEUR.md`. Fiche :
`content/programmes-officiels/programme/bac-techniques/physique.md` § 2.6 (l. 2601–3130). Le chapitre n'a pas
été modifié.

## Bilan

| Périmètre | Questions re-résolues | BLOCKER | MAJOR | MINOR |
|---|---|---|---|---|
| quiz (10) + 4 exercices (24) + cours (8 exemples, 8 vérifie, 9 figures) + résumé | 34 / 34 | 0 | 2 | 5 |

- **Clés** : les 34 clés sont celles que donne la résolution à l'aveugle, faite avant de lire les clés. Les
  scripts sont hors dépôt (`scratchpad/audit-06/fig.py`, `inst.py`). Tolérances numériques : toutes
  correctes. Les nombres des exemples, des vérifie et des explications ont tous été recalculés. Ils sont
  justes : X_m = 1,81 cm et φ = −0,78 rad à 1,0 Hz, φ = −2,13 rad à 1,5 Hz, N_r = 1,252 Hz, tableau
  1,17 / 2,17 / 3,17 / 3,26 / 3,17 / 1,94 / 0,66 cm, h₀ = 1,14 kg/s, 8,1 cm et 1,70 cm aux pics, 0,71 et
  0,23 cm pour h = 1,40 kg/s, Δφ = +1,02 rad, P = 2,32 et 8,45 mW, RLC 50,3 et 50,1 Hz, v_c = 7,2 m/s,
  270 tr/min.
- **Instants de l'étape « loi fondamentale »** : les deux états (x_B, x, v) = (+0,59 cm ; −0,41 cm ;
  +0,0975 m/s) et (+0,95 ; +0,58 ; +0,094) sont de vrais états du régime permanent à N = 1,0 Hz
  (h = 0,50 kg/s, X_Bm = 1 cm). L'écart est inférieur à 0,2 %.
- **Figures** : les 9 SVG ont été vérifiés point par point (polylignes converties en grandeurs avec les
  graduations). Écart maximal : 0,016 cm sur x(t), X_m(N) et les trois courbes d'amortissement, et 0,1 % sur
  les courbes relatives X_m et V_m. Les maxima (1,252 / 1,278 / 1,153 / 0,914 Hz) et N₀ = 1,283 Hz sont bien
  placés. Le Fresnel « à l'échelle » est vraiment à l'échelle : kX_m fait 135,7 px à −44,6° (soit
  −0,778 rad), et hωX_m (52,5 px) et mω²X_m (82,4 px) sont dans le rapport attendu, perpendiculaire et
  opposé. La somme tombe sur F_m (74,8 px) sur l'axe. Le schéma des forces est cohérent : x = −0,41 cm,
  x_B = +0,59 cm, compression de 1,0 cm, à la même échelle de 24 px/cm. La figure de la révision n°4 trace
  x_B = 1,0 sin 4πt et x = 1,8 sin(4πt − 2π/5) : Δt = 0,10 s et φ = −1,26 rad.
- **Gates** : `content:qa` donne 0 erreur. Il y a 1 avertissement de matière (« un seul domaine »), sans
  lien avec ce chapitre. `content:tranche --chapters 06` : clé strictement la plus longue 0/19, positions
  21/26/32/21 %, 0 paire proche, 0 candidat gabarit.
- **Hors-programme (⛔)** : rien n'est enseigné ou testé hors programme. Il n'y a pas de régime transitoire,
  de facteur de qualité, de nombres complexes ni d'équation en v dans le cours. La résonance de charge est
  présentée comme « établie par l'analogie seulement », ce qui est conforme (« résultat admis »). Les
  tableaux des ex. 4 et 8 du manuel (quiz n°7, pratique n°4) sont bien dans la fiche.
- **Verdict** : **le chapitre peut partir après correction des 2 MAJOR.** Ce sont des réécritures locales,
  et une seule question est à remplacer. Aucune autre clé ne change. Les MINOR sont recommandés mais ne
  bloquent pas.

## Les points demandés

1. **Signes de φ** : justes partout. La définition donne sin φ = −hωX_m/F_m < 0. La propriété donne les
   trois intervalles ]−π/2 ; 0[, −π/2 et ]−π ; −π/2[, conformes à la p.160. Le piège sur l'arctangente
   (1,01 − π = −2,13 rad) est juste, ainsi que le défi n°4 (−2,27 rad), le quiz n°5 et le quiz n°6
   (−π/4). La figure des trois cas a les bons arcs : −35°, −90° et −145°, tracés sous l'axe.
2. **X_m** : X_m = F_m/√(h²ω² + (k − mω²)²) est juste (Pythagore sur la construction de Fresnel). Les cas
   limites sont justes : F_m/k aux basses fréquences, 0 et −π aux hautes, F_m/|k − mω²| pour h = 0.
3. **N_r par la dérivée** : la dérivation dD/dω = 2h²ω − 4mω(k − mω²) est juste. Le piège « h²/(2m²) au
   lieu de h²/(8π²m²) » est juste.
4. **h₀ = mω₀√2** : **oui, il est dans la fiche**, à deux endroits. Il apparaît dans *L'essentiel* (p.164) :
   « Lorsque h dépasse la valeur limite h₀ = mω₀√2, la résonance devient impossible ». Il apparaît aussi en
   question encadrée (p.161) : « Montrer que la résonance d'élongation devient impossible pour h > h₀ ». La
   fiche range h₀ en ✅ « limite h₀ = mω₀√2 (question) » et range sa démonstration en ⛔ (« laissée en
   question »). Le cours n'en donne pas de démonstration en règle. Il en donne une justification d'une
   ligne (« ce maximum n'existe que si ω_r² est positif »), qui n'est autre que la réponse à la question
   du manuel. Elle se tire directement de la formule établie juste avant. Je la tolère, voir m5. Aucune
   question ne fait refaire cette démonstration : le défi n°2 donne h₀, et le quiz n°8 en fait seulement
   lire la conséquence.
5. **Coquilles du manuel corrigées** :
   - **cos φ = (k − mω²)·X_m/F_m** : la correction est juste (le X_m manque p.160). Elle est accompagnée,
     à juste titre, de sin φ = −hωX_m/F_m, qui lève l'ambiguïté du quadrant.
   - **Tableau du § 5** : il est juste ligne à ligne. Pour l'impédance électrique et l'impédance mécanique,
     tan(φ_i − φ_u) = (1/Cω − Lω)/R et tan(φ_v − φ_F) = (k/ω − mω)/h. Pour Q_m et X_m,
     tan(φ_q − φ_u) = Rω/(Lω² − 1/C) et tan(φ_x − φ_F) = hω/(mω² − k). Les deux formules de N_r sont
     justes. La coquille « Résonance de charge » côté mécanique est bien corrigée en « Résonance
     d'élongation ».
   - **φ_F = φ_x + π/2 = 2π/3** : ce calcul se trouve en **boss n°5** (et non en défi n°6). Il est juste : à
     la résonance de vitesse, v est en phase avec F et x est en retard de π/2. La réponse douteuse du
     manuel (ex. 6, « φ_F = 0 ») n'est pas reprise.

## MAJOR

### M1 — cours (définition de la notion « influence de l'amortissement ») et `resume.md` (puce Amortissement) : le « régime linéaire » est assimilé à h ≥ h₀ et décrit d'une façon que l'exemple contredit

- **Problème** : la définition dit : « Pour h ≥ h₀, il n'y a plus de pic : l'amplitude, très petite, dépend
  peu de N, et le régime forcé est dit linéaire ». Le résumé dit la même chose : « pour h ≥ h₀ … d'amplitude
  très petite mais non nulle, est dit linéaire ».
  - L'exemple de la même notion (étape 4) dit le contraire. Pour h = 1,40 kg/s, qui est supérieur à h₀,
    X_m **décroît de 1,0 à 0,23 cm**, soit un rapport de 4 : l'amplitude n'est donc ni « très petite » ni
    « peu dépendante de N ».
  - Le cours lui-même dit qu'aux basses fréquences X_m tend vers F_m/k **quel que soit h**. Une amplitude
    « très petite » à toute fréquence est donc impossible juste au-dessus de h₀.
  - Le manuel (p.157) définit le régime linéaire **qualitativement** : « amortissement très important …
    amplitude très petite, pratiquement indépendante de N ». Il ne l'assimile nulle part au seuil h₀.
    Cette assimilation est une inférence de l'auteur, présentée comme une définition.
- **Correction (cours, définition)** : remplacer la dernière phrase par :
  « Pour h ≥ h₀, il n'y a plus de pic : X_m décroît dès N = 0. Pour un amortissement très important, le
  pendule ne répond plus que par des oscillations de faible amplitude, qui varient peu au voisinage de N₀ :
  ce régime forcé, sans résonance, est dit **linéaire**. »
- **Correction (résumé, puce Amortissement)** : « … ; pour h ≥ h₀, il n'y a plus de pic (X_m décroît dès
  N = 0) ; avec un amortissement très important, l'amplitude, faible mais non nulle, varie peu avec N : le
  régime forcé est dit linéaire. »
- Le `retenir` (« pour h ≥ h₀, il n'y a plus de résonance (régime linéaire) ») peut rester, à condition
  d'écrire « (vers le régime linéaire) ». Le quiz n°8 reste juste (clé « décroît dès N = 0 »).

### M2 — `02-boss.json` n°3 : question re-chiffrée de deux chapitres frères

- **Problème** : la question est « m, N₀, N_r donnés → h = √(8π²m²(N₀² − N_r²)) ». C'est exactement le
  calcul de `physique-bac-sciences-exp/06…/02-boss.json` n°4 (N_r lue sur une figure, h = 3,0 kg/s) et de
  `physique-bac-math/06…/02-boss.json` n°4 (N_r lue dans un tableau, h = 1,6 kg/s). La version de ce
  chapitre en est la forme la plus simple, sans lecture. Un élève qui suit plusieurs parcours rencontre trois
  fois la même tâche. Cette question est donc un doublon re-chiffré, classé MAJOR.
- **Correction (remplacement, ⭐⭐⭐, numeric)** : « Un pendule de masse m = 0,250 kg a pour fréquence propre
  N₀ = 2,00 Hz ; avec la voile actuelle, sa résonance d'élongation est relevée à N_r = 1,90 Hz. On agrandit
  la voile, ce qui multiplie le coefficient de frottement h par un facteur n. Quelle est la plus grande
  valeur de n pour laquelle la résonance d'élongation existe encore ? »
  - answerKey : `{"value": 3.20, "tolerance": 0.05, "unit": "sans unité"}`.
  - Explication : « h² = 8π²m²(N₀² − N_r²) et h₀² = 2m²ω₀² = 8π²m²N₀², donc (h₀/h)² = N₀²/(N₀² − N_r²) =
    4,00 / 0,39 = 10,3 et n = h₀/h = 3,20 ✓ (h = 1,39 kg/s, h₀ = 4,44 kg/s). Au-delà, ω_r² deviendrait
    négatif : plus de maximum. »
  - Cette question mobilise N_r et h₀ ensemble. Aucun chapitre frère ne la pose.

## MINOR

- **m1 — `02-boss.json` n°2** : la question demande « X_m = F_m/(h·ω₀) », c'est-à-dire un résultat **écrit
  tel quel** dans le cours, à l'étape 5 de l'exemple « Établir N_r » et à l'étape 2 de l'exemple « résonance
  de vitesse ». La leçon n°2 de la tranche 1 l'interdit pour un boss. Correction : en faire une question
  propre au bac Techniques, en remplaçant l'énoncé par « … excité à ω₀ par un excentrique d'amplitude X_Bm.
  Que vaut le rapport X_m/X_Bm ? ». Options : `k/(h·ω₀)` (clé), `h·ω₀/k`, `k/h`, `1`. Explication :
  « F_m = k·X_Bm et X_m = F_m/(hω₀), donc X_m/X_Bm = k/(hω₀) ✓ ; 1 est la limite des basses fréquences ;
  hω₀/k est l'inverse ; k/h n'a pas la dimension d'un nombre. »
- **m2 — `02-boss.json` n°6** : l'énoncé parle d'« accélération angulaire constante ». La cinématique de
  rotation n'est pas dans la fiche (aucune occurrence). Correction : « … passe du repos à 900 tr/min en 18 s,
  sa fréquence de rotation croissant proportionnellement au temps. » L'explication dit déjà cela, et la clé
  reste 4,93 s.
- **m3 — `03-revision.json` n°6** : c'est le 4ᵉ item du chapitre sur la machine à laver (après le vérifie du
  cours, le quiz n°2 et le boss n°6). C'est aussi l'**inverse exact du vérifie** : (m, k) → tr/min dans le
  vérifie, (m, tr/min) → k ici. Correction : changer de support, par exemple « Une machine-outil de 18 kg,
  posée sur des plots élastiques, vibre le plus fort lorsque son moteur tourne à 300 tr/min. Calculer la
  raideur équivalente des plots, en kN/m. » La clé reste 17,77, et la fin de l'explication est inchangée.
- **m4 — cours, propriété de la notion 8** : « recherchée dans la caisse d'un instrument à cordes
  (**résonance aiguë**) ». Le qualificatif n'est pas dans la fiche (§ 7 Acoustique : « caisses … en
  résonance »), et il est discutable : une caisse doit renforcer toutes les notes. Correction : supprimer
  « (résonance aiguë) ».
- **m5 — cours, définition de la résonance d'élongation (justification de h₀)** : elle est tolérée (voir le
  point 4). Si l'auteur veut coller à la fiche (« démonstration … laissée en question »), il peut ajouter
  « — c'est la question que pose le manuel ». Aucune autre modification n'est requise.
- **m6 — `quiz.json` n°2, explication** : la dernière phrase est confuse : « Un ensemble ne peut pas exciter
  ses propres ressorts, qui le transmettent. » La remplacer par : « Le tambour et le panier ne peuvent pas
  être ensemble l'excitateur : le panier est mis en mouvement, il ne fournit pas l'énergie. »

## Examinés, non retenus

- **Pratique n°5** (x_B, x, v → a) : elle ressemble à `physique-bac-math/06` boss n°1 (F, x, v → a). Elle s'en
  distingue par le calcul T = −k(x − x_B), propre à ce manuel. Ce n'est pas un doublon.
- **Boss n°1 (multi)** : il recoupe en partie les items de `physique-bac-math/06` défi n°4 (x en retard, X_m
  non maximale en N₀). La formulation est différente et la question n'a pas de données chiffrées. Accepté.
- **Quiz n°7 et pratique n°4** : ils reprennent les tableaux des ex. 8 et 4 du manuel. C'est conforme à la
  fiche, et ces tableaux n'apparaissent pas dans les chapitres frères.
- **Doublons dans la tranche** (ch. 04 et 05) : aucune question identique.
- **Rendu** : aucun `> -`, aucun `>` seul. Le gras est apparié, et les tableaux sont précédés d'une ligne
  vide. Le cours a 8 notions, comme annoncé. Aucune explication ne cite une option par sa lettre.

## Revérification (après corrections de l'auteur)

J'ai re-résolu à l'aveugle les questions modifiées. Je n'ai pas touché au chapitre.

- **Boss n°2** : la clé `d` = k/(h·ω₀) est juste, puisque F_m = k·X_Bm et X_m = F_m/(hω₀). Les distracteurs
  sont sains. k/(hω₀²) a bien la dimension d'un temps, comme le dit l'explication.
- **Boss n°3** : (h₀/h)² = N₀²/(N₀² − N_r²) = 4,00/0,39 = 10,26, donc n = 3,20. La clé 3,20 ± 0,05 est
  juste, et h = 1,39 kg/s et h₀ = 4,44 kg/s concordent. Ce n'est plus un doublon de sciences-exp/06 ni de
  math/06.
- **Boss n°6** : N₀ = 4,11 Hz, soit 246,6 tr/min, d'où t = 4,93 s. La clé est juste et le texte ne parle
  plus d'accélération angulaire.
- **Révision n°6** : k = 18 × (10π)² = 17,77 kN/m. La clé est juste et le support (machine-outil sur
  plots) est nouveau.
- **M1** : la définition, le `retenir` et le résumé sont corrigés et conformes à la fiche. **Il reste un
  point (MINOR r1)** : l'exemple de la même notion, étape 4 (`cours.md` l. 241), se termine encore par
  « … X_m décroît de 1,0 cm (N = 0) à 0,23 cm (N = 2,5 Hz) : c'est le régime linéaire ». Cela contredit la
  nouvelle définition (« varient peu »). Remplacer « : c'est le régime linéaire. » par « : il n'y a plus de
  résonance ; le régime linéaire n'apparaît que pour un amortissement bien plus important. »
- **m4 et m6** : appliqués comme demandé.

**Verdict** : les 2 MAJOR sont levés et les MINOR sont appliqués. Seul reste r1, une phrase dans
l'exemple, qui ne bloque pas. **La tranche peut partir.**
