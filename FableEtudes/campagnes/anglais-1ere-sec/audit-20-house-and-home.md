# Audit à l'aveugle — `english-1ere-sec/20-house-and-home`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Leçon 20 « House and home », pp. 74-78.

Source de vérité : `content/programmes-officiels/programme/1ere-sec/anglais.md`, leçon 20, Grammar
summary (rubriques 10 et 20), Vocabulaire officiel L20, Bornes de scope, Incertitudes.

## Constats (au fil de l'eau)

### Re-résolution à l'aveugle

23 questions re-résolues (quiz 5 + pratique 6 + boss 6 + révision 6), énoncé et options lus avant
`correctOption`. Mes 23 réponses coïncident avec les clés : **0 clé fausse, 0 item à deux options
défendables**. `content:tranche` (avant corrections) : clé strictement la plus longue 0/23, strictement
la plus courte 0/23 (mesure maison), 0 paire proche, 0 candidat gabarit.

### BLOCKER

Aucun.

### MAJOR

1. **Vote terme à terme — la clé est l'option majoritaire à chaque composante (motif de chapitre,
   9 items).** Les items « choisir la phrase juste » sont construits avec une clé à 2-3 composantes et
   trois distracteurs qui changent chacun UNE composante : un élève qui compte les termes communs
   retrouve la clé sans la notion. Items touchés :
   - `quiz.json` — « A technician repaired our neighbours' heater. Which sentence says that? » (had ×2,
     repaired ×3 → clé).
   - `01-pratique.json` — « Which sentence turns the note "husband qualified: no need for builders"… »
     (was ×3, so ×3, did not need ×2).
   - `02-boss.json` — « The Thorleys employed an electrician, but they decorated the house with no
     help… » (had…done ×2, themselves ×2) ; « A classmate asks about the roof… » (question
     « tile…themselves » ×2, « No, they didn't » ×2, « had it tiled » ×2) ; « A teacher asks a group
     of pupils… » (yourselves ×3, have it painted ×2) ; « Which sentence uses the Morisseys' notes… »
     (took ×3, 11 weeks ×3, own ×3).
   - `03-revision.json` — « A mechanic repairs Mr Gharbi's car every year… » (has ×2, repaired ×3) ;
     « Which list gives exactly the workers the Thorleys employed? » (bricklayers ×3, roof tilers ×3,
     electrician ×3) ; « Which line turns the notes "Paul and Lorraine…" » (got/built ×3,
     themselves ×2).
   - (« Complete the question: "___ you ___ your hair cut every month?" » : vote à égalité Do/have vs
     Do/had — pas de fuite, non modifié.)

   **Correction** : plan 2 × 2 (deux axes, une option à deux erreurs, laissée muette) ou option
   remplacée pour que le vote désigne un distracteur ou finisse à égalité ; mêmes identifiants de
   clé ; explications réécrites option par option, par leur texte.
   - quiz heater : b → « Our neighbours have their heater repair. » (le vote désigne désormais c).
   - pratique Paul : d → « Paul is qualified, because they do not need any builders. » (temps ×
     lien logique ; étiquette retirée de d, muette).
   - boss électricien : d → « They did the electrical work theirselves, but they had the house
     decorated. » (répartition des tâches × forme ; muette).
   - boss toit : d → « Did they have the roof tiled? Yes, they did: they tiled it themselves. » (le
     vote désigne a/d).
   - boss classe : c → « …yourself, or did you have it painting? » (yourselves/yourself × painted/
     painting ; muette ; la clé n'est plus la plus longue grâce à « painting »).
   - boss Morisseys : a → « The building takes 11 weeks, and now they owned… » (took/takes ×
     own/owned) ; énoncé réduit à « with the right tenses » (l'axe « 11 days » disparaît).
   - révision Gharbi : a → « He have his car repair every year. » (muette, étiquette
     `s-oublie-3e-personne` retirée ; vote b/d à égalité).
   - révision liste : a → « bricklayers, a plasterer, a plumber and a decorator », d → « …a plumber and
     a decorator » (vote c/d à égalité ; clé ni la plus longue ni la plus courte).
   - révision Paul et Lorraine : d → « Paul and Lorraine get a bank loan and build the house
     theirselves. » (temps × réfléchi ; muette).

   **Corrigé et revérifié** : les 9 items re-résolus à l'aveugle après réécriture → clé unique, égale
   à `correctOption` ; vote terme à terme recompté (égalité ou distracteur) ; longueurs remesurées
   (aucune clé strictement la plus longue ni la plus courte).

### MINOR

2. **`02-boss.json` — « According to the text, where did the money for the plot come from? »** —
   l'explication n'écartait pas la moitié « Dammi's building firm » du distracteur. Correction : phrase
   ajoutée (« The building firm is only where Dammi works… »). **Corrigé.**
3. **`cours.md`, § mots de la maison, exemple « a view »** — « a house from which you see far » :
   anglais peu idiomatique. Correction : « from which you can see a long way ». **Corrigé.**
4. **`cours.md`, § Thorleys, `::: verifie` « slowly or quickly »** — « quickly » est une appréciation
   (cinq mois) plus qu'un fait du texte ; l'explication s'appuie bien sur le détail de temps. Laissé.
5. **`cours.md`, notes des Morisseys** — la liste « in short » omet le cabinet de toilette (fiche :
   « un cabinet de toilette ») ; annoncée comme résumé, sans incidence sur les items. Laissé.

### Contrôles non bloquants (rien à signaler)

- Cours : 7 sections-notions (≤ 8), patron T1→retenir respecté dans chacune (`content:tranche` :
  0 en recul), tableaux / exemples / pièges / mur des pièges / résumé cohérents ; anglais correct ;
  pas de `> - `, pas de `>` seul, gras sur une ligne ; renvois inter-leçons vérifiés (L14 Old Covell et
  *to have it mended*, L17 *lift*, L2 present perfect).
- Fidélité à la fiche : liste des 16 mots, intrus, plan de la maison, 4 corps de métier, prêt bancaire
  + vente de la maison, fondations 1999, cinq mois, citation de Mrs Thorley, Activity 2.10 (plumber au
  dictionnaire), notes des Morisseys (11 semaines), pp. 74-78, Grammar summary rubriques 10 et 20 :
  conformes. Aucune borne EXCLU franchie ; la coquille « Theorleys » de la fiche n'est pas reprise.
- Doublons : aucun avec 01-21 (le seul voisin, L14 « In which sentence did the speaker do the work? »
  et « Mrs Ben Ali had her kitchen painted », porte d'autres phrases et une autre tâche).
- Aucune explication ne cite une option par son rang ; aucune question ne rejoue un `::: verifie`.

## Contrôles relancés (après corrections)

- `content:check` : ✓ (english-1ere-sec 21 chapitres, 378 questions).
- `content:qa:strict --subject english-1ere-sec` : ✓ aucune clé suspecte.
- `content:figures:check` : ✓.
- `content:tranche --changed --fresh --strict-lessons` : ✓ clé strictement la plus longue 0/181,
  0 paire proche, patron de notion 0 en recul.
- `npx prettier --check` (chemin absolu du chapitre) : ✓.

## Verdict

**Conforme après corrections** — 0 BLOCKER, 1 MAJOR (motif sur 9 items, corrigé), 4 MINOR (2 corrigés,
2 laissés). Rien à trancher par le propriétaire.
