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

## 2.2 Chapitre 2 — La bobine ; le dipôle RL (manuel 223451, p.42–75)

> **Constat d'ensemble** : même chapitre que 223433 p.42–77 (mêmes deux parties, mêmes manipulations, mêmes
> données numériques, mêmes Fig.1–33, même exercice résolu, mêmes 14 exercices aux mêmes numéros, même « En
> savoir plus »), **recomposé sur 34 pages au lieu de 36**. **Les 2 pages « en moins » ne sont pas du contenu
> retiré** : (i) dans la partie A, le §6 « Applications » (seul sur la p.56 de 223433) remonte en bas de la
> **p.55** ; (ii) dans la partie B, le texte est resserré (p.57–60) et les méthodes graphiques de τ (p.65–66
> de 223433, dont la p.66 n'a pas de couche texte) tiennent sur la **seule p.64**. Toutes les pages de
> 223433 ont leur correspondant (couverture de chaque page de référence par trigrammes 0,56–1,00 ; p.66 et p.73
> de 223433 sont sans couche texte et ont été retrouvées sur l'image de 223451 p.64 et p.71). **Écarts de
> contenu réels** (détail en « Écart avec la référence ») : objectif τ reformulé, un prérequis retiré, les
> mentions de l'**ordinateur** effacées du cours (p.58, p.60–61), renvoi « page 54 » supprimé, notation u_AB
> unifiée au §5, **ex. 12 modifié** (R₀ = 50 Ω au lieu de R = r + R₀ = 50 Ω), **questions de l'ex. 14
> réécrites**, et **réponses des ex. 5, 7 et 12 absentes** de la p.261.
> Section de référence : `bac-sciences-exp/physique.md` § 2.2 (l.585–1102) ; modèle : `bac-math` § 2.2.

Bandeau « Evolution de systèmes ◆ La bobine ; le dipôle RL » (sur toutes les pages, y compris p.55 où
223433 imprimait « …systèmes électriques »). Deux parties titrées : « L'INDUCTION ÉLECTROMAGNÉTIQUE »
(p.44–55, §1 à 6) et « LE DIPÔLE RL » (p.56–64, §1 à 3) ; L'essentiel (p.65) ; Exercices (exercice résolu
p.66–68 ; tests p.69 ; application p.70–71 ; synthèse p.72–74) ; En savoir plus (p.75). Pas de fiche
technique.

**Page d'ouverture (p.43)** — « LA BOBINE / LE DIPÔLE RL », n° 2 ; photo d'un transformateur, légende « Même
les gros transformateurs utilisent des bobines » ; « ◆ Pourquoi, les transformateurs ne peuvent pas être
utilisés en courant continu ? ◆ Comment fonctionnent les ralentisseurs électromagnétiques des véhicules
“poids lourds” ? » (identique).

**Objectifs (p.42, VERBATIM, vu)** — « ◆ Mettre en évidence expérimentalement le phénomène d'induction
électromagnétique. ◆ Appliquer la loi de Lenz. ◆ Reconnaître les facteurs dont dépend la f.e.m.
d'auto-induction. ◆ Calculer l'énergie emmagasinée dans un solénoïde. ◆ Établir, pour un dipôle RL soumis à
un échelon de tension, l'équation différentielle qui régit les variations de l'intensité i du courant
parcourant la bobine en fonction du temps. ◆ Déterminer graphiquement la constante de temps τ = L/R à partir
de la courbe u_L(t) ou i(t) d'un dipôle RL. » [223433 : « à partir des courbes de réponse u_L(t) ou i(t) ».]

**Prérequis (p.42, vu)** — SAVOIR : « Définir un champ magnétique. Définir le vecteur champ magnétique.
Définir un champ magnétique uniforme. Enumérer les caractéristiques d'un champ magnétique créé par un courant
continu circulaire (solénoïde). » ⚠️ [223433 ajoute « Définir une ligne de champ magnétique » : **retiré** ;
la coquille « hamp » de 223433 est corrigée.] SAVOIR FAIRE (identique) : « Identifier les pôles d'un aimant
et les faces d'une bobine. Mettre en évidence expérimentalement l'existence d'un champ magnétique. Déterminer
les caractéristiques d'un vecteur champ magnétique. Reconnaître un champ magnétique uniforme à partir de la
forme de son spectre. »

**Plan** (titres lus dans le corps, identiques à 223433) — *L'induction électromagnétique* : 1 Le phénomène
d'induction (1.1 aimant-bobine, p.44–45 ; 1.2 autre mode, p.45–46) · 2 Loi de Lenz (p.46–48) · 3 La f.e.m.
d'induction (p.48) · 4 L'auto-induction (4.1 mise en évidence, p.48–49 ; 4.2 f.e.m. d'auto-induction
[imprimé « ÉLOCTROMOTRICE », p.49–51] ; 4.3 facteurs de l'inductance, p.51–52 ; 4.4 relation tension-intensité,
p.52) · 5 Énergie magnétique (p.53–55) · 6 Applications (6.1 alternateurs ; 6.2 transformateurs, p.55).
*Le dipôle RL* : 1 Réponse à un échelon (1.1 p.56–57 ; 1.2 p.57–59) · 2 Rupture du courant (2.1 p.59–60 ;
2.2 p.60–61) · 3 Influence des grandeurs caractéristiques (3.1 R, p.61–62 ; 3.2 L, p.62–63 ; 3.3 constante
de temps, p.63–64).

Texte d'introduction (p.44, identique) : « Une bobine est un dipôle électrocinétique constitué d'un
enroulement dans le même sens, de fil conducteur recouvert d'un vernis isolant. De ce fait, elle a une
résistance électrique interne. Un tel dipôle placé dans un circuit électrique, se comporte-t-il alors comme
un résistor vis à vis du courant électrique ? La bobine est-elle, comme le condensateur, un réservoir
d'énergie ? »

### Partie A — L'induction électromagnétique : manipulations (texte identique à 223433 p.44–56 sauf ⚠️)

- **1.1 Expérience 1** (p.44) — bobine fermée sur un milliampèremètre à zéro central « sensible aux courants
  très brefs » (Fig.1) ; approcher un pôle d'un barreau aimanté : déviation dans un sens (Fig.2a), retour à
  zéro dès que cesse le déplacement ; éloigner : sens contraire (Fig.2b) ; mêmes observations en déplaçant la
  bobine. Remarque : mieux avec un « galvanomètre balistique ».
- **1.1 Expérience 2** (p.44–45) — bobine (B1) fermée sur un résistor R (Fig.3, A, M) ; voie Y1 d'un
  oscilloscope à mémoire → u_R(t) ; approche du pôle nord : oscillogramme 1 (Fig.4a, impulsion négative) ;
  éloignement : oscillogramme 2 (Fig.4b, impulsion positive) ; approche plus rapide : « pic plus prononcé ».
  Questions : 1°) que se passe-t-il dans la bobine ? 2°) recours à u_R(t) pour suivre i ; 3°) facteurs dont
  dépendent les propriétés du phénomène. Conclusion (p.45) : « Avec un déplacement relatif bobine-aimant, on
  peut produire un courant électrique dans la bobine en circuit fermé. Un tel courant électrique est appelé
  courant induit, alors que l'aimant est appelé inducteur. L'intensité du courant induit est d'autant plus
  grande que le déplacement relatif bobine-aimant est plus rapide. »
