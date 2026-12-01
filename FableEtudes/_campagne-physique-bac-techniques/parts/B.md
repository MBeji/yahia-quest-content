<!-- Partie B de la fiche différentielle « Physique — Bac Sciences techniques », manuel élève CNP
     223451P00. Chapitres 4 à 6 (p.104–171). Lu le 2026-12-01 : couche texte page par page
     (pdftotext -layout), diff mot à mot automatisé contre la page de référence, et image 110 dpi de
     la grande majorité des pages (zooms 160–220 dpi sur p.159–161, 168, 170). Page PDF = page
     imprimée (vérifié : p.104 porte le folio « 104 », p.262 le folio « 262 »). Références :
     223471 ch.5 (bac-info §2.5) pour le chapitre 4, 223433 ch.5–6 (bac-sciences-exp §2.5–2.6) pour
     les chapitres 5 et 6. -->

## 2.4 Chapitre 4 — Oscillations électriques forcées en régime sinusoïdal (manuel 223451, p.104–129)

> **Constat d'ensemble** : ce chapitre est **le chapitre 5 du manuel Sciences de l'informatique
> (223471, p.130–157, fiche `bac-info/physique.md` § 2.5)**, page pour page à une compression près
> (26 pages au lieu de 28 : le cours tient en p.106–117 au lieu de 132–145), c'est-à-dire le chapitre
> 4 de 223433 **amputé de tout ce qui concerne la charge q(t)** (montage u_C du §1.1, §1.2.2
> déphasage i/q, Q_m, résonance de charge, réponse linéaire, équation en q). Mêmes figures, mêmes
> valeurs (C = 0,47 μF, L = 0,2 H, r = 12,5 Ω, N₀ = 520 Hz, tableau U_Cm 40/21/6,5), même exercice
> résolu, mêmes exercices 1 à 16 numérotés à l'identique, mêmes réponses (p.262 = 223471 p.393).
> Le diff mot à mot du texte (p.104–129 contre 223471 p.130–157) ne laisse, hors césures et mise en
> page, que **les écarts de rédaction listés en « Écart avec la référence »** ; toutes les pages
> d'exercices (multicolonnes, couche texte inexploitable) ont été vues sur l'image.
> Rapport à 223433 (référence nominale du brief) : voir la même rubrique.

**Rubrique** (bandeau) : « Evolution de systèmes ◆ Oscillations électriques forcées en régime sinusoïdal »
(p.113 : « sinusoïdall » [sic]). Le chapitre suit ici les **oscillations électriques libres** (ch.3) :
la phrase d'introduction « On a vu dans le chapitre précédent… » est donc juste dans ce manuel.

**Objectifs (p.104, VERBATIM, vu sur l'image)** — « Distinguer, en régime forcé, le résonateur de
l'excitateur. » · « Visualiser simultanément à l'oscilloscope la tension excitatrice u(t) et l'intensité
du courant i(t). » · « Mesurer l'amplitude et la fréquence d'une grandeur oscillante en régime forcé
sinusoïdal. » · « Déterminer le déphasage entre la tension excitatrice u(t) et l'intensité du courant
i(t). » · « Mettre en évidence, expérimentalement, le phénomène de résonance d'intensité. » · « Établir
l'expression de l'intensité maximale I_m du courant oscillant en fonction de la fréquence des
excitations. » · « Interpréter théoriquement le phénomène de résonance. » · « Calculer la puissance
moyenne absorbée par un oscillateur électrique. » · « Expliquer l'importance du facteur de puissance dans
les transformations de l'énergie électrique. » (= 223471 p.130 mot pour mot.)

**Prérequis (p.104)** — SAVOIR : Définir un oscillateur. · Caractériser une grandeur oscillante
sinusoïdale par sa période, son amplitude et sa phase initiale. · Écrire les relations : T = 2π/ω et
N = 1/T. · Définir les valeurs maximale I_m et efficace I de l'intensité du courant alternatif. · Définir
les valeurs maximale U_m et efficace U d'une tension alternative. · Ecrire les relations : I_m = I√2 et
U_m = U√2. · Ecrire les relations : E_c = q²/2C et E_L = ½ L.i². SAVOIR FAIRE : Reconnaître un
oscillateur. · Visualiser à l'oscilloscope : une tension électrique, une intensité de courant. ·
Déterminer, graphiquement, la période et l'amplitude d'une grandeur électrique oscillante. · Calculer la
période propre d'un oscillateur RLC série. · Établir l'équation différentielle régissant les oscillations
libres d'un circuit RLC série par application de la loi des mailles. · Calculer l'énergie totale d'un
oscillateur RLC série.

**Ouverture (p.105)** — n° 4, photo de guitare électrique ; légende inclinée (illisible en couche
texte, lue sur l'image) : « La guitare électrique est munie d'une caisse creuse à laquelle sont adjoints
des microphones électromagnétiques. Grâce à la résonance électrique, le son amplifié prime sur la
résonance naturelle de la caisse. » Questions (VERBATIM) : « En quoi consiste la recherche manuelle ou
automatique d'une chaîne radio ou d'un canal de télévision? » · « Que veut-on dire par “résonance
électrique” dont les applications sont trés [sic] nombreuses ? »

**Plan** — titre p.106 « OSCILLATIONS ÉLECTIRQUES [sic] FORCÉES EN RÉGIME SINUSOÏDAL » ; introduction ·
**1** Réponse d'un circuit RLC série à une tension sinusoïdale (1.1 Production d'oscillations forcées,
p.106–107 ; 1.2 Déphasage, p.108 — pas de 1.2.2) · **2** Influence de la fréquence d'excitation sur la
réponse d'un circuit RLC série (p.109–112 : manipulation ; interprétation théorique — I_m et φ par
Fresnel ; résonance d'intensité) · **3** Influence de la résistance totale du circuit sur la résonance
(p.112–113) · **4** Le phénomène de surtension (p.113–114) · **5** Applications de la résonance (p.114) ·
**6** Puissance moyenne et facteur de puissance (6.1 Puissance électrique instantanée ; 6.2 Puissance
électrique moyenne ; 6.3 Résonance de puissance ; 6.4 Transfert de puissance moyenne ; 6.5 Importance du
facteur de puissance cosφ ; p.115–117) · L'essentiel (p.118) · Exercices : résolu (p.119–121) ; Tests
rapides (1 V/F, 2 QCM, p.122) ; Exercices d'application (3–11, p.123–125) ; Exercices de synthèse
(12–15, p.125–127) ; 16 Étude de texte (p.127) · Fiche technique « Construction de Fresnel » (p.128) ·
En savoir plus « Générateur de courant haute fréquence » (p.129).

### Cours — manipulations et questions (= 223471 p.132–145 ; écarts de rédaction signalés « ≠ »)

- **Introduction (p.106, VERBATIM)** — « On a vu dans le chapitre précédent que si un circuit RLC série
  peut effectuer des oscillations libres, celles-ci cessent plus au moins [sic] rapidement à cause de
  l'amortissement dû à sa résistance. Quel sera l'effet de l'application d'une tension sinusoïdale aux
  bornes d'un tel oscillateur, une simple compensation de l'amortissement ou plus ! »
- **§1.1 Manipulation (p.106, vue sur l'image)** — Fig.1 « Circuit RLC série soumis à une tension
  sinusoïdale » : GBF entre A et M, interrupteur K, condensateur C, bobine (L, r) (point D entre C et la
  bobine), R₀ réglable entre B et M ; M à la masse, A → Y₁, B → Y₂. u(t) = U_m.sinωt, U_m maintenue
  constante ; C = 0,47 μF, L = 0,2 H, r = 12,5 Ω. N = 400 Hz, U_m = 2 V, R₀ = 50 Ω « par exemple » ;
  K ouvert : seul l'oscillogramme (1) ; K fermé : (1) et (2) stables (Fig.2 « Oscillogrammes de u et de
  u_R0 », « avec une sensibilité horizontale de 1 ms/div »). À 400 Hz, « on réalise une série de mesures
  de U_R0m pour différentes valeurs de l'amplitude U_m de la tension d'entrée U_m » [≠ 223471 « en
  fonction de U_m »] → Fig.3 « Tracé de U_m = f (U_R0m) » [légende inversée : l'axe vertical porte
  U_R0m (0–0,8 V), l'axe horizontal U_m (0–4 V) ; droite par l'origine, point final ≈ (4 V ; 0,6 V)].
- **Questions §1.1 (p.107, VERBATIM)** — « 1°) Comparer la forme de l'oscillogramme représentant i(t) à
  celle de u(t). 2°) Mesurer la fréquence N de i(t) et la comparer à celle de u(t). 3°) Comparer la
  fréquence N à la fréquence propre No de l'oscillateur. 4°) a- A l'aide de la courbe de la figure 3,
  montrer que : U_m = kU_R0m, où k est une constante que l'on calculera. b- Montrer que la tension
  maximale U_m peut s'écrire sous la forme : U_m = Z I_m où Z une constante dont on déterminera la
  dimension. » [≠ 223471 : « en fonction de l'intensité maximale I_m » supprimé en 4°b.]
- **§1.2 Déphasage — exemples (p.108)** — Fig.4a (u₁, u₂ en concordance de phase), Fig.4b (opposition),
  Fig.5a (u₂ en quadrature retard sur u₁), Fig.5b (quadrature avance) ; « deux tensions u₁ et u₂
  synchrones (de même période et simultanées) ». Questions (VERBATIM) : « 1°) Justifier qualitativement
  les appellations : concordance de phase et opposition de phase. 2°) a-Montrer que la concordance de
  phase signifie : Δφ = 2kπ rad, avec k entier relatif. b-Montrer que l'opposition de phase signifie
  que : Δφ = (π + 2kπ) rad, avec k entier relatif. 3°) Dans les cas de la figure 5 où le décalage horaire
  Δt entre u₁ et u₂ est égale à T/4, on dit que u₂ et u₁ évoluent au cours du temps en quadrature de
  phase. Plus précisement, u₂ est en quadrature retard sur u₁ dans le cas de la figure 5a, tandis
  qu'elle est en quadrature avance sur u₁ dans le cas de la figure 5b. Expliquer cette différence par le
  calcul de Δφ dans les deux cas. 4°) Déduire des exemples traités précedemment que la valeur absolue du
  déphasage |Δφ| entre deux fonctions sinusoïdales isochrones est liée à leur décalage horaire Δt par la
  relation : |Δφ| = (2π/T)Δt »
- **§2 Manipulation (p.109, vue sur l'image)** — montage Fig.1, u(t) = U_m sin2πNt, U_m = 2 V ; u_R0
  reste sinusoïdale, U_R0m et Δt changent ; mesures de I_m et de Δt en fonction de N → Fig.6a
  « Evolution de I_m en fonction de N » (I_m en mA, 0–32 ; N 0–700 Hz ; pic ≈ 31 mA vers 520 Hz) et
  Fig.6b « Evolution de la phase initiale φ en fonction de N » (φ en rad, positive aux basses
  fréquences, nulle vers 520 Hz, négative au-delà, axe vertical sans graduation chiffrée). Remarque :
  « Il est pratique aussi de suivre à l'aide d'un ampèremètre l'évolution de l'intensité efficace I en
  fonction de la fréquence N. » Questions (VERBATIM) : « 1°) Montrer que, dans les conditions de
  l'expérience réalisée, la valeur de la phase initiale φ est égale à la valeur du déphasage entre i et
  u. 2°) Décrire la forme particulière de la courbe représentant I_m en fonction de N. 3°) a-Déterminer
  graphiquement la valeur de la fréquence N pour laquelle l'intensité maximale I_m du courant oscillant
  est à sa valeur la plus élevée I_mo et la comparer à celle de la fréquence propre N_o de l'oscillateur.
  b-Relever I_mo et la valeur correspondante φ_o de φ. c-Calculer l'impédance Z qu'a le circuit RLC
  dans ce cas particulier et la comparer à sa résistance totale (R_o + r). »
- **§2 Interprétation théorique (p.110–111)** — Fresnel, renvoi « à la fiche technique de fin de
  chapitre » ; Fig.7a (Lω > 1/Cω : OA⃗ = U_m horizontal « φ=0, u », R.I_m sous l'axe, angle φ, point B
  « i »), Fig.7b (Lω < 1/Cω, R.I_m au-dessus), Fig.7c (Lω = 1/Cω : R.I_m confondu avec U_m, « u;i »).
  Phrase ajoutée p.110 [≠ 223471] : « A chaque terme de cette dernière équation on associe un vecteur
  tournant. » ; les trois cas se terminent par « (Fig. 7a) », « (Fig. 7b) », « (Fig. 7c) » au lieu de
  « il donne la construction de la figure … ».
- **§3 Manipulation (p.112, vue)** — « On refait l'étude expérimentale du paragrahe [sic] 2, avec
  L = 0,2 H et C = 0,47 μF, mais en fixant R₀ successivement aux valeurs R₀₂ = 20 Ω et R₀₃ = 200 Ω » ;
  Fig.8a « Influence de l'amortissement sur I_m » : courbes (1) (pic ≈ 30 mA vers 520 Hz) et (2) (pic
  ≈ 9–10 mA) ; Fig.8b « Influence de l'amortissement sur le déphase [sic] φ » : courbes (a) et (b).
  Questions (VERBATIM) : « 1°) Comparer les allures des courbes de résonance (1) et (2) entre elles ; en
  déduire l'influence de la résistance totale du circuit sur la résonance d'intensité. 2°) Pour les
  valeurs R₀₂ et R₀₃ de R₀, déterminer graphiquement : a-la valeur de la fréquence de résonance, b-le
  déphasage φ, entre l'intensité i et la tension d'alimentation u. » [≠ 223471 : la comparaison « et avec
  celle de la courbe de la figure 6a » est supprimée en 1°).]
