# Audit à l'aveugle — 13-espece-lignee-caractere-hereditaire (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (1 BLOCKER, 5 MAJOR, 12 MINOR). Toutes les corrections sont prêtes à appliquer.

- Questions re-résolues avant lecture de la clé : **29 / 29** (5 quiz, 6 pratique, 6 boss, 6 révision, 6 défi). **Clés fausses : 0.**
- `verifier-chapitre.sh 13` : check, qa, figures, patron à 0 ; clé strictement la plus longue 0/20 ; paires proches 0. (Un premier passage donnait qa=1 ; disparu à deux relances, sans que le détail ait été relevé : relancer avant la PR.)
- 10 figures rendues et regardées (`/tmp/claude-0/s/213134801821/scratchpad/svt/audit-13/`) : aucun texte ne déborde ; deux retouches (m1).
- Longueurs des options proposées mesurées : la clé n'y est jamais strictement la plus longue. **[clé]** marque la bonne réponse ; les lettres de clé actuelles sont gardées.

## BLOCKER

**B1. `cours.md`, section « Trois types de caractères », bloc `::: methode` : la règle donne la mauvaise réponse.** « Cherche le plus petit groupe où il est partagé » : un caractère de tous les chiens est aussi partagé par tous les sloughis ; la règle le classe donc en caractère de lignée.
→ « Pour classer un caractère, cherche le **plus grand** groupe dont tous les membres le portent : toute l'espèce (caractère spécifique), toute la lignée seulement (caractère de lignée), un seul individu (caractère individuel). »

## MAJOR

**M1. `cours.md`, section 1, `::: propriete` : interfécondité posée en absolu, et démentie par les exemples de la section 2.** Des espèces voisines donnent parfois des hybrides fertiles, justement chez les Citrus et les chênes. Il faut « en général ».
→ « L'interfécondité est le critère **déterminant**. La ressemblance aide, mais deux individus très ressemblants peuvent appartenir à deux espèces. **En général**, deux espèces différentes ne sont pas interfécondes ; si elles sont très proches, elles peuvent donner des hybrides, le plus souvent stériles. Ce critère ne s'applique qu'aux êtres vivants à reproduction sexuée. »
(La dernière phrase évite une contradiction avec les bactéries de la section 7 ; facultative.) La définition, le piège et le `::: retenir` restent. Aucune clé n'est touchée : boss q1 et défi q1 opposent stérile à fertile.

**M2. `cours.md`, section 2, `::: verifie` « Chêne liège et chêne vert » : question mal formée et raisonnement contraire à la leçon.** On y déduit le genre du nom courant « chêne », alors que la section dit de ne pas s'y fier ; le nom latin du chêne vert n'est donné nulle part.
→ Question : « Le chêne liège se nomme Quercus suber et le chêne vert Quercus ilex. Sont-ils du même genre ? De la même espèce ? »
→ Réponse : « Même genre, car le premier mot, Quercus, est commun. Deux espèces, car les seconds mots, suber et ilex, diffèrent. »

**M3. `exercices/01-pratique.json` q5 rejoue l'exemple résolu « Lire le tableau »** (drosophile, ailes longues ou vestigiales, même réponse).
→ Énoncé : « Chez le lapin, les poils sont courts, ou longs comme chez l'angora. » Dans cette phrase, qu'est-ce qui est le caractère ?
 a **[clé]** « La longueur des poils » · b « Les poils courts du lapin » · c « Les poils longs de l'angora » · d « L'espèce lapin ». Étiquettes inchangées.
→ Explication : « Le caractère est ce qui varie : la longueur des poils. « Courts » et « longs » sont ses deux phénotypes. »

**M4. `exercices/01-pratique.json` q3 : le seul leurre s'élimine à la lecture.** L'énoncé demande des « ressemblances » ; quatre options commencent par « Les ressemblances », la cinquième dit « Le voisinage ». Il suffit de cocher les quatre semblables.
→ Énoncé : « Pour réunir des individus dans une même espèce, on compare plusieurs éléments. Coche-les. »
 a « La forme de leur corps » · b « Les molécules qui les constituent » · c « Leurs chromosomes » · d « Leur comportement » · e « Le lieu où ils vivent » · f (nouvelle) « Leur nombre dans ce lieu ». Clé inchangée : a, b, c, d.
→ Explication : « Le critère de ressemblance est morphologique, biochimique, chromosomique et comportemental. Le lieu de vie et le nombre d'individus n'en font pas partie : des espèces très différentes partagent un même milieu. »