- **1.2 Autre mode** (p.45–46) — solénoïde (B2) de plus grand diamètre alimenté par un GBF, (B1) à l'intérieur
  (Fig.5) ; Y1 → u_R, Y2 → u du générateur ; tension sinusoïdale sur (B2) → tension « de forme semblable » sur
  (B1) (Fig.6) ; avec une tension continue, « il ne se passe plus rien dans la bobine (B1), une fois le courant
  y est établi ». Constatation (courant inducteur, circuit inducteur) et interprétation (« champ magnétique
  inducteur »), identiques.
- **2 Loi de Lenz** (p.46–48) — expérience 2 avec le **pôle sud** : approche (Fig.7a) → Fig.7c impulsion
  positive ; éloignement (Fig.7b) → Fig.7d négative. Questions p.47 : 1°) signe de u_R, sens du courant induit ;
  2°) vecteur champ b⃗ du courant induit, nom de la face ; 3°) parmi 4a, 4b, même sens que 7c, 7d ; 4°) le
  courant induit s'oppose au déplacement et à la variation de ‖B⃗‖. Tableau p.47 (approche pôle N / pôle S :
  sens de B⃗, ‖B⃗‖ augmente, face nord / face sud présentée, répulsion, b⃗ opposé à B⃗) et question p.48
  (éloignement : attraction, b⃗ de même sens que B⃗) identiques. Remarque : « Le champ magnétique créé par le
  courant induit est appelé champ induit. »
- **3 f.e.m. d'induction** (p.48) — « une f.e.m. délocalisée ; elle est là, partout dans le circuit induit.
  Elle prend naissance dans le circuit avec la cause et cesse avec la cause. Si le circuit induit est ouvert,
  la f.e.m. se manifeste par l'apparition d'une tension à ses bornes. Cette force électromotrice est appelée
  force électromotrice d'induction ou force électromotrice induite. »
- **4.1 Auto-induction** (p.48–49, p.49 vue) — Fig.8 : E, K, (R ajustable + lampe L1) ∥ (bobine à noyau de fer
  doux + lampe L2) ; L2 n'atteint son éclat maximal « qu'avec un retard de quelques millièmes de secondes ».
  Questions : « 1°) A la fermeture de l'interrupteur K, les deux lampes sont-elles parcourues par des courants
  électriques de même intensité ? 2°) Préciser l'influence de la bobine sur l'intensité du courant dans la
  lampe L2, lors de la fermeture du circuit ? » [223433 : « Quelle est l'influence… »]. Interprétation :
  auto-induction (« le circuit induit est lui même le circuit inducteur »), f.e.m. auto-induite.
- **4.2 f.e.m. d'auto-induction** (p.49–50, vues) — Fig.9–10 : R₀ + bobine longue (B1) (r ≪ R₀) + GBF à masse
  flottante ; A → Y1, C → Y2, masse en B ; u_AB (Y1) et u_BC (Y2, bouton INV au lieu de u_CB) ; Fig.11
  (« tesions » [sic]) : u_AB triangulaire, u_BC carrée. Questions : « 1°) Donner les expressions des tensions
  u_AB et u_BC. 2°) Par exploitation des oscillogrammes de la figure 11 : a- exprimer les tensions u_AB et u_BC,
  entre les instants t1 = 0 et t2 = T/2, en fonction du temps. b- En déduire l'expression de la f.e.m.
  d'auto-induction en fonction de l'intensité i du courant parcourant la bobine. » Raisonnement (p.50, vu,
  identique) : u_AB = R₀ i ; u_BC = − e + r i ≃ − e ; t ∈ [nT, nT + T/2] : u_BC = + U₀, e = − U₀ ;
  t ∈ [nT + T/2, (n+1)T] : u_BC = − U₀, e = + U₀ ; « e = ± U₀ (1) » ; u_AB = a₁t + b₁, i = (a₁/R₀)t + b₁/R₀ ;
  u_AB = a₂t + b₂ ; « Or a₂ = − a₁ … Donc, di/dt = ± a₁/R₀ (2) » ; « e/(di/dt) = − U₀R₀/a₁ » ; « e = − L di/dt,
  où L = U₀R₀/a₁ est une constante positive appelée inductance. »
- **4.3 Facteurs de l'inductance** (p.51, vue) — tableau identique : (B1) N = 500, ℓ = 20 cm, D = 10 cm ;
  (B2) 500, 30, 10 ; (B3) 500, 20, 15 ; (B4) 250, 20, 10 ; Fig.12a–d (créneau u_BC : (B3) le plus ample, (B4)
  le plus petit, (B2) < (B1)). Questions : « 1°) a- montrer que l'inductance L de la bobine augmente avec N
  tandis qu'elle diminue lorque [sic] ℓ augmente. b- déterminer l'influence de la section de la bobine sur son
  inductance. 2°) Préciser parmi les oscillogrammes de la figure 12 ceux qu'il faut comparer avec les
  oscillogrammes de la figure 11 pour montrer si l'inductance de la bobine dépend de la fréquence du GBF. »
- **4.4 Relation tension-intensité** (p.52, vue) — symbole (Fig.13a « (L,r) »), modèle équivalent (Fig.13b, 14a,
  14b) ; « u_AB = u_AC + u_CB. Par application de la loi d'Ohm : u_AB = − e + r i. Or, e = − L di/dt. Ainsi :
  **u_AB = L di/dt + r i** » (encadré rouge). Remarque : variation très brusque ⇒ L di/dt l'emporte ; tension
  « pratiquement égale à L di/dt ».
- **5 Énergie magnétique** (p.53–55, vues) — Fig.15 : bobine (B) L = 10 mH (« bobine de 500 spires par
  exemple »), r ; E = 6 V ; diode D ; C = 5 μF ; voltmètre numérique ; milliampèremètre (« milliampèremère »
  [sic]). K fermé : I = 240 mA, tension nulle aux bornes du condensateur ; après ouverture : « tension u_AB
  négative ». Questions (p.53) : « 1°) Lorsque le circuit est fermé, la diode est-elle passante? justifier la
  réponse. 2°) Déterminer la résistance interne r de la bobine. 3°) Interpréter l'apparition de la tension
  négative u_AB aux bornes du condensateur après l'ouverture de l'interrupteur K et justifier l'utilisation du
  voltmètre numérique. 4°) Montrer que la bobine emmagasine de l'énergie quand on ferme K. 5°) Préciser
  l'importance de la diode dans un circuit renfermant une bobine. » ⚠️ [223433 nommait cette tension u_AM dans
  la manipulation et la question 3°, u_AB dans l'interprétation : **223451 écrit u_AB partout** (doute n°1 de
  la référence levé).] Interprétation : u_NM = L di/dt + ri (encadré) ; en régime permanent u_NM = ri,
  « l'énergie mise en jeu par la bobine est une énergie consommée par effet Joule » ; courant induit bref
  « dans le même sens que le courant permanent » ; « p = + u_NM.i, ce qui donne : p = r.i² + Li di/dt » ;
  encart (p.54) « p = ri² + Li di/dt = ri² + d/dt(½Li²) ; ri² : puissance dissipée par effet Joule ;
  d/dt(½Li²) : puissance magnétique p_L ; Or p_L = dE_L/dt. Donc, E_L = ½L.i² » ; la bobine « joue ainsi le rôle
  de générateur » ; à l'ouverture, elle restitue toute son énergie au condensateur (la diode l'empêche de se
  décharger dans la bobine). Étincelle de rupture (p.54–55) : « de l'ordre de 1ms » ; condensateurs pour
  récupérer l'énergie ; exemples : « Allumeur électrique de cuisinières à gaz, dispositif de soudage par arc
  électrique, dispositif d'amorçage de tube néon... ». (r non chiffré par le manuel : I = 240 mA, E = 6 V.)
