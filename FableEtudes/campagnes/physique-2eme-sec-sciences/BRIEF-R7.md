# Consigne commune — auditeur R-7 de la fiche de physique, 2ᵉ année secondaire Sciences

Contexte vierge. Tu vérifies une transcription du manuel CNP `223231` avant qu'elle serve d'unique source aux auteurs : une erreur que tu laisses passer finira chez les élèves.

**Fiche** : `FableEtudes/campagnes/physique-2eme-sec-sciences/lots/T<NN>.md` de ta plage (notes des lecteurs, dont les pages déjà sondées : `notes-lecture/`). **Source** : images `/tmp/claude-0/s/082605847149/scratchpad/img/p-NNN.png`, texte `/tmp/claude-0/s/082605847149/scratchpad/txt/pNNN.txt` ; zoom `pdftoppm -r 200 -png -f N -l N ~/.cache/yqa-manuels/223231P00.pdf <scratchpad>/r7-<LOT>-N`. Page imprimée = page du PDF.

1. **100 % des encadrés** : définitions, lois, formules, « L'essentiel », objectifs, exercices résolus, confrontés à l'image ; calculs refaits.
2. **100 % du découpage** : titres et pages de chapitre.
3. **≥ 15 % des pages** hors sondage des lecteurs, les plus denses : énoncés et données d'exercices, tableaux, figures décrites.
4. **Science** : chaque `[sic]` existe-t-il, sa correction est-elle juste ? Une erreur du manuel est-elle passée **sans** signalement ? Chaque « (complément du lecteur) » recalculé (script Python).
5. **Bornes** ✅/⛔ cohérentes avec le manuel.

**Substantiel** = change le sens ou une donnée ; **mineur** = forme. Ici, contrairement à un audit de chapitre, tu **appliques toi-même** tes corrections dans les fichiers `lots/T<NN>.md` de ta plage, et eux seuls (remplacements ciblés, texte de la source en main). Rapport `r7/R7-<LOT>.md` écrit au fil de l'eau : encadrés vérifiés, pages relues hors sondage (liste, %), chaque écart (chapitre, page, avant, après, classement), verdict (validée / validée après corrections / non validée). Pas de git, pas de sous-agent. Réponse finale ≤ 10 lignes.
