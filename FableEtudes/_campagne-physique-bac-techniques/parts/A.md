<!-- Partie A de la fiche différentielle « Physique — Bac Sciences techniques », manuel élève CNP 223451P00.
     Chapitres 1 à 3 (p.10–103). Lu le 2026-12-01 : couche texte page par page (pdftotext -layout ET
     pdftotext brut, ordre de lecture) comparée MOT À MOT par script à 223433 (Sciences expérimentales)
     sur toute l'étendue de chaque chapitre (alignement par n-grammes + difflib) ; images 110 dpi des pages
     à formule, à écart ou à exercice (liste en « Lecture »). Page PDF = page imprimée (vérifié p.10, 16, 261).
     ⚠️ 223451 est une RECOMPOSITION (autre mise en page : aucune page n'est pixel-identique à 223433,
     marges et coupures différentes) : « identique à 223433 » signifie ici « même texte, mêmes formules,
     mêmes données », constaté par la comparaison mot à mot + l'image, pas par un diff de pixels. -->

## 2.1 Chapitre 1 — Le condensateur ; le dipôle RC (manuel 223451, p.10–41)

> **Constat d'ensemble** : même chapitre que 223433 p.10–41 (mêmes 32 pages, mêmes leçons, mêmes figures
> numérotées Fig.1–35, mêmes 13 exercices, même exercice résolu, même fiche technique, même « En savoir
> plus »), mais **recomposé** : à partir du §4 le texte glisse d'environ une page (le §6 « Tension de service »
> passe de la p.19 à la p.18, « LE DIPÔLE RC » commence **p.20** au lieu de p.21, la §3.3 constante de temps
> p.28–30) puis se recale sur L'essentiel **p.31**. Comparaison mot à mot de tout le chapitre : 9 531 mots
> sur ~10 800 alignés à l'identique, le reste = coupures de mots, légendes déplacées, plus **les écarts de
> contenu listés en « Écart avec la référence »** (objectif τ tronqué, valeur de k supprimée, remarque GBF
> sans « créneaux », phrase d'introduction du dipôle RC, **questions de l'exercice 13 réécrites**, URL de la
> fiche technique supprimée). Réponses p.261 (colonne « Chapitre 1 ») = celles de 223433 p.316, mot pour mot.
> Section de référence : `bac-sciences-exp/physique.md` § 2.1 (l.55–584) ; modèle différentiel :
> `bac-math/physique.md` § 2.1. Notation : « Log » = logarithme népérien (p.30, p.33) ; le manuel écrit
> u_C / uc, Q_o / Q₀, I_o / I₀ indifféremment.

Partie « Évolution de systèmes » (bandeau « Evolution de systèmes ◆ Le condensateur ; le dipôle RC » ; le
sommaire p.4 titre la partie « ÉVOLUTION DE SYSTÈMES ÉLECTRIQUES »). Deux leçons : « LE CONDENSATEUR »
(p.12–19), « LE DIPÔLE RC » (p.20–30) ; puis « L'essentiel » (p.31), « Exercices » (p.32–37, dont
l'exercice résolu p.32–33), « Fiche technique » (p.38–39), « En savoir plus » (p.40–41). Ouverture p.11
(appareil photo à flash).

**Objectifs (p.10, VERBATIM, lu sur l'image)** — « Réaliser la charge et la décharge d'un condensateur. » ·
« Reconnaitre que l'intensité i du courant électrique est une grandeur algébrique. » · « Déterminer à l'aide
de la courbe de charge d'un condensateur, la valeur de la capacité C. » · « Déterminer graphiquement la
constante de temps τ = RC d'un dipôle RC. » · « Établir l'équation différentielle régissant, au cours du
phénomène de charge d'un condensateur : - la charge instantanée q(t) du condensateur, - la tension u(t) à
ses bornes, - l'intensité i(t) du courant transitoire parcourant le circuit. » · « Calculer l'énergie
emmagasinée par un condensateur. » **[Écart : 223433 ajoute « …d'un dipôle RC, à partir des courbes de
réponse u_C(t) ou i(t) » ; 223451 s'arrête à « d'un dipôle RC. » — même formulation que 223471.]**

**Prérequis (p.10, lu sur l'image ; identiques à 223433)** — SAVOIR : Définir : l'intensité du courant
électrique, la tension (ou d.d.p) électrique, la quantité d'électricité, un résistor ; Ecrire la relation
Q = I.Δt ; Enoncer : la loi des mailles, la loi des noeuds, la loi d'Ohm relative à un résistor, la loi
d'Ohm relative à un générateur. SAVOIR FAIRE : Distinguer entre une tension continue et une tension
variable ; Utiliser un oscilloscope bicourbe ; Calculer la quantité d'électricité transportée par un courant
continu d'intensité I pendant une durée Δt : Q = I.Δt ; Reconnaître une tension variable alternative ;
Reconnaître une tension en créneaux ; Appliquer la loi d'Ohm pour un résistor ; pour un générateur ;
Appliquer la loi des mailles. (Pas de « conventions récepteur/générateur », contrairement à 223471.)

**Ouverture (p.11, VERBATIM, identique à 223433)** — « L'éclair lumineux de très forte intensité d'une lampe
flasch d'un appareil photo se produit grâce à un condensateur. » · « Le condensateur est un composant
électrique connu comme un réservoir d'énergie. De quelle forme d'énergie s'agit-il et qu'est-ce qui confère
au condensateur cette propriété ? » · « Quel est le principe de fonctionnement du flash d'un appareil
photo ? »

**Plan** — LE CONDENSATEUR : 1 Définition et exemples (p.12 ; 1.1, 1.2) · 2 Charge et décharge (p.13) ·
3 Charge d'un condensateur (p.14–15 ; 3.1 caractère algébrique de i ; 3.2 charge q ; 3.3 relation i–q) ·
4 Relation q–u_C (p.16–17) · 5 Capacité d'un condensateur plan (p.17–18) · 6 Tension de service et de
claquage (p.18) · 7 Énergie emmagasinée (p.19 ; 7.1 réservoir d'énergie ; 7.2 expression). LE DIPÔLE RC
(p.20) : 1 Réponse à un échelon de tension (1.1 expérimentale, p.20 ; 1.2 théorique, p.21–22) ·
2 Décharge dans un résistor (p.23 ; 2.1 expérimentale, 2.2 théorique p.23–25) · 3 Influence des grandeurs
caractéristiques sur la durée de charge ou de décharge (p.25 ; 3.1 R, p.25–26 ; 3.2 C, p.26–27 ;
3.3 constante de temps, p.28–30).

### Cours — manipulations et questions (texte identique à 223433 p.12–30 sauf écarts signalés ⚠️ ; relevé complet)

- **Histoire et exemples (p.12, VERBATIM)** — « Le condensateur est un terme introduit en 1782 par Volta
  (physicien italien, 1745-1827) après avoir constaté que l'électricité “se condense” sur les surfaces en
  regard de deux conducteurs quand on les approche l'un de l'autre. » Diélectriques : air, papier imbibé
  d'huile de paraffine, céramique (oxyde de titane, titanates), mica, téflon, polyéthène, alumine. Types
  (Fig.2) : à air ; à diélectrique solide (feuilles métalliques minces roulées) ; électrochimiques (armatures
  en aluminium, diélectrique = couche d'alumine déposée par électrolyse).
- **§2 Manipulation charge/décharge (p.13–14)** — Fig.3 : générateur E, galvanomètre balistique G, résistor R,
  commutateur K (1/2), armatures A, B. K en 2 : rien ; K en 1 : déviation α dans le sens 1 puis retour à zéro
  (Fig.4a) ; ouvrir/refermer : rien (« chargé ») ; K en 2 : même angle α dans le sens 2, retour lent à zéro
  (Fig.4b) ; rien ensuite (« déchargé »). Questions : « 1°) Peut-on décharger un condensateur non chargé ?
  […] 2°) Expliquer les phénomènes de charge et de décharge d'un condensateur et en déduire si l'on peut
  recharger un condensateur déchargé. » Interprétation : position 1, électrons de A vers (+) et de (−) vers B,
  +q sur A, −q sur B, (V_A − V_B) = tension délivrée par le générateur ; position 2, électrons de B vers A à
  travers R jusqu'à neutralité. **Conclusion (VERBATIM)** : « Le condensateur est un composant électrique
  capable de stocker des charges électriques. »
- **§3.1 Manipulation i algébrique (p.14–15)** — Fig.5 : générateur idéal E, R, condensateur, K, deux DEL D1 et
  D2 tête-bêche, voltmètre, voie Y sur u_R ; Fig.6 (vue) : u_R > 0 décroissant vers 0 puis u_R < 0 croissant
  vers 0. Questions : « 1°) Montrer que lorsque le commutateur K est dans la position 1, la diode D1 seulement
  s'allume, tandis que lorsqu'il est dans la position 2, c'est seulement D2 qui s'allume. 2°) […] u_R = Ri,
  montrer graphiquement que i est positive et décroissante pendant la charge, négative et croissante pendant
  la décharge. » Interprétation (p.15, vue) : sens positif de la Fig.5 ; i > 0 en charge (D1 passante),
  i < 0 en décharge (luminescence de D2).