- **6 Applications** (p.55, vue) — introduction : « Les applications de l'induction électromagnétique sont très
  nombreuses. Ici, on cite essentiellement les alternateurs […] et les transformateurs pour élever ou abaisser
  une tension alternative. » 6.1 alternateur (énergie mécanique → électrique ; induit mobile / fixe ;
  alternateur de voiture Fig.16 : stator induit, rotor aimant multipolaire ; fréquence liée à la rotation).
  6.2 transformateur (Fig.17) : « Comme on a vu en deuxième année secondaire, le transformateur […] est un
  quadripôle qui permet d'abaisser ou d'augmenter une tension alternative » ; ne fonctionne qu'en alternatif
  car « en courant continu, le primaire créerait un champ magnétique constant au cours du temps. Par
  conséquent, il ne pourrait rien induire dans le secondaire. »

### Partie B — Le dipôle RL : manipulations (texte identique à 223433 p.57–66 sauf ⚠️)

Définition (p.56) : « On appelle dipôle RL l'association en série d'une bobine d'inductance L, de résistance r
et d'un résistor de résistance R₀, R étant la résistance totale R₀ + r du dipôle. »

- **1.1 Établissement — expérience** (p.56–57, p.57 vue) — générateur idéal **E = 6 V**, bobine **L = 0,1 H,
  r = 10 Ω**, résistor **R₀ = 40 Ω**, diode D, K (Fig.18) ; A → Y1, B → Y2 d'un oscilloscope à mémoire « (ou à
  une interface d'acquisition informatique de données) » ; Fig.19 : chronogrammes (1) u_AM et (2) u_BM.
  Questions : « 1°) La réponse visualisée du dipôle RL à un échelon de tension représente une intensité d'un
  courant qu'on demande d'identifier. 2°) Identifier parmi les chronogrammes (1) et (2) celui qui représente
  l'intensité i(t) […]. 3°) Déterminer graphiquement la valeur maximale I_o […] et la comparer à la valeur E/R.
  4°) Quelle est la raison pour laquelle le courant continu s'établit dans la bobine avec un certain retard […] ?
  5°) Quelle serait l'allure de u_BM(t) ainsi que sa valeur maximale si la résistance interne de la bobine était
  nulle ? 6°) Quel est le rôle de la diode D […] ? » Interprétation : u_AM = E instantanément ; u_R₀ croît
  jusqu'à U₀ < E (régime transitoire) puis constante (régime permanent, Fig.20) ; i = u_R₀/R₀ ; I₀ = U₀/R₀ ;
  « on peut constater que I₀ = E/R » ; u_AB = rI : « la bobine n'est plus le siège d'une f.e.m.
  d'auto-induction ; elle se comporte alors comme un résistor de résistance égale à sa résistance interne r. Si
  r = 0, u_AB = 0. Or u_AB + u_BM = E, d'où u_R₀ = u_BM = E. »
- **1.2 Étude théorique** (p.57–59, vues) — Fig.21 ; loi des mailles u_AB + u_BM − E = 0 ⇒ u_AB + u_BM = E (1) ;
  u_AB = L di/dt + ri ; u_BM = R₀.i ; « L di/dt + Ri = E (2), avec R = R₀ + r » ; « di/dt + (R/L)i = E/L » ;
  « di/dt + (1/τ)i = E/L (3), avec τ = L/R ». Analogie avec « du_C/dt + (1/τ)u_C = E/τ (équation (1) de la page
  22) » [⚠️ renvoi conservé tel quel, mais dans 223451 cette équation est en p.21 et numérotée (1)' — renvoi
  périmé]. Solution i(t) = Ae^{−αt} + B ; i(0) = 0 ⇒ i(t) = A(e^{−αt} − 1) ; di/dt = −αA.e^{−αt} ;
  « −A/τ = E/L, d'où A = −E/R » ; « Ae^{−αt}(1/τ − α) − A/τ = E/L (4) » ; « Ae^{−αt}(1/τ − α) = 0 quel que soit
  t » ⇒ α = 1/τ ; **i(t) = (E/R)(1 − e^{−t/τ}), avec τ = L/R** (Fig.22) — « (courbe pouvant être tracée à
  l'ordinateur avec un logiciel approprié) ». Tension aux bornes de la bobine (p.58–59) : u_AB =
  L(E/(Rτ)).e^{−t/τ} + r(E/R)(1 − e^{−t/τ}) = E.e^{−t/τ} + r(E/R)(1 − e^{−t/τ}) ; « L'évolution de la tension
  u_AB, aux bornes de la bobine, au cours du temps est donnée par la figure 23. » ⚠️ [223433 : « Avec un
  logiciel approprié, le tracé de u_AB(t) à l'ordinateur donne la courbe de la figure 23 ».] « u_AB(0) = E » ;
  « lim_{t→∞} u_AB = (r/R)E » ; Remarque : « Si r = 0, on aura : u_AB = Ee^{−t/τ}. Dans ces conditions
  lim u_AB = 0. » Questions (p.59) : « 1°) Reprendre le schéma du montage de la figure 18 et y introduire les
  modifications de branchement indispensables à la visualisation de la tension u_AB aux bornes de la bobine au
  lieu de celle aux bornes du résistor. 2°) Refaire l'expérience et vérifier que la courbe u_AB(t) enregistrée
  à l'écran de l'oscilloscope est la même que la courbe théorique de la figure 23. »
- **2.1 Rupture — expérience** (p.59–60, vues) — montage Fig.18, régime permanent, on ouvre K : Fig.24 (u_R₀
  décroissante). Questions : « 1°) Expliquer l'allure de la courbe de la tension u_R₀. 2°) La rupture du courant
  dans le circuit est-elle instantanée ? Pourquoi ? 3°) Que se passerait-il au niveau de l'interrupteur K s'il
  n'y avait pas de diode ? » Interprétation : u_AM = E = RI, u_BM = R₀I, diode non passante ; courant
  transitoire « dans le même sens que celui établi avant la rupture ». Sans diode (p.60) : étincelle de
  rupture ; « Par conséquent, comme il a été signalé précédemment, il faut absolument éviter de réaliser de
  telles expériences sans la diode (surtout avec une bobine de grande inductance). Exemple : Avec L = 1 H,
  I = 500 mA, e = − L di/dt ≃ − L Δi/Δt. Δt ≃ 1 ms, ce qui donne e ≃ 500 V ! » ⚠️ [223433 renvoyait au
  « paragraphe 5 de la première partie du présent chapitre page 54 » : renvoi remplacé par « comme il a été
  signalé précédemment ».]