- **§4 Manipulation (p.113, vue)** — montage Fig.1, L = 0,2 H, C = 0,47 μF, U_m = 2 V, N = N₀ = 520 Hz ;
  R₀₁ = 20 Ω, R₀₂ = 50 Ω, R₀₃ = 200 Ω → U_Cm = 40,0 / 21,0 / 6,5 V. Questions (VERBATIM) : « 1°)
  Reproduire, puis compléter le tableau suivant : [R₀ (Ω) 20 | 50 | 200 ; Q = U_Cm/U_m (vide)] 2°) Le
  quotient Q = U_Cm/U_m est appelé facteur de surtension à la résonance. Justifier cette appellation.
  3°) a-Montrer théoriquement que Q peut s'écrire uniquement en fonction des caractéristiques R, L et C
  de l'oscillateur. b-Calculer les valeurs théoriques de Q, correspondant respectivement aux valeurs
  20 Ω, 50 Ω et 200 Ω de la résistance R₀. 4°) Quelle précaution faut-il prendre pour avoir un facteur de
  surtension modéré ? » [≠ 223471 : « à la résonance » supprimé en 4°).] Remarque p.114 et Fig.9
  « Surtension aux bornes de la bobine » (voir Encadrés).
- **§5 Applications (p.114)** — voir Encadrés (texte documentaire recopié).
- **§6 Puissance (p.115–117)** — développement théorique sans manipulation ; ouverture (VERBATIM) :
  « Dans ce paragraphe, on se propose d'étudier le bilan énergétique des oscillations forcées d'un
  circuit RLC série en régime sinusoïdal. » ; Fig.10 « Dipôle D parcouru par un courant alternatif » ;
  Fig.11 « Evolution de P en fonction de N » (P en mW gradué 08–64, N 0–700 Hz, pic ≈ 60 mW vers
  520 Hz) ; Fig.12 « Courbes de résonance aiguë et de résonance floue ».

### Encadrés, définitions, lois et relations (VERBATIM, relus sur l'image de CE manuel)

> **Commentaire §1.1 (p.107)** — « L'analyse des oscillogrammes de la figure 2 montre que, comme celle
> de u(t), la courbe représentant i(t) varie sinusoïdalement au cours du temps. De plus, il y a
> constamment le même décalage horaire entre les deux oscillogrammes. Par conséquent, l'intensité i(t)
> varie avec la même fréquence que la tension u(t) imposée par le GBF et non avec la fréquence propre du
> circuit RLC série : les oscillations imposées par le GBF ne sont plus libres, elles sont forcées.
> Ainsi, le GBF a joué le rôle d'excitateur. La forme linéaire de la courbe représentant U_R0m en
> fonction de U_m montre que le quotient U_m/I_m est une constante qui ne dépend que des
> caractéristiques de l'oscillateur. On l'appelle impédance du circuit et on la note Z. »

> **Interprétation théorique §1.1 (p.107)** — « Pour le circuit utilisé précédemment, la loi des mailles
> s'écrit : u_BM + u_DB + u_AD + (-u_AM) = 0, d'où u_AM = u_BM + u_DB + u_AD. Donc, u_AM = R₀.i + r.i +
> L di/dt + q/C, soit u_AM = R₀.i + r.i + L di/dt + q/C. Or, q = ∫i.dt. Donc, **u_AM = R.i + L di/dt +
> (1/C)∫i.dt, où R = R₀ + r et ω = 2πN.** Une telle équation différentielle à second membre non nul
> admet comme solution particulière celle du régime permanent : **i(t) = I_m sin(ωt + φ).** »
> **Remarque** : « La solution générale faisant apparaître de plus le régime transitoire qui ne dure
> qu'une très petite fraction de seconde est hors programme. »

> **Conclusion §1.1 (p.107)** — « La réponse d'un circuit RLC série à une tension sinusoïdale est un
> courant alternatif sinusoïdal y oscillant : - à la fréquence N de la tension excitatrice, - avec une
> amplitude I_m = U_m / Z, où Z est une grandeur physique ayant la dimension d'une résistance appelée
> impédance du circuit RLC série. »

> **Définition §1.2 (p.108)** — « On appelle déphasage entre deux fonctions sinusoïdales de phases
> initiales φ₁ et φ₂ la différence de phase Δφ = (φ₂ - φ₁) ou (φ₁ - φ₂). » ; « Dans le premier cas
> (Fig.4a), u₁ et u₂ sont dites en phase ou en concordance de phase tandis que dans le deuxième cas
> (Fig.4b), u₁ et u₂ sont dites en opposition de phase. »

> **Conclusion §1.2 (p.108)** — « A tout décalage horaire Δt entre deux fonctions sinusoïdales y₁(t) et
> y₂(t) isochrones (de même péride [sic] T), représentées dans le même système d'axes, est associé un
> déphasage Δφ tel que : **|Δφ| = (2π/T)Δt**. - Si Δt = 0, Δφ = 0 : les deux fonctions sont en
> concordance de phase. - Si Δt = T/2, Δφ = ± π rad : les deux fonctions sont en opposition de phase.
> - Si Δt = T/4, Δφ = ± π/2 rad : les deux fonctions sont en quadrature de phase. Si le déphasage
> (φ₂ - φ₁) est positif, y₂(t) est en avance de phase par rapport à y₁(t) et inversement. »

> **Conclusion §2, expérimentale (p.109)** — « En régime forcé sinusoïdal, l'intensité maximale I_m et
> la phase initiale φ du courant oscillant dans un circuit RLC série dépendent de la fréquence N de la
> tension excitatrice et des grandeurs R, L et C caractéristiques de l'oscillateur. La réponse d'un
> circuit RLC série à une tension sinusoïdale de fréquence N égale à la fréquence propre N_o du circuit
> est un courant oscillant en phase avec la tension excitatrice et avec l'intensité maximale la plus
> élevée : c'est la résonance d'intensité. A la résonance d'intensité, le circuit RLC série se comporte
> comme un résistor de résistance R. »

