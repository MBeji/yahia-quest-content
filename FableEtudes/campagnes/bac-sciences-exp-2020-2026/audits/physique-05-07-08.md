# Audit physique B : chapitres 05, 07 et 08, 11 missions, 82 questions

**Verdict : NE PART PAS en l'état ; PEUT PARTIR avec les 11 fichiers corrigés.**
- 82 questions re-résolues, **0 clé fausse**.
- Transcriptions confrontées aux images : aucun écart de donnée.
- Fichiers dans `/tmp/claude-0/s/838869618967/scratchpad/audit-physique-b/cp/`.
- Sur une copie isolée du corpus : `content:check`, `qa:strict` et `figures:check` passent. `overflow:check` plante dans ce conteneur (limite de police déjà notée au brief) ; j'ai rendu et regardé les figures à la place.
- Rien n'est modifié dans le dépôt.

## Une action de votre côté
**07/17 (2021 contrôle ex3) passe au chapitre 08.** Sa Q5 demande la diffraction de la lumière, absente des chapitres 01 à 07 et enseignée au 08.
- Le fichier corrigé est `08-nature-ondulatoire-lumiere__10-examen-2021-controle-ex3-histoire-des-ondes.json` (`displayOrder` 10).
- **Supprimer `07-ondes-mecaniques-progressives/exercices/17-…`**, sinon doublon, et mettre `AFFECTATION-PC.md` à jour.
- `mock-exams.json` ne cite pas encore la physique : rien à y changer. Le trou au numéro 17 passe `content:check`.

## Points à trancher
- **07/16 Q8 : quatre points (0, 20, 40, 60 cm).** S est l'extrémité de la corde, donc un de ses points, et elle est bien en quadrature avance sur A. L'énoncé dit maintenant « extrémités comprises » : une seule réponse défendable (x = 70 cm est en quadrature retard).
- **07/20 Q7 : [N₁ ; 4N₁] était juste, mais trop loin du sujet.**
  - Nouvel énoncé : « de N₁ jusqu'à 100 Hz », options en hertz, clé 50 et 100 Hz. L'élève refait le vrai calcul (N = k·v₁/x_A).
  - 25 Hz, clé de Q5, n'apparaît nulle part ailleurs dans les énoncés ni les options. L'explication cite l'intervalle officiel.
  - La figure 6, qui manquait à cette question, est ajoutée.
- **07/21 Q8 : la loi en symboles est gardée.** C'est mot pour mot la réponse du corrigé officiel (trois intervalles). Un choix de diagrammes montrerait t₀, Δt et t₂, clés de Q5 à Q7. Les sept autres réponses et leur démarche concordent avec le corrigé. L'explication reprend la fin officielle (0,75 T après la reprise, y_O = −a), et OA = 1 cm, absent de l'énoncé, est rétabli.
- **05/07 : E_c(0) = 4,8·10⁻² J est confirmé** sur un agrandissement à 300 dpi (troisième graduation sur quatre ; premier zéro à π/30 s, cohérent). E_c décroît à t = 0, donc v₀ > 0 et φ = π/6 : clés justes.
- **Documents cités :** 07/22 est fidèle.
  - 07/19 ne l'était pas : phrase sur l'eau réécrite entre guillemets (Q3 à Q5), coupe non signalée (Q1), phrase arrêtée par un faux point final (Q6).
  - 2021 contrôle ex3 : coupes non distinguées des « … » du texte.
  - Tout est rétabli, coupes marquées […].
- **Courbes devenues du texte :** toutes les courbes à lire étaient déjà en figure. Trois tracés demandés au candidat étaient réduits à des phrases, et l'élève y perdait le travail sur le graphique : **07/15 Q3, 07/16 Q7, 08/09 Q6**. Chaque énoncé porte maintenant une figure avec quatre courbes numérotées, les options renvoyant au numéro (une figure placée dans une option ne s'affiche qu'à 64 px).

## Autres défauts corrigés
**MAJOR**
- 05/06 Q3 : une seule option donnait T₀ = 0,5 s, valeur imprimée dans l'énoncé ; la clé sortait sans lire la courbe.
- 05/07 Q1 : sa clé figurait dans une étape de Q2. Options refaites, la clé passe de b à c.
- 05/07 Q2, 07/15 Q4 et 07/22 Q5 : deux étapes interchangeables ; chaque étape est rattachée à la précédente.
- 07/20 figure 7 : la coupure « // » de l'axe des temps manquait, et la période (donc N) se lisait directement. Coupure rétablie.
- 07/22 Q2 : renvoyait à une définition absente de l'énoncé ; extrait ajouté.

**MINOR**
- 05/06 Q5 : tolérance portée à 0,005 kg, comme l'annonce l'énoncé.
- 05/06 Q2 : l'option « sa vitesse diminue » se défendait en valeur algébrique.
- 08/09 Q1 : une option nommait la diffraction, clé de Q8.
- 07/22 Q3 : une option reprenait la clé de Q4.
- 2021 contrôle ex3 Q1 : une option annonçait Q4.
- 07/18 : étiquette « 4,5 » masquée par « x (cm) » ; 07/21 : étiquette trop serrée.
- Options gonflées ou maladroites réécrites (07/22 Q2 et Q6, 08/09 Q4).
- `<title>` neutre ajouté aux figures.

## Laissé en l'état, à votre appréciation
08/09 Q8 et Q9 et 05/06 Q9 sont annoncées d3 mais valent plutôt d1-d2. Les baisser casserait l'ordre imprimé du sujet, puisque les questions sont triées par difficulté. J'ai gardé l'ordre du sujet, utile à l'examen blanc.