- **§4 Manipulation courant constant (p.16, vue)** — Fig.8 : générateur de courant, K1, ampèremètre,
  condensateur en série ; voltmètre numérique + K2 aux bornes du condensateur ; « Étant idéal, le générateur du
  courant débite dans le circuit un courant continu d'intenstié [sic] I » ; q = I.t ; fermer puis rouvrir K2 ;
  chronomètre ; mesure toutes les 5 s. **I = 0,144 mA** :

  | t (s) | 0 | 5 | 10 | 15 | 20 | 25 | 30 |
  |---|---|---|---|---|---|---|---|
  | u_C (V) | 0 | 1,5 | 3,0 | 4,6 | 6,1 | 7,6 | 9,2 |

  Questions (p.16) : « 1°) Que se passe-t-il quand on ferme K2 ? Quelle est l'indication du voltmètre ?
  2°) Avant de fermer K2, le voltmètre peut indiquer une tension non nulle. Expliquer cette possibilité.
  3°) A l'aide du tableau de mesures dressé, montrer que la charge q augmente avec u_C. 4°) […] figure 9.
  Montrer, graphiquement, que u_C = kt où k est une constante que l'on calculera. 5°) Déterminer la relation
  entre la charge q du condensateur et la tension u_C à ses bornes. » Interprétation : « La courbe u_C = f(t)
  est une droite qui passe par l'origine (Fig.9). Par suite, u_C = kt avec k une constante positive. »
  ⚠️ **[Écart : 223433 donne « k = 0,3 V.s⁻¹ » ; 223451 ne donne plus la valeur (« une constante positive »),
  et la Fig.9 (vue) n'a ni graduation ni valeur — seul le tableau permet de calculer k ≈ 0,3 V.s⁻¹.]**
  u_C = k q/I ⇒ q = (I/k) u_C ; I/k constante notée C ; **q = C u_C**. Remarque (p.17) : autre condensateur →
  même proportionnalité, autre C. (C numérique non calculé par le manuel ; avec k = 0,3 V.s⁻¹ on aurait
  C = 0,144·10⁻³/0,3 = 480 μF — calcul NON imprimé.)
- **§6 (p.18, vue)** — question d'entrée (VERBATIM) : « En plus de la valeur de la capacité du condensateur, le
  constructeur indique généralement sur le boitier deux valeurs différentes de tensions électriques, que
  représentent-elles ? » ; q = C.u ne peut pas augmenter indéfiniment ; étincelles à travers le diélectrique
  « qui sera à son tour troué quand il est autre que l'air ou le vide » ; crépitement ; « le condensateur a
  claqué ».
- **§7.1 + Expérience complémentaire (p.19, vue)** — décharge sans générateur ⇒ réservoir d'énergie. Fig.11 :
  « constitué d'un générateur délivrant une tension continue E réglable, d'un condensateur de trés grande
  capacité C, d'un petit moteur électrique M et d'un commutateur K » ; K en 1 puis en 2 : le moteur tourne
  puis s'arrête spontanément. Questions : « 1°) Qu'est ce qui montre, dans cette expérience, que le
  condensateur est un réservoir d'énergie? 2°) Quelle est l'opération avec laquelle le condensateur est devenu
  ce réservoir d'énergie?. 3°) Expliquer la petite durée de rotation du moteur. »
- **RC intro (p.20, VERBATIM, vue)** — « Le dipôle RC est constitué d'un résistor de résistance R associé en
  série avec un condensateur de capacité C. On se propose d'étudier la variation de la charge q du
  condensateur en fonction du temps ; lorsque la tension aux bornes du dipôle RC passe brusquement de zéro à
  une valeur constante E. L'évolution brusque de la tension constitue l'échelon de tension. » ⚠️ **[Écart :
  223433 « …dans un tel dipôle lorsque la tension à ses bornes passe brusquement de zéro à une valeur
  constante E ou inversement » — « ou inversement » (la décharge) a disparu de la phrase.]**
- **RC §1.1 (p.20, vue)** — Fig.12 (C, R, générateur E, K 1/2) ; Fig.13 : D, A, B (masse en B), Y1 en D, Y2 en A
  (flèches u_DA, u_AB) ; oscilloscope numérique à mémoire ; K en 1 → Fig.14 (une seule courbe croissante à
  palier). Questions : « 1°) Identifier la courbe obtenue sur la voie Y1 de l'oscilloscope et celle obtenue
  sur la voie Y2. 2°) La charge du condensateur est-elle instantanée ? » Interprétation : u_C = 0 avant ; K en
  1 → u_DB = E ; u_AB croît jusqu'à E ; q = Cu_AB évolue de même.
