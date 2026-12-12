# Lot CE — notes de lecture (Chimie 224333P00, pages physiques 281–336)

## (a) Plages exactes et décalage

- **Décalage pages imprimées / physiques : nul** (pied de page imprimé = page physique, vérifié p.281, 284–301,
  303–335). p.336 : page de fin sans contenu (quelques « X » en marge ; aucune matière).
- **Chapitre 13** « Détermination d'une quantité de matière par mesure d'une grandeur physique » : **p.281–301**
  (ouverture p.281 = sommaire « 281 » ✔ ; plan/objectifs/prérequis p.282–283 ; cours p.284–293 ; exercice résolu
  p.293–294 ; L'essentiel p.294 ; fiche expérimentale p.295–296 ; exercices p.297–300 ; exercice documentaire
  p.301). Fin du **thème IV « La mesure en chimie »** (la page de thème IV et le ch.12 sont avant ma plage ;
  p.279–280 = fin des exercices du ch.12, non lues au-delà du repérage de la borne).
- **Page de thème V** « EVOLUTION D'UN SYSTÈME CHIMIQUE » : **p.302** (rattachée à T14 dans la fiche).
- **Chapitre 14** « Avancement d'une réaction chimique, transformation totale et transformation limitée » :
  **p.303–322** (ouverture p.303 = sommaire « 303 » ✔ ; plan p.304 ; cours p.305–315 ; exercice résolu p.315–316 ;
  L'essentiel p.317 ; fiche expérimentale p.318 ; exercices p.319–322).
- **« REPONSES AUX EXERCICES »** : **p.323–335** (CHAPITRE 1 p.323 … CHAPITRE 12 p.333–334 ; **CHAPITRE 13 p.334** ;
  **CHAPITRE 14 p.335**). Seules les réponses des ch.13 et 14 sont reprises dans `lot-CE.md`. Les réponses des
  ch.1–12 (p.323–334) sont dans ma plage mais concernent les autres lots : à signaler aux lecteurs CA–CD si leurs
  fiches ne les ont pas (titres « CHAPITRE n » : 1 p.323 ; 2 p.324 ; 3 p.325 ; 4 et 5 p.327 ; 6 p.328 ; 7 p.329 ;
  8 p.330 ; 9 p.331 ; 10 et 11 p.332 ; 12 p.333).
- Pas de tableau périodique ni d'annexe dans la plage (le « tableau périodique à la fin du manuel » cité p.298
  n'apparaît pas dans le PDF de 336 pages [?]).

## (b) Pages lues par barreau

- **L1 couche texte** (pdftotext -layout) : toutes les pages 281–336 (et 279–280 pour la borne).
- **L3 image 110 dpi** (31 pages) : 284, 285, 286, 287, 288, 289, 290, 291, 293, 294 (+ zoom 300 dpi sur le
  graphique), 296, 297, 298, 300, 304, 305, 306, 307, 309, 310, 311, 313, 314, 315, 316, 317, 318, 319, 321, 322,
  335.
- **Texte seul** (prose / tableaux bien rendus) : 281, 282, 283, 292, 295, 299, 301, 302, 303, 308, 312, 320, 334
  (formules simples recoupées avec les pages image voisines) ; 323–333 (réponses d'autres chapitres, survolées
  pour la borne).
- PNG supprimés en fin de lecture.

## (c) Sondage (page entière texte ↔ image)

Pages confrontées en entier : **288, 294, 307, 310, 316, 321** (6 pages sur 56 ; les plus denses en formules et
tableaux). Écarts substantiels de la couche texte :
- p.288 : toutes les fractions (C_H₂O = m₁·ρ·10³/(M·m), applications numériques 51,9 et 0,303) **absentes** du
  texte (seuls des « ρ » isolés subsistent) → recopiées de l'image.
- p.294 : relations de L'essentiel (n = m/M, n = V/V_M, C = n/V, G = 1/R) absentes du texte ; graphique non rendu.
- p.307 : la relation x = (nᵢ(A) − n(A))/a = … absente du texte ; exposants des tableaux déplacés.
- p.310 : équation 2 Fe + 3 Cl₂ → 2 FeCl₃ mal rendue (« (sd) » orphelin) ; flèches absentes partout.
- p.316 : tableau d'avancement à exposants décalés (« 2,2.10 » / « -2 » sur une autre ligne).
- p.321 : courbe n(H₂O₂) = f(t) absente ; double flèche de l'ex. 9 absente.
- Partout : flèches → et ⇄ supprimées par la couche texte ; exposants/indices sur lignes séparées.
Aucun écart sur la prose (définitions, énoncés) : la couche texte est fiable pour le texte courant.

## (d) Incertitudes, erreurs de la source [sic], pages illisibles

Erreurs imprimées (toutes signalées `[sic]` dans la fiche avec la version juste) :
1. **p.288** (1er ex. d'entraînement, éthanol à 95 %) : n_éthanol = 0,79×0,95/46 = **0,016 mol** — facteur ρ_eau
   oublié ; juste : 1000×0,79×0,95/46 ≈ **16,3 mol**.
2. **p.288** : ρ_solution = 1,038 sans unité (g·cm⁻³ implicite).
3. **p.291** : « la conductence augmente quand le quotient l/S augmente » — **faux** : G diminue quand l/S
   augmente (G = σ·S/l). La constante de cellule est définie K = l/S.
4. **p.292** : « M_NaCl = 58,5 mol.L⁻¹ » → g·mol⁻¹. Lecture graphique C₁ = 3,1·10⁻² (la pente du tableau donne
   ≈ 3,2·10⁻²) — imprécision, conclusion inchangée. La solution est numérotée 1–3 pour un énoncé 1–4.
5. **p.293–294 (exercice résolu KCl)** : C_d = 6,7·10⁻³ mol·L⁻¹ incohérent avec la gamme (Cᵢ = Ce·Vᵢ/50 de
   2,4·10⁻⁴ à 2,4·10⁻³ mol·L⁻¹) : 6,7 est l'abscisse en mL de Vᵢ. Avec les données : C_d ≈ 1,6·10⁻³ ; C₁ ≈ 0,33
   mol·L⁻¹ ; m ≈ 0,49 g (le manuel : 1,34 mol·L⁻¹ et 2,0 g). Le libellé de l'axe des abscisses du graphique est
   illisible même à 300 dpi [?]. G₁ = 293 mS n'est cohérent avec aucune des deux valeurs (simple argument « hors
   gamme »). **À ne pas reprendre tel quel** dans une mission : soit corriger, soit refaire les données.
6. **p.298 ex. 3** : « 2 N₂ + 3 H₂ → 2 NH₃ » non équilibrée → N₂ + 3 H₂ → 2 NH₃ (le corrigé p.334 utilise la
   bonne).
7. **p.299/334 ex. 6 (ch.13)** : corrigé c = 4,97·10⁻³ mol·L⁻¹ ; les données donnent ≈ 4,8·10⁻³ (probable
   coquille 4,77 → 4,97).
8. **p.300/334 ex. 9 (ch.13)** : énoncé I = 2,94 mA au dernier point, corrigé 2,49 (inversion de chiffres) ;
   énoncé en g·L⁻¹, corrigé en mol·L⁻¹ ; réponse 0,35 n'a de sens que dans l'unité du tableau.
9. **p.310** : tableau Fe/Cl₂ avec nᵢ(Fe) = 0,03 au lieu de 0,3 (avec 0,03, Fe deviendrait limitant).
10. **p.312** : « la quantité initiale de [S₂O₈²⁻] est inférieure au double de celle des ions iodure » —
    formulation inversée (il faut n(S₂O₈²⁻) < n(I⁻)/2).
11. **p.315** : question 3 « entre le zinc et l'acide chlorhydrique » → aluminium.
12. **p.316** : en-tête du tableau « … + 3 H₂O » au lieu de 6 H₂O ; « x = 10⁻³ mol < 1,1 10⁻³ mol » → 1,1·10⁻².
13. **p.321 ex. 7** : « anhydre éthanoïque » → anhydride ; ρ = 1,08 g·L⁻¹ → g·mL⁻¹.
14. **p.335 ex. 6 (ch.14)** : n_f(Fe³⁺) = 2,01·10⁻³ → 2,07·10⁻³ mol.
15. **p.319 QCM C.2.c** : fraction « 1/(2 − α) » sans sens clair [?] (sans doute une coquille de mise en page).

Incohérences mineures (non [sic]) : t_f = 25 min (p.309) vs « une trentaine de minutes » (p.312) ; p.313
flèche simple pour la dissociation de HCO₂H alors que p.311 utilise ⇄ pour CH₃CO₂H ; p.314 « le chlorure de
potassium est le réactif limitant » (c'est Cl⁻). Les réponses du manuel ne couvrent pas : ch.13 vérifier ses
acquis, ex. documentaire ; ch.14 vérifier ses acquis, ex. 1, 3, 7, 8, 9, 11 — compléments du lecteur fournis.
Aucune page illisible ; seul le libellé d'axe du graphique p.294 est illisible.

## (e) Slugs proposés et notion d'une ligne

- **13-quantite-de-matiere-conductance** — Déterminer une quantité de matière par pesée, par mesure de volume
  (gaz, ρ, d), par n = C·V, et une concentration inconnue par conductimétrie (G = 1/R = I/U, courbe
  d'étalonnage G = f(C)).
- **14-avancement-totale-limitee** — Système et transformation chimiques, avancement et tableau d'avancement,
  réactif limitant, x_f, x_M, t₁/₂, taux d'avancement final τ_f = x_f/x_M : réaction totale (τ_f = 1) ou limitée
  (τ_f < 1).

## (f) Sommaire / programme officiel

Ni le sommaire (p.3) ni une page « Programme officiel » ne sont dans la plage 281–336. Le sommaire, transcrit
par le lot CA (`lot-CA-notes.md`), donne « Chapitre n° 13 … — 281 » (thème IV « LA MESURE EN CHIMIE ») et
« THEME V : EVOLUTION D'UN SYSTEME CHIMIQUE — Chapitre n° 14 Avancement d'une réaction chimique . Transformation
totale et transformation limitée — 303 » : les deux pages d'ouverture sont confirmées à la page près.
Page de thème V (p.302), verbatim : « Thème N° 5 — EVOLUTION D'UN SYSTÈME CHIMIQUE — Dans la nature on trouve une
multitude de systèmes chimiques en évolution permanente. En général, la manière d'évolution d'un système dépend de
plusieurs paramètres, le temps en est un. Comment ce paramètre intervient-il dans la transformation d'un système
chimique? »
