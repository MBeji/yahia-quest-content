**Verdict : le chapitre NE PART PAS tel quel ; il PEUT PARTIR avec mes fichiers.**
Ils sont dans `/tmp/claude-0/s/838869618967/scratchpad/audit-svt-red/cp/` : `chapter.json`, `cours.md`, `resume.md`, `quiz.json`, `exercices/01` à `04`. Rien n'a été modifié dans le dépôt.

J'ai re-résolu les 30 questions des exercices et du quiz, les 7 copies modèles et les 7 « à toi » : **aucune clé fausse**, mais une option contestable (défi, question du neurone M). La ligne du manifeste est bonne.

**Contrôles**
- **Validation** : sur une copie temporaire du corpus avec mes fichiers, `content:check`, `content:qa:strict` (0 erreur, rien sur le chapitre 16), `content:figures:check` et prettier passent.
- **Non passés** : `content:overflow:check` a planté (code d'erreur Node, je n'en ai pas cherché la cause). J'ai regardé à l'œil les 4 figures et les 3 tableaux à 358 px de large, avec un CSS approché et non dans l'application. Rien n'est coupé, le tableau de croisement tient. `content:tranche` n'a pas été lancé.
- **Croisements, par script** : 2023 P donne 650/150/100/100 et 40 cM. Pour 2020 P, la F₂ prévue est la même avec liaison totale ou partielle (r = 0, 1/5 et 1/2 testés).
- **Arbres, par script** : en 2023 C, les quatre hypothèses sont possibles ; en 2024 C, seule « dominant sur X » est rejetée. Les deux dessins sont conformes aux sujets.
- **Courbes, face aux images** :
  - réflexe : 10→30→≈ 10 et 7→≈ 1,5→≈ 7 ;
  - anticorps 2025 C : S₁ ≈ 60 UA vers J10,5, S₂ sous 10 UA ;
  - coopération 2021 P : 0, ≈ 1 et ≈ 10 UA à J14.

**Décisions demandées**
- **Items de QCM officiels : remplacés** (BLOCKER, ils donnaient la clé de quatre questions des exercices 13, 15 et 17). Les remplaçants sont antérieurs à 2020 et absents des missions du portail sous cet énoncé. Je les ai vérifiés sur les PDF d'origine, dont l'empreinte est identique à celle des transcriptions :
  - copie modèle : 2017 C, item 4 → a, b ;
  - copie fautive : 2011 P, item 3 → a ;
  - « à toi » : 2009 C, item 4 → b, et item 7 → b, c.
  - `sources[]` est complété.
  - Le même fait que 2009 C, item 4 (marqueurs des hématies) est aussi interrogé au chapitre 12, dans un item de 2010.
- **Culture d de 2024 P : c'est bien la restriction par le CMH.** Aucune membrane n'y est dessinée ; les lymphocytes sont à l'écart parce qu'ils ne reconnaissent pas les cellules de S₅. Le cours et la copie le disent maintenant.

**Défauts corrigés dans `cours.md`**
- **MAJOR** :
  - Croisement : les effectifs tombaient sans l'addition des cases, pourtant dans sa propre méthode.
  - Arbre 2023 C : des génotypes manquaient (I₁, II₁, II₂, III₂ selon l'hypothèse).
  - Arbre 2024 C : même défaut (I₁, II₂, II₃, II₄, III₂, III₃).
  - « À toi » anticorps : S₂ n'avait aucune valeur, alors que la méthode exige des chiffres.
  - « À toi » coopération : ni l'irradiation et la thymectomie, ni la comparaison à S₃ n'étaient exploitées.
- **MINOR** :
  - Sarcomère : il manquait la fin de la stimulation et la reprise du cycle.
  - VIH : il manquait le récepteur CD4.
  - Expériences en tableau : la culture a était dite « avec contact » avant la preuve.
  - Schéma testiculaire : le texte ne correspondait pas au dessin de la testostérone, et la phrase omettait la LH.
  - Anticorps : « (constante ici) » devient une vraie légende « partie constante », et un trait mal placé est corrigé.

**Exercices**
- **Clés** : les bonnes réponses des QCM sont désormais réparties 3 en b, 5 en c et 5 en d ; les remises en ordre ne suivent plus a-b-c-d-e.
- **Défi, neurone M** : « deux messages de N1 donneraient forcément un potentiel d'action » était défendable (−70 + 24 = −46 mV, au-dessus du seuil). Option remplacée.
- **Deux questions du défi rejouaient des missions publiées**, je les ai réécrites :
  - sérum et lymphocytes (2024 P, exercice 3) → localiser l'action d'une substance entre nerf et muscle ;
  - virus et CMH (2021 P, exercice 3) → prouver l'action directe de l'inhibine sur l'hypophyse.
- **Boss, test-cross** : il doublonnait le quiz. Il demande maintenant le génotype de la femelle (Ab//aB) et la distance.
- **Questions à choix multiples** : distracteurs absurdes remplacés (« nom du savant », « nom du laboratoire »), consigne « éléments indispensables », nombre de bonnes réponses varié.
- **Boss, trois cultures** : « LT8 sensibilisés » devient « LTc ».

**À savoir** : les sections 2 à 7 citent des exercices de 2020 à 2026 qui sont aussi des missions des chapitres 1 à 15. C'est le principe du chapitre selon la consigne ; je n'y ai pas touché.