- **2.2 Rupture — théorie** (p.60–61, vues) — Fig.25 (bobine A–B, R₀ B–M, diode D) ; « u_AB + u_BM = 0 (1) » ;
  « u_AB = L di/dt + r.i et u_BM = R₀.i » ; « L di/dt + R.i = 0 avec R = R₀ + r » ; « di/dt + (1/τ).i = 0 (2),
  avec τ = L/R : équation différentielle en i à coefficient constant [sic] et à second membre nul » ;
  i(t) = A.e^{−αt} ; i(0) = A = I₀ = E/R ; « −αAe^{−αt} + (1/τ)Ae^{−αt} = 0, d'où Ae^{−αt}(−α + 1/τ) = 0 ∀t » ;
  α = 1/τ ; **i(t) = (E/R)e^{−t/τ} avec R = R₀ + r et τ = L/R** ; « Le tracé de la courbe avec un logiciel
  approprié donne le graphique de la figure 26. » Questions (p.61) : « 1°) Montrer par deux méthodes différentes
  que, lors de la rupture du courant dans le dipôle RL du circuit schématisé dans la figure 25, la tension aux
  bornes de la bobine évolue selon la loi : u_AB = (r/R − 1) E.e^{−t/τ}. 2°) Vérifier que la courbe d'évolution
  de u_AB est celle de la figure 27. 3°) Comparer la valeur de u_AB à t = 0 avec la valeur qu'elle avait juste
  avant l'ouverture du circuit et en déduire que si r = 0, u_AB passe de zéro à la valeur (−E). » ⚠️ [223433 :
  « 2°) Vérifier à l'ordinateur que… » — « à l'ordinateur » supprimé.] (Fig.27 : u_AB part de −R₀E/R, tend
  vers 0.)
- **3.1 Influence de R** (p.61–62, vues) — L = 0,2 H ; **R₁ = 210 Ω ; R₂ = 230 Ω ; R₃ = 270 Ω ; R₄ = 350 Ω** ;
  1 ms/div, 1 V/div (Fig.28a–d). Questions : « 1°) Dresser un tableau consignant les durées t au bout
  desquelles u_R₀ atteint une valeur arbitraire 4V par exemple. » (R (W [sic, Ω]) 210 / 230 / 270 / 350 ; t vide) ;
  « 2°) […] préciser, qualitativement, l'influence de la valeur de la résistance totale R sur la durée t écoulée
  pour que u_R₀ atteingne [sic] la valeur 4V ; montrer que la durée t est inversement proportionnelle à R. »
- **3.2 Influence de L** (p.62–63, vues) — bobine d'inductance L réglable (note : « Bobine dépourvue de tout
  noyau de fer doux ») ; R = R₀ + r maintenue constante = 210 Ω ; **L₁ = 0,10 H ; L₂ = 0,13 H ; L₃ = 0,15 H ;
  L₄ = 0,20 H** ; 0,5 ms/div, 1 V/div (Fig.29a–d). Questions : tableau L (H) 0,10 / 0,13 / 0,15 / 0,20 — t (ms)
  vide (u_R₀ = 4 V) ; influence qualitative ; « montrer que la durée t est proportionnelle à L ».
- **3.3 Constante de temps** (p.63–64, vues) — notion (t ∝ L « lorsque la résistance totale R n'est pas
  modifiée » ; ∝ 1/R « lorsque l'inductance L n'est pas modifiée » [223433 : « changée »]), dimension,
  définition, méthodes : voir Encadrés.

### Encadrés (VERBATIM ; vus sur l'image de 223451 aux pages indiquées)

> **Conclusion** (p.46) — « Toute variation de champ magnétique crée dans un circuit électrique fermé situé à
> proximité du champ, un courant électrique appelé courant induit : c'est le phénomène d'induction
> électromagnétique. Le courant induit est d'autant plus intense que la variation locale des caractéristiques
> du champ inducteur est plus rapide. Le sens du vecteur champ magnétique inducteur est un facteur dont dépend
> le sens du courant induit. » (couche texte = 223433)

> **Conclusion : la loi de Lenz** (p.48) — « Le courant induit a un sens tel qu'il s'oppose par ses effets à la
> cause qui lui donne naissance. » (couche texte = 223433)

> **Conclusion** (p.49, vue) — « Une bobine ne se comporte pas comme un conducteur ohmique. Placée dans un
> circuit fermé, elle s'oppose aux variations de l'intensité du courant électrique qui y circule. »

> **Définition** (p.50, vue) — « L'inductance est une grandeur caratérisant [sic] l'aptitude d'une bobine à
> modérer les variations de tout courant électrique qui y circule. Dans le système international d'unités,
> l'inductance s'exprime en henry ⊙ (H). » Note ⊙ : « Nom dédié au physicien américain Joseph Henry
> (1797-1878) ».

> **Signe de −L di/dt** (p.50, vue, hors encadré) — « Dans l'expression (− L di/dt), le signe (−) traduit la loi
> de Lenz : - Quand i croît, L.di/dt > 0. Donc, e < 0 : la f.e.m. d'auto-induction s'oppose à l'augmentation de
> l'intensité du courant. - Quand i décroît, L.di/dt < 0. Donc, e > 0 : la f.e.m. d'auto-induction s'oppose à
> la diminution de l'intensité du courant. »

> **Conclusion : Expression de la f.e.m. d'auto-induction** (p.51, vue) — « Toute bobine d'inductance L
> parcourue par un courant électrique d'intensité i variable est le siège d'une force électromotrice e appelée
> force électromotrice auto-induite (ou d'auto-induction) **e = − L di/dt**. »

> **Conclusion** (p.52, vue) — « L'inductance L d'une bobine ne dépend que de ses caractéristiques
> géométriques, à savoir le nombre total de spires, la longueur et la section moyenne, d'où sa qualification
> d'inductance propre. »
> **Remarques** (p.52, vue) — « Les bobines usuelles ont une inductance nettement inférieure à 1 H. Exemple : un
> solénoïde de 150 spires, de 15 cm de longueur et de 3 cm de diamètre a une inductance L = 140 μH, ·
> L'introduction d'un barreau de fer doux dans un solénoïde fait augmenter la valeur de son inductance L. Mais,
> dans ces conditions, l'expression e = − L di/dt n'est plus valable. · Du fait que la f.e.m. auto-induite est
> due à l'inductance L de la bobine, toute bobine d'inductance L non nulle est qualifiée de bobine inductive.
> Si en plus, sa résistance est nulle, elle est dite purement inductive. »

> **Tension aux bornes d'une bobine** (p.52, vue, encadré rouge) — **u_AB = L di/dt + r i** (sens positif de A
> vers B).

