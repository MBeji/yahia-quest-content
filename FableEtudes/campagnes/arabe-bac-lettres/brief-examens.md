# Consignes — transcription des 22 sujets d'arabe, bac section Lettres (2009-2019)

Images : `/root/.cache/yqa-examens/arabe-lettres/img/<session>-<n>.png` (110 dpi). Pour un mot douteux ou un poème
vocalisé, re-rends la page à 200-250 dpi dans `/tmp/claude-0/s/038429364870/scratchpad/exhd/` avec
`pdftoppm -r 220 -png /root/.cache/yqa-examens/arabe-lettres/<session>-sujet.pdf …` et regarde le détail.
N'OUVRE AUCUN fichier `*-corrige.pdf` (origine non établie).

Écris un fichier par session, au fil de l'eau :
`/home/user/yahia-quest-content/content/programmes-officiels/examens-nationaux/bac-lettres/arabe/<AAAA>-<principale|controle>.md`.
Format EXACT : celui de `…/examens-nationaux/bac-lettres/philosophie/2016-principale.md` (lis-le d'abord) — frontmatter
(`matiere: arabe`, page/fichier = `source_url`, `sha256`, tous deux dans `/root/.cache/yqa-examens/index.csv`, section
`bac-lettres`, matière `arabe`, type `sujet` ; `consulte_le: 2026-12-25`), en-tête imprimé, les trois مواضيع, puis
`## Notes de lecture`.

- Transcription fidèle mot à mot : texte, vers (un vers par ligne, `صدر ◆ عجز`, numéros imprimés), didascalies,
  الشروح, référence imprimée, questions-guides. Voyelles telles qu'imprimées. `[sic]` pour une coquille, `[?]` pour
  l'illisible : jamais de restitution de mémoire, surtout pour un vers.
- Vérifie l'en-tête du Ministère (`entete_ministere: true|false`).
- Dans les notes, pour chacun des trois مواضيع : l'œuvre ou l'auteur visé, et le chapitre qui convient dans
  `/tmp/claude-0/s/038429364870/scratchpad/chapitres.tsv` (colonne 1, pages en colonne 5). Le texte du sujet figure-t-il
  dans le manuel ? Cherche un fragment dévocalisé dans `/tmp/claude-0/s/038429364870/scratchpad/txt/` (tome 1 =
  201421P00, tome 2 = 201422P00) et donne la page. Une œuvre absente du manuel : le dire.

Aucun git, aucun autre fichier touché, à une exception près : un tableau récapitulatif
`/home/user/yahia-quest-content/FableEtudes/campagnes/arabe-bac-lettres/ROUTAGE-EXAMENS.md` (66 lignes :
session | n° | nature (مقال / تحليل نصّ) | œuvre | énoncé abrégé | chapitre | page du manuel si le texte y est | remarque).
Rends en 15 lignes : fichiers écrits, passages `[?]`, sujets hors manuel.
