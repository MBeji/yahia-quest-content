# Leçons des audits — ce que les auditeurs trouvent, et comment ne plus l'écrire

> **Une seule liste pour toutes les campagnes.** Regroupée le 2026-12-30 depuis les 18 consignes
> d'auteur de `FableEtudes/campagnes/`, où chaque campagne redécouvrait les mêmes défauts. L'auteur la
> lit avant d'écrire et la rejoue avant de rendre ; l'auditeur y cherche en priorité ; l'orchestrateur
> l'enrichit (§ 13).
>
> **Elle ne répète pas les autres références.** La fuite par la forme est dans `quality-bar.md`
> (« No form clue »), le patron du cours dans `course-explanation.md`, le dessin dans
> `course-figures.md`, les missions d'examen dans `content-ingest/references/gisement-*.md`. Ce qui ne
> vaut que pour une matière est dans son skill `prof-<matière>-lycee`, « Leçons des audits ».
> **Une consigne de campagne qui la contredit est périmée : c'est cette page qui gagne.**

## 1. Rejouer le cours — le défaut le plus fréquent (17 consignes sur 18)

Une question qui reprend un exemple, un `::: verifie`, un `::: piege`, un cas limite, un tableau ou une
phrase du cours, avec d'autres noms ou d'autres nombres, ne mesure que la mémoire. L'écrire dans une
consigne n'a jamais suffi : en gestion de 3ᵉ, une vingtaine de rejeux sont revenus **après** la règle.
Ce qui marche, ce sont deux passes :

1. **Avant d'écrire, le tableau-plan**, une ligne par question : phrase du cours qui l'enseigne ·
   bloc du cours le plus proche · **ce que la question demande de plus**. Si la dernière colonne dit
   « autres nombres » ou reste vide, la question change avant d'être écrite.
2. **Avant de rendre, cours ouvert**, question par question : dans quel bloc l'élève trouverait-il la
   réponse telle quelle, ou la même suite d'étapes ? S'il existe, réécrire. Une liste ou une figure du
   cours ne se redonne ni en `ordering` ni en `matching`.

« De plus » veut dire : inconnue inversée, étape ajoutée, document ou courbe à lire, erreur à trouver
dans une copie, cas limite nouveau, choix de méthode, deux notions combinées.

## 2. Doublons — dans le chapitre, chez les voisins, d'une année à l'autre

- **Même geste et mêmes étapes = doublon**, même avec d'autres nombres, en miroir, ou la même fonction
  écrite autrement. On change la **tâche**, pas le décor.
- **Comparer à** : le quiz et tous les exercices du chapitre, deux à deux ; les chapitres déjà écrits
  de la matière ; **la même notion l'année d'avant et l'année d'après** (2ᵉ ↔ 3ᵉ ↔ Bac) ; les sections
  sœurs ; les missions d'examen. `content:tranche` ne croise que la matière et en rate : lire les
  énoncés un par un, puis `grep -r` sur les données dans `content/<matière>-*`.
- **Un même fait ou un même piège s'interroge deux fois au plus** dans tout le chapitre ; un même calcul,
  cinq ou six fois sur trente questions.
- **Varier la forme d'un chapitre à l'autre** : pas toujours une remise en ordre au même rang du quiz.

## 3. Une seule réponse défendable

- **Résoudre l'énoncé, puis tester la vérité de CHAQUE option**, par script quand c'est calculable :
  contrôler la seule clé laisse passer les distracteurs vrais.
