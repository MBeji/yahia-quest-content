# Audit à l'aveugle — `english-1ere-sec/18-will-you-surf-on-the-internet`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon 18 (p. 67–70), Grammar summary rubrique 18,
vocabulaire officiel L18.

## Re-résolution à l'aveugle

23 questions re-résolues sans regarder la clé (quiz 5, pratique 6, boss 6, révision 6) : **0 clé fausse,
0 double réponse**. Le matching (4 appareils ↔ 4 phrases du manuel) est une bijection univoque, chaque
phrase de droite reste plausible pour deux appareils (scanner/printer, keyboard/central unit). La
`short_answer` (« was not able to ») : la contraction « wasn't able to » est dérivée au build
(`EN_CONTRACTIONS`, règle « n't » ↔ « not »), « couldn't » est exclu par la consigne (« with be able
to »), les deux erreurs attendues sont taguées ; l'explication ne contient pas la réponse littérale.

Mesures : clé strictement la plus longue 0/21, positions de clé 19/29/29/24 %, 0 paire proche, 0 doublon
avec les autres chapitres de la matière (recherche sur able to / used for / tell me / not sure that).

## Constats

### MAJOR

1. **`exercices/03-revision.json` — « The report says pupils will use chatrooms. What is a chatroom? »**
   Le distracteur « a machine that is used for getting photos or documents on paper » est absurde
   (un _room_ défini comme une machine, c'est la définition du printer) : éliminé à vue, il ne teste rien.
   Correction : remplacé par « a message that you send to one teacher who is on line to ask a question »
   (confusion chatroom / email, que le rapport associe), explication mise à jour.
   **Corrigé et revérifié** (re-résolue à l'aveugle : seule la clé « a place on the Internet where
   people write to each other at the same time » convient ; la clé n'est pas la plus longue).

### MINOR

2. **`quiz.json` — « The lesson gives three requests, from the most direct to the most polite… »**
   Le manuel donne les trois formules sans les classer ; le classement est celui du cours de l'app.
   « The lesson » pouvait l'attribuer au manuel. Correction : « This chapter ranks three requests… ».
   **Corrigé et revérifié** (clé inchangée : « an adult you have never met »).
3. **`cours.md` — section « It's used for + -ing », `::: verifie`.** Le contrôle (loudspeakers / listen
   to music) rejouait mot pour mot la dernière ligne du tableau juste au-dessus : rien à produire.
   Correction : jumeau neuf (« computers … are used for sending emails to teachers »), sans recouper la
   question de pratique sur « The keys of a keyboard \_\_\_ used for ».
   **Corrigé et revérifié.**
4. **`cours.md` — tableau des requêtes, colonne « Who you say it to ».** Le public par formule est une
   inférence de l'app (le manuel fait employer les trois formules en pair work). Correction : en-tête
   adouci en « Who it suits best ». **Corrigé.**
5. **`exercices/01-pratique.json` — « The report says that children will be encouraged to fit what
   they study to their own needs… »** Le mot « needs » de l'énoncé n'est repris que par la clé. Laissé :
   la clé est l'énoncé officiel du manuel (« study only what he needs ») et l'énoncé reprend la ligne
   du rapport ; le repérage lexical est précisément la compétence que l'activité 2 entraîne. Le
   reformuler trahirait l'un ou l'autre.
6. **`quiz.json` — même question des requêtes.** Les trois distracteurs (petit frère, meilleur ami,
   voisin de classe) relèvent de la même catégorie « personne connue » ; acceptable en d1, laissé.
7. **`exercices/01-pratique.json` — « Which request is correct? »** Le distracteur « Will you tell me
   the printer where is? » est peu plausible ; il encode toutefois un ordre des mots fautif. Laissé.

## Cours et résumé

- 7 notions + mur des pièges (≤ 8). Patron de notion respecté dans chaque section (ancrage + question,
  représentation, exemple raisonné, piège, règle avec cas limite, contrôle replié, à-retenir).
- Exemples, pièges et contrôles re-dérivés : tous justes. Renvois aux leçons 3, 6, 11, 14, 16 vérifiés
  dans les chapitres concernés.
- Rendu Markdown : pas de `> - `, pas de `>` seul, pas de gras coupé, lignes vides avant `:::`.
- `resume.md` miroir du cours, une puce par section, rien d'inventé.

## Fidélité à la fiche

- Six phrases du manuel citées exactement ; loudspeakers signalés « no sentence in the book ».
- Rapport et lettre de John Brown conformes au résumé de la fiche ; énoncés vrai/faux du manuel repris.
- Encadré be able to (was/were · am/is/are · will be) et indices du futur (shop, work at home, drive)
  conformes. Fonctions « making requests ; expressing certainty/doubt » couvertes.
- `manuel.pages` 67-70 et `sources[]` justes. Rien d'EXCLU (pas d'audio inventé).

## Contrôles relancés (depuis `/home/user/engine`)

- `content:check` : ✓ (136 matières validées)
- `content:qa:strict -- --subject english-1ere-sec` : ✓ aucune clé suspecte
- `content:figures:check` : ✓
- `content:tranche -- --changed --fresh --strict-lessons` : ✓ (0 % clé la plus longue, patron de notion
  0 en recul)
- `prettier --check` sur le chapitre : ✓

## Bilan

| Questions re-résolues | Clés fausses | BLOCKER | MAJOR | MINOR (trouvés / corrigés) |
| --------------------- | ------------ | ------- | ----- | -------------------------- |
| 23                    | 0            | 0       | 1 / 1 | 6 / 3                      |

**Verdict : conforme après corrections.**