**M5. `exercices/03-revision.json` q5 : rappel du cours, leurres absurdes.** « Identique chez tous les habitants d'un même pays » et « par une analyse de sang » s'écartent au bon sens. « Ne suffit-elle pas à découper l'espèce » laisse aussi entendre qu'un autre critère y suffirait. L'argument du manuel se teste mieux sur des données.
→ Énoncé :

« Exemple d'illustration : on compte les différences moléculaires entre trois personnes, prises deux à deux.

| Personnes comparées | Couleur de peau | Différences |
|---|---|---|
| A et B | la même | 95 |
| A et C | différente | 80 |
| B et C | différente | 90 |

Que montre ce tableau ? »
 a « A et B se ressemblent le plus, car leur couleur est la même »
 b **[clé]** « A et C se ressemblent le plus, malgré leur couleur différente »
 c « B et C se ressemblent le plus, malgré leur couleur différente »
 d « A, B et C se ressemblent autant, car la couleur ne compte pas »
 (59 / 61 / 61 / 61 signes.) Retirer les étiquettes actuelles, aucune ne décrit ces erreurs.
→ Explication : « A et C n'ont que 80 différences, contre 95 pour A et B, pourtant de même couleur. La couleur de la peau ne dit donc pas qui se ressemble le plus sur le plan moléculaire : c'est pourquoi la science juge non valide le concept de « races humaines ». Tous les humains forment une seule espèce. »

## MINOR

**m1. Figures** (rendu corrigé vérifié : `audit-13/all.png`).
- Moutons : la Sicilo-sarde a les pattes aussi courtes que les autres, alors que le tableau dit « longue » ; la Noire de Thibar est grise. → `x1="308" y1="113" x2="308" y2="132"` → `y2="142"` ; `x1="344" y1="113" x2="344" y2="132"` → `y2="142"` ; les deux `fill="#475569"` → `fill="#1f2937"`.
- `04-defi.json` q4 : une colonie touche les lettres T et U. → `cx="48" cy="40"` → `cx="52" cy="50"` ; `cx="76" cy="40"` → `cx="72" cy="50"` ; `cx="166" cy="40"` → `cx="170" cy="50"` ; `cx="312" cy="40"` → `cx="308" cy="50"`.

**m2. `cours.md`, section 1 : « aucun de ces petits ne peut avoir de descendants ».** Trop absolu (de très rares mules ont mis bas). → « Sur le schéma, chaque croisement donne un petit, mais ces petits sont stériles. »

**m3. `cours.md`, section 2.**
- « tandis que « limon » désigne le citronnier » : le second mot seul ne nomme pas l'espèce. → « tandis que « limon » précise de quelle espèce de Citrus il s'agit. »
- Méthode, cas manquant : ajouter « Deux mots identiques : même espèce. »

**m4. `cours.md`, section 3.**
- « diffèrent par la couleur, les pattes et d'autres aptitudes » (couleur et pattes ne sont pas des aptitudes). → « diffèrent par la couleur, la longueur des pattes ou certaines aptitudes ».
- « Races humaines », phrase bancale. → « … deux personnes de même couleur de peau peuvent différer davantage, sur le plan génétique et moléculaire, que deux personnes de couleurs différentes. Tous les humains forment une seule espèce. »

**m5. `cours.md`, section 4.**
- « D'où viennent ces trois sortes de ressemblances… ? » : la section n'y répond pas. → « Comment classer ces ressemblances et ces différences ? »
- « propres à l'espèce » : boss q2 donne les moustaches du chat, que d'autres espèces ont aussi. → « **Caractères spécifiques** — communs à tous les individus de l'espèce. » (texte du BILAN)
- Étape 1 circulaire. → « Espèce : son flair, ses crocs et ses chromosomes sont ceux de tous les chiens. »

**m6. `cours.md`, section 5 : la forme des lobes de l'oreille, testée au quiz q5 et en révision q4, n'y figure pas.** → « Certains caractères héréditaires sont observables (couleur des yeux, forme des lobes des oreilles, taille) ; … ». Le quiz q5 donne en outre un des trois éléments de la révision q4 : dans celle-ci, remplacer « forme des lobes de ses oreilles » par « couleur naturelle de ses cheveux » (énoncé et explication) ; écrire aussi « cals (peau durcie) ». Résultat inchangé : 3.

**m7. `cours.md`, section 7 : « colonie », « ensemencer », « repiquer » ne sont pas définis.** → « On ensemence (on dépose) deux souches… » ; « Chaque point dessine une colonie, un amas de bactéries visible à l'œil nu. » ; « repiquer (reporter sur un milieu neuf) plusieurs fois la souche 1 ».