- **Plaider chaque distracteur à voix haute.** S'il tient, l'énoncé change.
- **Pièges connus** : une option qui _contient_ la clé (intervalle, encadrement) est vraie aussi ; une
  forme non simplifiée de la clé, un même ensemble écrit autrement ; une option juste sous une autre
  convention (la fixer dans l'énoncé) ; un distracteur vrai dans l'absolu quand on demande « où est
  l'erreur ? » ; un argument qui suffit lui aussi quand on demande « quel fait prouve… ? ».
- **Hypothèses complètes** dans l'énoncé, même quand le manuel les omet : domaine, unité, arrondi,
  tirage, repère, qui agit, sur quelle période.
- **Un ajout au cours peut rendre vrai un distracteur** : relire les questions après chaque ajout.

## 4. La réponse ne se trouve pas sans le cours

- **Test du voisin** : quelqu'un qui n'a pas lu le cours trouve-t-il, avec l'énoncé seul ? Mot de
  l'énoncé repris dans la clé, situation qui se nomme elle-même, bon sens, unités qui trahissent : refaire.
- **L'énoncé donne des faits, pas leur nom.** « Précises, fiables et à jour » élimine ces options ;
  décrire le document et laisser l'élève nommer.
- **Quatre options de même construction** : si trois portent un « car », la quatrième aussi. La clé
  n'est ni la plus longue (viser 0 ; la CI bloque au-delà du hasard), ni la plus courte, ni la seule nuancée,
  chiffrée ou entre guillemets.
- **Deux distracteurs équivalents** (synonymes, symétrie, parité) s'éliminent ensemble.
- **La clé ne se recompose pas** par vote : si chaque distracteur ne change qu'un élément, une option
  porte deux erreurs. Elle ne se trouve pas non plus en testant un cas simple (n = 0).
- **Un distracteur est une erreur d'élève exécutée jusqu'au bout**, dont on sait écrire le calcul ou le
  raisonnement faux. Il ne s'appuie jamais sur un fait vrai que le cours n'enseigne pas.
- **L'erreur appliquée aux données ne redonne pas la bonne réponse** (même arrondi, seuil non franchi).
- **Une donnée piège sert** : un seuil atteint dans un cas et manqué dans l'autre. Une donnée inutile
  est un indice : la retirer.

## 5. Rien de testé qui ne soit enseigné et montré

- **Lister les mots techniques des énoncés, options et explications, puis chercher chacun dans
  `cours.md`** (un chapitre de gestion posait onze questions sur « solde », défini nulle part). Un mot
  venu d'un autre chapitre se rappelle dans l'énoncé.
- **Chaque opération demandée a un exemple dans le cours**, avec d'autres données : sens inverse, cas
  limite, changement d'unité compris. Une phrase qui l'énonce ne suffit pas.
- **Dans l'autre sens** : chaque notion du cours et chaque point « à retenir » de la fiche a au moins
  une question. Partir des ✅ INCLUS de la fiche, pas d'une liste de titres.
- **Relire les ⛔ et les `[sic]` de la fiche** avant d'écrire une règle ou un calcul.

## 6. La difficulté annoncée est la vraie

- **d3 = au moins deux étapes, ou un document à interpréter.** Un résultat écrit tel quel dans le cours,
  une définition reconnue, trois éléments permutés dans quatre options : d1 ou d2.
- **Boss et défi ne sont pas des applications directes** ; la dernière question du défi enchaîne au
  moins deux notions.
- **Chapitre qualitatif** : partir d'une situation neuve et demander un **diagnostic** (quel objectif
  est manqué, quelle étape a sauté), jamais « quel est le nom de… ». Aucune question ne se résout en
  relisant une seule phrase du cours.

## 7. Chaque question se lit seule, et n'en révèle aucune autre

- Le donjon tire les questions au hasard : l'énoncé redonne données, texte, figure, méthode et arrondi.
  Interdits : « ces femelles », « on suppose au contraire », « même méthode », « le manuel ».
- Ni l'énoncé, ni l'explication, ni un distracteur ne donne la clé d'une autre question.
- Chaque lettre d'un énoncé y est définie ; une même lettre ne désigne pas deux objets.
- **Une mission d'examen sert aussi d'examen blanc, où tout se voit.** Cherche la clé de chaque question
  dans les autres énoncés **et options**. L'énoncé suivant redonne les données d'origine, pas le
  résultat ; un « montrer que » imprimé fait justifier (calcul, argument, étapes), jamais trouver.

## 8. Les formats autres que le QCM

- **`ordering`** : un seul ordre possible. Deux étapes indépendantes s'échangent : fixer l'une dans
  l'énoncé, ou donner à chaque étape le mot qui la rattache à la précédente.
- **`multi`** : au moins deux distracteurs plausibles ; le nombre de bonnes réponses varie d'une
  question à l'autre et l'énoncé ne l'annonce pas.
- **`numeric`** : données suffisantes, unité, arrondi et tolérance annoncés.
- **QCM officiel « une ou deux réponses exactes »** : un `multi` réservé aux items à deux réponses trahit
  leur nombre. Une seule forme pour tous : propositions ①-④ dans l'énoncé, options « ① seule »… et deux
  paires complémentaires, placées sans rapport avec la clé.

## 9. Étiquettes d'erreur

- **Écrire le calcul fautif, puis choisir l'étiquette** : elle nomme cette erreur-là et mène à CETTE
  option. Sinon l'option reste muette ; pas d'étiquette passe-partout, ni d'étiquette sur une option à
  deux erreurs.