> **I_m et φ par Fresnel (p.110–111, vues sur l'image)** — « i(t) = I_m sin(ωt+φ). Pour déterminer
> l'amplitude I_m et la phase initiale φ de i(t), il est commode de recourir à la construction de
> Fresnel dont le principe est expliqué dans la fiche technique de fin de chapitre. » « On a :
> Ri + L di/dt + (1/C)∫i.dt = U_m sin ωt, avec R = R_o + r ; i(t) = I_m sin(ωt + φ). di/dt =
> ωI_m sin(ωt + φ + π/2) ; ∫i.dt = (I_m/ω) sin(ωt + φ − π/2) + cte. Etant une fonction sinusoïdale,
> U_m sinωt ne peut être qu'une somme de fonctions sinusoïdales. Donc, cte = 0. Il vient alors :
> RI_m sin(ωt+φ) + LωI_m sin(ωt + φ + π/2) + (I_m/Cω) sin(ωt+φ − π/2) = U_m sin(ωt). A chaque terme de
> cette dernière équation on associe un vecteur tournant. • RI_m sin(ωt + φ) ↦ OA⃗₁ [RI_m, φ] •
> LωI_m sin(ωt + φ + π/2) ↦ OA⃗₂ [LωI_m, φ + π/2] • (I_m/Cω) sin(ωt+φ − π/2) ↦ OA⃗₃ [I_m/Cω, φ − π/2]
> • U_m sinωt ↦ OA⃗ [U_m, 0] tel que : OA⃗ = OA⃗₁ + OA⃗₂ + OA⃗₃. Les vecteurs de Fresnel OA⃗₂ et OA⃗₃
> étant de sens contraires, il en résulte trois constructions possibles : • ‖OA⃗₂‖ > ‖OA⃗₃‖, cas
> correspondant à Lω > 1/Cω, c'est-à-dire N > N_o (Fig. 7a), • ‖OA⃗₂‖ < ‖OA⃗₃‖, cas correspondant à
> Lω < 1/Cω, c'est-à-dire N < N_o (Fig. 7b), • ‖OA⃗₂‖ = ‖OA⃗₃‖, cas correspondant à Lω = 1/Cω,
> c'est-à-dire N = N_o (Fig. 7c). » (p.111) « Dans le cas général, on a : U_m² = (RI_m)² +
> (LωI_m − I_m/Cω)², d'où U_m = √(R² + (Lω − 1/Cω)²) I_m. Donc, **I_m = U_m / √(R² + (Lω − 1/Cω)²)**,
> soit : **I_m = U_m/Z avec Z = √(R² + (Lω − 1/Cω)²)**. D'après le cas de la figure 7a, Lω > 1/Cω, on a
> φ < 0, ça signifie que l'intensité i(t) du courant est en retard de phase par rapport à la tension
> excitatrice u(t) : le circuit RLC série est dit inductif. D'après le cas de la figure 7b, Lω < 1/Cω,
> on a φ > 0, ça signifie que l'intensité i(t) du courant est en avance de phase par rapport à la tension
> excitatrice u(t): le circuit RLC série est dit capacitif. D'après les constructions précédentes et en
> tenant compte de la dépendance du signe de φ de celui de (Lω − 1/Cω), la phase initiale φ de i est
> telle que : **tgφ = (1/Cω − Lω)/R, avec − π/2 rad < φ < π/2 rad** » ; Remarque : « Le déphasage φ entre
> i et u peut être aussi caractérisé par : **cosφ = R/Z** » [Contrairement à 223471, la ligne
> intermédiaire « |tgφ| = |Lω − 1/Cω|/R » n'est pas imprimée ; « + cte/C » non écrit dans l'équation.]

> **Résonance d'intensité (p.111)** — « L'impédance du circuit s'écrit Z = √(R² + (Lω − 1/Cω)²).
> ∞ [sic, puce] Aux très basses pulsations ainsi qu'aux pulsations beaucoup plus élèvées [sic] que la
> pulsation propre ω_o de l'oscillateur, l'écart entre Lω et 1/Cω augmente. Par suite, l'impédance Z
> devient de plus en plus grande. Donc, dans l'un ou dans l'autre cas, I_m(ω) = U_m/Z → 0, ce qui
> signifie que la réponse du circuit RLC série devient de plus en plus faible. Cette réponse s'améliore
> lorsque Z prend une valeur modérée, ce qui n'est possible qu'avec des valeurs comparables de Lω et de
> 1/Cω. Dans le cas particulier où Lω = 1/Cω obtenu avec ω = ω_o = 1/√LC, ∞ l'impédance Z est minimale :
> Z = R. Par conséquent, l'intensité maximale prend sa valeur la plus élevée **I_m0 = U_m/R** : c'est la
> résonance d'intensité. ∞ tgφ = (1/Cω − Lω)/R = 0, ce qui signifie qu'à la résonance, la tension u et
> l'intensité i sont en phase. » Remarque : « L'appellation d'un oscillateur en régime forcé comme étant
> un résonateur revient au phénomène de résonance. »

> **Conclusion (p.112, encadré)** — « La réponse d'un circuit RLC série à une tension sinusoïdale de
> fréquence N égale à la fréquence propre N_o du circuit est un courant oscillant en phase avec la tension
> excitatrice et avec l'intensité maximale I_m la plus élevée : c'est la résonance d'intensité.
> **N = N_o = 1/(2π√LC) : Résonance d'intensité ⇔ { I_m est la plus élevée ; u et i sont en phase }** »

> **Interprétation §3 (p.112)** — « A la résonance d'intensité, on a I_m0 = U_m/R. Cela signifie que
> l'importance de la résonance dépend de l'ordre de grandeur de R, donc de R_o car R = R_o + r : I_mo est
> d'autant plus grande que R est plus petite. - Si R est très petite, le maximum de I_m est très élevé, ce
> qui se traduit par un pic de résonance très pointu (courbe (1) de la figure 8a) : c'est la résonance
> aiguë. - Si R est grande, I_mo est faible, ce qui se traduit par un pic de résonance très peu prononcé
> (courbe (2) de la figure 8a) : c'est la résonance floue. »

> **Conclusion §3 (p.113)** — « La résonance d'intensité du courant d'un oscillateur RLC série est
> d'autant plus aiguë que l'amortissement est faible. Cependant, quel que soit l'amortissement, la
> fréquence de résonance reste toujours égale à la fréquence propre du résonateur. »

> **Expression de Q (p.113–114, vue)** — « Pour une pulsation ω égale à la pulsation propre ω_o,
> U_C = I_o/(Cω_o) et I_o = U/(R_o + r). D'où : **Q = 1/((R_o + r) Cω_o)** (1). Or, 1/(Cω₀) = Lω₀.
> Donc, Q s'exprime autrement comme suit : **Q = Lω₀/(R₀ + r)** (2). En remplaçant ω_o par 1/√LC dans (1)
> par exemple, il vient : Q = (1/((R_o + r) C)) √LC. Donc : **Q = (1/(R_o + r)) √(L/C)** » (p.114)
> « Donc, le facteur de surtension Q augmente quand l'inductance L augmente et lorsque la capacité C et
> la résistance R du circuit diminuent. S'il est trop élevé, la surtension devient dangereuse tant pour
> l'utilisateur que pour les composants du circuit ou les appareils d'une manière générale : elle peut
> provoquer le claquage du condensateur et des étincelles entre les spires de la bobine, d'où le risque
> d'électrocution. » **Remarque** : « A la résonance d'intensité : U = (R_o + r) I et U_Bobine =
> √(r² + (Lω_o)²) I. Si la valeur de l'inductance L est telle que, Lω_o >> (R_o + r), La valeur de la
> tension efficace aux bornes de la bobine sera plus grande que la valeur de la tension efficace
> d'alimentation. Donc, il y a aussi risque de surtension aux bornes de la bobine (Fig.9). »

> **Conclusion §4 (p.114)** — « - A la résonance d'intensité d'un circuit RLC série, il peut surgir aux
> bornes du condensateur, une surtension caractérisée par le facteur : **Q = (1/(R_o + r)) √(L/C)** - Le
> facteur de surtension Q est d'autant plus grand que la résonance est plus aiguë. - Une surtension
> élevée peut entraîner des conséquences néfastes. »

> **§5 Applications (p.114)** — « Les applications de la résonance sont très nombreuses. on [sic] cite
> essentiellement : - les oscillateurs à quartz, - le haut-parleur et le microphone électrodynamique, - la
> réception d'émissions radiophoniques. Dans le dernier exemple cité, lorsqu'il s'agit d'un poste radio
> ordinaire, la résonance aiguë est recherchée pour écouter nettement une émission, on doit accorder la
> fréquence propre de l'oscillateur RLC série du récepteur (poste radio) avec la fréquence sur laquelle
> émet la station choisie. Cependant, dans le cas d'une chaîne “haute fidélité”, les étages
> d'amplification doivent répondre avec des courbes de résonance floue (les plus aplaties possibles)
> dans le domaine des sons audibles afin que l'appareil puisse restituer les timbres des voix et des
> instruments de musique. »

> **Puissance instantanée §6.1 (p.115, vue)** — « On applique aux bornes A et B du dipôle D une tension
> sinusoïdale de basse fréquence u(t) = U√2 sin ωt (Fig.10). Il sera parcouru par un courant d'intensité
> sinusoïdale i(t) = I√2 sin(ωt + φ) et recevra, à tout instant, une puissance électrique instantanée :
> p(t) = u(t).i(t). Étant générale, cette expression est applicable au circuit RLC série. Ainsi,
> p = u . i = U√2 sin(ωt) . I√2 sin(ωt + φ) = 2U . I . sin(ωt + φ)sin(ωt). En appliquant au produit des
> deux facteurs sinusoïdaux figurant dans cette expression de p, la relation trigonométrique
> sin a . sin b = ½[cos(a − b) − cos(a + b)], on aboutit à : **p = UIcosφ - UIcos(2ωt + φ).** On constate
> que la puissance instantanée est la somme algébrique du terme constant “UIcosφ” et du terme
> “-UIcos(2ωt+φ)” évoluant périodiquement au cours du temps avec une fréquence double de celle de u et de
> i, ce qui rend p(t) périodique de période **T_p = T/2**. Ainsi, pendant une demi oscillation de i,
> cos(2ωt+φ) varie entre +1 et -1. Par conséquent, p peut être positive et le dipôle RLC série est
> effectivement un récepteur. Puis, elle peut devenir négative et le même dipôle se comporte alors comme
> un générateur. Cependant, pour déterminer le bilan, ces constatations restent insuffisantes. »
> [≠ 223471 : « s'écrivant en convention récepteur » absent.]

> **Définition §6.2 (p.115)** — « La puissance moyenne d'un dipôle D est la valeur moyenne prise par sa
> puissance instantanée p(t) sur une très grande durée Δt (tendant vers l'infini). Lorsque p(t) est
> périodique, il est équivalent de prendre Δt égale à une période. On note la puissance électrique
> moyenne P et on l'appelle aussi en régime forcé sinusoïdal, puissance électrique active ou réelle.
> Comme toute puissance, la puissance moyenne s'exprime en watt (W) et se mesure avec un wattmètre. Le
> cas unique qui figure dans le programme est celui du régime sinusoïdal forcé. »

> **Expression de P (p.115–116, vues)** — « Lorsque la puissance instantanée p(t) est périodique, sa
> valeur moyenne P sur une période T_p s'écrit : **P = (1/T_p) ∫_{kT_p}^{(k+1)T_p} p(t)dt** où k est un
> entier naturel. En régime sinusoïdal, on vient de trouver : p(t) = UIcosφ - UIcos(2ωt + φ). Donc,
> P = (1/T_p)∫UIcosφdt − (1/T_p)∫UIcos(2ωt+φ)dt. Ce qui donne : P = (UIcosφ/T_p)[t] − (UI/(2ωT_p))
> [sin(2ωt+φ)]. La fonction sin(2ωt+φ) étant périodique de période T_p = 2π/ω [sic : lire π/ω,
> puisque T_p = T/2 ; 223471 imprimait « 2/ω »], on a : [sin(2ωt + φ)]_{kT_p}^{(k+1)T_p} = 0.
> Cependant, [t]_{kT_p}^{(k+1)T_p} = T_p. Il vient donc : **P = UIcosφ** » ; « Cette forme générale de
> l'expression de la puissance moyenne est indépendante de la nature du dipôle. Etant semblable à
> l'expression de la puissance consommée en courant continu, le produit UI intervenant dans l'expression
> de P est appelé puissance apparente du dipôle. La puissance apparente s'exprime en volt-ampère (V.A).
> Le facteur cosφ auquel la puissance moyenne est proportionnelle s'appelle facteur de puissance. Pour un
> circuit RLC série, cosφ = R/Z. Donc, ce facteur est toujours positif. Par suite, la puissance moyenne
> est positive, ce qui veut dire que le circuit RLC série se comporte dans l'ensemble comme un dipôle
> passif. D'autre part, on a U = Z.I, d'où : **P = R.I²** Ainsi, on montre que la puissance active d'un
> circuit RLC série est due à sa résistance totale R : c'est une puissance consommée par effet Joule. En
> d'autres termes, la puissance moyenne dissipée dans le circuit sert à compenser l'amortissement : en
> moyenne, l'énergie transférée de l'excitateur à l'oscillateur sert, lorsque le régime oscillatoire est
> établi, à compenser les pertes par effet Joule. »

> **Résonance de puissance §6.3 (p.116)** — « La puissance moyenne (P = RI²) d'un circuit RLC série est
> proportionnelle au carré de l'intensité efficace du courant oscillant dans le circuit. Il s'en suit une
> résonance de puissance à chaque fois qu'il y a résonance d'intensité (Fig.11). A la résonance
> d'intensité, P est maximale, ce qui est en accord avec la condition (cosφ = 1) établie précédemment. »

> **Transfert de puissance §6.4 (p.116–117)** — « La puissance moyenne fournie par le GBF au circuit RLC
> série en régime forcé sinusoïdal est : **P = R U²/Z² = RU² / (R² + (Lω − 1/Cω)²)** Discutons cette
> relation dans les deux cas extrêmes d'amortissement. - Si l'amortissement est important, lorsque ω tend
> vers zéro ou ω est très grand, la puissance transférée est quasiment nulle. Mais, au voisinage de ω_o, P
> devient égale à U²/R. Le transfert de puissance s'effectue alors quelle que soit la fréquence mais il
> reste faible. Par conséquent, l'amplitude des oscillations est faible. C'est ce qui justifie la
> résonance floue (Fig.12). - Si l'amortissement est faible, le transfert de puissance est important. Par
> conséquent, l'amplitude des oscillations est élevée. C'est ce qui justifie la résonance aiguë
> (Fig.12). »

> **Facteur de puissance §6.5 (p.117)** — « Dans toute installation électrique, la tension
> d'alimentation est imposée par le réseau de la distribution de la STEG. Tout appareil de l'installation
> est caractérisé par sa puissance nominale, la puissance moyenne en fonctionnement normal. En marche, il
> sera parcouru par un courant d'intensité efficace : **I = P/(U cosφ)**. Le courant électrique débité
> provoque un échauffement par effet Joule des câbles de la ligne de transport d'électricité. Par
> conséquent, la puissance est perdue et, en grande partie, la perte est à la charge de la STEG : c'est la
> perte en ligne. Comment minimiser la perte en ligne ? Si l'on désigne par P_o la puissance moyenne
> perdue par effet Joule dans la ligne d'alimentation de résistance R_o, on a : P_o = R_oI², soit :
> **P_o = R_o P²/(U² cos²φ)** P et U étant imposées, pour minimiser P_o, il faut chercher à minimiser R_o
> et à augmenter cosφ. Les possibilités de diminution de R_o sont limitées. En effet, l'opération demande
> l'augmentation du diamètre des câbles électriques, ce qui augmente leurs poids. Par conséquent, les
> lignes et leur infrastructure coûteront beaucoup plus cher. Ainsi, la seule solution pratique pour
> rendre minimales les pertes par effet Joule est d'augmenter le facteur de puissance cosφ. Pour ce, on
> exige qu'une installation électrique ait un facteur de puissance élevé (cosφ > 0,8). »

> **Conclusion §6 (p.117)** — « La puissance moyenne d'un circuit RLC série est dissipée par effet Joule.
> Cette dissipation se fait à n'importe quelle fréquence mais elle est d'autant plus importante que la
> résistance est plus grande. A la résonance d'intensité, correspond une résonance de puissance : la
> puissance moyenne de l'oscillateur RLC série est dans ces conditions la plus élevée. »

### L'essentiel (p.118, VERBATIM, vu sur l'image)

« ■ Comme en régime libre non amorti, les oscillations forcées d'un circuit RLC série sont sinusoïdales
mais de fréquence imposée par l'excitateur. ■ La réponse d'un circuit RLC série à une tension excitatrice
sinusoïdale de fréquence N est un courant électrique d'intensité sinusoïdale de valeur maximale I_m et de
phase initiale φ dépendant de la fréquence des excitations et des grandeurs électriques R, L et C de
l'oscillateur : **I_m = U_m/√(R² + (Lω − 1/Cω)²)** ; **tgφ = (1/Cω − Lω)/R** ■ Selon le signe de
(Lω - 1/Cω) ou du déphasage Δφ entre i et u, l'oscillateur électrique RLC série peut étre [sic] inductif ou
capacitif. ■ En régime forcé sinusoïdal, la valeur maximale de l'intensité du courant est d'autant plus
élevée que l'amortissement est plus faible. ■ La résonance d'intensité est obtenue pour une fréquence N_e
des excitations égale à la fréquence propre N₀ de l'oscillateur. ■ La résonance d'intensité d'un circuit
RLC série peut être accompagnée d'une surtension aux bornes du condensateur, caractérisée par un quotient
Q > 1 appelé dans ces conditions facteur de surtension : **Q = U_C/U** ■ En régime sinusoïdal forcé, la
puissance moyenne P d'un circuit RLC série est la valeur moyenne prise par sa puissance instantanée p(t)
durant une période : **P = UIcosφ = RI²** ■ Comme la résonance d'intensité, la résonance de puissance est
obtenue pour une fréquence des excitations égale à la fréquence propre de l'oscillateur. ■ Les pertes,
par effet Joule, sont d'autant plus faibles que le facteur de puissance est plus grand. »
[≠ 223471 : « déphasage Δφ » (au lieu de φ), « fréquence N_e des excitations égale à la fréquence propre
N₀ » (indices ajoutés).]

### Exercice résolu (p.119–121, vues ; = 223471 p.147–149)

**Énoncé** : condensateur C, bobine B (L), résistor R₀ = 81,5 Ω en série ; GBF, u(t) alternative
sinusoïdale, U_m = 6 V, N réglable (Fig.1, sans lettres [?]). 1°) a- point (A ou B) où relier la masse du
GBF pour visualiser simultanément u(t) et u_R0 ; b- reproduire le schéma avec les branchements.
2°) fréquence N₁ ; oscillogrammes (1) et (2) Fig.2 : base de temps 0,5 ms/div ; voie de u(t) 2 V/div ;
voie de u_R0(t) 1 V/div. a- identifier u(t) ; b- N₁ et I_m ; c- Z ; d- déphasage entre i(t) et u(t) ;
« En déduire que la bobine a une résistance interne non nulle que l'on calculera. » 3°) autre fréquence
N₂, u(t) et u_C(t) : a- point de masse ; b- schéma, « branchechements » [sic] ; c- Fig.3, 1 ms/div,
2 V/div sur Y₁ et Y₂ : identifier u_C(t) ; d- fréquence de u_C(t) et déphasage par rapport à u(t) ;
e- montrer que l'oscillateur est en résonance d'intensité ; f- facteur de surtension, danger ?
(justifier) ; g- calculer C et L.
**Solution** : 1°a) masse en B ; b) A → Y₁ (ou Y₂), D → Y₂ (ou Y₁) (Fig.4). 2°a) (1) = u(t) (« crrêtes »
[sic] distantes de 6 div) ; b) T₁ = 6 div × 0,5 ms = 3 ms, **N₁ ≈ 333 Hz** ; U_R0m = 2 div × 1 V =
2 V, **I_m = U_R0m/R₀ = 24,5 mA** ; c) **Z = U_m/I_m = 244,9 Ω ≈ 245 Ω** ; d) Δφ = φ_i − φ_u ; Δt = T/6 ⇒
|Δφ| = π/3 rad ; u_R0 en retard ⇒ **Δφ = −π/3 rad** ; R = Z.cosφ = 122,5 Ω > R₀ ⇒ **r = R − R₀ = 41 Ω**.
3°a) masse en A (Fig.5) ; b) B → Y₁ (ou Y₂), E → Y₂ (ou Y₁) ; c) (1) seul d'amplitude 6 V = u(t) ⇒ (2) =
u_C ; d) **N₂ = 167 Hz** ; maxima de u atteints T/4 avant ceux de u_C ⇒ **φ_uC − φ_u = −π/2 rad** ;
e) i = dq/dt ⇒ φ_i = φ_q + π/2 ; u_C = q/C ⇒ φ_uC = φ_q ⇒ φ_i = φ_uC + π/2 ⇒ **φ_u − φ_i = 0** :
résonance d'intensité ; f) U_Cm = 7 V, **Q = U_Cm/U_m ≈ 1,17**, « on ne court aucun danger » ;
g) Q = 1/(RCω₂) ⇒ C = 1/(RQω₂), ω₂ = 2πN₂ : **C = 6,68 μF** (imprimé « 6,68 ∝F » [sic]) ; N₂ = 1/(2π√LC)
⇒ L = 1/(4π²N₂²C) : **L = 137 mH**. (La relation φ_i = φ_q + π/2 n'est utilisée qu'ici : le cours de ce
manuel ne l'établit pas.)

### Exercices à résoudre (p.122–127, toutes vues sur l'image ; = 223471 p.150–155) — réponses p.262

**Tests rapides des acquis (p.122)**
- **1 — Vrai ou faux** (« Evaluer les propositions suivantes par vrai ou faux. ») : 1°) Les oscillations
  d'un circuit RLC série auquel est appliquée une tension sinusoïdale sont libres. 2°) La fréquence des
  oscillations forcées d'un circuit RLC série peut être égale à sa fréquence propre. 3°) La résonance
  d'intensité est obtenue lorsque la tension aux bornes du circuit RLC série est en phase avec
  l'intensité du courant qui y circule. 4°) La résonance d'intensité est obtenue lorsque l'impédance du
  circuit RLC série est maximale. 5°) Le facteur de surtension d'un circuit RLC série augmente lorsque la
  résistance totale du circuit augmente. 6°) La puissance moyenne consommée par le condensateur est
  nulle. 7°) La résonance de puissance est elle même une résonance d'intensité. 8°) Pour minimiser les
  pertes par effet Joule dans les lignes d'alimentation en électricité, on diminue le facteur de
  puissance. (Pas de réponse imprimée.)
