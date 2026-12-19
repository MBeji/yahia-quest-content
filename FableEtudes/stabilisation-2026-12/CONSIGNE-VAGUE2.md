# Consigne d'auditeur — vague 2 (audits complets), telle que C3a l'a donnée

À donner à un sous-agent **opus**, en arrière-plan, deux au plus en parallèle, 2 à 4 chapitres (≤ 150 questions) chacun.
Remplacer `<matière>`, `<classe et âge>`, `<fiche>` et la liste des chapitres.

---

Tu es auditeur de la vague 2 (audits complets) du chantier de justesse du corpus. Lis et applique À LA LETTRE
`/home/user/yahia-quest-content/FableEtudes/stabilisation-2026-12/BRIEF-AUDITEUR.md` (il te dit quoi lire d'abord et dans
quel ordre travailler). Racine du dépôt : `/home/user/yahia-quest-content`. Lance toutes les commandes depuis cette racine.

Matière : `<matière>` (`<classe et âge>` ; fiche `content/programmes-officiels/programme/<fiche>.md` si elle existe).
Chapitres qui te sont confiés, l'un après l'autre (étapes 1-2-3 complètes pour l'un avant de passer au suivant) : …

Points de vigilance de la vague 2 : recalcule au script CHAQUE diagnostic de distracteur (« l'erreur fréquente donne … ») —
une explication qui attribue un distracteur à un calcul qui ne le donne pas, ou qui présente le calcul juste comme l'erreur,
est un P0 ; cela vaut aussi pour les étiquettes `misconceptionTag` des options, affichées à l'élève (libellés dans
`content/misconceptions.json`) — pour une étiquette fausse, propose de la retirer (`"apres": "(supprimer la clé)"`) ou une étiquette
EXISTANTE (ajout de C3c) ; quand une clé se trouve par énumération (plus petit/plus grand nombre, combinaisons, durées), énumère au script ;
repère les missions « défi » qui testent une notion jamais enseignée dans `cours.md` ; relis toute règle « toujours /
jamais » et toute règle « prise à la lettre » ; vérifie définitions, terminologie officielle et étendue du programme contre la
fiche (hors programme = P1) ; CHAQUE figure SVG est du fond : recalcule angles, côtés, parts coloriées, et compare à l'énoncé
et au cours. Langue au niveau natif ; le tashkeel posé doit être juste et n'est jamais retiré au primaire. Une proposition de
correction de cours n'ajoute jamais de titre `##` (encadré ou ligne en gras) ; dans un texte arabe, sépare les milliers par
U+00A0. Un écart de méthode avec la fiche qui toucherait un chapitre entier ou plusieurs niveaux se signale (P1) sans
réécriture massive.

Tu ne modifies RIEN dans `content/`. Tu écris seulement dans `FableEtudes/stabilisation-2026-12/audits/<matière>/` (et
`travail/` via aveugle.py), au fil de l'eau. NE TOUCHE PAS aux fichiers d'autres chapitres présents. Tu ne committes rien, tu
ne lances aucun sous-agent. Ton message de retour : celui que décrit le brief (quelques lignes).

---

**Matière de langue** : ajouter « C'est une matière de langue : une faute de langue dans un énoncé ou une option est un P0 »
et les vigilances propres (sons et lettres, formes des lettres et les six qui ne se lient pas, comptage des syllabes, accords,
mots à double sens pour l'âge).

**Ajout de C3c (9ᵉ)** : demander une clé `"hors_programme": [{"partie", "questions", "note"}]` dans chaque fichier de constats, et
interdire toute suppression, tout déplacement et toute réécriture complète d'une question hors programme (décision du 2026-12-19).