> **Énergie magnétique** (p.54, vue, encadré) — « On montre ⊙ que l'énergie magnétique emmagasinée dans une
> bobine d'inductance L s'écrit : **E_L = ½ L.i²** ». Suite : « Si | i | diminue, p_L = L.di/dt diminue, ce qui
> signifie que l'énergie magnétique diminue : la bobine restitue à l'extérieur un peu de l'énergie qu'elle a
> emmagasinée avec l'augmentation de | i |, elle joue ainsi le rôle de générateur. » [« p_L = L.di/dt » sans le
> facteur i : même coquille que 223433.]
> **Conclusion** (p.54, vue) — « Tant qu'elle est parcourue par un courant électrique, la bobine inductive est
> un réservoir d'énergie dite magnétique. »
> **Remarque** (p.54, vue) — « L'énergie magnétique ne peut rester stockée dans une bobine en l'absence de
> courant. Par contre, l'énergie potentielle électrique reste stockée dans le condensateur même hors circuit.
> Donc, le condensateur est un réservoir permanent d'énergie, tandis que la bobine en est un réservoir
> temporaire. »

> **Conclusion** (p.57, vue) — « La réponse d'un dipôle RL à un échelon de tension E est un courant continu
> d'intensité I₀ = E/R. Celui-ci ne s'établit pas instantanément à cause de l'inductance L de la bobine.
> Autrement dit, la bobine s'oppose à l'établissement du courant électrique dans la portion de circuit où elle
> se trouve insérée. »

> **Équation différentielle (établissement)** (p.57, vue) — **di/dt + (1/τ) i = E/L (3), avec τ = L/R** ;
> « Cette équation différentielle régit l'évolution dans le temps de l'intensité i du courant circulant dans le
> dipôle RL soumis à un échelon de tension E. »
> **Solution** (p.58, vue) — **i(t) = (E/R)(1 − e^{−t/τ}), avec τ = L/R**.

> **Conclusion** (p.58, vue) — « La réponse d'un dipôle RL en courant est constituée de deux régimes : un régime
> transitoire au cours duquel l'intensité augmente en exponentielle à partir de la valeur zéro en tendant vers
> la valeur I₀ = E/R et un régime permanent caractérisé par un courant continu d'intensité I₀. »
> **Conclusion** (p.59, vue) — « Quand on soumet un dipôle RL à un échelon de tension E, il apparaît
> instantanément aux bornes de la bobine une tension égale à E mais qui décroît selon un régime transitoire pour
> s'annuler si la résistance de la bobine est nulle. »

> **Conclusion** (p.60, vue) — « Lors de la rupture du courant dans un circuit comportant une bobine, celle-ci a
> pour effet d'assurer la continuité du courant électrique par une annulation progressive de son intensité. »

> **Rupture** (p.60, vue) — **di/dt + (1/τ).i = 0 (2), avec τ = L/R** ; **i(t) = (E/R)e^{−t/τ} avec R = R₀ + r
> et τ = L/R**.

> **Constante de temps** (p.63, vue) — « Donc, la durée d'établissement du courant dans le circuit est
> proportionnelle au quotient L/R. De ce fait, le quotient L/R est appelé constante de temps du dipôle RL ; on
> la note τ. » Remarque : « On sait que la résistance R a la dimension du quotient d'une tension par une
> intensité de courant et que L a celle de U.t/I. Donc le quotient L/R a la dimension d'un temps, ce qui
> justifie encore son appéllation de constante de temps. » Encadré : **τ = L/R : constante de temps**.
> **Définition** (p.63, vue) — « La constante de temps τ est une grandeur caractéristique du dipôle RL, elle
> renseigne sur le retard avec lequel s'établit le régime permanent ou la rupture du courant dans le dipôle.
> τ ayant la dimension d'un temps, elle s'exprime en seconde. »

> **Détermination de τ** (p.64, vue ; = 223433 p.65–66) — « Les méthodes possibles pour déterminer la constante
> de temps sont les mêmes que celles utilisées dans le cas du dipôle RC. » ▸ Par calcul direct : « Connaissant
> les valeurs de L et de R, on peut calculer directement la valeur de la constante de temps τ = L/R. » ▸
> Détermination graphique (1ère méthode) : « Sur la courbe de i(t) représentant l'établissement du régime
> permanent, on trace la tangente au point d'abscisse t = 0s. L'abscisse du point d'intersection de la tangente
> avec l'asymptote I_o = E/R est τ. (Fig.30) » Justification : « L'équation de la tangente à la courbe i = f(t)
> à t = 0 est i = k t, k étant son coefficient directeur dont la valeur est donnée par k = di/dt (t = 0) = I_o/τ.
> Ainsi, l'équation de la tangente […] a pour équation : i(t) = (I_o/τ) t. L'intersection de la tangente avec
> l'asymptote correspond donc à i(t) = (I_o/τ) t = I_o, d'où t = τ. » Remarque : « La même méthode de
> détermination graphique de τ s'applique à la courbe i(t) relative à la rupture du courant. En effet, la
> tangente à l'origine des temps coupe l'axe des abscisses au point d'abscisse τ (Fig.31). » ▸ Détermination
> graphique (2ème méthode) : « i(τ) = (E/R)(1 − e⁻¹) = 0,63 E/R » ; abscisse du point d'ordonnée 0,63 E/R
> (Fig.32) ; rupture : « i(τ) = (E/R)e⁻¹ = 0,37 E/R » ; τ = abscisse du point d'ordonnée 0,37 E/R (Fig.33).

### L'essentiel (p.65, VERBATIM, vu)

