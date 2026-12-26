# Consignes — lecteur de la fiche histoire-géographie, Bac Lettres et Économie-gestion

But : écrire les sections « leçon » de la fiche, à PROFONDEUR DE GÉNÉRATION. Les auteurs de cours et d'exercices
n'auront que la fiche : ils ne rouvrent pas le PDF.

**Sources** (corpus officiel du CNP), dans `/root/.cache/yqa-manuels/` :
- histoire `207422P00` : page PDF = page imprimée jusqu'à la page 325. Texte décodé page par page `txt/207422P00-NNN.txt`
  (bon pour les lettres ; colonnes entrelacées, `‖` = grand blanc, tableaux aplatis, cartes et images absentes) et images
  `png/207422P00-NNN.png` ;
- géographie tome 1 `206422P01` : page PDF = page imprimée ; tome 2 `206422P02` : page imprimée = page PDF + 142.
  Couche texte inutilisable : lis les images `png/206422P0T-NNN.png` (NNN = page PDF). La police du PDF perd des lettres au
  rendu (« أ ولى », « فإن    ») : rétablis le mot évident, `[?]` sinon.
Zoom : `pdftoppm -r 220 -png -f N -l N -x … -y … -W … -H … <pdf> <scratch>/z`, dans
`/tmp/claude-0/s/145414191837/scratchpad/`. Lis plusieurs images par tour. Dates, chiffres, noms propres, cartes, graphiques et
tableaux se lisent TOUJOURS sur l'image, histoire comprise ; zoome dès qu'un chiffre est petit.

**Pour chaque leçon**, un fichier `FableEtudes/campagnes/histoire-geo-bac/parts/<nom>.md` (noms donnés dans ta mission),
écrit au fil de l'eau (toutes les 4 à 6 pages) :
- titre `## <NOM> — <titre arabe> (<code>, p. A–B)` ; plan imprimé (I, 1, أ…) verbatim ; مدخل / إشكاليّة ;
- `### الوثائق` : chaque document numéroté, dans l'ordre : nature, titre, page, source et date imprimées ; tableaux en
  tableau markdown avec toutes les valeurs, l'unité et l'année ; graphique : valeurs imprimées (jamais une valeur estimée à
  l'œil sans le mot « estimée ») ; carte : légende complète, ce qu'elle situe ; texte : auteur, date, idées dans l'ordre, une à
  trois citations courtes exactes ; questions (التعليمات) verbatim ;
- `### النصّ التأليفي` (ou الخلاصة) : TOUT son contenu, partie par partie, en arabe, au plus près du texte :
  chaque date, chiffre, nom, cause, conséquence, avec sa page `(p. N)` ;
- définitions et encadrés, notices de personnages, chronologies : verbatim ;
- points de méthode (نقطة منهجيّة), exercices, « الطريق إلى البكالوريا », sujets : énoncés verbatim, étapes de la méthode ;
- `### Synthèse` : 5 à 8 notions à enseigner (avec leurs pages), vocabulaire officiel, liens de cause à conséquence établis PAR le
  manuel, confusions possibles, bornes ✅/⛔, propre à une seule section (Lettres / Éco-gestion) s'il y a lieu, anomalies.

**Fidélité.** Rien de ta culture générale : ce qui n'est pas imprimé n'est pas écrit. Une erreur imprimée (date fausse, total
incohérent, texte et tableau en désaccord) se recopie suivie de `[sic]` et se liste dans « anomalies » avec la raison. `[?]` pour
l'illisible. Sujets sensibles (colonisation, conflits, Palestine, partis, personnalités) : les mots du manuel, aucun jugement ajouté.
Attention aux contresens par négation, et à l'idée citée d'un auteur qui n'est pas celle du manuel. Chiffres 0-9. Matière en arabe,
commentaires en français. Compact : 30 à 55 Ko par leçon (la synthèse du manuel en entier, les documents sans paraphrase longue).

Aucun autre fichier, aucun git, aucun sous-agent. Rends en 12 lignes au plus : fichiers écrits, pages lues à l'image, anomalies, doutes.
