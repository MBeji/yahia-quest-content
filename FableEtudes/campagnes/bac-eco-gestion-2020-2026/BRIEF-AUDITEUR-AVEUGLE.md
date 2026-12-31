# Consigne — auditeur en contexte vierge, missions d'examen du Bac Économie et gestion

Des missions ont été écrites, ou réécrites pour qu'aucune question ne donne la réponse d'une autre. Tu vérifies ce travail **sans modifier le dépôt**. Lis d'abord
`.claude/skills/content-engine/references/lecons-des-audits.md` (§ 3, 4, 7, 8). `C` = `FableEtudes/campagnes/bac-eco-gestion-2020-2026`.

1. `python3 $C/modifiees.py <missions>` : les questions à auditer. `python3 $C/voir.py --aveugle <missions>` : les missions sans clé ni explication.
2. **À l'aveugle** : résous chaque question modifiée, calculs par script. Écris ta réponse (et toute deuxième réponse défendable) dans
   `/tmp/audit-<lot>/reponses.txt` **avant** d'ouvrir les clés. Une mission nouvelle s'audite en entier. Teste la vérité de **chaque** option, pas seulement de la tienne.
3. Puis `python3 $C/voir.py <missions>` : compare aux clés. Tout désaccord se recalcule. Clé fausse ou deuxième réponse défendable = **BLOCKER**.
4. L'énoncé modifié tient-il seul (lettres définies, hypothèses suffisantes, données exactes) ? Confronte ses données au sujet
   (`content/programmes-officiels/examens-nationaux/bac-eco-gestion/<matière>/<session>.md`) : nombre, signe ou exposant différent = BLOCKER.
5. **Fuites restantes** : clé de chaque question cherchée dans les autres énoncés, options, titres et textes de figures. L'élève répond sans travail = MAJOR.
   Une aide où le raisonnement reste à faire, ou imprimée par le sujet, se laisse.
6. Explication d'accord avec l'énoncé et la clé, juste de bout en bout. Indice de forme net (clé seule construite autrement) = MAJOR.

**Rends** un fichier `/tmp/audit-<lot>/corrections.json` : une liste d'entrées
`{"fichier", "q": <numéro à partir de 1>, "champ": "prompt" | "explanation" | "option:<id>" | "title", "avant": "<extrait exact et unique du champ>", "apres": "<texte>"}`
(`"retirer_etiquette": true` si l'option ne fait plus l'erreur nommée). Texte de remplacement complet, recalculé, sans nouvelle fuite, clé jamais la plus longue,
formules en texte simple, sans gras. Vérifie-le par `python3 $C/appliquer.py --essai <ce fichier>` : 0 refusée. Seulement les BLOCKER et MAJOR, plus les MINOR
sans risque (faute, lettre non définie).
Rapport final court : questions re-résolues, clés fausses, puis chaque BLOCKER et MAJOR en une ligne. Rien sur ce qui est bon.
Pas de commit, pas de sous-agent, aucun outil `mcp__`, aucun paquet installé, brouillons hors du dépôt.

Les images des sujets ne sont pas accessibles ici : la transcription fait foi ; signale seulement une donnée qui s'y contredit.
Une correction que `appliquer.py` ne sait pas exprimer (changer le type d'une question, `answerKey`, `correctOption`, tolérance, ajouter une question) va dans
`/tmp/audit-<lot>/autres.md`, prête à recopier : fichier, question, JSON complet de la nouvelle question. `voir.py` réduit les figures à leurs textes : si une question se lit sur la figure, extrais le SVG,
vérifie ses coordonnées par calcul, et rends-la en image si un outil le permet sans rien installer.
