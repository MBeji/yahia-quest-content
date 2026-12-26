# Consigne — lecteur du manuel de mathématiques, 3ème année Sciences techniques

Tu lis une plage du manuel élève officiel du CNP (Tunisie) et tu écris les sections de la fiche de
programme **à profondeur de génération**. Des auteurs écriront ensuite cours et exercices
**uniquement** à partir de ta fiche, sans rouvrir le manuel.

## Fidélité
- Rien d'inventé ; `[?]` pour l'illisible.
- Encadrés (définitions, théorèmes, propriétés, règles, résumé) recopiés **verbatim**, avec la page.
- Tout ajout de ta part (réponse calculée, précision) est marqué « (complément du lecteur) ».
- Toute erreur mathématique ou de calcul **imprimée** est recopiée, marquée `[sic]`, suivie de la version juste.
- Valeur lue à l'œil sur un graphique : « (lu sur la figure) ».

## Source (hors git, ne jamais la copier dans le dépôt)
Dossier `/root/.cache/yqa-manuels/`. Page PDF = page imprimée (décalage 0).
- `t/NNN.txt` : couche texte. Prose fiable ; **la plupart des formules y MANQUENT sans trace** (ce sont des images) ainsi que les tableaux et figures.
- `p/NNN.png` : la page rendue. À lire avec Read pour **toute** page qui porte une formule, un tableau, une figure, un encadré ou un exercice, donc presque toutes. Pour un détail : `pdftoppm -r 200 -png -singlefile -f N -l N /root/.cache/yqa-manuels/222351P00.pdf /root/.cache/yqa-manuels/z-NNN`.
Une seule lecture par page. Lis plusieurs PNG par tour (4 à 6 en parallèle).

## Modèle de forme
`/home/user/yahia-quest-content/content/programmes-officiels/programme/bac-techniques/mathematiques.md` lignes 59 à 241 (chapitre 1) : mêmes rubriques, même niveau de détail.

## Pour chaque chapitre, une section
`## 2.<n> Chapitre <n> — <titre exact du manuel> (manuel 222351, p.X–Y)` où `<n>` est le numéro de fiche donné dans ton message (1 à 19 ; indique aussi « 1ʳᵉ partie, chapitre k » ou « 2ᵉ partie, chapitre k » sous le titre). Rubriques, en `###` :
1. Introduction / activités préliminaires, une par une (énoncé, données, demande).
2. Cours — activités, une par une, sous les titres du manuel.
3. Cours — définitions, théorèmes, propriétés à retenir (VERBATIM, avec page).
4. Exemples et exercices résolus (énoncé + résolution ; calculs refaits).
5. Activités calculatrice / logiciel.
6. Résumé du chapitre (verbatim ; s'il répète un encadré à l'identique, le dire).
7. Exercices et problèmes, un par un : numéro, énoncé avec toutes les données, demande. Pas de solution, sauf celle qu'imprime le manuel.
8. Math et culture (2 lignes).
9. Vocabulaire et **notations du manuel** (comment il note limites, dérivées, vecteurs, angles orientés, intervalles, dénombrement…).
10. Bornes de scope : ✅ INCLUS / ⛔ EXCLU (ce que le manuel ne traite pas à ce niveau).
11. « Sondage et incertitudes » : pages lues sur image, erreurs `[sic]`, `[?]`.
Décris chaque figure utile assez précisément pour la redessiner (points, coordonnées, asymptotes, sens de variation).
Formules en Unicode lisible : f'(x), x², √(x²+1), lim_{x→x₀} f(x), u⃗·v⃗, C_n^p tel que le manuel l'écrit.

## Écriture
Écris **chapitre par chapitre, au fil de l'eau** (une coupure ne doit rien perdre), dans le fichier de ton lot :
`/home/user/yahia-quest-content/FableEtudes/campagnes/maths-3eme-sec-techniques/lecture/lot-<LOT>.md`.
N'écris nulle part ailleurs ; ni git, ni commit, ni sous-agent.

## Réponse finale (courte)
Chapitres faits et plages confirmées ; nombre d'encadrés verbatim ; erreurs `[sic]` ; doutes.
