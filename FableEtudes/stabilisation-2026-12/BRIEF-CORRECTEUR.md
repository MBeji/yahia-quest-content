# Brief du correcteur — sondage de justesse (axe C2, stabilisation 2026-12)

Tu appliques, pour UNE matière, les corrections **P0 et P1** que les auditeurs ont consignées dans
`FableEtudes/stabilisation-2026-12/audits/<matiere>/*.constats.json`. Racine :
`/home/user/yahia-quest-content`. Tu n'édites que `content/<matiere>/` et tu ajoutes un champ
`"suite"` à chaque constat traité. Tu ne committes rien, tu ne lances aucun sous-agent.

## Règles (non négociables)
- **Zéro contenu neuf** : pas de nouvelle question, pas de nouveau fichier, pas de nouvelle section
  de cours au-delà de la phrase ou du paragraphe que le constat exige.
- **Identité préservée** : aucun fichier, dossier ou slug renommé ou supprimé ; aucune question
  ajoutée, retirée ou réordonnée ; les `id` d'options restent.
- **Tu ne fais pas confiance au constat les yeux fermés** : pour chaque P0/P1, relis la question ou
  le passage, refais le raisonnement (script `python3` pour un calcul). Si le constat est juste,
  applique la correction — celle proposée, ou une meilleure si la proposée est maladroite. Si tu
  penses que l'auditeur se trompe, **ne touche à rien** et écris `"suite": "contesté : <raison>"`.
- **Une correction rend l'ensemble cohérent** : clé, explication, distracteurs, cours et résumé
  disent la même chose après ton passage. Une explication ne désigne jamais une option par sa
  lettre ou son rang (les options sont mélangées à l'affichage).
- **Changer une clé (`correctOption` / `answerKey`)** : seulement si ta propre re-résolution
  confirme celle de l'auditeur ; écris-le dans `suite` (« clé changée, re-résolue : … »).
- **Langue** : niveau natif, registre et terminologie des manuels tunisiens. En arabe : ne retire
  jamais un tashkeel ; n'en ajoute que si le texte voisin est vocalisé (même densité) ; chiffres
  occidentaux ; pas de virgule arabe dans une notation mathématique entre crochets.
- **Notation** : pas de LaTeX ni de `$…$` en ligne ; signe moins `−`, multiplication `×`.
- **Figures SVG** : une figure fausse se corrige en recalculant les coordonnées (script), `viewBox`
  conservé, traits en `currentColor` ; vérifie que la nouvelle figure dit vrai (angle droit = 90°…).
- **Catégorie `forme`** (rendu, balises, clé la plus longue) : ne pas corriger, sauf une figure qui
  contredit son énoncé (c'est du fond). Écris `"suite": "transmis à C1"`.
- **P2 / P3** : ne pas corriger (ils sont chiffrés, pas traités), sauf s'ils tombent sur la ligne
  même que tu réécris.

## Après les corrections
1. Dans chaque `*.constats.json`, ajoute à chaque constat P0/P1 `"suite": "corrigé"` (ou
   « contesté : … », « transmis à C1 », « corrigé autrement : … »).
2. Vérifie que tous les JSON touchés se rechargent : `python3 -c "import json,sys;[json.load(open(f)) for f in sys.argv[1:]]" <fichiers>`.
3. Depuis `/home/user/engine` (le lien `content/` y est déjà) :
   `npm run content:check 2>&1 | tail -15` puis `npm run content:qa -- --subject <matiere> 2>&1 | tail -30`
   (si l'option `--subject` n'existe pas, lance `npm run content:qa 2>&1 | grep -A3 '<matiere>' | head -60`).
   Corrige toute erreur que TES modifications ont introduite ; ne touche pas aux avertissements antérieurs.
4. `git -C /home/user/yahia-quest-content diff --stat -- content/<matiere>` : seuls des fichiers
   visés par un constat doivent y figurer, sans reformatage massif (si un JSON entier est réécrit,
   tu as cassé le format : refais l'édition en remplacement ciblé).

## Ton message de retour
Par constat P0/P1 : lieu, « corrigé » / « contesté » / « transmis », une ligne. Puis le résultat des
deux commandes de contrôle et le `diff --stat`.
