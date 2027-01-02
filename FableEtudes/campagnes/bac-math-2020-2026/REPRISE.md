# Reprise — Bac section Mathématiques (maths, physique, chimie)

Branche de réservation : `wip/duet-math`. Consigne de Mohamed du 2026-12-31. Un agent doit pouvoir continuer avec ce seul fichier.

## État

- **Sujets récents : tous disponibles depuis le 2027-01-02.** Transcrits dans `content/programmes-officiels/examens-nationaux/bac-math/`, lus à l'image
  puis relus par un second lecteur : maths contrôle 2024, puis 2025 et 2026 (5 sujets) ; sciences physiques 2020 à 2026 (14 sujets), principale et contrôle.
  Aucun sujet introuvable. Chaque fichier finit par `## Rattachement` : chapitre publié visé par exercice, et questions hors programme. Liens et empreintes :
  `sources.json` ; contrôle de forme : `python3 ../bac-info-2020-2026/controle-transcriptions.py bac-math`. À lire avant d'écrire : « Sujets récents, à savoir ».
- **Maths** : en ligne et vérifiées le 2026-12-31 (PR 1599) : 131 missions sans fuite, chapitre 20 « rédiger sa copie », 31 examens blancs 2009-2024.
  Rapport : `audits/maths-2026-12-31.md`.
- **Sciences physiques** : 110 missions relues, chapitres « rédiger sa copie » (physique ch.12, chimie ch.13), 22 examens blancs 2009-2019. Livraison par
  `duet/bac-math-sciences-physiques`. Rapport : `audits/sciences-physiques-2026-12-31.md`.
- **Reste** : les missions et les examens blancs des 19 sujets récents ci-dessus (transcription faite). Pour chacun : une mission par exercice
  (`campagnes/bac-sciences-exp-2020-2026/BRIEF-AUTEUR-MISSIONS.md`), relecture à l'aveugle, puis `scripts/mock-exams-bac.mjs … --write`.
- **À regarder à l'écran** (Chromium absent ici) : `content:overflow:check`, et sur téléphone 07/07 Q7 et 07/10 Q6 (deux figures empilées) en physique.
- **PILOTAGE.md** : ne pas y passer Prettier, il réaligne tout le tableau et crée des conflits avec les autres sessions.
- **Outils** : `voir.py` (lire sans les figures, `--aveugle`), `modifiees.py`, `appliquer.py` (corrections d'auditeur). `lot-lint.mjs` se lance avec `ENGINE=<moteur>`.

## Sujets récents, à savoir

Relevé par les lecteurs, à lire avant d'écrire la mission. Une valeur « lu ≈ » vient d'un dessin : prévoir une tolérance, ou demander une comparaison.

- **Maths, contrôle 2024, annexe, figure 1** : la graduation « −5 » est mal placée à l'impression ; redessiner l'axe juste.
- **Principale 2020, physique, figure 3 (Fresnel)** : la projection donne r ≈ 17 Ω, alors que la suite de l'énoncé prend 15 Ω. Ne pas croiser les deux.
- **Contrôle 2021, figure 3** : le sens d'enroulement de la bobine décide de la question 4 ; suivre la description à la lettre.
- **Principale 2021** : chimie exercice 1 rattachée au ch.06 (le ch.05 conviendrait) ; physique exercice 3 au ch.08, bien qu'elle relève surtout du ch.07.
- **Principale 2022, figure 7** : profil de O à P = 2,5 λ, qui commence par un creux ; la réponse en dépend.
- **Principale 2024, figure 1** : la vitesse à t = 0 dépend d'une tangente lue à 0,5 min près ; prévoir une tolérance.
- **Contrôle 2024, chimie exercice 1** : C₀ = 0,5 mol.L⁻¹ dépasse la limite de 0,1 mol.L⁻¹ du manuel pour le pH ; donnée imprimée ainsi.
- **Contrôle 2024, physique exercice 1** : la résonance de tension se traite comme dans l'exercice résolu du ch.04 ; ne pas l'étendre à la charge q.
- **Principale 2025, texte sur le polonium** : « ainsi que celle du thorium » est imprimé ainsi, mais l'affirmation est douteuse ; ne pas interroger dessus.
- **Principale 2025, physique exercice 1, II-2-b** : la question demande la résonance de charge. Le manuel la donne par l'analogie électrique-mécanique (p. 172),
  mais le cours publié du ch.06 ne l'a pas : la mission doit rappeler la formule.
- **Principale 2025, figure 7** : réfraction, au programme (ch.08). Interlignes 1,0 et 0,70 cm, bord incliné de 30° : le dessin doit les garder.
- **Contrôle 2025, chimie exercice 1** : les cases V_b des tubes 2 et 3 sont noircies dans le sujet, exprès.
- **Contrôle 2025, figure 2** : le sens d'enroulement de la bobine est décrit ; la question 4-b (loi de Lenz) en dépend.
- **Contrôle 2026, Franck et Hertz** : au programme, mais pas le montage électrique (grille, tension de freinage). Questions 1-a à 1-c : elles se répondent avec le texte.
- **Contrôle 2026** : « Frank-Hertz » est imprimé ainsi (Franck-Hertz) ; la tangente de la figure 4 est imprécise.

## Journal

- 2026-12-31 : section réservée, consignes écrites, contrôles verts au départ.
- 2026-12-31, 7 h 45 UTC : maths prêtes, livraison.
- 2026-12-31, 8 h 15 UTC : maths en ligne ; sciences physiques prêtes, livraison.
- 2027-01-02 : les 19 sujets récents sont transcrits et relus (session de lecture ; aucune mission écrite). La suite est à Duet.