- **RC §1.2 (p.21–22, vues)** — Fig.15 circuit de charge. **Remarque p.21 (VERBATIM)** : « En l'absence
  d'oscilloscope à mémoire ou d'un système informatique d'aqcuisition [sic] de données, on peut utiliser dans
  le montage de la figure 12 un générateur basse fréquence à la place du générateur de tension continue. »
  ⚠️ [223433 : « …un générateur basse fréquence délivrant une tension en créneaux » ; « en créneaux » absent
  ici.] Fig.19–20 (p.22) : générateur à **masse flottante** (ou secteur via transformateur d'isolement), masse
  en A, Y1 : u_DA = Ri, Y2 : u_AB « au lieu de u_BA et ce, en appuyant sur le bouton INV » ; oscillogrammes (1)
  décroissant, (2) croissant. Question p.22 : « Dans la figure 20, montrer que l'oscillogramme (1) représente
  la tension u_DA aux bornes du résistor et que l'oscillogramme (2) représente la tension u_AB aux bornes du
  condensateur. »
- **RC §2.1 (p.23, vue)** — « On reprend le montage de la figure 13. Le condensateur est préalablement chargé et
  la tension à ses bornes est supposée égale à E, on bascule le commutateur dans la position 2. » [phrase
  légèrement réécrite, même sens] ; Y2 → Fig.21 (u_C décroissant). Questions : « 1°) Expliquer l'allure de
  u_C(t). 2°) La décharge du condensateur est-elle instantanée? » Interprétation : énergie emmagasinée
  progressivement dissipée dans le résistor ; q s'annule quand le condensateur est complètement déchargé.
- **RC §2.2 (p.23–25, vues)** — Fig.22. Remarque p.25 (Fig.26–27) : visualisation simultanée en décharge,
  générateur à masse flottante (note ⊙), Y1 = u_DA « positive lors de la charge, est devenue négative »,
  Y2 = u_AB (« u_BA changée de signe », positive, diminue jusqu'à s'annuler).
- **RC §3.1 influence de R (p.25–26, vues)** — montage Fig.13, B à la masse, A sur Y1 (u_C), D sur Y2 (Fig.28).
  **E = 6 V ; C = 1 μF ; R1 = 5, R2 = 10, R3 = 15, R4 = 20 kΩ** ; 5 ms/div, 1 V/div ; Fig.29a–d. Questions :
  « 1°) Dresser un tableau consignant les durées t au bout des quelles la tension u_C(t) a atteint la valeur
  4V par exemple. » (R (kΩ) 5 / 10 / 15 / 20 — t (ms) cases vides) ; « 2°) […] préciser qualitativement
  l'influence de la valeur de la résistance sur la durée t de la charge du condensateur ; montrer que la durée
  t est proportionnelle à R. »
- **RC §3.2 influence de C (p.26–27, vues)** — R = 10 kΩ ; **C1 = 0,5 ; C2 = 2 ; C3 = 5 ; C4 = 10 μF** ;
  1 V/div ; 5 ms/div (Fig.30a,b) et 50 ms/div (Fig.30c,d) ; même tableau (C (μF) 0,5 / 2 / 5 / 10 ; t vide) ;
  influence qualitative ; t ∝ C. Remarque : « Les mêmes expériences, faites avec la décharge d'un
  condensateur, conduisent aux mêmes résultats. »
- **RC §3.3 (p.28–30, vues)** — t ∝ R (C constante) et ∝ C (R constante) ⇒ ∝ RC = « constante de temps, notée
  τ » ; dimension : R = tension/intensité, C = charge/tension ⇒ RC = charge/intensité = un temps. Questions :
  p.28 « Tant au cours de la charge qu'au cours de la décharge, u_C(t) est une fonction exponentielle du temps
  d'exposant (−t/τ). En déduire que τ = RC ne peut avoir effectivement que la dimension d'un temps. » ; p.29
  « Montrer que l'intersection de la tangente à la courbe i(t) avec l'axe des abscisses donne t = τ (Fig.35a et
  Fig.35b) » ; p.30 « Montrer que les mêmes durées 4,6 τ et 6,9 τ sont indispensables pour décharger
  complètement un condensateur respectivement à 1 % et à 1 ‰ près. »

### Encadrés, définitions, lois et relations (VERBATIM — relus sur l'image de 223451 quand la page est citée « vue »)

> **Définition (1.1, p.12)** — « Un condensateur est un composant électrique constitué de deux plaques
> conductrices trés faiblement espacées et séparées par un isolant électrique. Les plaques sont désignées par
> les armatures du condensateur et le matériau isolant est appelé diélectrique. Le condensateur est
> symboliquement représenté par deux traits parallèles qui représentent les armatures (Fig.1). » […] « Étant
> un dipôle électrocinétique, le condensateur a deux bornes reliées directement à ses armatures. Dans le cas où
> les armatres sont planes et parallèles, le condensateur est dit plan. » (couche texte = 223433, 0 écart)

> **Conclusion (§3.1, p.15, vue)** — « L'intensité du courant électrique est une grandeur algébrique. Elle est
> positive si le courant circule dans le sens arbitraire choisi et négative si le courant circule dans le sens
> contraire. »

> **Définition (§3.2, p.15, vue)** — « On appelle charge q d'un condensateur ⊙, la charge de l'une de ses
> armatures, choisie conventionnellement, celle vers laquelle est orienté le sens positif du courant. »
> (note ⊙ : « Ne pas confondre entre la charge q d'un condensateur et le phénomène de charge » ; Fig.7 : i vers
> A portant q, B portant −q.)

> **Relation i–q (§3.3, p.15, vue)** — « Les grandeurs i et q sont variables au cours du temps. Entre les
> instants t et t + Δt, le courant circulant dans le sens positif, transporte la quantité d'électricité
> Δq > 0, ce qui fait augmenter la charge de l'armature A de Δq. L'intensité du courant étant la quantité
> d'électricité transportée (ou traversant une section droite) par unité de temps, on a : »
> **i(t) = lim_{Δt→0} Δq/Δt = dq/dt**

> **Relation charge–tension (§4, p.16, vue)** — « On a ainsi : » **q = C u_C**

> **Capacité (p.17)** — « La charge q d'un condensateur est proportionnelle à la tension u_C à ses bornes :
> q = C u_C. Le facteur de proportionnalité C est une grandeur qui caractérise l'aptitude du condensateur à
> emmagasiner une charge électrique q lorsqu'il est soumis à une tension u_C, appelée capacité du condensateur.
> C ne dépend que des caractéristiques géométriques du condensateur et de la nature du diélectrique. »

> **Unité et ordres de grandeur (p.17)** — « La capacité C d'un condensateur est une grandeur mesurable. Dans
> le système international d'unités, elle s'exprime en Farad (F). Le farad est la capacité d'un condensateur
> qui, soumis à une différence de potentiel de 1 V, prend une charge de 1 Coulomb. » [223433 : « de 1 C »]
> « […] le farad est une grande unité de capacité. » 1 mF = 10⁻³ F ; 1 μF = 10⁻⁶ F ; 1 nF = 10⁻⁹ F ;
> 1 pF = 10⁻¹² F ; 1 fF = 10⁻¹⁵ F. Note : « Le nom de l'unité de capacité est dédié à Michael Faraday
> (physicien et chimiste anglais, 1791-1867) ». Tableau : électrochimique μF - F ; mica, céramique pF - nF ;
> papier μF ; tantale 0,1 μF - 0,01 μF ; polypropylène nF - μF.