- **2 — QCM** (« la (ou les) proposition(s) juste(s) ») : I- résonance d'intensité lorsque : a-son
  impédance est maximale ; b-la fréquence qui lui est imposée est égale à sa fréquence propre ; c-son
  impédance est égale à la résistance du résistor ; d-l'intensité du courant et la tension appliquée sont
  en phase. II- à la résonance d'intensité, i est : a-en quadrature avance de phase sur la tension aux
  bornes du condensateur ; b-en quadrature retard par rapport à la tension aux bornes de la bobine ; c-en
  phase avec la tension aux bornes du résistor ; d-en phase avec la tension aux bornes du circuit RLC
  série. III- caractère capacitif lorsque : a-LCω² < 1 ; b-la tension aux bornes du condensateur est
  supérieure à celle aux bornes de la bobine en valeur maximale ; c-l'intensité est en avance de phase sur
  la tension appliquée. [pas de IV, sic] V- à la résonance d'intensité, une augmentation de la résistance
  entraîne : a-la diminution de la fréquence caractéristique de la résonance ; b-la diminution de la
  valeur maximale de l'amplitude de l'intensité ; c-l'augmentantion [sic] de la valeur maximale de la
  puissance moyenne. VI- Q s'écrit : a- 2πLN_o/R ; b- U_L/U quelle que soit la fréquence N ;
  c- (1/R)√(C/L) ; d- U_C/U à la résonance d'intensité. (Pas de réponse imprimée.)

**Exercices d'application (p.123–125)**
- **3** — émetteurs, circuits d'accord, recherche des stations = résonance d'intensité ; capter
  N = 16233 Hz avec L = 10⁻⁴ H : C ? — **Réponse : C = 9,5.10⁻⁷ F.**
- **4** — C et bobine (L, r) en série, u(t) = 30√2 sinωt ; ω = 2000 rad.s⁻¹ : I = 600 mA, U₁ (bobine) =
  30 V, U₂ (condensateur) = 30 V ; i = I_m sin(ωt+φ). 1°) Fresnel : φ, r, L, C ; 2°) comparer ω et ω_o par
  leur quotient, sens de variation de ω pour la résonance d'intensité. (Pas de réponse.)
- **5** — C = 20 μF, R = 20 Ω, L = 0,55 H, r = 12,5 Ω ; u(t) = 100√2 sin2πNt avec N = 48 Hz. 1°) Z en
  fonction de R, r, L, C (sans démonstration), la calculer ; 2°) I en « fontion » [sic] de Z ; 3°) circuit
  équivalent à un résistor (R + r) : a- N = N_o, la calculer ; b- Z_o et I_o. — **Réponse : 2°) I = U/Z ;
  3°) a- N = 48 Hz ; b- Z₀ = 32,5 Ω ; I₀ = 3,077 A.**
- **6** — R, L, C, GBF U efficace, ω réglable, ampèremètre. 1°) Fresnel : Z et déphasage (ω, R, L, C) ;
  2°) U constante, ω varie : a- allure de I = f(ω), phénomène ; b- ω_o dépend-elle de R, L, C ? expression ;
  c- Z et déphasage pour ω = ω_o. — **Réponse : 2°) a- Résonance d'intensité. b- ω₀ ne dépend que de L et
  de C. c- Z = R et Δφ = 0.**
- **7** — bobine B (L, r), C = 0,5 μF ; U = 2 V ; N_o = 2325 Hz, I_o = 130 mA. 1°) caractéristiques de la
  bobine ; 2°) facteur de surtension et puissance moyenne maximale. — **Réponse : 1°) r = 15,4 Ω ;
  2°) Q = 10,445 ; P = 0,26 W** [? Q, voir Lecture].
- **8** — portion MN : C + bobine (L, r) ; I = 0,20 A ; U_MN = 120 V, U_MP = 160 V, U_PN = 56 V (P :
  connexion bobine/condensateur). 1°) impédances bobine et condensateur, r ; 2°) déphasage de u_MN par
  rapport à i ; 3°) ω_o = 250 rad.s⁻¹ (courant en phase avec u_MN) : a- L et C ; b- ω et N ; c- puissance
  moyenne ; 4°) seconde pulsation ω' pour I = 0,20 A ; 5°) comparer les puissances à ω, ω_o, ω'. (Pas de
  réponse.)
- **9** — R = 50 Ω, C = 1 μF, L réglable (résistance négligeable) ; u(t) = 10√2 sin(100πt). 1°) équation
  différentielle en i ; 2°) i(t) = I_m sin(100πt + φ) : a- L_o pour la résonance d'intensité ; b- surtension
  aux bornes du condensateur si L = L_o ; 2°) [sic, pour 3°] tension de rupture U_o = 100 V : L à ne pas
  dépasser. — **Réponse : 2°) a- L₀ = 1 H ; b- Q = 6,28 > 1 ; 3°) L < 1,6 H** [? L₀, voir Lecture].
- **10** — résistor, C, bobine purement inductive L ; R résistance totale ; u_AB = U_m sinωt (valeur
  efficace U constante, ω réglable) ; wattmètre. 1°) à ω = ω_o, P_o (U, R) ; énergie E_o reçue pendant une
  période (U, R, ω_o) ; 2°) à la résonance, E_t = E_L + E_C en fonction du temps, constante, en fonction de
  L, U, R ; que devient l'énergie reçue ? 3°) E_t/E_o en fonction de Q (« surtention » [sic]). —
  **Réponse : 1°) E₀ = 2πU²/ω₀R ; 2°) E_t = LU²/R² ; 3°) E_t/E₀ = Q/2π.**
- **11** — G : N réglable, U efficace ; R = 300 Ω, C = 3 μF, bobine (L, r) ; u(t) sur Y₁ (4 V/div), u_R(t)
  sur Y₂ (2 V/div), 1 ms/div ; « Pour une valeur N_o » : deux sinusoïdes en phase, la flèche « voie Y₂ »
  désigne la plus ample (≈ 2,5 div), Y₁ ≈ 1,5 div ; période ≈ 4 div. a- phénomène ; b- L et r. (Pas de
  réponse dans ce manuel ; 223433 donnait L = 0,135 H ; r = 60 Ω, cohérent avec la figure.)

**Exercices de synthèse (p.125–127)**
- **12** — condensateur « Références EFD-CPM13B ; Capacité 1,2 MF ; Tolérence [sic] 10% ; Tension maximale
  160 V » ; GBF U = 2 V, R = 10 Ω, bobine L = 58 mH (r) ; voltmètre, ampèremètre. 1°) schéma (vérifier
  U = 2 V, mesurer I) ; 2°) N = 610 Hz, I maximale = 96,7 mA : a- fréquence propre (justifier) ; b- C,
  indication à la place de « MF » ; c- dans la tolérance ? (Pas de réponse.)
- **13** — R = 40 Ω, C, bobine (L, r) ; u(t) = 10√2 sin(2πNt). 1°) à N_o : U_R = 9,6 V, u_c(t) =
  U_c√2 sin(318πt − π/2), U_c = 36 V : a- résonance d'intensité ; b- I_o ; C, L, r ; Q ; c- u_c² = − Q²u² +
  2U_c² ; d- énergie électrique totale en fonction de u et u_c, conservation. (Pas de réponse.)
- **14** — G.B.F U = 10 V ; R = 100 Ω, C = 0,5 μF, bobine r = 100 Ω, L = 50 mH. 1°) N₁ = 318 Hz : a- Z₁ ;
  b- I₁ ; c- P₁ ; d- phase φ₁ de u par rapport à i, grandeur en avance, caractère (résistif, capacitif ou
  inductif) ; 2°) Fresnel à l'échelle à N₁ ; 3°) N = N_o : a- nouveau diagramme ; b- Z_o, I_o, P_o. (Pas de
  réponse.)
- **15** — générateur 0–10 V efficace, « de 5 à 5 kHz » [sic] ; ampèremètre, deux voltmètres, bobine (L, r),
  C, boîte 0–1,1 kΩ, oscilloscope bicourbe. 1°) schéma ; 2°) U = 5 V, tableau N (Hz) / I (mA) : 100/1,6 ;
  200/3,4 ; 300/5,7 ; 400/8,9 ; 500/15,1 ; 600/27,6 ; 700/47,0 ; 800/31,5 ; 900/20,5 ; 1000/14,6 ;
  1100/11,7 ; 1200/9,8 ; 1300/8,5 ; 1400/7,6 ; a- tracer I = f(N) (1 cm ↔ 100 Hz ; 1 cm ↔ 2,5 mA) ; b- N_o ;
  c- résistance totale ; 3°) a- branchements (u voie A, intensité voie B) ; b- à N_o : voie A 2 V/div, voie
  B 1 V/div, 0,2 ms/div, courbes (1) et (2) en phase, (2) plus ample : courbe de la voie A, R puis r ;
  c- U_C maximale 21,5 V : C ; d- L. (Pas de réponse.)
- **16 — Étude de texte « Le facteur de puissance » (p.127)** — efficacité d'une installation, pertes en
  ligne, STEG, structure tarifaire, puissance apparente = puissance active + puissance réactive (« La
  puissance active assure le fonctionnement des équipements produisant de la chaleur (appareils
  d'éclairage, radiateurs, etc.), alors que la puissance réactive résulte de la création de champs
  magnétiques utiles au fonctionnement de divers équipements (moteurs, compresseurs, etc.). »),
  condensateurs chez les industriels. Questions : 1°) effets d'un mauvais facteur de puissance ? 2°)
  avantages d'un facteur élevé ; 3°) démontrer l'amélioration par l'insertion de condensateurs.

**Réponses (p.262, colonne gauche « Chapitre 4 », vue sur l'image à 130 dpi)** : « 3. C = 9,5.10⁻⁷ F ·
5. 2°) I = U/Z; 3°) a- N = 48 Hz; b- Z₀ = 32,5 Ω ; I₀ = 3,077 A. · 6. 2°) a- Résonance d'intensité. b- ω₀ ne
dépend que de L et de C. c- Z = R et Δφ = 0. · 7. 1°) r = 15,4 Ω ; 2°) Q = 10,445; P = 0,26 W. · 9. 2°) a-
L₀ = 1H; b- Q = 6,28 >1; 3°) L < 1,6 H. · 10. 1°) E₀ = 2πU²/ω₀R ; 2°) E_t = LU²/R². 3°) E_t/E₀ = Q/2π. »
Aucune réponse pour 1, 2, 4, 8, 11–16.