**m8. `cours.md`, section 8.**
- « la synthèse de l'hémoglobine est héréditaire » → « le type d'hémoglobine fabriqué est héréditaire ».
- Double négation « n'est pas incapable de fixer ». → « L'hémoglobine HbS fixe le dioxygène ; c'est surtout la forme rigide des hématies qui gêne leur circulation, et donc le transport des gaz. »

**m9. `resume.md`.** Aligner sur M1 et compléter le BILAN : « … ; en général, deux espèces différentes ne sont pas interfécondes (mulet et bardot stériles). » ; « (race chez les animaux, variété chez les végétaux, souche chez les microorganismes) » ; puce Hérédité : ajouter « certains caractères héréditaires se voient, d'autres exigent une analyse (groupe sanguin). »

**m10. Leurres faibles.**
- `quiz.json` q1 : a et d (formes / couleurs) disent la même chose. → d « Le nombre de leurs descendants », sans étiquette.
- `01-pratique.json` q6 : d « Deux plants… » est contredit par « deux groupes ». → d « Deux genres d'une seule espèce », étiquette `bio.espece.nom-scientifique-mal-lu`. Explication, « Ils se ressemblent assez pour se croiser » est faux. → « Leurs descendants sont fertiles : c'est une seule espèce. »
- `02-boss.json` q5 : c « ne dépend jamais », absolu. → c « Les graines du lot 1 ont perdu la grande taille héritée des parents ». Fin de l'explication : « Rien n'a été perdu : cette grande taille n'était pas héritée, mais due à l'ombre. »
- `03-revision.json` q6 : « loupe puissante », « peser » sont du remplissage, et la clé est seule à parler de descendance. → a « La garder longtemps sur son milieu et noter qu'elle reste orange », b « La repiquer une seule fois sur un milieu coloré en orange », c « La comparer à une colonie blanche placée sur le même milieu », d **[clé]** « La repiquer plusieurs fois sur milieu neuf et noter sa couleur ». Étiquette inchangée. Dernière phrase de l'explication : « Garder ou comparer la colonie ne renseigne pas sur la transmission, et un milieu orange fausserait l'observation. »

**m11. Formulations des exercices.**
- `02-boss.json` q6 : le tableau dit « gros / petit », les options « la masse du fruit ». → « La taille du fruit » dans a et b, et dans l'explication (« La taille sépare K de L et M »).
- `03-revision.json` q3 : un individu n'est pas un ensemble. → « Range ces termes du plus large au plus restreint. »

**m12. `04-defi.json`, drépanocytose.** q2 a → « L'hémoglobine HbA est soluble, HbS peut former des fibres » (comme le cours). q6, explication : le traitement agit « en partie ». → « Avec moins de fibres rigides, les hématies gardent mieux leur forme… »

## Points demandés

- **Interfécondité** : posée en absolu dans la règle, à nuancer (M1). L'exemple faux du chien et du loup n'est pas repris.
- **Âne × cheval** : sens justes partout (âne ♂ × jument ♀ → mulet ; cheval ♂ × ânesse ♀ → bardot), dans la figure, l'exemple et la pratique q1.
- **Colibacille** : juste à chaque étape. Témoin M1 bien interprété, S1 résistante, S2 sensible, hérédité vérifiée par repiquages sans antibiotique puis sur M2. Boss q4 : S2 et S5 sensibles, S4 non concluante. Défi q4 cohérent avec la figure.
- **Drépanocytose** : trois niveaux et sens de la causalité justes ; « notamment quand le dioxygène manque » est présent ; HbS n'est jamais dite « incapable » (l'option c du défi q2, « ne fixe aucune molécule », est bien comptée fausse).
- **« Races humaines »** : ton factuel, conforme au manuel ; phrase à redresser (m4) ; révision q5 trop proche du cours (M5).
- **Lignée et descendance** : pas de notion de lignée pure. Énoncés de descendance exacts (boss q5, défi q1, « ne se retrouve pas forcément chez chaque descendant »), sauf l'explication de la pratique q6 (m10).
- **Moutons** : les deux reformulations sont bonnes. « Tolère le millepertuis » rend bien « résistante à la digestion », « élevée pour son lait » évite l'exclusivité du manuel. La queue « large et fine » est écartée à raison.
- **Termes exclus** : aucun (gène, mutation, allèle, méiose, ADN, génotype, clone).
- **Doublons** : aucun avec 12-cellule, la 1ère sec (ch.03 à 06) ni la 8ème. La 9ème (ch. hérédité) traite déjà héréditaire / acquis, avec muscles et cicatrice : reprise dans le cours, pas dans les questions. En 3ème Sc. exp., ch.10 quiz q1 (deux races de moutons interfécondes) est proche de la pratique q6 : même idée, autre support, acceptable.