> **Condensateur plan (§5, p.17–18, p.18 vue)** — « La capacité d'un condensateur plan est proportionnelle à la
> surface S des armatures en regard et inversement proportionnelle à l'écartement e de ses armatures
> (Fig.10). On peut écrire : » **C = ε S/e** — « Le facteur de proportinnalité [sic] ε est une constante qui ne
> dépend que de la nature du diélectrique, on l'appelle permittivité absolue du diélectrique. Dans le système
> international d'unités, ε s'exprime en farads par mètre. La permittivité ε_o du vide est : »
> **ε₀ = 1/(36π.10⁹) (F.m⁻¹)** — « La permittivité de l'air est pratiquement égale à celle du vide. Tous les
> autres diélectriques ont une permittivité absolue plus grande que celle du vide. Pour des raisons de
> commodité de travail, on définit aussi la permittivité relative ε_r d'un diélectrique comme étant le rapport
> de sa permittivité absolue sur la permittivité du vide : » **ε_r = ε/ε₀ d'où C = ε_r ε_o S/e**. Tableau
> (ε_r ; ε en 10⁻¹¹ F.m⁻¹) : Vide, air 1 ; 0,885 · Papier paraffiné 2 - 2,5 ; 1,8 - 2,2 · Polystyrène 2 - 3 ;
> 1,8 - 2,7 · Verre 4 - 7 ; 3,5 - 6,2 · Mica 5 - 8 ; 4,4 - 7,1 · Céramique 15 - 2500 ; 13,2 - 2200.

> **Tension de claquage (§6, p.18, vue)** — « On appelle tension de claquage d'un condensateur la plus petite
> tension (en valeur absolue) faisant jaillir une étincelle entre les armatures du condensateur. » « Ainsi,
> pour éviter de détériorer un condensateur, il faut éviter d'appliquer à ses bornes une tension de valeur
> absolue voisine de la valeur de la tension de claquage indiquée par le constructeur. La deuxième valeur de
> tension indiquée sur le boitier d'un condensateur est appelée tension de service, elle est d'une valeur
> nettement inférieure à celle de claquage, c'est la tension nominale du composant. »

> **Conclusion (§7.1, p.19, vue)** — « Le condensateur est un réservoir d'énergie potentielle électrique (ou
> électrostatique). Cette énergie se manifeste, lors de la décharge du condensateur, en se transformant en
> énergie thermique dans les différents conducteurs, en énergie cinétique dans un moteur, en énergie
> lumineuse dans une diode LED par exemple... »

> **Énergie (§7.2, p.19, vue)** — « L'énergie électrostatique emmagasinée par un condensateur de capacité C,
> chargé sous une tension u, s'exprime par : » **E_C = ½ C u²** — « Avec C en farad et u en volt, E_C s'exprime
> en joule. En utilisant la relation q = C.u, on obtient d'autres expressions de E_C soit : »
> **E_C = q²/(2C) = ½ q u²** [sic : l'image imprime « ½ q u² » (exposant 2 sur u) ; 223433 imprime ½ q u ;
> lire ½ q u — coquille propre à 223451]. Formule donnée, non démontrée.

> **Conclusion (RC §1.1, p.20, vue)** — « La réponse d'un dipôle RC à un échelon de tension est la charge du
> condensateur. N'étant pas instantanée, celle-ci constitue un phénomène transitoire. »

> **Mise en équation — charge (p.21, vue)** — « En régime transitoire et pendant que le condensateur se charge,
> le circuit de la figure 12 est équivalent à celui de la figure 15. Appliquons la loi des mailles à ce
> circuit : u_DA + u_AB − E = 0, soit : Ri + u_C − E = 0. Or, i = dq/dt = C du_C/dt, d'où :
> **u_C + RC du_C/dt = E (1)** ou bien : **du_C/dt + (1/τ) u_C = E/τ avec τ = RC, (1)'** équation
> différentielle en u_C avec second membre non nul. Avec u_C = q/C et i = dq/dt, la même équation
> différentielle s'écrit : **dq/dt + (1/τ) q = E/R (2)** ou **i + (1/τ) ∫ i dt = E/R (3).** » [223451 numérote
> « (1)' » la forme en τ ; la solution est ensuite dite « de l'équation différentielle (1)' ».]

> **u_C(t) — charge (p.21, vue)** — « La solution de l'équation différentielle (1)' est de la forme :
> u_C(t) = Ae^{−αt} + B où A, B et α sont des constantes à déterminer. A t = 0, u_C(t = 0) = A + B = 0, d'où
> B = − A. Il vient : u_C(t) = A(e^{−αt} − 1). La dérivée de u_C(t) par rapport au temps s'écrit :
> du_C/dt = − αAe^{−αt}. En remplaçant du_C/dt par son expression dans l'équation (1), on trouve :
> A(e^{−αt} − 1) − ατAe^{−αt} = E ; ce qui donne : − A + (1 − ατ)Ae^{−αt} = E. En égalisant membre à membre
> cette équation qui doit être satisfaite pour toute valeur de t, on obtient : A = − E et 1 − ατ = 0 d'où
> α = 1/τ. Ainsi, avec A = − E et α = 1/τ, la tension aux bornes du condensateur s'écrit :
> **u_C(t) = E(1 − e^{−t/τ})** » (Fig.16 : croissante, asymptote E.)

> **q(t) — charge (p.22, vue)** — « L'expression de la charge q du condensateur est q(t) = C.u_C(t), d'où :
> **q(t) = Q₀(1 − e^{−t/τ}) avec Q_o = CE.** » « La courbe d'évolution de la charge q(t) présente une allure
> analogue à celle de u_C(t) (Fig.17). Lorsque t tend vers l'infini u_C(t) tend vers E et q vers Q_o, le
> condensateur porte sa charge maximale. »

> **i(t) — charge (p.22, vue)** — « On a i = dq/dt. En remplaçant q par son expression, on trouve
> i(t) = (Q_o/τ) e^{−t/τ} ou encore : **i(t) = I_o e^{−t/τ} avec I_o = E/R** » ; « La courbe de la figure 18
> représente la variation de l'intensité i(t) du courant, dans le circuit, au cours du temps. L'intensité i
> du courant est alors positive au cours de la charge du condensateur, résultat attendu du fait que le sens
> positif du courant est orienté vers l'armature située dans le circuit du côté du pôle positif du
> générateur. »

> **Conclusion (RC §2.1, p.23, vue)** — « Dans un dipôle RC, un condensateur chargé se décharge progressivement
> dans le résistor. »