### Fiche technique / En savoir plus (= 223471 p.156–157)

- **Fiche technique « Construction de Fresnel » (p.128)** — somme y de fonctions sinusoïdales isochrones
  y_k = a_k sin(ωt + φ_k) ; vecteur de Fresnel OA⃗ de module a, tournant à ω dans le sens trigonométrique,
  angle φ avec (O, i⃗) à t = 0 ; projection sur l'axe y'y (Fig.1 « Vecteur de Fresnel tournant », Fig.2
  « Projection d'un vecteur de Fresnel sur l'axe y'y », Fig.3, Fig.4 « Exemple de construction ») ;
  y = Σy_k ↦ OA⃗ = ΣOA⃗_k. [Couche texte : seule différence avec 223471, l'amplitude notée « a » au lieu de
  « A » ; page non vue sur l'image.]
- **En savoir plus « Générateur de courant haute fréquence » (p.129)** — appareil vers 1895 (bobine de
  Ruhmkorff, décharge oscillante des condensateurs), Tesla, d'Arsonval (1893, « d'arsonvalisation »),
  résonateur du docteur Oudin. (Titre en casse normale au lieu de capitales ; texte identique.)

### Écart avec la référence

- **Référence effective : 223471 ch.5 (bac-info § 2.5), confirmée** par diff mot à mot (couche texte) et
  images. Écarts de rédaction relevés (aucun ne change le contenu enseigné) : objectifs identiques ;
  §1.1 « pour différentes valeurs de l'amplitude U_m » et « sensibilité horizontale de 1 ms/div » ; Q4°b
  sans « en fonction de l'intensité maximale I_m » ; §1.2 Q1 « les appellations : » ; p.110 « A chaque
  terme … vecteur tournant » ; |tgφ| intermédiaire non imprimé ; conclusion p.112 « I_m la plus élevée » ;
  §3 Q1 sans comparaison à la Fig.6a ; §4 Q4 sans « à la résonance » ; §6.1 sans « convention
  récepteur » ; T_p imprimé 2π/ω (223471 : 2/ω) ; L'essentiel « Δφ », « N_e », « N₀ ». Exercices 1–16,
  exercice résolu, fiche technique, En savoir plus, réponses : identiques à 223471.
- **Par rapport à 223433 ch.4 (bac-sciences-exp § 2.4)** — ⛔ absents de ce manuel : montage u_C du §1.1
  (Fig.4–5 de 223433) et questions sur q(t), Q_m ; §1.2.2 « Déphasage entre i(t) et q(t) » ; équation
  différentielle en q ; Q_m = I_m/2πN, Q_m(ω), φ_q, −π < φ_q < 0 ; résonance de charge (g(ω), N_r =
  √(N₀² − R²/8π²L²), Q_mo, condition R² < 2L/C) ; Fig.9 et 11b (Q_m(N)) ; résonance « très floue » et
  « réponse linéaire » ; objectifs correspondants ; QCM III et ex. 12, 17 de 223433 ; « l'impédance
  s'exprime en ohm » (le texte dit seulement « dimension d'une résistance »). ✅ en plus : QCM III
  « caractère capacitif » ; Fig.8 à deux courbes (R₀ = 20 Ω et 200 Ω) ; numérotation des exercices
  223433 13→12, 14→13, 15→14, 16→15, 18→16.
- **Note de génération** : la résonance de charge, absente ici, est réintroduite **au chapitre 6** de ce
  manuel par analogie (tableau p.161 : Q_m, tgΔφ entre q et u, N_r = √(N₀² − R²/8π²L²)) — voir § 2.6.

### Bornes de scope (chapitre 4, section Sciences techniques)

- ✅ **INCLUS** : excitateur (GBF) / résonateur (RLC série) ; oscilloscope bicourbe, choix du point de
  masse, u_R0 image de i ; lecture d'oscillogrammes (période, amplitude, décalage) ; impédance Z = U_m/I_m ;
  équation intégro-différentielle en i, solution permanente admise i = I_m sin(ωt + φ) ; déphasage,
  |Δφ| = 2πΔt/T, concordance / opposition / quadrature ; construction de Fresnel (fiche technique) ;
  Z = √(R² + (Lω − 1/Cω)²), tgφ = (1/Cω − Lω)/R, −π/2 < φ < π/2, cosφ = R/Z ; inductif / capacitif ;
  résonance d'intensité (N₀ = 1/2π√LC, Z = R, I_m0 = U_m/R, u et i en phase) ; influence de R (aiguë /
  floue, N_r = N₀ inchangée) ; surtension Q = U_C/U = 1/((R₀ + r)Cω₀) = Lω₀/(R₀ + r) = (1/(R₀ + r))√(L/C),
  dangers, surtension aux bornes de la bobine ; applications (quartz, haut-parleur, microphone, radio,
  hi-fi) ; puissance instantanée, T_p = T/2 ; puissance moyenne (définition, intégrale, P = UIcosφ = RI²),
  puissance apparente (V.A), facteur de puissance, résonance de puissance, P = RU²/Z², pertes en ligne
  P₀ = R₀P²/(U²cos²φ), cosφ > 0,8 ; en exercices : E_t/E₀ = Q/2π, u_c² = −Q²u² + 2U_c², Fresnel à
  l'échelle, tracé I = f(N), tolérance d'un composant, φ_i = φ_q + π/2 (exercice résolu seulement).
- ⛔ **EXCLU** : charge q(t) comme grandeur de cours (Q_m, équation en q, déphasage i/q comme résultat,
  résonance de charge — renvoyée au ch.6 par analogie) ; régime transitoire (« hors programme ») ;
  régimes non sinusoïdaux ; bande passante, Q = N₀/ΔN ; nombres complexes ; puissance réactive chiffrée ;
  résonance mécanique (ch.6).

### Lecture

- **Pages lues en couche texte (L1)** : 104–129 (26 pages) et 262 ; diff mot à mot automatisé de la
  plage entière contre 223471 p.130–157 (puis tri des écarts ≥ 2 mots absents de l'autre texte).
- **Pages vues sur l'image (110 dpi)** : 106, 107, 109, 110, 111, 112, 113, 116, 118, 122, 123, 124, 125,
  126, 127 ; p.262 à 130 dpi (15 + 1 pages, dont toutes les pages à formule de Fresnel, de Q, de P et
  toutes les pages d'exercices). Non vues sur l'image (texte comparé mot à mot à 223471, 0 écart hors
  mise en page) : 104, 105 (légende inclinée reprise de 223471, vue chez lui), 108, 114, 115, 117, 119,
  120, 121, 128, 129.
- **Écarts couche texte ↔ image** : p.104 « T = 2 / N = 1 » (π, ω perdus) et √2 perdus ; p.105 légende
  inclinée hachée ; p.107 ∫ et ω perdus ; p.110–111 vecteurs, π/2, φ, fractions perdus ; puces « ∞ »
  présentes aussi sur l'image ; p.112 accolade de l'encadré perdue ; p.113 ω₀ perdu ; p.115 √2 perdus,
  bornes d'intégrale éclatées ; p.116 « T_p = 2π/ω » (π du dénominateur absent aussi sur l'image) ;
  p.118 encadrés éclatés ; p.122–127 colonnes entremêlées (inexploitables en L1, lues sur l'image).
- **Coquilles [sic]** : p.105 « trés » ; p.106 « ÉLECTIRQUES », « plus au moins » ; p.108 « est égale »,
  « précisement », « précedemment », « péride » ; p.111 « élèvées », puces « ∞ » ; p.112 « paragrahe »,
  « déphase φ » ; p.113 bandeau « sinusoïdall » ; p.114 « on cite » ; p.116 T_p = 2π/ω ; p.118 « étre » ;
  p.119 « branchechements » ; p.120 « crrêtes » ; p.121 « 6,68 ∝F » ; p.122 QCM sans IV,
  « augmentantion » ; p.123 « fontion » ; p.124 « 2°) » répété (ex.9), « surtention » ; p.125
  « Tolérence » ; p.126 « de 5 à 5 kHz ».
- **Doutes [?]** (repris de la fiche bac-info, recalculés, toujours valables ici) : (1) ex.9 réponse
  L₀ = 1 H incohérente avec C = 1 μF et ω = 100π (L₀ = 1/Cω² ≈ 10,1 H ; Q = 6,28 correspond à L = 1 H) ;
  (2) ex.7 réponse Q = 10,445 = Q théorique du cours pour R₀ = 50 Ω, alors que Lω₀/r ≈ 8,9 ; (3) Fig.11
  pic ≈ 60 mW alors que U²/R = 32 mW (confusion U_m/U probable) ; (4) Fig.8a courbe (1) (R₀ = 20 Ω)
  culminant à ≈ 30 mA au lieu de ≈ 61 mA ; (5) Fig.1 de l'exercice résolu sans lettres A, B ; (6) indices
  R₀₂/R₀₃ au §3 et R₀₁/R₀₂/R₀₃ au §4 incohérents ; (7) ex.11 « U = 6 V » efficace vs 6 V crête lus sur Y₁.
- **Contrôles** : Q théoriques §4 = 20,1 ; 10,44 ; 3,07 → U_Cm 40 ; 20,9 ; 6,1 V (cohérent avec
  40 / 21 / 6,5 V) ; Fig.6a I_m0 = 2/62,5 = 32 mA (cohérent).

<!-- fin chapitre 4 -->

## 2.5 Chapitre 5 — Oscillations libres d'un pendule élastique (manuel 223451, p.130–151)

> **Constat d'ensemble** : ce chapitre est **celui du manuel 223433 (ch.5, p.144–167, fiche
> `bac-sciences-exp/physique.md` § 2.5)**, en 22 pages au lieu de 24 (exercices recomposés sur
> p.146–150 au lieu de 160–166). Correspondance des pages : 130–142 ↔ 144–156 (+14) ; 143–145 ↔ 157–159
> (exercice résolu) ; 146 ↔ 160–161 ; 147 ↔ 161–162 ; 148 ↔ 162–163 ; 149 ↔ 164 ; 150 ↔ 165–166 ;
> 151 ↔ 167. Mêmes manipulations, mêmes données, mêmes figures, même tableau d'analogie, même
> L'essentiel, même exercice résolu, mêmes exercices 1 à 13 numérotés à l'identique, mêmes réponses
> (p.262 colonne droite « Chapitre 5 » = 223433 p.317). Le diff mot à mot ne laisse que les **corrections
> et retouches de rédaction** listées en « Écart avec la référence » (quatre coquilles de 223433
> corrigées ici). Chapitre précédé du ch.4 (forcées électriques) et suivi du ch.6.

**Rubrique** (bandeau) : « Evolution de systèmes ◆ Oscillations libres d'un pendule élastique ». Notation :
ω₀ imprimé « ω0 » ou « ωo », T₀ « T0 » ou « To ».

