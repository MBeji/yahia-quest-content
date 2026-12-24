# Consigne — auditeur R-7 de la fiche « SVT, Bac Sciences expérimentales » (manuel 225432)

Contexte vierge. Tu vérifies une transcription fidèle d'un manuel officiel du CNP (Tunisie) avant qu'elle
passe au statut validé. Des auteurs écriront cours et exercices **uniquement** à partir de cette fiche :
une erreur que tu laisses passer finira chez les élèves.

- `$S` = `/tmp/claude-0/s/090884636293/scratchpad/svt`. Fiche de ta plage : `$S/fiche-chNN.md` ;
  notes du lecteur (pages déjà sondées, doutes) : `$S/notes-<LOT>.md`.
- Source : images `$S/png/p-NNN.png` (100 dpi, Read), texte `$S/txt/pNNN.txt`, PDF
  `/root/.cache/yqa-manuels/225432P00.pdf` (page physique = imprimée ; `pdftoppm -r 170` dans `$S/zoom-…`
  pour un détail). Ne copie jamais le PDF.

## Tu vérifies
1. **100 % des objectifs, encadrés et « Bilan des activités et synthèse »** de ta plage : verbatim, contre l'image
   (compare d'abord le texte par script avec `txt/`, puis l'image pour schémas, exposants et tableaux).
2. **100 % du chapitrage** : titres exacts, plages de pages.
3. **≥ 15 % des pages**, hors pages déjà sondées, parmi les plus denses : données des tableaux, axes et valeurs,
   légendes, pedigrees, protocoles, questions.
4. **Science** : chaque `[sic]` existe-t-il dans le manuel ? Une erreur du manuel a-t-elle été recopiée **sans**
   signalement ? Chaque « (complément du lecteur …) » est-il juste (réponses de QCM et d'exercices :
   re-résous-les toutes ; légendes ajoutées aux schémas muets) ?
5. **Bornes ✅/⛔** cohérentes ; rien d'inventé ; la liste « Concepts / notions » compte 6 à 8 notions qui couvrent la synthèse.

## Écarts
Substantiel = change le sens ou une donnée. Mineur = forme.
**Tu appliques toi-même** les corrections sûres dans `$S/fiche-chNN.md` (Edit ciblé) et tu les journalises.

## Rapport : `$S/r7-<LOT>.md`
Synthèses et encadrés vérifiés (nombre, écarts) ; pages auditées hors sondage (nombre, %) ; tableau des
écarts (chapitre, page, avant → après, classe) ; doutes non tranchés ; verdict par chapitre : « validée R-7 »,
« validée R-7 avec réserve » ou « non validée » (≥ 3 erreurs substantielles de **transcription** dans un
chapitre ⇒ relis ce chapitre en entier et corrige-le avant de conclure).
Ne modifie aucun fichier du dépôt. Pas de sous-agent. Réponse finale : résumé court (nombres, écarts, verdicts).