> **Mise en équation — décharge (p.23, vue)** — « Le condensateur étant initialement chargé, à l'instant t = 0,
> la tension à ses bornes est égale à E. Le circuit est équivalent à celui de la figure 22. Avec l'orientation
> choisie pour le circuit, on peut écrire : u_C + u_R = 0 et u_R = Ri d'où u_C + Ri = 0. Or, i = dq/dt et
> q = Cu_C, on aura : **u_C + RC du_C/dt = 0** ou bien **du_C/dt + (1/τ) u_C = 0 (4).** On obtient une équation
> différentielle en u_C sans second membre. On obtient aussi les équations différentielles (5) et (6)
> respectivement en q et en i : **dq/dt + (1/τ) q = 0 (5) ; i + (1/τ) ∫ i dt = 0 (6).** »

> **u_C(t) — décharge (p.24, vue)** — « La solution de l'équation différentielle (4) est de la forme :
> u_C(t) = A e^{−αt} où les constantes A et α sont déterminées par les conditions initiales : A t = 0,
> u_C = E, d'où A = E. En remplaçant u_C et du_C/dt par leurs expressions dans (4), on obtient :
> − α A e^{−αt} + (1/τ) A e^{−αt} = 0, ce qui entraine : (− α + 1/τ)A e^{−αt} = 0 ∀t. D'où − α + 1/τ = 0, ce
> qui donne : α = 1/τ. Il vient finalement : **u_C(t) = E e^{−t/τ}** » (Fig.23.)

> **q(t) — décharge (p.24, vue)** — « **q(t) = Q_o e^{−t/τ} avec Q_o = CE** » ; « La courbe q(t) présente une
> allure analogue à celle de u_C(t) (Fig.24). Lorsque t tend vers l'infini, q tend vers zéro ; le condensateur
> est déchargé. »

> **i(t) — décharge (p.24, vue)** — « On a : i = dq/dt, donc : i(t) = − (E/R) e^{−t/τ} ou encore :
> **i(t) = − I_o e^{−t/τ} avec I_o = E/R** » ; « On note bien pour i(t) le signe contraire de celui de
> l'intensité du courant de charge, c'est à dire que le courant de décharge circule dans le sens contraire de
> celui de charge (Fig.25). » [Fig.25 (vue) : la courbe part du bas de l'axe, point marqué « I_o » sans signe
> moins — coquille de figure ; Fig.35b marque bien « −I_o ».]

> **Constante de temps (p.28, vue)** — **τ = RC : constante de temps**

> **Définition (p.28, vue)** — « La constante de temps τ est une grandeur caractéristique du dipôle RC, elle
> renseigne sur la rapidité avec laquelle s'établit la tension u_C = E entre les armatures du condensateur. La
> charge et la décharge du condensateur sont d'autant plus rapides que la constante de temps τ est plus
> petite. » (223433 imprimait « constatnte » ; corrigé ici.)

> **Détermination de τ (p.28–29, vues)** — « Par calcul direct : Connaissant les valeurs de C et de R, on peut
> calculer directement la valeur de la constante de temps τ = RC. » · « Détermination graphique (première
> méthode) : Pour déterminer τ, on trace la tangente à la courbe de charge ou de décharge u_C(t) au point
> d'abscisse t = 0. Cette tangente a pour équation u_C = a t, a étant son coefficient directeur dont la valeur
> est donnée par : a = (du_C/dt)_{t=0}. Or : du_C/dt = (E/τ) e^{−t/τ}, alors (du_C/dt)_{t=0} = E/τ = a.
> Finalement, l'équation de la tangente s'écrit : u_C = E t/τ. L'intersection de cette tangente avec la droite
> u_C = E donne t = τ (fig.31). » Remarque : « La même méthode de détermination graphique de τ s'applique à la
> courbe de décharge. L'intersection de la tangente à la courbe u_C(t) à l'origine avec l'axe des abscisses
> donne t = τ (fig.32). » · « Détermination graphique (deuxième méthode) : Dans le cas de la charge du
> condensateur, en remplaçant t par τ dans l'expression de u_C(t), on obtient : u_C = E(1−e⁻¹) = 0,63 E.
> Donc, par lecture graphique de l'abscisse du point de la courbe u_C(t) d'ordonnée 0,63E, on obtient la
> valeur de τ (Fig.33). τ correspond donc au temps nécessaire pour charger un condensateur à 63%. Dans le cas
> de la décharge, en remplaçant t par τ dans l'expression de u_C(t), on obtient u_C = E e⁻¹ = 0,37E. τ est
> alors l'abscisse du point de la courbe u_C(t) d'ordonnée 0,37E (Fig.34). » Remarque : « On peut déterminer τ
> en traçant la tangente à la courbe i(t) au point d'abscisse t = 0. »

> **Intérêt pratique de τ (p.29–30, vues)** — « La tension u_C aux bornes du condensateur, étant donnée par
> l'expression u_C(t) = E (1 − e^{−t/τ}) pendant la charge et par l'expression u_C(t) = Ee^{−t/τ} pendant la
> décharge, atteint respectivement les valeurs u_C = E et u_C = 0 au bout des durées t infinies respectivement
> de charge et de décharge, ce qui n'est pas physiquement pratique. On admet alors que le condensateur est
> complètement chargé ou déchargé quand la différence relative entre la valeur atteinte par u_C et la valeur
> asymptotique E (pour la charge) ou zéro (pour la décharge) ne dépasse pas 1%. » « Pour la charge par
> exemple : (E − u_C)/E ≤ 1% ce qui signifie que E − u_C ≤ 0,01 E d'où u_C ≥ 0,99 E. Or, u_C = E(1 − e^{−t/τ}).
> Donc, pour t_c = t_charge, on a : 0,99E = E(1 − e^{−t/τ}) d'où 0,99 = (1 − e^{−t/τ}), ce qui entraine
> e^{−t/τ} = 0,01, d'où Log e^{−t/τ} = Log 0,01 ou bien t_c/τ = 2Log10 = 4,6, d'où **t_c ≃ 5 τ**. » « Quand
> l'étude se veut plus précise, on exige une erreur relative ne dépassant pas 1‰. Avec un calcul semblable au
> précédent, on aboutit à t_c = 6,9 τ ≃ 7 τ pour avoir u_C = 0,999E. »

> **Récapitulation (p.30, vue)** — Durée t : 0 | τ | 4,6 τ | 6,9 τ ; Charge u_C : 0 | 0,63 E | 0,99 E | 0,999 E ;
> Décharge u_C : E | 0,37 E | 0,01 E | 0,001 E.

### L'essentiel (p.31, VERBATIM, vu sur l'image)