**Objectifs (p.130, VERBATIM, vu sur l'image)** — « A l'aide d'un enregistrement graphique, reconnaitre le
régime d'oscillations libres (amorties ou non amorties) d'un pendule élastique. » · « Distinguer les
régimes pseudopériodique, apériodique et critique des oscillations amorties. » · « Etablir l'équation
différentielle des oscillations libres d'un pendule élastique. » · « Mesurer la période des oscillations
d'un pendule élastique. » · « Calculer l'énergie mécanique d'un pendule élastique en régime libre. » ·
« Expliquer la conservation de l'énergie mécanique d'un oscillateur non amorti. » · « Expliquer la
diminution d'amplitude des oscillations libres amorties d'un pendule élastique par la non conservation
de son énergie mécanique. » (= 223433.)

**Prérequis (p.130, vu)** — SAVOIR : Ecrire l'expression de l'énergie cinétique. · Enumérer les facteurs
dont dépend l'énergie potentielle élastique. · Ecrire l'équation horaire d'un mouvement rectiligne
sinusoïdal. · Enoncer la loi de Hooke. SAVOIR FAIRE : Délimiter un système matériel. · Distinguer les
forces intérieures des forces extérieures d'un système. · « Reconnaitre la période et la fréquence d'un
mouvement périodique. » · Calculer la pulsation d'un mouvement rectiligne sinusoïdal. · Appliquer la
relation fondamentale de la dynamique à un solide en mouvement de translation. · « Ecrire la solution
générale de toute équation différentielle de la forme **m d²x/dt² + kx = 0**, où k est une constante
positive. » [≠ 223433 : forme « d²x/dt² + kx = 0 » ; et « Appliquer la loi de Hooke » n'est plus listé.]

**Ouverture (p.131)** — n° 5 ; photos VTT (« Avec son amortissur [sic] à ressort, le VTT (Vélo Tout
Terrain) TS (Tout Suspendu) donne au cycliste un confort d'utilisation supérieur dans une compétition de
descente d'une montagne. ») et gymnaste aux anneaux (« En évitant le balancement des anneaux, le gymnaste
démontre tant sa force que son équilibre. »). Questions (VERBATIM) : « Les geysers, le coeur humain et le
balancier d'une horloge sont, entre beaucoup d'autres exemples, des systèmes oscillants. Pourquoi ? » ·
« Quelle est l'origine du ronflement continu que l'on entend souvent à proximité de fils électriques ou
téléphoniques aériens ? » · « A quoi est due la catastrophe naturelle connue sous le nom de tsunami ? »

**Définition liminaire (p.132, VERBATIM, vue)** — « On désigne par pendule élastique tout système
constitué d'un solide (S) de masse m attaché à un ressort à spires non jointives, de masse négligeable et
de raideur k. Dans le présent chapitre on s'intéresse à l'évolution d'un tel système mécanique au cours
du temps. » (coquilles « sonstitué », « mase », « s'interesse » de 223433 corrigées.)

**Plan** — OSCILLATIONS LIBRES NON AMORTIES (p.132–137) : 1 Mise en évidence · 2 Facteurs dont dépend la
période des oscillations (2.1 Influence de l'amplitude ; 2.2 Influence de la masse du solide (S) ;
2.3 Influence de la raideur du ressort ; 2.4 Conclusion générale : expression de la période T₀) · 3 Etude
théorique · 4 Energie d'un pendule élastique (4.1 Energie cinétique ; 4.2 Energie potentielle élastique ;
4.3 L'énergie mécanique et sa conservation ; 4.4 Transformations mutuelles de l'énergie cinétique et de
l'énergie potentielle). OSCILLATIONS LIBRES AMORTIES (p.138–140) : 1 Etude expérimentale · 2 Etude
théorique (2.1 Equation différentielle des oscillations ; 2.2 L'énergie mécanique et sa non
conservation). Analogie entre un oscillateur mécanique et un oscillateur électrique (p.141, tableau) ·
L'essentiel (p.142) · Exercices : exercice résolu (p.143–145) ; Tests rapides (1 V/F, 2 QCM, p.146) ;
Exercices d'application (3–5, p.147) ; Exercices de synthèse (6–12, p.147–149) ; 13 Etude de texte « Le
tsunami » (p.150) · En savoir plus « Les oscillations libres de la Terre » (p.151). Pas de fiche technique.

### Cours — manipulations et questions (identique à 223433 p.146–154 ; relevé complet)

- **I.1 Mise en évidence (p.132, vue)** — pendule élastique horizontal sur banc à coussin d'air (Fig.1
  photo « Oscillateur mécanique sur banc à coussin d'air ») ; m = 0.1 kg ; k = 20 N.m⁻¹ ; écarté de
  d = 2 cm dans la direction de l'axe du ressort, abandonné sans vitesse initiale ; « on dit que les
  oscillations sont libres. Le système {solide, ressort} constitue un oscillateur libre. » Remarque :
  acquisition informatique possible. Fig.2 **« Enregistrement graphique des premières oscillations libres
  du solide (S) »** [légende corrigée : 223433 portait « Fig.3 : Tracé de Um en fonction de f (URom) »] :
  sinusoïde x(mm) ±20, départ à +20, repère pointillé « 1,1 » (s) sur le 3ᵉ minimum (2,5 oscillations ⇒
  T₀ ≈ 0,44 s, non imprimé). Questions (VERBATIM, p.132) : « 1°) A l'aide de l'enregistrement graphique de
  la figure 2 : a- mesurer les valeurs maximales ainsi que les valeurs minimales de l'élongation x du centre
  d'inertie G du solide (S), les comparer entre elles et à la distance d dont on a écarté G initialement de
  sa position d'équilibre. b- mesurer les intervalles de temps séparant les maximums (ou les minimums)
  successifs et les comparer entre eux. 2°) Déduire des réponses aux questions 1-a et 1-b si les
  oscillations du pendule élastique utilisé sont amorties ou bien non amorties et qu'elles sont
  périodiques de période T₀ que l'on précisera. 3°) Conclure quant à la nature du mouvement de G. »
- **2.1 Influence de l'amplitude (p.133, vue)** — dix oscillations au chronomètre : X_m (cm) 1 | 2 | 3 |
  4 | 5 ; Δt (s) 4.4 | 4.5 | 4.4 | 4.4 | 4.5. Remarque : pendule vertical possible (Fig.3 « pendule
  élastique vertical »). Questions : « 1°) Calculer la période T₀ des oscillations correspondant à chacune
  des amplitudes X_m choisies. 2°) Comparer les valeurs trouvées entre elles et en déduire si les
  oscillations, d'amplitudes différentes, sont isochrones. »
- **2.2 Influence de la masse (p.133–134, vues)** — m (kg) 0.050 | 0.100 | 0.150 | 0.200 | **0.250** |
  0.300 ; Δt = 10T₀ (s) 3.2 | 4.4 | 5.4 | 6.3 | 7.0 | 7.7 [≠ 223433 « 0,50 », coquille corrigée].
  Fig.4 « Courbe T₀² = f(m) » (droite par l'origine, T₀² en s² 0–0,6, m 0–0,3 kg). Questions : « 1°)
  Montrer, qualitativement, que la période T₀ des oscillations n'est pas proportionnelle à m. 2°)
  L'évolution de T₀² en fonction de la masse m est donnée par la figure 4. Montrer que T₀² est
  proportionnelle à m et déterminer la constante de proportionnalité entre ces deux grandeurs. 3°) En
  déduire la relation entre la période T₀ des oscillations et la masse m du solide (S). »
- **2.3 Influence de la raideur (p.134, vue)** — solide de 100 g : k (N.m⁻¹) 10 | 20 | 30 | 40 | 50 ;
  Δt = 10 T₀ (s) 6.28 | 4.44 | 3.62 | 3.14 | 2.80. Fig.5 « Courbe T₀² = f(1/k) » (T₀² en 10⁻² s² 0–40 ;
  1/k en 10⁻² N⁻¹.m 0–10). Questions : « 1°) Montrer, qualitativement, que la période T₀ des oscillations
  n'est pas inversement proportionnelle à la raideur k du ressort. 2°) La courbe représentant T₀² = f(1/k)
  est donnée par la figure 5. Montrer que T₀² est proportionnelle à 1/k. Déterminer la constante de
  proportionnalité. 3°) En déduire la relation entre la période T₀ des oscillations et la raideur k du
  ressort. »
- **3 Etude théorique (p.135, vue)** — forces P⃗, R⃗ (coussin d'air), T⃗ (Fig.6 « Forces extérieures au
  solide (S) »). Questions (VERBATIM) : « 1°) a-Montrer que : T⃗ = -kx .i⃗, où k est la raideur du ressort
  et x est l'élongation du centre d'inertie G de (S) à un instant t (fig. 6). b-Justifier la
  qualification de la tension T⃗ du ressort comme étant une force de rappel. 2°) Par application de la
  relation fondamentale de la dynamique au solide (S) dans un repère lié au laboratoire, montrer que
  l'équation différentielle du mouvement de G s'écrit: d²x/dt² + ω₀²x = 0 avec ω₀² = k/m. 3°) Vérifier
  que cette équation différentielle admet une solution générale de la forme : x = X_m sin (ω₀t + φ).
  4°) Montrer que l'expression théorique de la période propre T₀ du pendule élastique s'identifie bien à
  celle trouvée expérimentalement. »
- **4.2 (p.136, vue)** — Questions : « 1°) Montrer que l'énergie potentielle élastique E_p du système
  {solide, ressort} s'écrit : E_p = ¼kX_m²[1 − cos2(ω₀t + φ)] 2°) Représenter la courbe E_p = f(t) et
  montrer que sa période est T₀/2. »
- **4.4 (p.137, vue)** — « Au cours de ses oscillations libres non amorties, le pendule élastique passe
  périodiquement par sa position de repos (x = 0) avec une vitesse maximale en valeur absolue (v = ± V_m)
  et rebrousse chemin lorsque, simultanément, sa vitesse s'annule et son élongation est extrémale
  (x = ± X_m). » Question : « Interpréter énergétiquement ces propriétés oscillatoires. » Interprétation
  rédigée (énergie purement potentielle en x = X_m ; E_p diminue aux dépens de E_c en se rapprochant du
  repos ; en x = −X_m, E_c s'annule, E_p maximale, rebroussement ; « La courbe de la figure 8 montre que
  l'énergie cinétique et l'énergie potentielle dont la somme est constante varient toujours en sens
  inverses. En effet, lorsque l'une diminue, l'autre augmente et quand l'une s'annule, l'autre est
  maximale. ») ; Fig.8 « Transformation de l'énergie cinétique en énergie potentielle et inversement »
  (E horizontale, E_p parabole, E_c parabole renversée, x de −X_m à X_m).
- **II Amorties — introduction (p.138, VERBATIM)** — « Dans la pratique, on constate que l'amplitude des
  oscillations libres du pendule élastique diminue progressivement à cause des facteurs dissipatifs
  inévitables (essentiellement les frottements). Même sur une table à coussin d'air, où les frottements
  sont notablement amoindris, les oscillations prennent fin au bout d'un temps plus ou moins long. De
  telles oscillations sont dites amorties. »
- **II.1 Manipulation (p.138, vue)** — dispositif Fig.1 + palette perpendiculaire au déplacement, dans
  l'air puis dans l'eau ; Fig.9 « Oscillations dans l'air » (repère « 1,8 s » = 4 pseudopériodes ⇒
  T₁ ≈ 0,45 s, non imprimé), Fig.10 « Oscillations dans l'eau » (repère « 2 s » = 4 pseudopériodes ⇒
  T₂ ≈ 0,5 s, non imprimé). Questions (VERBATIM) : « 1°) A l'aide des chronogrammes des figures 9 et 10 :
  a-préciser comment évolue l'amplitude des oscillations libres du pendule au cours du temps ; en déduire
  que les oscillations sont plus amorties dans l'eau que dans l'air. b-montrer que les maximums (ou
  minimums) sont atteints avec la palette dans l'air puis dans l'eau, à des intervalles de temps
  successifs égaux respectivement à T₁ et à T₂ que l'on calculera. 2°) Comparer les intervalles de temps
  T₁ et T₂ entre eux et avec la période propre T₀ du pendule. 3°) Déduire des réponses aux questions 1-a et
  1-b que, comme celles d'un circuit RLC série, les oscillations libres amorties d'un pendule élastique
  sont pseudopériodiques. » Interprétation (VERBATIM) : « Les courbes des figures 9 et 10 montrent que
  l'amplitude des oscillations décroît plus vite dans l'eau que dans l'air. Or, on sait que la
  décroissance de l'amplitude est d'autant plus grande que l'amortissement est plus important. Donc, l'eau
  amortit plus les oscillations que l'air. Le passage du solide par la position d'équilibre est toujours
  périodique, mais le mouvement oscillatoire n'est plus périodique à cause de la diminution de
  l'amplitude. Le mouvement est dit pseudopériodique. »
- **Régimes (p.139, vue)** — Fig.11 « Régime apériodique » (x(t) décroît sans osciller) ; texte et
  conclusion : voir Encadrés.
- **II.2.2 ouverture (p.140, VERBATIM)** — « En l'absence de frottement, on a montré que le caractère non
  amorti des oscillations est dû à la conservation de l'énergie mécanique E du pendule (système
  solide-ressort). Qu'en est-il pour E et qu'est-ce qui fait diminuer l'amplitude des oscillations lorsque
  les frottements sont présents ? » ; « N'ayant pas les expressions de x(t) et de v(t), pour étudier
  l'évolution de E au cours du temps, il suffit de déterminer l'expression de sa dérivée par rapport au
  temps ».

### Encadrés, définitions, lois et relations (VERBATIM, relus sur l'image de CE manuel)

> **Conclusion I.1 (p.133)** — « Les oscillations libres non amorties d'un pendule élastique sont
> rectilignes sinusoïdales. L'élongation s'écrit : **x = X_m sin((2π/T₀)t + φ)** » Remarque : « Les valeurs
> de l'amplitude X_m et de la phase initiale φ dépendent des conditions initiales. »

> **Conclusion 2.1 (p.133)** — « La période T₀ des oscillations libres non amorties d'un pendule élastique
> est indépendante de leur amplitude. »

> **Conclusion 2.2 (p.134)** — « La période des oscillations libres non amorties d'un pendule élastique est
> proportionnelle à la racine carrée de la masse du solide (S). »

> **Conclusion 2.3 (p.134)** — « La période des oscillations libres non amorties d'un pendule élastique est
> inversement proportionnelle à la racine carrée de la raideur k du ressort. »