« ■ Une bobine est un dipôle électrocinétique constitué généralement par un enroulement cylindrique dans le
même sens, de fil conducteur recouvert d'une gaine isolante. ■ Toute variation de champ magnétique à proximité
d'une bobine en circuit fermé produit un courant électrique appelé courant induit. ■ Loi de Lenz : Le courant
induit a un sens tel qu'il s'oppose par ses effets à la cause qui lui donne naissance. ■ Tout courant induit est
dû à une f.e.m. délocalisée appelée f.e.m. d'induction. ■ Toute bobine parcourue par un courant variable
d'intensité i est le siège d'une f.e.m. d'auto-induction : **e = − L di/dt**, où L est l'inductance de la
bobine. ■ L'auto-induction traduit l'opposition d'une bobine à toute variation du courant électrique. ■ Pour
une bobine d'inductance L, de résistance interne r, parcourue de sa borne A à sa borne B par un courant
variable d'intensité i, la tension à ses bornes s'écrit : **u_AB = L di/dt + ri** ■ L'énergie magnétique
emmagasinée dans une bobine parcourue par un courant d'intensité i est : **E_L = ½ Li²** ■ L'inductance d'une
bobine est une grandeur caractérisant sa faculté d'emmagasiner de l'énergie magnétique. ■ Etant liée à
l'intensité du courant, l'énergie magnétique stockée par une bobine est transférée à l'extérieur du circuit
avec la rupture du courant. ■ Un dipôle RL soumis à un échelon de tension de valeur E est parcouru par un
courant continu qui ne s'établit pas brusquement, mais à la suite d'un régime transitoire, selon la loi :
**i(t) = (E/R)(1 − e^{−t/τ})** où τ = L/R est la constante de temps du dipôle RL. ■ Lors de la rupture du
courant dans un circuit comportant une bobine, l'intensité i du courant ne s'annule pas brusquement, mais ele
[sic] diminue de manière continue selon la loi : **i(t) = (E/R)e^{−t/τ}** » [Retouches de forme vs 223433 :
« toute variation du courant électrique », « s'exprime » → « est », « en diminuant » → « mais ele diminue ».]

### Exercice résolu (p.66–68 ; identique à 223433 p.68–70 ; p.67–68 vues)

**Énoncé (p.66)** — générateur E = 6 V, K, bobine (L, r), résistor R₀ = 140 Ω ; oscilloscope à mémoire ;
Fig.1 : montée exponentielle, 2 ms/div, 1 V/div. « 1°) - Préciser parmi les schémas (1) et (2) de la figure 2,
celui du montage qui a servi à l'enregistrement de l'oscillogramme de la figure 1. - Y ajouter les connexions
faites avec l'oscilloscope. 2°) Expliquer qualitativement l'allure de l'oscillogramme de la figure 1. 3°) a-
Montrer que la tension u aux bornes du résistor est régie par l'équation différentielle du/dt + (1/τ)u =
(R₀/L)E, où τ = L/R avec R = R₀ + r. b- Sachant que cette équation admet une solution de la forme :
u = Ae^{−αt} + B, déterminer les constantes A, B et α. 4°) Déterminer graphiquement les valeurs de τ, r et L.
5°) Déduire de l'expression de u, celle de l'intensité i du courant parcourant le dipôle RL. »
**Solution (p.67–68, vues)** — 1°) schéma 2, B relié à une entrée (Fig.3 « Entrée Y ») ; 2°) i ne peut augmenter
que progressivement ; 3°a) u_AB + u_BM + u_MA = 0 ⇒ u + ri + L di/dt = E (u = u_BM) ; i = u/R₀ ⇒
**du/dt + (1/τ)u = (R₀/L)E avec τ = L/R** ; b) u = B(1 − e^{−αt}) ; « αBe^{−αt} + (B/α)(1 − e^{−αt}) = (R₀/L)E »
[sic, B/α pour B/τ, comme 223433] ; B = (R₀/R)E ; α = 1/τ ; **u = (R₀/R)E(1 − e^{−t/τ})** ; 4°) r = (E/U₀ − 1)R₀,
U₀ = 5,6 V ⇒ **r = 10 Ω** ; « u(τ) = U₀(1 − 1/e) = 0,632 U₀ = 3,45 V » [sic] puis « En portant u = 3.54 V »
⇒ **τ = 2 ms** ; **L = 300 mH** ; 5°) **i = I₀(1 − e^{−t/τ}) avec I₀ = E/R = 0,04 A**. [p.68 : « graphiquement »
remplace « le tracé donne » ; p.67 la phrase « il faut une tension proportionnelle à i » est reformulée « il
faut brancher l'oscilloscope aux bornes du résistor de résistance R₀ où u = R₀.i ».]

### Tests rapides des acquis (p.69 ; identiques à 223433 p.71, couche texte 0 écart hors « ° »)

- **Ex.1 Vrai ou faux** (8 items, pas de réponse) : bobine dans un champ variable siège d'une f.e.m. induite ;
  toute variation du courant dans un circuit donne naissance à une f.e.m. induite ; noyau de fer doux fait
  diminuer L ; abaisser une tension continue avec un transformateur ; τ caractérise la durée du transitoire ;
  augmenter la durée du transitoire en augmentant la résistance totale ; à l'établissement, la tension aux
  bornes de la bobine diminue et tend vers une limite ; à l'ouverture, i ne subit pas une discontinuité.
- **Ex.2 QCM** (5 items, pas de réponse) : I- bobine inductive (s'oppose aux variations de la tension / de
  l'intensité / équivalente en continu à r) ; II- u_AB pour un courant de B vers A (L.i + r.i / L.di/dt + r.i /
  − L.di/dt − r.i / − (dL/dt).i − r.i) ; III- L dépend de (tension / géométrie / intensité) ; IV- bobine purement
  inductive à l'établissement (augmente sans cesse / tend vers zéro / prend E / tend vers une constante < E) ;
  V- courant i (augmente continûment vers E/R / diminue vers zéro / prend directement E/R).

### Exercices d'application (p.70–71, vues) — réponses p.261, colonne « Chapitre 2 » (vue)

- **Ex.3** — 4 schémas : Fig.1 pôle nord en avant s'approche ; Fig.2 nord s'éloigne ; Fig.3 sud s'éloigne ;
  Fig.4 sud s'approche ; sens du courant induit et face en regard. Rép. : « a- Nord, b- Sud, c- Sud ; d- Nord. »
- **Ex.4** — bobine fermée sur R ; 1°) approche par le pôle nord : a- champ induit ; b- sens du courant ;
  2°) pôle sud en regard, on l'éloigne : a- champs inducteur et induit au centre ; b- sens. Rép. : « 1°) a- Bp
  et Ba sont opposés, b- La règle du bonhomme d'Ampère. 2°) a- Bp et Ba ont le même sens, b- La règle du
  bonhomme d'Ampère. »
- **Ex.5** — L = 40 mH ; e(t) créneau : 240 mV sur [0, 5 ms], − 400 mV sur [5, 8 ms], périodique (13, 16 ms) ;
  1°) di/dt en fonction de e et L ; 2°) di/dt sur [0, 5 ms] et [5, 8 ms] ; 3°) tracer i(t) avec i(5 ms) = 0.
  ⚠️ **Pas de réponse p.261** (223433 donnait di/dt = −e/L ; −6 A.s⁻¹ ; 10 A.s⁻¹).
- **Ex.6** — L = 470 mH, r = 10 Ω, i(t) = 0,006 t² de A vers B ; 1°) u_AB(L, r, t) ; 2°) u_AB 10 s après la
  fermeture. Rép. : « u_AB = (12.L.t + 6.r.t²).10⁻³ V » ; « u_AB ≃ 6,06 V ».
- **Ex.7** — L = 0,1 H, résistance négligeable, générateur de courant variable (GBF), K (Fig.1) ; Fig.2 : i en
  dents de scie, 0 → 120 mA de 0 à 40 ms, retour à 0 à 50 ms, période 50 ms (graduations 30/60/90/120 mA ;
  0/50/100 ms) ; 1°) u_AB(t) sur les deux phases, t de 0 à 50 ms ; 2°) tracer u_AB (10 ms/div, 0,5 V/div).
  ⚠️ **Pas de réponse p.261** (223433 : 0,3 V puis −1,2 V).