« ■ Un condensateur est un ensemble de deux plaques conductrices séparées par un isolant. Il se charge
lorsqu'on établit entre ses bornes une tension continue et se décharge lorsqu'on le ferme sur un récepteur.
■ En désignant par q la charge portée par l'armature du condensateur vers laquelle est orienté le sens
positif du courant, on a : **i = dq/dt** ■ La capacité C est une grandeur mesurable caractérisant la faculté
d'un condensateur à stocker une charge q sous une tension u : **q = C.u** ■ La capacité C d'un condensateur
plan est proportionnelle à la surface S en regard des armatures et inversement proportionnelle à la distance
e qui les sépare : **C = ε.S/e** où ε est la permittivité absolue du diélectrique. ■ Sous une tension u, un
condensateur de capacité C emmagasine une énergie potentielle électrique : **E_C = ½ C u²** ■ Toute décharge
d'un condensateur s'explique par une restitution d'énergie emmagasinée. ■ Un dipôle RC soumis à un échelon
de tension E répond par une évolution de la tension u_C aux bornes du condensateur régie par la loi :
**u_C(t) = E(1 − e^{−t/τ})** où τ = RC est la constante de temps du dipôle. ■ Quand un dipôle RC chargé est
fermé sur lui même, la tension u_C aux bornes du condensateur, initialement égale à E, évolue selon la loi :
**u_C(t) = E e^{−t/τ}** ■ La constante de temps τ = RC renseigne sur la rapidité de la charge et de la
décharge du condensateur. » [La coquille « C = e S/e » de 223433/223432 n'existe pas ici : 223451 imprime bien ε.]

### Exercice résolu (p.32–33 ; texte identique à 223433, p.33 vue)

**Énoncé** — Fig.1 : générateur E, R1, K (1 : charge à travers R1 ; 2 : décharge dans R2), condensateur C ;
« À l'aide d'un ordinateur, d'un capteur et d'une interface de saisie de données, on suit l'évolution
temporelle de la tension u_C ». « 1°) En plaçant le commutateur dans la position 1, on obtient la courbe u_C(t)
de la figure 2. a- Interpréter l'allure […]. b- Déterminer graphiquement le temps mis par le condensateur
pour se charger. Pour cela on suppose que le condensateur est complètement chargé quand u_C = E à 1% près.
2°) On bascule le commutateur dans la position 2, le condensateur se décharge complètement dans le résistor
de résistance R2 = 1 kΩ au bout d'une durée t = 250 ms. La courbe de décharge u_C(t) est représentée sur la
figure 3. a- Interpréter […]. b- Déterminer graphiquement la constante de temps τ2 et en déduire la valeur de
la capacité C du condensateur. 3°) Déterminer la valeur de la résistance R1. » (Fig.2 vue : u_C de 0 à 6 V,
t 0–0,8 s, tangente et point P ; Fig.3 : part de 6 V, t 50 … 200 ms ; E = 6 V se lit sur les figures.)
**Solution (p.33, vue)** — 1°a) u_C + u_R1 − E = 0 ; u_R1 = R1 i, u_C = q/C, i = dq/dt ⇒
τ1 du_C/dt + u_C = E, τ1 = R1C ; solution u_C(t) = E(1 − e^{−t/τ1}). 1°b) u_C(θ) = 0,99E ⇒ θ/τ1 = 2 log10,
θ = 4,6 τ1 ≃ 5 τ1 ; tangente à l'origine, intersection P avec u = E ⇒ **τ1 = 0,1 s, θ = 0,5 s**. 2°a)
u_C + u_R2 = 0 ⇒ τ2 du_C/dt + u_C = 0, **τ2 = R2C** (imprimé correctement ici, alors que 223433/223432 portent
« τ1 = R2C ») ; u_C(t) = E.e^{−t/τ2}. 2°b) tangente ⇒ **τ2 = 50 ms** ; C = τ2/R2 = **50 μF**. 3°) R1 = τ1/C =
**2 kΩ**.

### Exercices à résoudre (p.34–37) — 13 exercices ; réponses p.261, colonne « Chapitre 1 » (vue)

- **Ex. 1 — Vrai ou faux** (p.34, vue), 9 items (identiques) : 1°) chargé sous U, emmagasine q = CU ; 2°)
  caractérisé par sa capacité C ; 3°) « ne restitue jamais la même quantité d'énergie emmagasinée » ; 4°)
  i = dq/dt ; 5°) au cours de la charge (initialement déchargé), i maximale au début et nulle à la fin ; 6°)
  intensité maximale du courant de charge E/R ; 7°) au début de la décharge, i nulle ; 8°) τ par la tangente à
  l'origine de la décharge u_C(t) et son intersection avec l'axe des abscisses ; 9°) « Un condensateur de
  charge 2q emmagasine l'énergie : E_C = q²/2C ». Pas de réponse.
- **Ex. 2 — QCM** (p.34, vue), 6 items : I. 5 s à 1,2 mA ⇒ Q = a- 8.10⁻³ C / b- 6.10⁻³ C / c- 5.10⁻³ C ;
  II. q quadruplée si chargé sous une tension 2 fois / 4 fois plus grande / capacité 4 fois plus petite ;
  III. C = 10 μF, τ = 2 ms ⇒ R = 20 Ω / 200 Ω / 2000 Ω ; IV. τ = durée au bout de laquelle complètement chargé /
  à moitié chargé / chargé à 63 % ; V. ralentir la décharge dans R réglable : diminuer R / augmenter τ en
  augmentant R / diminuer τ en diminuant R ; VI. énergie doublée si on double la charge q / la capacité C / la
  tension u. Pas de réponse.
- **Ex. 3** (p.35, vue) : plan, deux feuilles d'aluminium, S = 1 m², ε_r = 8, e = 0,1 mm ; 1°) C ; 2°) énergie
  sous 50 V. Rép. p.261 : **1°) 0.7 μF, 2°) 8.8 10⁻³ J** [?] (recalcul ½·0,71 μF·(50 V)² ≈ 8,8·10⁻⁴ J :
  facteur 10, même erreur que 223433).
- **Ex. 4** : C = 20 μF, générateur de courant I = 1,8 μA ; 1°) q après 10 s ; 2°) a- u_AB à t = 10 s, b- énergie.
  Rép. : **18 μc [sic, μC] ; 0.9 V ; 8.1 10⁻⁶ J**.
- **Ex. 5** : C = 3 μF, R = 80 kΩ, E = 12 V ; 1°) τ ; 2°) après 2 s : a) u_C, b) i. Rép. : **0.24 s ; 12 V ;
  3.6 10⁻⁸ A**.
- **Ex. 6** : E = 6 V, C = 2 μF, R = 10 kΩ, K ; 1°) i à la fermeture ; 2°) τ ; 3°) durée pour u_C = 0,99E ; 4°)
  allure de u_C(t). Rép. : **6 10⁻⁴ A ; 20 ms ; 92 ms**.
- **Ex. 7** : R = 100 Ω, E = 5 V ; t (μs) 0 ; 0,5 ; 1 ; 1,5 ; 2 ; 3 ; 4 ; 5 — u_C (V) 0 ; 2,2 ; 3,3 ; 4,0 ; 4,3 ;
  4,7 ; 4,8 ; 4,9 ; 1°) schéma ; 2°) graphe ; 3°) τ ; 4°) C. Rép. : **3°) 1 μs ; 4°) 10⁻⁸ F**.
