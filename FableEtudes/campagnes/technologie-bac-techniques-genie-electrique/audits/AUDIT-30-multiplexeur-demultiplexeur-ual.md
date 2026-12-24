# Audit — `30-multiplexeur-demultiplexeur-ual` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04 (aucune mission routée).
**30 questions re-résolues, clés masquées : 0 clé fausse. 0 BLOCKER · 0 MAJOR · 3 MINOR. Verdict : publiable.**

## Points sensibles vérifiés

- **Table du 74381** : comparée à la fiche Texas Instruments (SN54LS381A / SN74LS381A / SN74S381, copie pulsar-cad.com). Les huit lignes concordent : mise à 0, B − A, A − B, A + B, OU exclusif, OU, ET, mise à 1. L'attribution au document constructeur est exacte, et le cours dit que le manuel ne l'imprime pas. Les cinq lignes de l'activité 8 (p.71) sont cohérentes avec elle.
- **Cn** : A − B exige Cn = 1 ; Cn = 0 donne A − B − 1 (défi Q1 : 8). Juste.
- **74151 bloqué** : Y = 0, /Y = 1. **74138** : E1 à 1, /E2 et /E3 à 0, sorties actives à 0. Justes ; LED vers la masse, sept allumées : conforme à la note de la fiche.
- **MikroC** : `&&` rend 1, `char` non signé (4 − 9 donne 251, 27 sur cinq LED), produit limité à 31, `PORTB = Fc` avant les calculs : justes.
- **Figures** : les sept du cours et celle du boss Q3 rendues et regardées ; brochages 74151, 74138 et 74381 conformes à la fiche, aucun texte superposé.
- **Forme** : aucune clé strictement la plus longue. Rien d'EXCLU (pas de fonction logique réalisée par multiplexeur).

## MINOR

- **m1 — `01-pratique.json`, Q3** : même gabarit que le `::: verifie` du 74151 (une entrée à 0, les sept autres à 1, son adresse, mêmes Y et /Y).
  - `prompt` : « Un 74151 validé (/E = 0) reçoit C B A = 011. Toutes ses entrées de données sont à 0, sauf X6 qui est à 1. Que valent Y et /Y (« /Y » se lit « Y barre ») ? » Clé inchangée (**a**).
  - `explanation` : « 011 désigne X3, qui vaut 0 : Y = 0 et sa complémentaire /Y = 1. X6 serait désignée par 110, l'adresse lue à l'envers. »
- **m2 — `01-pratique.json`, Q4** : même gabarit que le `::: verifie` du 74138 (une validation à 1).
  - `prompt` : « Un 74138 reçoit E1 = 0, /E2 = 0, /E3 = 0 et C B A = 101 (« / » se lit « barre »). Dans quel état sont ses sorties ? » Options et clé inchangées (**c**).
  - `explanation` : « E1 est active à 1 : au niveau 0, elle bloque le circuit et les huit sorties restent à 1, quelle que soit l'adresse. »
- **m3 — `quiz.json`, Q4** : la clé est la plus courte. Option d : « La même adresse de sélection reçue au même instant » (50 caractères ; l'option c en a 52).

## Doublons
Chapitre 29 : la soustraction par complément à 2 est reprise sur un autre circuit, sans question commune. Aucun recoupement avec `physique-bac-techniques`.

## Contre-contrôle (2026-12-24, état du commit 99da3251)
- Aucun BLOCKER ni MAJOR à lever. Les trois MINOR sont posés et re-résolus : 01 Q3 clé a, 01 Q4 clé c, quiz Q4 clé d, qui n'est plus la plus courte.
- Table du 74381 : non imprimée au manuel, qui renvoie au document constructeur ; le cours et `sources[]` le disent, et les deux questions relues donnent la fonction du code 010. Rien à corriger.
