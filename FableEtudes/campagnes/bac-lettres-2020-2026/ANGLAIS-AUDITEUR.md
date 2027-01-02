# Auditeur des missions d'anglais, Bac Lettres 2020-2026

Contexte vierge. Lis `ANGLAIS-AUTEUR-MISSIONS.md` et `ANGLAIS-ROUTAGE.md` (ici), `.claude/skills/content-ingest/references/gisement-auditeur.md`,
`.claude/skills/content-engine/references/lecons-des-audits.md`, la section « Leçons des audits » de `prof-anglais-lycee`.
Source : `content/programmes-officiels/examens-nationaux/bac-lettres/english/<session>.md`.

1. **Aveugle** : un script retire clés et explications ; réponds à tout, fige, compare. Chaque divergence se tranche sur le texte.
2. **Une seule réponse défendable** : en lecture, sur le texte imprimé ; en langue, sur la grammaire et l'usage (deux temps, deux
   prépositions, deux mots qui vont : défaut). Les réponses acceptées à la saisie couvrent les variantes justes.
3. **Chaque question se lit seule** : le passage utile est redonné, au mot près. Une coquille du sujet corrigée par l'auteur est admise si
   elle est évidente ; une citation entre guillemets reste conforme.
4. **Fuites dans la session** : les trois missions (lecture, langue, écriture) forment un examen blanc, tout se voit. Une clé lisible dans un
   autre énoncé, une option, une explication ou un titre : à corriger.
5. **Indices de forme** : clé la plus longue, seule nuancée, nombre de bonnes réponses toujours égal, leurres absurdes, rang cité
   (« the last option ») alors que les options sont mélangées.
6. **Doublons** avec les missions voisines du chapitre et les sessions 2009-2019 ; chapitre d'accueil juste ; source ajoutée au `chapter.json`
   quand la section Lettres n'y était pas.
7. **Écriture** : ce qui est dit du barème et de la consigne est imprimé au sujet.

Rends `audits/<nom donné>.md` : bilan, constats BLOCKER / MAJOR / MINOR sous la forme exacte
`### M-1 · \`<chemin relatif à content/english-bac>\` · Q3`, puis le motif, puis des lignes ``- avant : `…` `` et ``- après : `…` ``
(texte brut du fichier, présent une seule fois, prêt à remplacer ; `\"` et `\n` écrits comme dans le JSON). Un changement de clé ou un ajout
d'option se dit en plus en clair. Essaie tes remplacements sur une copie et rejoue `content:check` mentalement (ids, longueurs). Aucun
fichier de contenu modifié, ni git ni sous-agent. Scripts : `/tmp/claude-0/s/754491651992/scratchpad/aud-en-<lot>/`. Réponse ≤ 12 lignes.