- **Ex. 8** : « L'équation différentielle, vérifiée par la charge q dans un circuit fermé constitué d'un
  générateur de tension de f.e.m E associé en série avec un dipôle RC, est : 0,12 dq/dt + q = 12.10⁻⁵ » (vu :
  exposant −5) ; 1°) τ ; 2°) E = 12 V ⇒ R ; 3°) C. Rép. : **0.12 s ; 12 kΩ ; 10 μF**.
- **Ex. 9** (synthèse, p.35–36, vues) : E, R, C = 10 μF ; 1°) schéma et connexions (oscilloscope numérique)
  pour u_C et u_R ; 2°) identifier les oscillogrammes (Courbe (a) croissante vers 12 V, Courbe (b)
  décroissante depuis 12 V ; u (V) 0–12 par 2, t (ms) 100–400) ; 3°) E et τ ; 4°) R. Rép. : **3°) 12 V,
  150 ms ; 4°) 15 kΩ**.
- **Ex. 10** (p.36, vue) : C = 22 μF, E = 6 V (alimentation stabilisée), R = 1 kΩ (schéma N, P, K, D, B, A) ;
  déchargé, K fermé à t = 0 ; 1°) q charge de l'armature B, sens positif pour i = dq/dt ; 2°) équation
  différentielle en q ; 3°) q(t) = α.(1 − e^{−t/β}) : a- expressions littérales et valeurs de α, β ; b- i(t) ;
  4°) a- « Déterminer l'instant t_{1/2} pour lequel q(t) = ½ CE. Comparer cet instant à la constante de
  temps τ. » b- « A quel instant t a-t-on q(t) = CE/4 ? » Pas de réponse.
- **Ex. 11** (p.36–37, vues) : C, R en série, K (1 : générateur E ; 2 : décharge), points A, B, G, interface +
  ordinateur ; K en 1 depuis longtemps ; courbe u (V) décroissante depuis 5 V, t (ms) 0–80 ; 1°) état à t = 0
  (K en 2) ; 2°) la courbe ; 3°) manipulation ; 4°) signe de i en décharge ; 5°) relations i–u_BG, q_A–u_AB,
  i–q_A, u_BG–u_AB ; 6°) montrer (1/α) du_AB/dt + u_AB = 0, α en fonction des caractéristiques (ici « u_AB »
  minuscule : la coquille « U_AB » de 223433 n'existe pas). Pas de réponse.
- **Ex. 12** (p.37, vue) : C = 5 μF chargé sous u_AB = U_o > 0, inséré dans le circuit (C ∥ R, voie Y en A,
  B à la masse, interrupteur) ; 2,5 ms/div et 2 V/div ; 1°) équation en u_AB ; 2°) R1 = 500 Ω → courbe 1,
  R2 → courbe 2 (axes sans valeurs chiffrées ; courbe 2 au-dessus) : a- U_o ; b- résistance la plus grande,
  méthode et calcul de R2 ; 3°) a- énergie emmagasinée ; b- énergie E1 dissipée dans R1 ; c- E1 varie-t-elle
  si R1 → R2 ? Pas de réponse.
- ⚠️ **Ex. 13 — Étude de texte « Le défibrillateur cardiaque »** (p.37, vue) — **texte identique** (choc
  électrique sur le thorax, fibrillation ; « circuit à choc exponentiel tronqué » ; C = 32.10⁻⁶ F, U ≈ 5 kV ;
  libération « en une dizaine de milli-secondes » ; résistance du thorax ≈ 75 ohms chez l'adulte, mesurée par
  le défibrillateur par des courants de faible intensité ; niveau d'énergie adapté « avec le moins d'effets
  délètères » [imprimé « élètères »]) **mais QUESTIONS RÉÉCRITES** (VERBATIM) : « 1°) Préciser l'utilité d'un
  défibrillateur cardiaque. 2°) Montrer que le défibrillateur et le thorax peuvent être assimilés à un dipôle
  RC. 3°) Décrire brièvement, le principe de fonctionnement d'un défibrillateur cardiaque. 4°) Trouver une
  explication à l'expression “circuit à choc exponentiel tronqué” utilisée dans le texte. » — **plus aucun
  calcul** : 223433 demandait « 2°) Calculer la constante de temps τ du circuit. 3°) Calculer l'ordre de
  grandeur de l'énergie emmagasinée par le condensateur ». Pas de réponse. (Les données numériques restent
  dans le texte : une mission peut toujours faire calculer τ = 75 × 32·10⁻⁶ = 2,4 ms et E ≈ ½CU² = 400 J —
  calculs NON demandés par ce manuel.)