> **2.4 Conclusion générale (p.134–135)** — « La période d'un pendule élastique est indépendante de
> l'amplitude des oscillations. Elle ne dépend que des grandeurs m et k caractéristiques du pendule, d'où
> sa qualification de période propre. Etant à la fois proportionnelle à √m et inversement
> proportionnelle à √k, la période propre d'un pendule élastique est alors proportionnelle à √(m/k) ce qui
> signifie T₀ = C√(m/k) où C est une constante dont la valeur 2π peut être déduite des résultats obtenus
> précédemment. Ainsi, la période propre T₀ d'un pendule élastique de masse m et raideur k, a pour
> expression **T₀ = 2π√(m/k)**. » [≠ 223433 « D'où : T₀ = 2π√(m/k) ».]

> **Conclusion 3 (p.135)** — « Etant sinusoïdales, les oscillations libres non amorties d'un pendule
> élastique sont régies par l'équation différentielle : **d²x/dt² + ω₀²x = 0 avec ω₀² = k/m**. »

> **4 Énergie (p.136, vue)** — « L'énergie mécanique E du système {solide (S) + ressort} est la somme de
> l'énergie cinétique E_c due au mouvement du solide (S) et de l'énergie potentielle élastique E_p due à la
> déformation du ressort : E = E_c + E_p. » **4.1** « L'énergie cinétique du solide (S) est E_c = ½mv²
> or, v = dx/dt = X_mω₀ cos(ω₀t + φ) d'où : E_c = ½mX_m²ω₀² cos²(ω₀t + φ). Compte tenu de ω₀²m = k, il
> vient : **E_c = ½kX_m² cos²(ω₀t + φ) = ¼kX_m²[1 + cos2(ω₀t + φ)]** Donc, les variations de l'énergie
> cinétique en fonction du temps sont périodiques de période T₀/2 (Fig. 7, cas où φ = 0) » (Fig.7
> « Energie cinétique en fonction du temps (cas où φ = 0) », maximum ½kX_m² en 0, T₀/2, T₀). **4.2** « On a
> vu en deuxième année que l'énergie potentielle élastique d'un système matériel déformable dépend de ses
> caractéristiques. Pour un pendule élastique, étant une fonction de la raideur k du ressort et de sa
> déformation Δl, elle s'écrit sous la forme : **E_p = ½k Δl²** » **4.3** « E = E_c + E_p. En remplaçant
> E_c et E_p par les expressions trouvées, on aura : E = ½kX_m²[cos²(ω₀t + φ) + sin²(ω₀t + φ)]. Or,
> cos²(ω₀t + φ) + sin²(ω₀t + φ) = 1. Il vient donc : **E = ½kX_m² = ½mV_m²**. Ainsi,
> **E = ½mv²(t) + ½kx²(t) = cte, ∀ t**. »

> **Conclusion 4.3 (p.137)** — « En régime libre non amorti, l'énergie mécanique d'un pendule élastique
> horizontal est constante. Par suite, un tel système est dit conservatif. »

> **Conclusion 4.4 (p.137)** — « Les oscillations libres non amorties d'un pendule élastique sont
> auto-entretenues par les transformations mutuelles de ses énergies cinétique et potentielle. »

> **Définitions II.1 (p.139, vue)** — « On appelle pseudopériode la durée T qui sépare deux passages
> successifs du solide par la même position et dans le même sens. La pseudopériode T (T₁ ou T₂) est
> voisine de la période propre T₀ des oscillations. » [≠ 223433 : la phrase « T est légèrement supérieure
> à T₀ » est supprimée ici — elle reste dans L'essentiel.] « Lorsqu'on augmente les frottements en
> immergeant totalement la palette dans l'eau, ou en utilisant un liquide plus visqueux que l'eau (de
> l'huile par exemple), on constate que le mouvement cesse d'être oscillatoire à partir d'une certaine
> valeur de l'amortissement : on dit qu'il est apériodique (Fig.11). Pour un amortissement particulier,
> l'oscillateur retourne à sa position d'équilibre, sans osciller, en un minimum de temps : un tel régime
> est dit apériodique critique. »

> **Conclusion II.1 (p.139)** — « Selon l'importance de l'amortissement, les oscillations d'un pendule
> élastique sont : - faiblement amorties, le régime est pseudopériodique. - fortement amorties, le régime
> est apériodique. »

> **II.2.1 Équation différentielle (p.139–140, vues)** — « Dans un repère lié au laboratoire, le solide
> (S) est soumis aux forces extérieures suivantes (Fig.12) : - son poids P⃗, - la réaction R⃗ du coussin
> d'air, - la tension du ressort (force de rappel) T⃗ = - K x i⃗ [K majuscule, sic], - les forces de
> frottement ; celles- ci étant supposées de type visqueux, elles sont équivalentes à une force f⃗ de sens
> contraire au vecteur vitesse et de la forme : **f⃗ = - hv⃗** où h est est [sic] une constante positive, ne
> dépendant que de la nature du liquide visqueux, appelée coefficient de frottement. La deuxième loi de
> Newton, appliquée au solide (S), s'écrit : P⃗ + R⃗ + T⃗ + f⃗ = ma⃗ Par projection orthogonale sur l'axe
> x'x on obtient : − kx − h dx/dt = m d²x/dt², avec dx/dt = v et d²x/dt² = a, il vient finalement :
> **m d²x/dt² + h dx/dt + kx = 0** ou encore : **d²x/dt² + (h/m) dx/dt + (k/m) x = 0 (1)** » Remarque :
> « Cette équation différentielle admet des solutions qui dépendent de la valeur de h et qui donnent les
> régimes mis en évidence expérimentalement. » (Fig.12 « Bilan des forces extérieureà [sic] (S) ».)

> **II.2.2 (p.140, vue)** — « L'énergie mécanique E du pendule élastique a pour expression : E = ½mv² +
> ½kx². […] dE/dt = mv dv/dt + kx dx/dt. En remplaçant v par dx/dt et dv/dt par d²x/dt², on obtient :
> dE/dt = (dx/dt)[m d²x/dt² + kx]. Or d'après (1), dans le cas où les frottements sont de type visqueux,
> m d²x/dt² + kx = − h dx/dt. D'où : dE/dt = − h (dx/dt)² = − hv². **dE/dt = − hv²** (h est une constante
> positive). On a ainsi : dE/dt < 0. dE/dt négative signifie que l'énergie mécanique de l'oscillateur
> diminue au cours du temps. Etant due aux frottements, cette diminution de E se traduit par une
> dissipation progressive sous forme d'énergie thermique. Celle-ci ne permet pas des transformations
> mutuelles intégrales d'énergie cinétique et d'énergie potentielle du pendule au cours de ses
> oscillations, ce qui explique la diminution de l'amplitude de ces dernières. »

> **Conclusion II.2 (p.140)** — « Un pendule élastique soumis à des forces de frottement constitue un
> système non conservatif. Dans le cas de frottements visqueux, la diminution d'énergie mécanique d'un
> pendule élastique est telle que : **dE/dt = − hv²**, où h est le coefficient de frottement. La diminution
> d'énergie due aux frottements est elle-même la cause d'amortissement des oscillations libres. »
> [≠ 223433 « Le pendule élastique … n'est pas conservatif ».]

### Tableau — Analogie entre un oscillateur mécanique et un oscillateur électrique (p.141, vu sur l'image)

Introduction (VERBATIM) : « L'étude des oscillations libres d'un pendule élastique et celle d'un circuit
RLC révèle une analogie formelle entre l'oscillateur mécanique et l'oscillateur électrique. Cette analogie
est récapitulée dans le tableau suivant : » — tableau **identique à 223433 p.155** :

| Oscillateur | le pendule élastique | le circuit RLC série |
|---|---|---|
| Coefficient d'inertie | masse m | inductance L (imprimé « indulance » [sic]) |
| Coefficient de rappel | raideur k | inverse de la capacité 1/C |
| Facteur dissipatif | coefficient de frottement h | résistance R |
| Grandeurs oscillantes | élongation x ; vitesse v = dx/dt | charge q ; intensité i = dq/dt |
| Éq. diff. amorties | d²x/dt² + (h/m)dx/dt + (k/m)x = 0 | d²q/dt² + (R/L)dq/dt + (1/LC)q = 0 |
| Éq. diff. non amorties | d²x/dt² + ω₀²x = 0 avec ω₀² = k/m | d²q/dt² + ω₀²q = 0 avec ω₀² = 1/LC |
| Période propre | T₀ = 2π√(m/k) | T₀ = 2π√(LC) |
| Équation horaire (non amorties) | x = x_m sin(ω₀t + φ_x) ou v = V_m sin(ω₀t + φ_v) | q = Q_m sin(ω₀t + φ_q) ou i = I_m sin(ω₀t + φ_i) |
| Énergie — formes | potentielle élastique ½kx² ; cinétique ½mv² ; mécanique E = ½kx² + ½mv² | électrostatique ½q²/C ; magnétique ½Li² ; totale E = ½q²/C + ½Li² |
| Non amorti : se conserve | E = ½kX_m² = ½mV_m² = cte | E = ½Q_m²/C = ½LI_m² = cte |
| Amorti : diminue | dE/dt = − hv² < 0 | dE/dt = − Ri² < 0 |

### L'essentiel (p.142, VERBATIM, vu sur l'image ; = 223433 p.156)

« ■ En l'absence de tout frottement, les oscillations libres d'un pendule élastique sont non amorties.
Autrement, elles sont d'autant plus amorties que les frottements sont plus importants. ■ Les oscillations
libres non amorties d'un pendule élastique sont régies par l'équation différentielle : **d²x/dt² + ω₀²x =
0**, où x est l'élongation du centre d'inertie du solide S et **ω₀² = k/m**. ■ Les oscillations libres non
amorties d'un pendule élastique sont périodiques de période propre : **T₀ = 2π√(m/k)**. ■ En l'absence de
tout frottement, le pendule élastique oscillant est un système conservatif. ■ Les oscillations libres non
amorties d'un pendule élastique résultent des transformations mutuelles d'énergie cinétique et d'énergie
potentielle. ■ Les oscillations libres amorties d'un pendule élastique soumis à des frottements visqueux
sont régies par l'équation différentielle : **d²x/dt² + (h/m) dx/dt + ω₀²x = 0**, où h est le coefficient
de frottement. Selon l'importance de l'amortissement, le régime peut être : - pseudopériodique
(amortissement faible) - apériodique (amortissement important) ■ Les oscillations libres amorties d'un
pendule élastique sont pseudopériodiques ; leur pseudopériode T est légèrement supérieure à la période
propre T₀ de l'oscillateur : l'écart (T – T₀) est d'autant plus remarquable que l'amortissement est plus
important. ■ La diminution d'énergie due aux frottements rend les oscillations libres du pendule élastique
amorties. »

### Exercice résolu (p.143–145, vues ; identique à 223433 p.157–159)

**Énoncé** : ressort k = 10 N.m⁻¹ enfilé sur une tige horizontale ; cylindre creux (C), m = 100 g,
coulisse sans frottement ; x repéré par rapport à O (équilibre) (Fig.1) ; écarté de x₀ = 2 cm, abandonné
à t₀ = 0. 1°) sans vitesse initiale : a- théorème du centre d'inertie ⇒ oscillations sinusoïdales, ω₀ à
calculer ; b- par dE/dt, système conservatif ; c- E en fonction de k et x₀, en déduire X_m1 = x₀ ;
d- équation horaire. 2°) v₀ = 0,2 m.s⁻¹ : a- qu'est-ce qui change ? (qualitatif) ; b- x(t) =
X_m2 sin(ω₀t + φ₂) : X_m2, φ₂, V_m2 ; c- E₀₂ à t₀ = 0 ; d- retrouver énergétiquement X_m2 et V_m2. 3°)
comparer les énergies mécaniques des deux expériences.
**Solution** : 1°a) P⃗ + T⃗ + R⃗ = ma⃗ ; −kx = m d²x/dt² ⇒ d²x/dt² + ω₀²x = 0 (1), ω₀² = k/m, **ω₀ = √(k/m) =
10 rad.s⁻¹** ; b) dE/dt = v[kx + m d²x/dt²] = 0 ⇒ conservatif ; c) E₁ = E₀₁ = ½kx₀² = ½kX_m1² ⇒
**X_m1 = x₀** ; d) sin φ₁ = 1, **φ₁ = π/2 rad**, **x(t) = 0.02 sin(10t + π/2)**. 2°a) E₀₂ > E₀₁ ⇒ X_m2 > x₀ ;
b) tg φ₂ = x₀ω₀/v₀ = 1 ⇒ π/4 ou 3π/4 ; cos φ₂ > 0 ⇒ **φ₂ = π/4 rad** ; X_m2 = x₀/sinφ₂ **≈ 2.83 10⁻² m** ;
V_m2 = X_m2ω₀ **= 0,283 m.s⁻¹** ; c) E₀₂ = ½mv₀² + ½kx₀² **= 4 10⁻³ J** ; d) X_m2 = √(2E₀₂/k) ≈ 2.83 10⁻² m ;
V_m2 = √(2E₀₂/m) = 2√2.10⁻¹ m.s⁻¹. 3°) E₂/E₁ = X_m2²/X_m1² > 1 ⇒ **E₂ > E₁** ; Remarque : E₂/E₁ = E₀₂/E₀₁ =
1 + (1/ω₀²)(v₀/x₀)² > 1.

### Exercices à résoudre (p.146–150, toutes vues sur l'image ; identiques à 223433 p.160–166) — réponses p.262

**Tests rapides des acquis (p.146)**
- **1 Vrai ou faux** : 1°) au passage par l'équilibre, v = ω₀X_m ; 2°) équation d²x/dt² **−** ω₀²x = 0 ;
  3°) les oscillations d'un pendule élastique ne sont pas amorties dans l'air ; 4°) E_c maximale = ½kX_m² ;
  5°) v(t) toujours en quadrature avance de phase sur x(t) ; 6°) les frottements influent sur l'amplitude ;
  7°) la pseudopériode augmente avec l'amortissement. (Pas de réponse imprimée.)