- **Ex.8** — montage (K, A → Y1, bobine (L,r), B → Y2, R₀, M, diode D) ; 1°) phénomène à la fermeture
  (R = R₀ + r) ; 2°) I₀ ; 3°) équation différentielle en i ; 4°) vérifier i(t) = A(1 − e^{−αt}) ; 5°) A et α
  (origine = fermeture) ; 6°) « Définir la constante de temps pour le régime transitoire et l'exprimer en
  fonction de α. » Rép. : « 1°) i(t) tend vers une limite I₀ ; 2°) I₀ = E/(r + R₀) ; 3°) di/dt + (R/L)i = E/L ;
  4°) On remplace i par son expression ; 5°) A = E/R ; α = R/L ; 6°) τ = L/R ; pour t = 5.τ le régime permanent
  s'établit. »
- **Ex.9** — bobine L, r nulle, résistor R, générateur U = 12 V ; 1°) schéma ; 2°) branchement de
  l'oscilloscope ; 3°) allure de i(t) ; 4°) a- I en régime permanent ; b- τ avec L = 100 mH, R = 120 Ω. Rép. :
  « a- I₀ = E/R = 0,1 A. b- τ = L/R = 0,83 ms. »

### Exercices de synthèse (p.72–74, vues)

- **Ex.10** — E = 6 V, K, bobine (L, r = 10 Ω), R = 200 Ω ; acquisition informatisée de u_AB et u_BC (Fig.1 :
  C–R–B–(L,r)–A) ; Fig.2 : courbe 1 croissante → ≈ 5,7 V, courbe 2 décroissante depuis 6 V (t 0–20 ms).
  Questions 1°–9° (u_AB(i, di/dt) ; u_BC(i) ; associer les courbes ; I₀ par la loi des mailles ; retrouver I₀ ;
  τ graphiquement, méthode ; τ en fonction des grandeurs, homogénéité ; L ; « 9°) A défaut de dispositif
  informatisé d'acquisition de données, quel type d'appareil peut-on utiliser ? »). Rép. : « 1°) u_AB = L.di/dt
  + r.i ; 2°) u_BC = Ri ; 3°) courbe 1 : u_BC, courbe 2 : u_AB ; 4°) I₀ = E/(r + R) = 28,6 mA ; 5°) I₀ = u_BC/R
  ≃ 28,5 mA ; 6°) Méthode de tangente ; 7°) τ = 2,5.10⁻³ s ; 8°) τ = L/(r + R) ; Donc L = τ.(r + R) = 0,53 H. »
- **Ex.11** — bobine (L, r) + r′ = 50 Ω, générateur idéal E = 6 V ; oscillogrammes (p.73, vu) : u(V) palier 6 V
  et courbe u_r′ → ≈ 5 V (t 0–10 ms, graduations 2/4/6 V et 0–10 ms) ; 1°) schéma, branchement ; 2°) tension
  aux bornes de la bobine en fonction de L, r et i ; 3°) a- I₀ ; b- r ; 4°) τ ; 5°) L ; 6°) énergie en régime
  permanent. Rép. : « 2°) u_AB = L.di/dt + r.i ; 3°) a- I₀ = u_r′/r′ = 0,1 A ; b- r′ = 10 Ω » [sic, lire
  r = 10 Ω] ; « 4°) τ ≃ 10⁻³ s ; 5°) L = (r + r′).τ = 60 mH ; 6°) W = 0,3 mJ. »
- ⚠️ **Ex.12 (MODIFIÉ)** (p.73, vu) — « Une bobine de résistance r très faible et d'inductance L est branchée en
  série avec un résistor de résistance R₀. Lors de la rupture du courant dans le circuit, on visualise la
  courbe de décroissance de l'intensité du courant électrique, donné[e] par la figure ci-dessous. 1°)
  Déterminer la valeur de l'intensité i du courant électrique à l'instant initial. 2°) Déterminer de deux
  façons différentes la constante de temps τ du dipôle RL. 3°) En déduire la valeur de l'inductance L de la
  bobine sachant que R₀ = 50 Ω. 4°) Calculer la valeur de la f.e.m. d'auto-induction e à t = 0. » Courbe
  i (mA) décroissante depuis 50 mA (graduations 20/40/60 mA ; t 0–50 ms par 10). [223433 : bobine de
  résistance r (non « très faible ») ; « sachant que R = r + R₀ = 50 Ω ».] **Pas de réponse p.261** (223433 :
  I₀ = 50 mA ; τ = 22 ms ; L = 1,1 H ; « e ≃ 3,3 V » [?]). Recalcul NON imprimé : r ≪ R₀ ⇒ R ≈ 50 Ω ;
  L = Rτ ≈ 1,1 H ; e(0) = − L di/dt(0) = L I₀/τ = R I₀ ≈ 2,5 V.
- **Ex.13** — générateur E = 6 V, r = 2 Ω ; bobine AB L = 1,8 H, R = 8 Ω ; en dérivation : moteur + diode au
  silicium D (Fig.1) ; 1°) sens du courant, I = 0,6 A, pourquoi le moteur ne tourne pas ; 2°) à l'ouverture,
  le moteur tourne quelques secondes : sens du courant, origine de l'énergie, phénomène ; 3°) il soulève
  m = 20 g de h = 18,5 cm (poulie, Fig.2), g = 9,8 N.kg⁻¹ : travail, comparaison avec l'énergie magnétique,
  rendement. Rép. : « 1°) Le courant i circule de A vers B à travers la bobine. I = E/(R + r) = 0,6 A. 2°) Le
  courant i circule de A vers B à travers la bobine, la diode est passante. 3°) W = m.‖g⃗‖.h = 36,3.10⁻³ J ;
  W_m = ½.L.I² = 324.10⁻³ J ; Le rendement τ [sic] = 11,2 %. »
- ⚠️ **Ex.14 Étude de texte « La cuisson par induction »** (p.74, vu) — texte identique (plaques froides ou très
  peu chaudes, c'est la casserole qui chauffe ; champ magnétique variable du générateur sous la plaque →
  courant induit dans la paroi de la casserole, qui « joue le rôle de noyau pour la bobine source de champ
  magnétique variable, ce qui fait augmenter, l'intensité du courant induit » ; effet Joule ; énergie
  transférée au contenu) ; **QUESTIONS RÉÉCRITES** (VERBATIM) : « 1°) Préciser l'inducteur et l'induit dans le
  dispositif de la plaque de cuisson par induction. 2°) Décrire, brièvement, le principe de fonctionnement
  d'une plaque de cuisson par induction. 3°) Quelle est la source d'énergie d'une plaque à induction ?
  4°) Justifier, l'augmentation de la température des aliments placés dans une casserole et sur une plaque
  cuisson par induction. » [223433 : 1°) « Qu'est-ce qui constitue le circuit où circule le courant induit… » ;
  2°) inducteur/induit ; 3°) source d'énergie ; 4°) « Expliquer comment la présence de la casserole elle-même
  au-dessus de la plaque en fonctionnement fait augmenter l'intensité du courant électrique qui y circule ».]
  Pas de réponse.

**En savoir plus (p.75)** — « Les pouvoirs de l'induction électromagnétique » (couche texte = 223433 p.77,
trigrammes 1,00) : plaque à induction, courants de Foucault, ralentisseurs électromagnétiques des poids lourds.