**Fiche technique (p.38–39)** — « Mesure d'une tension continue aux bornes d'un condensateur » : texte de
223433 (résistance R_v du voltmètre ; numérique ≈ 10 MΩ ; aiguille ≈ 20 kΩ/V soit 200 kΩ sur 10 V ; C = 5600 μF
→ 56000 s ; suiveur de tension TL081 ≈ 10¹² Ω, C = 10 nF → 10⁴ s ; oscilloscope (1 MΩ, 50 pF), R = 20 kΩ,
C = 125 nF : u = R_osc/(R + R_osc)·E(1 − e^{−t/τ}), τ = R·R_osc/(R + R_osc)·C, erreur 2 % ; R_oscC = 125 ms ;
montage par u_C = E − u_R). Écarts mineurs : titre en minuscules ; « un montage suiveur de tension » (au lieu
de « un montage électronique particulier appelé suiveur de tension ») ; source réduite à « D'après
web.ac-reims. » (l'URL complète a disparu).
**En savoir plus (p.40–41)** — « La foudre et les paratonnerres » (texte identique ; d'après Encarta 2006).

### Écart avec la référence (223433, Sciences expérimentales)

- **Ce que ce manuel ajoute** : **rien** en notions. Seules additions de forme : équation numérotée « (1)' »
  (p.21) ; phrase « la tension à ses bornes est supposée égale à E » (p.23) ; « 1 Coulomb » en toutes lettres.
- **Ce qu'il retire** :
  1. Objectif p.10 : « à partir des courbes de réponse u_C(t) ou i(t) » (le cours p.29 enseigne pourtant la
     tangente à i(t) et la question Fig.35a/35b : **rien à retirer du cours**).
  2. §4 p.16 : la valeur **k = 0,3 V.s⁻¹** (la question 4°) « que l'on calculera » demeure ; Fig.9 sans
     graduation) — la mission doit faire calculer k à partir du tableau.
  3. Introduction du dipôle RC p.20 : « ou inversement ».
  4. Remarque p.21 : « délivrant une tension en créneaux » (le GBF reste).
  5. **Ex. 13** : les deux questions de calcul (τ du circuit ; ordre de grandeur de l'énergie) remplacées par
     des questions qualitatives (utilité, principe de fonctionnement).
  6. Fiche technique : URL source.
- **Coquilles corrigées dans 223451** (présentes dans 223433) : « constatnte » (p.28) ; « τ1 = R2C » de
  l'exercice résolu (ici τ2 = R2C) ; « e S/e » de L'essentiel (ici ε.S/e) ; « U_AB » de l'ex. 11 6°).
  **Coquille propre à 223451** : « E_C = q²/2C = ½ q u² » (p.19 ; lire ½ q u) ; Fig.25 « I_o » sans signe.
- **Identiques** : 13 exercices (énoncés et données des ex. 1–12), réponses ex. 3–9 (p.261 = p.316 de 223433,
  y compris l'erreur ×10 de l'ex. 3 et « μc »), exercice résolu, figures Fig.1–35, valeurs des §3.1/3.2
  (E = 6 V, C = 1 μF, R = 5/10/15/20 kΩ ; R = 10 kΩ, C = 0,5/2/5/10 μF ; 5 et 50 ms/div ; 1 V/div), tableau
  I = 0,144 mA.

### Bornes de scope (chapitre 1, section Sciences techniques)

- ✅ **INCLUS** (mêmes bornes que Sciences exp., au détail près des écarts ci-dessus) :
  - Condensateur : définition (armatures, diélectrique), symbole, condensateur plan ; types usuels ; ordres de
    grandeur de C par type.
  - Charge et décharge qualitatives (galvanomètre balistique, électrons, +q / −q) ; le condensateur stocke des
    charges.
  - Intensité algébrique (sens positif arbitraire ; DEL tête-bêche ; signe de u_R = Ri) ; charge q d'un
    condensateur ; **i = dq/dt**.
  - Charge à **courant constant** : q = I.t, u_C = kt (k à calculer sur le tableau), **q = C u_C**, C = I/k ;
    **farad** et sous-multiples mF, μF, nF, pF, fF.
  - **C = εS/e**, ε₀ = 1/(36π·10⁹) F.m⁻¹, **ε_r = ε/ε₀**, C = ε_r ε₀ S/e ; tableau de permittivités.
  - Tension de claquage, tension de service (nominale).
  - Énergie : réservoir d'énergie potentielle électrique ; **E_C = ½Cu² = q²/2C = ½qu** (formule donnée) ;
    énergie dissipée par effet Joule (ex. 12).
  - Dipôle RC : échelon, phénomène transitoire ; **équations différentielles** en u_C, q, i (avec ∫ i dt),
    charge et décharge ; résolution par **solution de forme imposée** Ae^{−αt} + B / Ae^{−αt} et identification ;
    identification τ, R, C sur une équation numérique (ex. 8, 10).
  - **u_C(t), q(t), i(t)** en charge (Q₀ = CE, I₀ = E/R, i > 0) et en décharge (i = −I₀e^{−t/τ}) ; allures ;
    calcul à un instant donné ; instant où q atteint une fraction de CE (ex. 10, Log).
  - Oscilloscope numérique / à mémoire (voies, masse, bouton INV, masse flottante, u_DA = Ri image de i) ; GBF
    (mention) ; acquisition par ordinateur.
  - Influence de R et de C (t ∝ R, t ∝ C) ; **τ = RC**, dimension d'un temps ; τ par calcul, **tangente à
    l'origine** (u_C charge/décharge, i(t)), **0,63 E / 0,37 E** ; **4,6 τ ≃ 5 τ (1 %)**, **6,9 τ ≃ 7 τ (1 ‰)** ;
    tableau récapitulatif.
  - Calculs types : C plan, q = It, u = q/C, E_C ; τ, R, C ; I₀ = E/R ; lecture graphique de E et τ ;
    défibrillateur et flash en **lecture qualitative** (ex. 13 : utilité, modèle RC, principe, « choc
    exponentiel tronqué »).
- ⛔ **EXCLU** :
  - Associations de condensateurs, capacité équivalente ; champ électrique entre armatures ; démonstration
    de C = εS/e et de E_C = ½Cu².
  - Séparation des variables / intégration générale ; notation « ln » (le manuel écrit « Log »).
  - Réponse à un signal créneau (la mention « en créneaux » a même disparu de la remarque p.21) ; régime
    sinusoïdal ; dipôles RL et RLC (chapitres suivants).
  - Influence de E sur la durée de charge ; t_{1/2} = τ·Log2 en résultat de cours (ex. 10 seulement).
  - **Calcul de τ et de l'énergie du défibrillateur** : n'est plus demandé par ce manuel (ex. 13) — possible
    en mission dérivée, pas en reprise.
  - Suiveur de tension, impédance d'entrée de l'oscilloscope, résistance du voltmètre : fiche technique
    seulement ; foudre : lecture.

### Lecture

- **Couche texte lue** (`scratchpad/txt/223451/NNN.txt`, et `pdftotext` brut) : p.4, 10 à 41 (32 pages) et 261.
  **Comparaison mot à mot scriptée** avec 223433 p.10–41 (n-grammes de 4 mots dans les deux sens + difflib
  sur la couche brute) : seuls écarts de contenu = ceux listés ci-dessus ; tout le reste = coupures,
  légendes déplacées, recomposition.
- **Pages vues sur l'image (110 dpi, 223451P00)** : **23** — 10, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27,
  28, 29, 30, 31, 33, 34, 35, 36, 37, 261 (toutes les pages à formule ou à écart sauf 17 ; p.17 : couche texte,
  ε perdu, rétabli d'après p.18 et p.31 vues). Diff de pixels avec 223433 : inopérant (recomposition, aucune
  page pixel-identique).
- **Écarts couche texte ↔ image** : p.15 l'encadré i(t) = lim Δq/Δt n'existe que sur l'image ; p.17–18 ε, ε₀,
  ε_r perdus (« 0 = 1/36π.10⁹ », « r = ») ; p.19 « ½ q u² » (l'exposant est bien sur l'image) ; p.21–24 α, τ,
  exposants −t/τ, ∫, ∀ éclatés ; p.28–30 (du_C/dt)_{t=0}, ≤, ≥, ≃, « 1 ‰ » dégradés ; p.35 ex. 8 « 12.10⁻⁵ »
  (exposant éclaté) ; p.36 q(t) = ½CE et CE/4 éclatés ; p.261 colonnes mêlées chapitres 1–2.
- **Doutes [?]** :
  1. Réponse ex. 3 2°) « 8.8 10⁻³ J » : recalcul 8,8·10⁻⁴ J (facteur 10, hérité de 223433).
  2. p.19 « ½ q u² » : coquille propre à 223451 (lire ½ q u ; q²/2C = ½Cu² = ½qu).
  3. p.16 : k n'est plus donné et Fig.9 non graduée ; k ≈ 0,3 V.s⁻¹ se déduit du tableau (9,2/30 ≈ 0,307).
  4. Fig.25 p.24 : « I_o » marqué au bas de la courbe sans signe moins.
  5. Ex. 12 : graphe sans valeurs ; aucune réponse ; ex. 1, 2, 10–13 sans réponse ; tableaux §3.1/3.2 vides.
  6. Le programme officiel de la section **Sciences techniques** n'est pas au corpus (R-3) : bornes établies
     sur le manuel seul.

<!-- fin chapitre 1 -->