- **2 QCM** (« la proposition juste ») : 1°) T₀ : a- dépend de X_m ; b- proportionnelle à m ; c- ne dépend
  pas des conditions initiales ; d- temps entre deux passages successifs par l'équilibre. 2°) amplitude des
  oscillations non amorties : a- dépend de la vitesse initiale ; b- ne dépend que de l'écart initial ; c-
  augmente au cours du temps. 3°) diminution d'amplitude due : a- aux transformations mutuelles ; b- aux
  frottements ; c- uniquement à la dissipation de E_c en énergie thermique. 4°) vitesse au passage par
  l'équilibre : a- toujours maximale ; b- toujours nulle ; c- maximale ou minimale. 5°) k = 40 N.m⁻¹,
  m = 100 g : T₀ = a- 0,62 s ; b- 3,10 s ; c- 0,31 s. 6°) équation sans frottement : a- d²x/dt² + (m/k)x = 0 ;
  b- d²x/dt² + √(k/m) x = 0 ; c- d²x/dt² + (k/m)x = 0. 7°) oscillations amorties : a- pseudopériode
  croissante ; b- pseudopériode égale à T₀ ; c- amplitude qui diminue en raison des frottements.
  8°) régime pseudopériodique lorsque : a- amortissement faible ; b- abandon avec vitesse initiale ;
  c- amplitude constante. [L'item 9 (4 cm puis 3,8 cm) de la fiche 223433 n'apparaît pas sur la p.146 de
  ce manuel — vu sur l'image : 8 questions seulement.] (Pas de réponse imprimée.)

**Exercices d'application (p.147)**
- **3** — m = 300 g, k = 10 N.m⁻¹ ; lancé à t = 0 depuis l'équilibre avec v₀ = 0,2 m.s⁻¹ (sens positif) ;
  x(t) = X_m sin(ω₀t + φ) : X_m, ω₀, φ. — **Réponse : 3.46 cm, 5.77 rad.s⁻¹, 0 rad.**
- **4** — m = 0,1 kg, k = 10 N.m⁻¹, banc à coussin d'air ; allongement 2 cm, abandon sans vitesse à t₀.
  1°) équation différentielle ; 2°) période ; 3°) x(t). — **Réponse : 2°) 0.628 s.**
- **5** — k = 25 N.m⁻¹, m = 0,5 kg, écart 2 cm, non amorti. 1°) période propre ; 2°) vitesse au passage par
  l'équilibre ; 3°) évolution de l'amplitude si amorti. — **Réponse : 1°) 0.89 s, 2°) 0.14 m.s⁻¹, 3°) X_m
  diminue.**

**Exercices de synthèse (p.147–149)**
- **6** (« D'après Bac. Juin 2005 (section sport) ») — corps (C) M = 0,2 kg, ressort k = 20 N.m⁻¹, tige
  (T), repère (O, i⃗) ; x = 0,1 sin(ω₀t + φ), ω₀ = √(k/M). 1°) a- T₀ ; b- N₀. 2°) frottements visqueux,
  Fig.2 (x(m) : départ 0,10, 1ᵉʳ maximum 0,06 ; graduations t « 0,8 ; 0,16 ; 0,24 ; 0,32 ») : a- pseudo-
  période T, comparer à T₀ ; b- E₀ et E₁ à t₀ = 0 et t₁ = T ; c- comparer. — **Réponse : 1°) a- 0.628 s,
  b- 1.59 Hz ; 2°) a- 0.8 s ; T > T₀, b- E₀ = 0.1 J ; E₁ = 0.036 J** [? échelle, voir Lecture].
- **7** — d = 2 cm, sans vitesse. 1°) sans frottement : nature des oscillations ; 2°) m = 360 g, T₀ = 0.60 s :
  raideur ; 3°) vitesse maximale au passage par la position de repos. (Pas de réponse.)
- **8** — trois enregistrements x(t) (courbes 1 et 2 sans oscillation depuis 0,04 m ; courbe 3 oscillante,
  maxima ≈ 0,03 / 0,02 / 0,013 / 0,01 m vers 1, 2, 3, 4 s). 1°) pseudopériodiques / apériodique ;
  2°) obtenir un régime apériodique à partir d'un pseudopériodique ; 3°) régime critique = « retour le
  moins lent à l'état de repos » : identifier la courbe. (Pas de réponse.)
- **9** — ressort l₀ = 10 cm, allongement/raccourcissement maximal 8,5 cm. 1°) vertical, m = 0,1 kg,
  l = 15 cm : k ; 2°) sur banc à coussin d'air : pulsation, période, fréquence ; 3°) x₀ = 5,5 cm : x(t) si
  a- abandon sans vitesse à t = 0 ; b- lâché sans vitesse, premier passage par l'équilibre à t = 0 ;
  c- lancé à t = 0 vers les élongations croissantes avec une vitesse telle qu'il subit ensuite son
  raccourcissement maximal. (Pas de réponse ; g non donné.)
- **10** — m = 292 g, k = 8 N.m⁻¹, tige horizontale sans frottement. 1°) équation différentielle ;
  2°) expression littérale de T₀ ; Fig.1 x(mm)(t) : a- X_m, T₀ graphiquement, puis φ ; b- accord de T₀ avec
  m et k ; 3°) Fig.2 a = f(x) (droite décroissante par l'origine, a de −0,8 à 0,8 m.s⁻², x de −20 à 20 mm) :
  a- accord avec l'équation ; b- coefficient directeur littéral, accord avec l'expérience. (Pas de
  réponse.) [? Fig.1 graduée 20, 10, 0, −20, −40.]
- **11** (« D'aprés [sic] Bac juin 2004 ») — ressort vertical k = 12 N.m⁻¹, solide M = 0,304 kg dans un
  liquide visqueux, f⃗ = − hv⃗ ; stylet, cylindre enregistreur tournant (moteur) (Fig.1). 1°) enregistrement
  n°1, h_a = 0,2 N.s.m⁻¹, G écarté de 4 cm vers le bas, libéré sans vitesse ; « T ≈ T₀ = 2π√(M/k) » :
  a- T ; b- durée d'un tour du cylindre (enregistrement n°1 = un tour, gradué T, 2T, 3T). 2°) h_b = 1,
  h_c = 4, h_d = 6 N.s.m⁻¹ → enregistrements n°2 (oscillant), n°3, n°4 (non oscillants) (Fig.2) : tableau
  h / nature (pseudo périodique ou apériodique). (Pas de réponse.) [≠ 223433 : π présent dans T₀ ici.]
- **12** — graphe E (10⁻⁴ J) en fonction de x (cm) : E_m horizontale à 2, E_p parabole de sommet 0 coupant
  E_m en x = ±2 cm. 1°) variation de E, valeur, amorties ou non ; 2°) « domai-ne » d'élongation ; 3°) forme
  de E_p. (Pas de réponse.)
- **13 Etude de texte « Le tsunami » (p.150)** — séisme de Sumatra (26 décembre 2004) ; oscillations de la
  Terre jusqu'à 3 mHz, les plus graves entre 0,3 et 3 mHz ; en plein océan, oscillations horizontales de
  périodes entre 10 min (1 km d'eau) et plus de 60 min (6 km) ; près des côtes la période diminue,
  l'amplitude augmente ; courant horizontal de plusieurs dizaines de km/h ; vague classique de période
  d'au plus une minute ; élévation du niveau pendant 5 à 30 minutes. Questions : 1°) trois types
  d'oscillations libres ; 2°) a- ce qui montre que les oscillations de la Terre sont libres ; b- périodes
  minimale et maximale ; c- qualification de ces périodes ; 3°) ce qui montre que le tsunami est
  oscillatoire ; 4°) justifier la durée de 5 à 30 min. (Pas de réponse.)

**Réponses (p.262, colonne droite « Chapitre 5 », vue sur l'image)** : « 3. 3.46 cm, 5.77 rad.s⁻¹, 0 rad ·
4. 2°) 0.628 s · 5. 1°) 0.89s, 2°) 0.14 m.s⁻¹, 3°) X_m diminue. · 6. 1°) a- 0.628 s, b- 1.59 Hz, 2°) a- 0.8 s ;
T>T₀, b- E₀ = 0.1 J ; E₁ = 0.036 J ». Aucune pour 1, 2, 7–13.

### En savoir plus (p.151 ; = 223433 p.167)

« Les oscillations libres de la Terre » (d'après M. Van Camp) : modes normaux (fondamental, harmoniques)
excités par les grands séismes ; périodes de quelques secondes à 54 min ; 20,5 min ↔ 0,001 Hz ;
comparaison au « Do 256 Hertz » et à une corde de guitare de 300 km ; forces de rappel dues à
l'élasticité. (Titre en casse normale ; texte identique, couche texte.)

### Écart avec la référence (223433 ch.5)

- **Correspondance confirmée** (diff mot à mot + images) : même texte, mêmes données, mêmes figures,
  mêmes exercices et réponses. Écarts relevés :
  - ✅ **corrections** de coquilles de 223433 : légende de la Fig.2 (p.132) désormais « Enregistrement
    graphique des premières oscillations libres du solide (S) » ; masse « 0.250 » kg (au lieu de
    « 0,50 ») dans le tableau 2.2 ; π présent dans T₀ = 2π√(M/k) (ex.11) ; « constitué », « masse »,
    « s'intéresse » (p.132).
  - **retouches de rédaction** : prérequis « m d²x/dt² + kx = 0 » et « Appliquer la loi de Hooke »
    retiré ; « Ainsi, la période propre T₀ … a pour expression T₀ = 2π√(m/k) » (p.135) ; définition de
    la pseudopériode raccourcie (« voisine de la période propre T₀ », sans « légèrement supérieure » —
    l'information reste dans L'essentiel) ; conclusion II.2 « constitue un système non conservatif » ;
    QCM limité à 8 questions (vu sur l'image).
- Rien n'est ajouté ni retiré du contenu enseigné : la référence s'applique telle quelle.

### Bornes de scope (chapitre 5)

- ✅ **INCLUS** : pendule élastique horizontal (banc / table à coussin d'air, cylindre sur tige), vertical
  comme variante (Fig.3) et dans les ex.9, 11 ; lecture d'un enregistrement x(t) (amplitude, période,
  pseudopériode, nature amortie ou non, régimes pseudopériodique / apériodique / critique, qualitatif) ;
  mesure de T₀ (10 oscillations, acquisition) ; facteurs de T₀ (amplitude, m, k) par tableaux et graphes
  linéarisés T₀² = f(m), T₀² = f(1/k) ; T₀ = 2π√(m/k), N₀, ω₀ = √(k/m) ; bilan des forces, T⃗ = −kx i⃗,
  RFD, équation d²x/dt² + ω₀²x = 0, solution x = X_m sin(ω₀t + φ), X_m et φ par les conditions initiales
  (tg φ = x₀ω₀/v₀, signe de cos φ) ; énergies E_c, E_p = ½kΔl², E = ½kX_m² = ½mV_m², expressions en
  cos2(ω₀t + φ) et période T₀/2, dE/dt = 0 ; graphes E, E_c, E_p en fonction de t et de x ; frottement
  visqueux f⃗ = −hv⃗, m d²x/dt² + h dx/dt + kx = 0, dE/dt = −hv² ; analogie mécanique ↔ électrique
  (tableau p.141) ; graphe a = f(x) (ex.10).
- ⛔ **EXCLU** : résolution de l'équation amortie (aucune solution explicite, décrément, facteur de
  qualité, h critique, relation T–T₀ chiffrée) ; frottements solides ; pendule pesant / simple / de
  torsion ; équilibre du pendule vertical (décalage dû au poids) ; énergie potentielle de pesanteur ;
  oscillations forcées (ch.6) ; Fresnel mécanique (ch.6).

### Lecture

- **Pages lues en couche texte (L1)** : 130–151 (22 pages) et 262 ; diff mot à mot de la plage contre
  223433 p.144–167.
- **Pages vues sur l'image (110 dpi)** : 130, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143,
  144, 145, 146, 147, 148, 149 (19 pages : toutes les pages à formule, tableau, encadré et exercice) ;
  p.262 (130 dpi). Non vues : 131 (ouverture, texte identique), 150 (étude de texte, prose), 151 (En
  savoir plus, prose) — couche texte comparée à 223433, 0 écart hors mise en page et casse du titre.
- **Écarts couche texte ↔ image** : ω₀ et φ perdus ou déplacés, π perdu, vecteurs perdus, fractions
  éclatées, signe « − » rendu « - » mal placé ; tableaux 2.1–2.3 conformes ; tableau p.141 déstructuré
  (lu sur l'image) ; graphes absents (Fig.2, 4, 5, 7–12 et figures des ex.6, 8, 10, 11, 12) ; colonnes
  mélangées p.146–149.
- **Coquilles [sic]** : p.131 « amortissur » ; p.139 « est est » ; p.139 « T⃗ = - K x i⃗ » (K majuscule),
  légende Fig.12 « extérieureà » ; p.141 « indulance » ; p.149 « D'aprés », « domai-ne », « amor-ties ».
- **Doutes [?]** : (1) ex.6 Fig.2 graduée « 0,8 ; 0,16 ; 0,24 ; 0,32 » alors que la réponse donne
  T = 0,8 s (> T₀ = 0,628 s) — incohérence d'échelle (déjà dans 223433) ; (2) ex.10 Fig.1 graduations
  verticales 20, 10, 0, −20, −40 asymétriques ; (3) ex.9 : g non donné ; (4) T₁ ≈ 0,45 s, T₂ ≈ 0,5 s et
  T₀ ≈ 0,44 s seulement déductibles des figures (non imprimés) ; (5) aucune réponse pour tests 1–2 et
  exercices 7–13.

<!-- fin chapitre 5 -->
