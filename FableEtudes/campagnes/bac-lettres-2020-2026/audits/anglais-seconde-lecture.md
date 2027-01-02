# Anglais bac lettres — seconde lecture (2020-2026) et fuites (2009-2019)

Chemins relatifs à `content/english-bac/`. Aucun nom de fichier, `displayOrder` ni nombre de questions n'a changé.

## A. Points corrigés par les audits, missions 2020-2026

Tous les points corrigés d'`anglais-2020-2023.md` et d'`anglais-2024-2026.md` ont été relus dans leur état actuel (énoncé, options, clé, explication), et leurs citations comparées aux sujets transcrits. Les clés tiennent, avec une seule réponse défendable. Deux retouches :

| Fichier                                                   | Question | Pourquoi                                                     | Avant                                                           | Après                               |
| --------------------------------------------------------- | -------- | ------------------------------------------------------------ | --------------------------------------------------------------- | ----------------------------------- |
| `36-ecodriving/…/74-examen-2026-principale-language-…`    | Q10      | deux blancs dans la phrase : on ne sait pas lequel compléter | `(remove) ______ the skill … (use) ______`                      | `(remove) the skill … (use) ______` |
| `27-the-brain-drain/…/75-examen-2021-controle-language-…` | Q2       | la 2ᵉ phrase citée écrit la clé, « born »                    | `foreign-______ nationals. For instance, … was born in France…` | `foreign-______ nationals.`         |

## B. Fuites entre questions d'une même session, missions 2009-2019

Les 63 missions ont été lues session par session, puis passées à un script qui cherche chaque clé dans les autres champs visibles.

| Fichier                                                             | Question touchée         | Pourquoi                                                   | Avant                                                                                              | Après                                                                           |
| ------------------------------------------------------------------- | ------------------------ | ---------------------------------------------------------- | -------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| `18-lifelong-learning/…/80-examen-2009-principale-reading-…`        | Q7 (énoncé de Q8)        | Q8 affirme la clé de Q7, « A desire to learn »             | `Lori thinks that the desire to learn is not enough to achieve one's dreams. What else is needed?` | `Lori names two conditions for achieving one's dreams. Which one comes second?` |
| `09-at-the-travel-agency/…/80-examen-2010-controle-language-…`      | Q13                      | son propre énoncé écrit la clé « required »                | `Physical contact is not required, even if…`                                                       | `[…] even if…`                                                                  |
| `39-staff-management/…/80-examen-2011-controle-reading-…`           | Q8 ; langue Q12 (titre)  | le titre dit qu'elle a dû partir, et écrit « bullied »     | `bullied out of her job`                                                                           | `Angela at the office`                                                          |
| `32-life-concerns/…/80-examen-2012-controle-reading-…`              | Q6, Q2 (titre)           | clé « survivor » (of two disasters)                        | `a survivor of two disasters`                                                                      | `Itoko's story`                                                                 |
| `28-scientists-achievements/…/80-examen-2012-principale-language-…` | Q3 (titre)               | clé « lifelong »                                           | `lifelong learning, a science festival…`                                                           | `learning, a science festival…`                                                 |
| `13-education-for-all/…/79-examen-2013-controle-reading-…`          | Q1, Q11 (titre)          | donne « Better late than never » et « she could not read » | `learning to read at sixty`                                                                        | `A was for apple`                                                               |
| `33-attitudes/…/78-examen-2013-principale-reading-…`                | Q1 (titre)               | clé « deafness »                                           | `a deaf pupil and three words`                                                                     | `Stephen and his teacher`                                                       |
| `32-life-concerns/…/78-examen-2016-controle-language-…`             | Q1 (énoncé de Q4)        | clé « polluted »                                           | `the polluted water ______ cancer`                                                                 | `the […] water ______ cancer`                                                   |
| `15-online-learning/…/79-examen-2016-principale-language-…`         | Q4 (énoncés de Q1 et Q2) | clé « option »                                             | `a flexible study option`                                                                          | `a flexible study […]`                                                          |
| `25-prize-winners/…/78-examen-2018-controle-language-…`             | Q5 (énoncé de Q2)        | clé « even » (when women win)                              | `Even when women do win the prize`                                                                 | `[…] when women do win the prize`                                               |

Laissés tels quels : les listes de mots répétées, les passages du texte commun (« Hiroshima survivor », par exemple), les mots courants présents par hasard et les consignes officielles de rédaction. Aucune correction en 2014, 2015, 2017 et 2019.

## Contrôles

`prettier` passé sur les 12 fichiers ; il a aussi remis en forme des tableaux JSON, sans effet sur le contenu. `content:check` vert. Script de fuites relancé sur 2009-2019 : les fuites de mot exact corrigées n'apparaissent plus, aucune nouvelle.