- **Lire le libellé avant de l'employer** : l'élève le voit. Un libellé qui cite une notion hors
  programme ne convient pas.
- **Chaque piège du cours a un distracteur de QCM qui l'exécute** (une option de `multi` n'en porte pas).

## 10. Le cours

- **Tableau, figure, exemple, piège et résumé disent la même chose.** Une valeur corrigée se propage :
  relire tout ce qui s'en sert.
- **Une règle garde sa condition**, dans le cours ET dans le résumé. Avant « toujours », « jamais »,
  « seul » : tester les cas limites. Un repère pratique s'annonce « en général ».
- **« Admis » se dit** quand la preuve manque ; un « donc » est une vraie déduction.
- **Un mot garde un seul sens** dans le chapitre ; s'il en a deux, définir les deux.
- **Une donnée qui n'est pas dans la fiche porte « valeurs d'illustration »**, `::: verifie` compris.
- **Les `::: verifie` se recalculent comme les questions.** Un sens de rotation inversé dans l'un d'eux a
  été le seul point bloquant de toute une campagne.
- **Un exemple ne masque pas ce qu'il montre** : pas de coefficient égal à 1 ou à −1.

## 11. Les figures

- **Rendre chaque figure et la regarder** (`content:figures:preview`), puis `content:overflow:check`
  pour un texte rogné. Aucune étiquette sur un trait, un point ou une graduation ; le halo blanc d'une
  étiquette efface la courbe qu'elle touche.
- **La figure trace les valeurs du texte** (π/3 fait 60°) et la légende ne décrit que ce qui est dessiné.
- **Une figure copiée d'un chapitre frère copie ses erreurs** : recalculer chaque coordonnée.

## 12. Ce que le moteur fait vraiment (vérifié dans le code le 2026-12-30)

Des consignes de campagne disent encore le contraire de certaines de ces lignes.

| Sujet                   | Aujourd'hui                                                                                                                                                                                                                                                          |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Ordre des options       | **Mélangé pour tous les types**, `multi` compris (`useQuestionMaps`). Aucun rang ni lettre dans un énoncé, un indice ou une explication (« la dernière écriture », « les deux autres ») : citer l'erreur ; disperser les bonnes réponses d'un `multi` ne sert à rien |
| Tableau Markdown        | **Rendu** dans l'énoncé et l'explication depuis le 2026-12-27 (en-tête, ligne `\|---\|`, même nombre de cellules). **Pas dans une option**                                                                                                                           |
| Gras, titres Markdown   | **Refusés** dans tout champ de question. Une négation s'y écrit « PAS »                                                                                                                                                                                              |
| Balises HTML, LaTeX     | Affichés tels quels : exposants et indices en Unicode (`math-and-notation.md`)                                                                                                                                                                                       |
| Nombre négatif en arabe | **Bien rendu avec le vrai signe moins** (`−2.7%`, U+2212) ; mal avec le trait d'union                                                                                                                                                                                |
| Milliers                | Espace insécable, « 3 000 ». `content:qa` compare les **valeurs** : ne pas doubler le nombre pour le satisfaire                                                                                                                                                      |
| Ligne de pure notation  | Ne passe pas à la ligne sur téléphone : la couper par `\n`, 32 caractères au plus ; de même pour une ligne de code                                                                                                                                                   |

## 13. Corriger, puis faire remonter la leçon

- **Une correction introduit souvent le défaut suivant.** Auteur ou auditeur, on relit chaque texte de
  remplacement face au cours corrigé (§ 1), aux autres questions (§ 2, § 7) et aux longueurs (§ 4).
- **Après chaque audit, l'orchestrateur classe chaque constat nouveau**, dans la PR de la tranche :

| Le constat vaut…                                                  | Il va dans…                                                     |
| ----------------------------------------------------------------- | --------------------------------------------------------------- |
| pour ce couple seulement (source, notation du manuel, étiquettes) | la consigne de la campagne                                      |
| pour la matière                                                   | `prof-<matière>-<cycle>`, « Leçons des audits »                 |
| pour toute matière                                                | cette page                                                      |
| et une machine peut le voir                                       | un contrôle du moteur ; la ligne d'ici s'efface quand il existe |

- **Cette page ne grossit pas.** On affine la ligne existante avant d'en ajouter une ; on n'écrit ni
  date d'audit, ni numéro de chapitre ; le détail reste au rapport d'audit.
