**Verdict : PEUT PARTIR avec mes fichiers, pas dans l'état du dépôt** (1 clé fausse, et une forme qui donnait le nombre de réponses).

J'ai résolu les 112 items sur les images avant de lire les clés, puis je les ai confrontés au cours et à la fiche du manuel. En bac à sable, sur une copie du corpus avec mes fichiers : `content:check` vert, `content:qa:strict` 0 erreur et aucun avertissement sur la matière, `content:figures:check` vert. Je n'ai pas lancé les autres étages de `content-ci`. Rien n'est modifié dans le dépôt.

Fichiers dans `/tmp/claude-0/s/838869618967/scratchpad/audit-svt-qcm/cp/` : les 14 QCM, `16-rediger-sa-copie/chapter.json`, et les `cours.md` des chapitres 01, 06, 08, 09 et 15.

## Clé changée (1)
**2026-principale 8 (VIH) : d → b, d.** Le manuel (synthèse p. 334, fiche ligne 7214) écrit : « limité par une **capsule protéique et lipidique**, à l'intérieur de laquelle il y a 2 molécules d'ARN […] portant chacune une transcriptase reverse ». Les propositions b et d reprennent cette phrase. L'ancienne explication déclarait b fausse.

## Défaut de forme (MAJOR, corrigé)
- **Le défaut :** un `multi` avait toujours deux réponses, et un QCM combiné n'en avait toujours qu'une. L'élève connaissait donc le nombre de réponses avant de lire. De plus, dans les QCM combinés que j'ai relus, la première paire contenait toujours la bonne proposition.
- **La correction :** il n'y a plus aucun `multi` dans ces 14 fichiers. 105 items ont la même forme : propositions ①-④, puis quatre « seule » et deux paires complémentaires, la paire qui contient ① toujours en premier. La consigne est unique : « Une ou deux propositions sont exactes : choisis la réponse complète. »
- **Répartition des clés de ces 105 items :** 51 « seule », 54 paires (27 en e, 27 en f).
- **QCM simples :** 7 restent, là où les propositions s'excluent (2020p-1, 2021p-8, 2021c-3, 2022p-8, 2022c-3, 2022c-6, 2025p-6). J'en ai converti 5 où la forme simple supprimait un piège du sujet : 2022c-1, 2023p-1, 2025c-3, 2025c-7, 2026p-6. Exemple, 2023p-1 : ovogonies et spermatogonies à la fois, pour qui voit une mitose.
- **À savoir :** cela s'écarte de ta règle « deux réponses ⇒ `multi` ». Le schéma refuse un `multi` à une seule réponse, donc cette règle trahit forcément le nombre.

## Items douteux tranchés
| Item | Clé | Décision |
|---|---|---|
| 2022c-4 sélection | a, d | Gardée. La proposition a se discute : dans un seul milieu, la sélection élimine des formes. L'explication le dit. Ajout au cours 06. |
| 2022c-6 ATP | c (0 mV) | Confirmée par le mécanisme du cours et la question 5 de l'exercice 2 de 2020-contrôle. L'explication précise « à la longue ». Ajout au cours 08. |
| 2022c-7 LT4 | b | Confirmée : pendant l'induction, c'est le macrophage qui active le LT4. Le cours suffit. |
| 2022c-8 complément | c, d | Confirmée. Le manuel prend l'exemple d'une bactérie, le sujet dit « cellule infectée » : c'est signalé. |
| 2021p-2 testostérone | a, c | **Reste ambigu.** L'hypophyse porte aussi ces récepteurs, et le manuel dit que la testostérone freine tout le complexe hypothalamo-hypophysaire. Je garde a, c, car « sécrétrices de FSH » vise la confusion avec l'inhibine. L'explication le dit. Ajout au cours 01. |
| 2025p-8 transcriptase | d | Confirmée (manuel p. 335 : ADN simple brin, puis « une enzyme » forme le provirus). Notre cours définissait le provirus autrement, d'où l'ajout au cours 15. L'écart avec la biologie réelle est signalé. |
| 2023p-7 muscle | b, c | Confirmée : le manuel décrit un muscle dans l'azote qui se contracte. Ajout au cours 09. |

Les ajouts font une à quatre lignes par chapitre. Le cours 15 en a deux : la « capsule » et les deux molécules d'enzyme, puis le provirus.

## Autres corrections
- **Explications réécrites, 15 en tout :** les 8 items ci-dessus, plus :
  - 2020p-5 : l'histamine seule est au programme ; en réalité, les mastocytes libèrent aussi des interleukines.
  - 2021c-4 : le sang maternel signale un risque, le caryotype établit la trisomie.
  - 2022p-1 : faute « hormones ovarienne » et cause du corps jaune.
  - 2023p-1, 2023c-4, 2026p-4 et 2026c-5 : des propositions étaient mal ou pas justifiées.
- **Transcription :** fidèle. Les seuls écarts sont l'orthographe, les accords et la typographie. L'ordre des propositions est respecté.
- **Figures :** justes et lisibles. Deux écarts mineurs laissés : 2022p-8, panneau A, un rond orange de moins que l'original ; 2023p-1, bras des chromosomes égaux au lieu d'inégaux. Aucun ne change la réponse.
- **`chapter.json` :** `sources[]` oubliait 2020-contrôle et les deux sessions 2022.

## Reste ouvert
Aucun corrigé officiel n'existe pour ces QCM. Les deux clés les moins sûres sont 2021p-2 et 2022c-4.