### Écart avec la référence (223433)

- **Retiré** : (1) prérequis « Définir une ligne de champ magnétique » ; (2) les trois mentions de l'ordinateur
  dans le cours (tracé de u_AB(t) p.58, « vérifier à l'ordinateur » p.61 ; seule subsiste « courbe pouvant
  être tracée à l'ordinateur avec un logiciel approprié » p.58 et « le tracé de la courbe avec un logiciel
  approprié » p.60) — l'acquisition informatisée reste mentionnée (p.56, ex. 10) ; (3) le renvoi « paragraphe 5
  … page 54 » ; (4) les **réponses des ex. 5, 7 et 12** (p.261) ; (5) dans l'ex. 14, la question sur le circuit
  du courant induit et celle sur le rôle de la casserole dans l'augmentation de l'intensité.
- **Modifié** : objectif τ (« la courbe u_L(t) ou i(t) ») ; **ex. 12** (r très faible, R₀ = 50 Ω) ; **ex. 14**
  (questions « principe de fonctionnement » et « augmentation de la température ») ; notation u_AB unifiée au §5.
- **Ajouté** : rien en notions.
- **Pagination** : 34 pages au lieu de 36 par resserrement (aucune activité, figure, encadré ni exercice
  retiré) ; L'essentiel p.65 (au lieu de 67), exercices p.66–74 (au lieu de 68–76), En savoir plus p.75 (77).
- **Coquilles conservées** : « ÉLOCTROMOTRICE », « caratérisant », « p_L = L.di/dt », B/α et 3,45 V de l'exercice
  résolu, « r′ = 10 Ω » et « rendement τ » au corrigé ; **nouvelles** : « tesions » (Fig.11), « lorque », « R (W) »,
  « atteingne », « ele diminue », renvoi « équation (1) de la page 22 » périmé.

### Bornes de scope (chapitre 2, section Sciences techniques)

✅ **Inclus** (mêmes bornes que Sciences exp.)
- Induction qualitative (aimant-bobine, bobine voisine parcourue par un courant variable) ; inducteur / induit,
  courant, circuit et champ inducteurs, champ induit ; rapidité de variation et sens du champ inducteur.
- **Loi de Lenz** : sens du courant induit, face nord/sud, répulsion/attraction, b⃗ opposé ou de même sens que
  B⃗ ; règle du bonhomme d'Ampère (corrigé ex.4) ; signe de u_R sur un oscillogramme.
- f.e.m. d'induction (délocalisée) ; **auto-induction** ; **e = − L di/dt** ; signe de e ; inductance (henry),
  dépend de N, ℓ, section ; fer doux augmente L ; bobine inductive / purement inductive ; ordres de grandeur.
- Symbole, modèle équivalent ; **u_AB = L di/dt + r i** ; u_AB à partir d'un i(t) donné (polynôme, dents de
  scie) ; di/dt à partir de e(t) en créneaux ; tracés par morceaux.
- p = ri² + d/dt(½Li²) ; **E_L = ½ L i²** ; réservoir temporaire vs permanent ; rôle de la diode ; étincelle de
  rupture, e ≈ L Δi/Δt.
- Alternateur, transformateur (alternatif seulement), qualitatifs.
- Dipôle RL (R = R₀ + r), échelon : régimes transitoire / permanent ; I₀ = E/R ; bobine ≡ r en régime
  permanent ; **di/dt + (1/τ)i = E/L** ; forme Ae^{−αt} + B et identification ; **i(t) = (E/R)(1 − e^{−t/τ})** ;
  u_bobine(t), u(0) = E, limite rE/R ; équation en u_R₀ (exercice résolu).
- **Rupture** : di/dt + (1/τ)i = 0 ; **i(t) = (E/R)e^{−t/τ}** ; u_AB = (r/R − 1)Ee^{−t/τ} ; saut (−E si r = 0).
- **τ = L/R** : influence de R (t ∝ 1/R) et L (t ∝ L) ; homogénéité ; calcul direct, **tangente à l'origine**,
  **0,63 E/R**, **0,37 E/R** ; « pour t = 5τ » (corrigé ex.8).
- Exploitation d'oscillogrammes / acquisitions : U₀, I₀, τ, r, L, énergie ; branchements (masse, INV, masse
  flottante).

⛔ **Exclu**
- Flux Φ, loi de Faraday, L = μ₀N²S/ℓ, μ₀ ; force de Laplace, induction de mouvement.
- Calculs sur alternateurs/transformateurs ; courants de Foucault (lecture seulement) ; mutuelle, associations
  d'inductances, bobine à noyau (e = −L di/dt « n'est plus valable »).
- Régime sinusoïdal, oscillations RLC (chap. 3) ; résolution générale des équations différentielles ; t½.
- Énergie dissipée par effet Joule pendant le transitoire (intégrale).
- Notion de « ligne de champ » en prérequis (retirée ici ; elle reste une notion de 3e année).

### Lecture

- **Couche texte lue** : p.42–75 (34 pages) et p.261 ; comparaison mot à mot scriptée avec 223433 p.42–77
  (n-grammes + difflib), carte de correspondance page à page par trigrammes (ci-dessus).
- **Pages vues sur l'image (110 dpi)** : **25** — 42, 49, 50, 51, 52, 53, 54, 55, 57, 58, 59, 60, 61, 62, 63, 64,
  65, 67, 68, 70, 71, 72, 73, 74, 261. Non revues sur l'image (couche texte identique mot à mot à 223433, prose
  ou figures déjà décrites par la référence) : 43–48, 56, 66, 69, 75.
- **Écarts couche texte ↔ image** : toutes les fractions, exposants, indices (p.50, 52, 54, 57–61, 64, 67–68) ;
  le tableau des bobines p.51 éclaté ; « R (W) » p.62 est bien imprimé W (police symbole) ; graphes des ex. 5, 7,
  10, 11, 12 et Fig.12, 19, 23, 27 seulement sur l'image ; p.261 colonnes mêlées (ch.1/ch.2).
- **Doutes [?]** :
  1. Réponses ex. 5, 7, 12 absentes de p.261 : missions à re-résoudre (valeurs 223433 rappelées ci-dessus,
     calculs indépendants à refaire).
  2. Ex. 12 : avec r « très faible », R ≈ R₀ = 50 Ω ; e(0) = R I₀ ≈ 2,5 V (le « 3,3 V » de 223433 reste
     inexpliqué).
  3. p.57 : renvoi à « l'équation (1) de la page 22 » — dans 223451 c'est l'équation (1)' de la p.21.
  4. p.54 « p_L = L.di/dt » (facteur i manquant) ; p.67 « B/α » ; p.68 « 3,45 V » / « 3.54 V ».
  5. Corrigé ex. 11 « r′ = 10 Ω » (lire r) ; ex. 13 « rendement τ » (lire η ou ρ).
  6. Ex. 1, 2, 14 et 10 9°) sans réponse ; tableaux §3.1/3.2 vides.

<!-- fin chapitre 2 -->
