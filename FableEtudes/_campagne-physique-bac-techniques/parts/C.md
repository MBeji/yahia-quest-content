## 2.7 Chapitre 7 — Les filtres électriques (manuel 223451, p.172–189)

**Plage vérifiée** : objectifs/prérequis p.172 ; ouverture n° 7 p.173 ; cours p.174–182 ; L'essentiel p.183 ; Exercices
p.184–188 (résolu p.184–185 ; tests rapides p.186 ; application 3–4 p.187 ; synthèse 5 p.187–188 ; document scientifique
6 p.188) ; En savoir plus p.189. Bandeau : « Les filtres ◆ Les filtres électriques ». Page PDF = page imprimée (vérifié
sur p.174 et p.263). Thème du manuel : « FILTRES ÉLECTRIQUES » (chapitres 7 et 8 ; sommaire p.5). **Aucune référence
textuelle** : rédaction propre à 223451 (similarité ≈ 0,05 avec 223471 ch.6) → **transcription complète**.

**Objectifs (p.172, VERBATIM)** — « Reconnaître le schéma d'un filtre électrique. » · « Distinguer entre l'entrée et la
sortie d'un filtre électrique. » · « Représenter, sur le schéma d'un filtre, les grandeurs intensité et tension. » ·
« Définir la fonction de transfert (ou la transmittance) T d'un filtre. » · « Déterminer le gain d'un filtre électrique
en décibel. » · « Reconnaître la courbe de réponse d'un filtre : T= f(N) ou G = h(N). » · « Tracer la courbe de réponse
d'un filtre électrique. » · « Déterminer la (ou les) fréquence(s) de coupure d'un filtre électrique. » · « Déterminer la
bande passante à -3 dB d'un filtre électrique. »

**Prérequis (p.172)** — SAVOIR : Définir un quadripôle. · Caractériser une grandeur sinusoïdale par sa période, son
amplitude et sa phase initiale. · Ecrire les relations entre la pulsation, la période et la fréquence d'une grandeur
sinusoïdale. · Ecrire la relation entre la valeur maximale et la valeur efficace d'une tension sinusoïdale. · Définir
l'impédance d'un dipôle. SAVOIR-FAIRE : Schématiser un quadripôle. · Visualiser, simultanément, deux tensions électriques
à l'oscilloscope. · Déterminer, graphiquement, la période, l'amplitude et la phase initiale d'une grandeur électrique
oscillante. · Appliquer la relation entre la valeur maximale et la valeur efficace d'une tension sinusoïdale.

**Page d'ouverture (p.173)** — « LES FILTRES ELECTRIQUES », n° 7 ; photo d'une enceinte acoustique ; légende en arc
(VERBATIM, recomposée) : « Dans une enceinte acoustique, les filtres électriques permettent d'appliquer sur chaque
haut-parleur, de l'enceinte, la plage de fréquences qui lui correspond. » Texte d'accroche (VERBATIM) : « En acoustique,
en télécommunication et en électronique d'une manière générale, les filtres électriques font partie des fonctions très
fréquemment employées. Pour un signal complexe, on utilise des filtres pour extraire une partie de l'information et pour
affaiblir ou éliminer une plage de fréquences indésirable liée à ce signal. Qu'est-ce qu'un filtre électrique et qu'est
ce qui lui confère toutes ses propriétés ? »

**Plan** — titre p.174 « LES FILTRES ÉLECTRIQUES » ; introduction · **1** Filtrage (1.1 Manipulation, p.174–175 ;
1.2 Interprétation, p.175 ; 1.3 Schéma d'un filtre et grandeurs caractéristiques, p.176 ; 1.4 Régime périodique et
quadripôle linéaire, p.176) · **2** Fonction de transfert et gain d'un filtre (2.1 Fonction de transfert, p.176–177 ;
2.2 Gain d'un filtre, p.178 ; 2.3 Courbe de réponse d'un filtre, p.178–179) · **3** Bande passante et fréquence de
coupure d'un filtre (3.1 Bande passante, p.179–180 ; 3.2 Détermination graphique de la fréquence de coupure, p.180–181)
· **4** Applications des filtres (p.181–182) · L'essentiel (p.183) · Exercices : résolu (p.184–185) ; Tests rapides
(1 V/F, 2 QCM, p.186) ; Exercices d'application (3, 4, p.187) ; Exercice de synthèse (5, p.187–188) ; Document
scientifique (6, p.188) · En savoir plus « Les filtres répartiteurs des enceintes acoustiques » (p.189). Pas de fiche
technique dans ce chapitre (la fiche « Détermination des fréquences de coupure » est en fin de chapitre 8, p.227).

### Cours — Activités

- **Introduction (p.174, VERBATIM)** — « Dans les techniques de transmission d'information telles que la téléphonie, la
  télégraphie, la télévision, la radio, le filtrage constitue une opération fondamentale, c'est une forme de traitement du
  signal. Elle consiste à extraire une partie de l'information liée à ce signal. Sans filtres, il ne serait pratiquement
  pas possible de transmettre l'information. Un poste de radio, par exemple, sans l'utilisation de filtres, ne
  parviendrait pas à capter une station désirée. C'est avec des filtres électriques qu'on peut sélectionner la bande de
  fréquences relative à cette station. »
- **§1.1 Manipulation — filtrage par un quadripôle RC (p.174–175)** — résistor **R = 620 Ω**, condensateur **C = 1 µF** ;
  quadripôle RC (Fig.1 « Circuit RC excité par une tension sinusoïdale » : GBF – interrupteur K – E – R – S ; C entre S
  et M ; u_E entre E et M, u_S aux bornes de C ; S → « Voie Y₂ » ; masse en M). GBF d'amplitude U_Em et fréquence N
  réglable ; E et S reliés aux voies Y₁ et Y₂ d'un oscilloscope bicourbe. **Étape 1** : U_Em = 5 V, N = 50 Hz, K fermé
  → chronogrammes 1 et 2 de la Fig.2a (« représentant, respectivement, les tensions instantanées u_E(t) et u_S(t) »).
  **Étape 2** : N augmentée progressivement à U_Em constante → Fig.2b (N₂ = 100 Hz), Fig.2c (N₃ = 257 Hz), Fig.2d
  (N₄ = 1 kHz), Fig.2f (N₅ = 3 kHz) [sic : pas de Fig.2e]. « Les sensibilités verticales des deux voies Y₁ et Y₂ de
  l'oscilloscope sont les mêmes. » Lecture des oscillogrammes (image) : 2a — courbes (1) et (2) presque confondues ;
  2b — (2) légèrement plus petite et en retard ; 2c — (2) nettement plus petite (≈ 0,7 × (1)) et en retard ; 2d — (2)
  ≈ 1/4 de (1) ; 2f — (2) presque plate (≈ 1/10). Questions (VERBATIM) : « 1°) Justifier, en se basant sur les figures 2a,
  2b et2c, que l'oscillogramme (1) correspond à la tension d'entrée u_E(t). 2°) Comparer les valeurs des amplitudes U_Sm
  de la tension de sortie et U_Em de la tension d'entrée pour : - les faibles fréquences, - les fréquences élevées
  (N ≥ 1 kHz). 3°) Préciser l'effet de la fréquence N, de la tension d'entrée, sur l'amplitude U_Sm de la tension de
  sortie. 4°) La fréquence N, a-t-elle un effet sur le déphasage Δφ de u_E(t) par rapport à u_S(t)? »
  (Contrôle : 1/(2πRC) = 1/(2π × 620 × 10⁻⁶) ≈ 257 Hz = N₃, la fréquence de coupure ; non dit à ce stade.)
- **§1.2 Interprétation (p.175)** — voir Encadrés.
- **§1.3 Schéma (p.176)** — Fig.3 « Schéma d'un filtre en convention récepteur » : boîte « FILTRE », i_E(t) entrant
  à gauche (borne supérieure), i_S(t) entrant à droite (borne supérieure), flèches u_E(t) et u_S(t) vers le haut.
- **§1.4 Régime périodique et quadripôle linéaire (p.176)** — « On reprend le montage de la figure 1 et pour différentes
  valeurs de N, on compare la forme et la fréquence des signaux d'entrée et de sortie du filtre RC. » Voir Encadrés.
- **§2.1 Manipulation — fonction de transfert (p.176–177)** — montage Fig.1, U_Em = 5 V, N variable ; tableau (VERBATIM,
  vu sur l'image) :

  | N (Hz) | 10 | 50 | 100 | 257 | 300 | 500 | 10³ | 10⁴ |
  |---|---|---|---|---|---|---|---|---|
  | U_Em (V) | 5,00 | 5,00 | 5,00 | 5,00 | 5,00 | 5,00 | 5,00 | 5,00 |
  | U_Sm (V) | 5,00 | 4,90 | 4,65 | 3,53 | 3,25 | 1,88 | 1,24 | 0,12 |

  Remarque (p.177) : « Au lieu de mesurer les tensions maximales U_Em et U_Sm à l'aide d'un oscilloscope bicourbe, il est
  commode aussi de recourir à la mesure des tensions efficaces U_E et U_S avec des multimètres numériques ou
  voltmètres. » Questions (VERBATIM) : « 1°) En s'appuyant sur le tableau dressé précédemment, préciser comment varie
  U_Sm en fonction de la fréquence N en maintenant la valeur de U_Em constante. 2°) Reproduire le même tableau, y ajouter
  une ligne pour le calcul du rapport : U_Sm/U_Em et commenter le résultat obtenu. 3°) Préciser l'effet de la valeur de
  la fréquence N du signal d'entrée sur le rapport : U_Sm/U_Em. » (Rapports : 1 ; 0,98 ; 0,93 ; 0,706 ; 0,65 ; 0,376 ;
  0,248 ; 0,024 — la ligne n'est pas imprimée.)
- **§2.2 Gain — questions (p.178, VERBATIM)** : « 1°) Compléter le tableau ci-dessous : T 10⁻³ / 10⁻² / 10⁻¹ / 0,5 / 1 /
  10 / 10² ; G (dB) [cases vides]. 2°) Comparer les intervalles de variation de T et de G. 3°) Justifier que
  l'introduction du gain en décibel permet d'étirer les petites valeurs de T et de compresser les grandes valeurs. »
  Réponse partielle dans le texte (VERBATIM) : « Par introduction de la grandeur G, on peut étirer les petites valeurs
  de T. Par exemple, pour les valeurs de T appartenant à l'intervalle [10⁻³, 10⁻¹], correspond des valeurs de G
  comprises entre (-60) et (-20 dB). De même, à une transmittance T = 1, correspond un gain G = 0. » (Tableau complet
  attendu : −60 ; −40 ; −20 ; −6 ; 0 ; 20 ; 40 dB — non imprimé.)
- **§2.3 Courbes de réponse (p.178–179)** — Fig.4a « Courbe de réponse T = f(N) » (échelle linéaire, N de 0 à 1 kHz ;
  T part de 1 et décroît vers ≈ 0,25 à 1 kHz) ; Fig.4b « Courbe de réponse d'un filtre G = h(N) » (semi-log, N de 1 à
  ≈ 10³ Hz, repères 10 et 100 ; G = 0 jusque vers 100 Hz puis chute à −8 dB vers ≈ 800 Hz) ; Fig.4c « L'axe des
  abscisses gradué en logarithme décimal de N » (graduations 10, 20, 30, 40, 100, 200, 300, 1000, 2000, 10000, 20000,
  100000 Hz).
- **§3 Questions (p.180, VERBATIM)** — « 1°) Par exploitation graphique des courbes de réponse T(N) et G(N) des figures 4a
  et 4b, déterminer : a- les valeurs maximales T₀ de T et G₀ de G, b- la fréquence N_h de N pour laquelle T = T₀/√2 et en
  déduire le domaine de fréquences pour lequel le filtre est passant. 2°) Exprimer le gain G en fonction de G₀ pour :
  T = T₀/√2. 3°) Quelle est la valeur de N pour laquelle : G = G₀ - 3 dB ? » Fig.5a « Courbe de réponse d'un filtre
  T = f(N) » : T₀ = 1, ligne pointillée à ≈ 0,71, N_h repérée vers ≈ 0,25 kHz ; Fig.5b « Détermination de la fréquence de
  coupure N_h » : droite pointillée G = −3 dB, N_h entre 100 et 1000 Hz (≈ 250 Hz).
- **§3.2 Remarque — asymptote (p.181)** + figure « L'octave et la décade de fréquences » (axe log 10 → 100 000 Hz ; une
  octave = de 10 à 20 Hz ; une décade = de 1000 à 10000 Hz). Voir Encadrés.
- **§4 Applications (p.181–182)** — voir Encadrés ; figure p.182 : « Signal parasité » → « Filtrage » → « Signal
  filtré » ; photo d'une carte « Radio FM ».

### Cours — Encadrés (VERBATIM, vérifiés sur l'image)

> **Interprétation §1.2 (p.175)** — « A l'entrée du quadripôle RC, on applique une tension sinusoïdale
> u_E(t) = U_Em sin (2πNt), de fréquence N réglable. Une tension sinusoïdale u_S(t) = U_Sm sin(2πNt + φ_s), de même
> fréquence N, est obtenue à la sortie. Pour les faibles fréquences, la valeur de l'amplitude U_Sm est comparable à
> celle de U_Em comme le montre les figures : 2a, 2b et 2c. Pour les fréquences élevées, la valeur de U_Sm devient très
> atténuée d'une part et d'autre part on note une variation appréciable du déphasage Δφ entre les tensions u_E(t) et
> u_S(t), comme le montre la figure 2d. En conclusion, l'amplitude et la phase initiale de la tension de sortie u_S(t)
> du quadripôle RC dépendent de la fréquence N de la tension (ou signal) d'entrée u_E(t). Pour une plage de fréquences
> déterminée, la tension d'entrée u_E(t), à travers le quadripôle RC, subit une modification qui peut consister en une
> atténuation. Cette opération est appelé [sic] filtrage. Le quadripôle RC, dans ce cas, est un filtre électrique. En
> effet, ce quadripôle transmet, sans atténuation, les tensions (signaux) de faibles fréquences et il atténue les
> tensions (signaux) de fréquences élevées. »

> **Définitions (p.175, encadré vert)** — « ◆ Selon la valeur de sa fréquence, un signal sinusoïdal appliqué à l'entrée
> d'un quadripôle donné peut subir une atténuation, ou une amplification de son amplitude à la sortie. Une telle
> opération est appelée filtrage et le quadripôle utilisé est un filtre électrique. ◆ On appelle filtre électrique, tout
> quadripôle qui ne transmet que les signaux électriques dont les fréquences sont comprises dans un domaine de fréquences
> déterminé. »

> **§1.3 (p.176)** — « Un filtre électrique est un exemple de quadripôle. Il est caractérisé par ses tensions d'entrée
> u_E(t) et de sortie u_S(t), ses courants d'entrée i_E(t) et de sortie i_S(t). Le schéma d'un filtre électrique, en
> convention récepteur, est donné par la figure 3. »

> **§1.4 (p.176)** — « D'après les oscillogrammes des figures: 2b, 2c, 2d et 2f, la forme et la fréquence du signal
> d'entrée, à travers le filtre RC, ne subissent aucune modification. En effet, à partir d'une tension d'entrée
> sinusoïdale nous obtenons une tension de sortie sinusoïdale et de même fréquence. Dans ce cas, le filtre est qualifié
> de linéaire. » **Définition** (encadré) : « Un filtre est dit linéaire si, à partir d'un signal d'entrée sinusoïdal de
> fréquence N, il donne un signal de sortie sinusoïdal de même fréquence. » **Remarque** : « Le filtre RC est dit passif
> car il est constitué uniquement de dipôles passifs linéaires. »

> **Interprétation §2.1 (p.177)** — « Le rapport U_Sm/U_Em est pratiquement constant pour les faibles fréquences, sa
> valeur est pratiquement égale à un. Par contre, pour les fréquences élevées, on note une diminution importante de ce
> rapport, sa valeur tend vers zéro. Ainsi, le rapport U_Sm/U_Em varie avec la fréquence N du signal d'entrée. Ce rapport
> de tensions maximales renseigne sur la nature du filtre considéré et son comportement pour les faibles, moyennes et
> hautes fréquences (fréquences élevées). »
> **Définition** (encadré) : « Pour un filtre électrique donné, en régime sinusoïdal, le rapport U_Sm/U_Em, noté **T**
> est appelé fonction de transfert ou transmittance du filtre: **T = U_Sm/U_Em**. »
> **Conclusion** (encadré orange) : « En régime sinusoïdal, un filtre électrique est caractérisé par sa fonction de
> transfert ou transmittance T = U_Sm/U_Em. Cette fonction de transfert **T** dépend de la fréquence du signal
> d'entrée. »
> **Remarque** : « La transmittance T d'un filtre peut prendre des valeurs supérieures ou égales à l'unité. De même, elle
> peut prendre des valeurs inférieures à l'unité et qui peuvent tendre vers zéro. - Pour T = 1, la transmission du signal
> d'entrée, à travers le filtre, se fait sans atténuation. - Pour T < 1, il y a atténuation du signal d'entrée, à travers
> le filtre. - Pour T > 1, la transmission du signal d'entrée, à travers le filtre, se fait avec amplification. »

> **§2.2 Gain (p.178)** — « La fonction de transfert T d'un filtre électrique peut varier dans de très grandes
> proportions. Elle peut prendre des valeurs variant entre 0,001 et 100 et même plus. Pour pouvoir lire, sur un
> graphique, différentes valeurs de T, on cherche à étirer les petites valeurs et à compresser les grandes valeurs. Cette
> opération est réalisée par l'introduction d'une grandeur appelée gain du filtre et notée **G**. »
> **Définition** (encadré) : « Le gain d'un filtre électrique, noté **G**, est donné par la relation : **G = 20 logT**,
> avec **T** la fonction de transfert du filtre. Le gain **G** est une grandeur sans dimension qui s'exprime en décibel
> de symbole **dB**. »

> **§2.3 Courbe de réponse (p.178)** — « On appelle courbe de réponse d'un filtre, la représentation graphique 𝒞_T
> (fig.4a) de la variation de la transmittance **T** en fonction de la fréquence N du signal d'entrée : **T = f(N)** ou
> la représentation graphique 𝒞_G (fig.4b) de la variation du gain G en fonction de N: **G = h(N)**. L'avantage de la
> courbe de réponse 𝒞_G par rapport à 𝒞_T est la compression des grandes valeurs de fréquences et l'étirement des petites
> valeurs. »
> **Remarques (p.179)** — « ◆ Dans l'étude des filtres, le domaine de variation de la fréquence N reste très large et
> variant, généralement, entre 0,1 Hz et 300 kHz. Par suite, il est plus commode d'attribuer à l'axe de fréquences une
> échelle logarithmique (Fig. 4c). Dans ce cas, le quadrillage dans lequel est tracée la courbe de réponse du filtre est
> dit semi-logarithmique comme le montre la figure 4b. ◆ D'une manière générale les caractéristiques d'un filtre sont
> définies à partir des courbes de réponse en gain, **G = h(N)** et en déphasage **Δφ = f(N)**. Cependant, dans notre
> étude on se limitera, principalement, à la courbe de réponse en gain pour décrire les propriétés d'un filtre. »

> **§3 Bande passante et fréquence de coupure (p.179)** — « Un filtre électrique, d'une manière générale, est caractérisé
> par une plage de fréquences pour laquelle le signal d'entrée est transmis sans modification appréciable. Dans ce cas,
> le filtre est dit passant. Cependant, pour les fréquences où l'atténuation du signal d'entrée est importante, le filtre
> est dit non passant ou opaque. D'ailleurs, les courbes de réponse en transmittance T(N) et en gain G(N), du filtre RC
> (Fig. 4a et 4b), permettent de confirmer que les signaux de faibles fréquences sont transmis sans atténuation
> appréciable. Cependant, l'atténuation des signaux est très importante pour les fréquences élevées. Il s'agit de la
> partie oblique et sensiblement rectiligne de la courbe de réponse où le filtre est non passant. **La convention
> généralement adoptée : un filtre électrique est passant pour toute valeur de T ≥ T₀/√2, avec T₀ la valeur maximale de
> la transmittance T.** »

> **§3.1 Bande passante (p.179–180)** — « A partir des courbes de réponse T(N) et G(N) du filtre RC, données par les
> figures 4a et 4b, on obtient les valeurs maximales T₀ de T et G₀ de G. Par convention, le filtre RC est passant dans la
> plage de fréquences où la transmittance T est supérieure ou égale à T₀/√2 : **T ≥ T₀/√2**. D'autre part, la fréquence
> **N_h** de **N**, pour laquelle on a : T = T₀/√2, est appelée la fréquence de coupure « haute » du filtre.
> L'intervalle de fréquence **[0, N_h]** est appelée la bande passante du filtre RC. La condition sur le gain G, d'un
> filtre pour qu'il soit passant, est obtenue en exprimant G en fonction de G₀ pour T ≥ T₀/√2. On obtient ainsi :
> 20 log T ≥ 20 log (T₀/√2), par suite G ≥ 20 log T₀ - 10 log 2. Par suite, le filtre est passant pour :
> **G ≥ G₀ - 3dB**, avec G₀ = 20 log T₀. En conclusion, un filtre est passant pour : **T ≥ T₀/√2** ou bien
> **G ≥ G₀ - 3 dB**. »

> **§3.2 Définition (p.180, encadré)** — « On appelle bande passante à -3 dB d'un filtre, l'intervalle de fréquences
> **[N_b, N_h]** pour lequel le gain **G** est compris entre le gain maximale [sic] **G₀** et **G₀ - 3 dB** :
> **G ≥ G₀ - 3 dB** ou bien **T ≥ T₀/√2**. Les fréquences **N_b** et **N_h**, pour lesquelles **G = G₀ - 3 dB**, sont
> respectivement les fréquences de coupure basse et haute du filtre. »
> Suite (p.180) : « Par exploitation de la courbe de réponse en transmittance T(N) ou en gain G(N), on peut déterminer la
> (ou les) fréquence(s) de coupure du filtre et par suite délimiter sa bande passante. – La valeur de la fréquence de
> coupure N_h d'un filtre est l'abscisse en fréquences correspondant à une transmittance T = T₀/√2, comme le montre la
> figure 5a. – De même, pour la courbe de réponse en gain G(N), la fréquence de coupure N_h est l'abscisse en fréquences
> correspondant à un gain **G = G₀ - 3 dB** (Fig.5b). »
> **Remarque (p.181)** : « Pour les hautes fréquences (fréquences élevées), la courbe de réponse en gain d'un filtre RC
> est confondue avec une asymptote oblique de pente : (-20 dB) par décade*. Cette asymptote coupe l'axe de fréquences en
> N = N_h, fréquence de coupure du filtre (Fig. 5b). » (* renvoie à la figure « L'octave et la décade de fréquences ».)

> **§4 Applications (p.181–182)** — « Dans les montages électriques, les filtres sont utilisés pour extraire ou supprimer
> la composante continue d'un signal, éliminer les fréquences indésirables ou sélectionner une bande de fréquences bien
> déterminée d'un signal. Dans le cas d'une voiture, on utilise les filtres électriques pour éviter que les signaux
> «parasites» qui sont produits par l'allumage, soient transmis et amplifiés par la radio de bord. Dans les appareils
> électriques, alimentés par le courant du secteur, de fréquence 50 Hz, on utilise les filtres pour supprimer les bruits
> indésirables causés par cette fréquence. En médecine, un électrocardiogramme est un signal de faible fréquence et
> d'amplitude de quelques millivolts sur lequel se superpose des parasites (à 50 Hz). Pour un diagnostic correct, il faut
> amplifier les faibles fréquences et éliminer le bruit du secteur (50 Hz) en utilisant des filtres électriques. En
> télécommunication, une antenne reçoit une multitude d'ondes radio de différentes fréquences. La réception d'une station
> désirée, nécessite l'utilisation de filtres électriques. Ces filtres sélectionnent la bande de fréquences relative à
> cette station. Dans une enceinte acoustique, les filtres sont nécessaires pour guider les signaux amplifiés vers les
> haut-parleurs adéquats. »

> **L'essentiel (p.183, VERBATIM, vu sur l'image)** — « ■ Le filtre électrique est un quadripôle qui ne transmet que les
> signaux de fréquence(s) comprise(s) dans un certain domaine. ■ Le filtrage est une opération de tri de signaux
> électriques selon leurs fréquences. ■ Un filtre RC transmet les signaux de faible fréquence sans atténuation
> appréciable. ■ Un filtre est dit linéaire si, d'un signal d'entrée sinusoïdal de fréquence N, donne un signal de sortie
> sinusoïdal de même fréquence. ■ La fonction de transfert ou la transmittance T d'un filtre est le rapport :
> **T = U_Sm/U_Em ou bien T = U_S/U_E**. ■ La transmittance maximale T₀ d'un filtre passif est égale à un : **T₀ = 1**.
> ■ Le gain G d'un filtre, mesuré en décibel (dB), est : **G = 20 logT**. ■ La fréquence de coupure d'un filtre est
> celle pour laquelle on a : **T = T₀/√2 ou bien G = G₀ - 3 dB**. ■ La bande passante à -3 dB, d'un filtre est
> l'intervalle de fréquences pour lequel on a un gain G supérieur ou égal à G₀ - 3 dB : **G ≥ G₀ - 3 dB**. Avec G₀ la
> valeur maximale du gain G du filtre. ■ Un filtre est passant pour tout signal électrique dont la fréquence appartient
> à sa bande passante. »

### Exercice résolu (p.184–185)

- **Énoncé** : GBF de fréquence N réglable alimentant un filtre RC ; u_E(t) = U_Em sin(2πNt), u_S(t) = U_Sm sin(2πNt + φ).
  1°) Donner le schéma d'un filtre RC en précisant l'entrée et la sortie. 2°) Oscilloscope bicourbe, fréquence N₁, mêmes
  sensibilités → Fig.1 (courbe (1) magenta d'amplitude ≈ 3 div, courbe (2) bleue d'amplitude ≈ 2,6 div, en retard) :
  a- identifier les tensions d'entrée et de sortie ; b- justifier qu'il s'agit d'un filtre linéaire passif. 3°) U_Em
  donnée, « on fait varier la tension [sic] N du générateur », mesure de U_Sm → Fig.2 (courbe de réponse en gain,
  semi-log, repères 10², 10³, 10⁴, 10⁵ Hz ; G de 0 à −16 dB ; G = 0 jusque vers 300 Hz, −3 dB vers 1 kHz) : a- condition
  pour qu'un filtre soit passant ; b- déterminer graphiquement N_h et la bande passante, en précisant la méthode ;
  c- signaux (S₁) N₁ = 700 Hz et (S₂) N₂ = 7 kHz : lequel est transmis ? Justifier.
- **Solution (VERBATIM pour l'essentiel)** : 1°) « Un filtre RC est un quadripôle constitué par l'association en série
  d'un conducteur ohmique de résistance R et d'un condensateur de capacité C. L'entrée du filtre est aux bornes de
  l'association RC tandis que la sortie et [sic] aux bornes du condensateur (fig.3). » (Fig.3 « Schéma d'un filtre RC » :
  E – R – S, C entre S et M, flèches u_E et u_S.) 2°) a- « A travers un filtre passif, la tension d'entrée subit une
  atténuation plus ou moins appréciable. Par conséquent, la tension dont l'amplitude est la plus grande correspond à
  u_E(t). Ainsi, l'oscillogramme 2 correspond au signal de sortie u_S(t), tandis que le l'oscillogramme 1 correspond au
  signal d'entrée u_E(t). Autre méthode : on peut se baser sur le signe du déphasage Δφ = φ_S - φ_E. » b- forme et
  fréquence conservées → linéaire ; « le filtre RC est dit passif car il est constitué d'éléments passifs R et C. »
  3°) a- « Un filtre est passant dans le domaine de fréquences ou le gain G est supérieur ou égale à G₀ - 3 dB. »
  b- « D'après la courbe de réponse, à l'ordonnée G₀ - 3 dB correspond la fréquence **Nh = 1 kHz**. **Autre méthode** :
  On trace l'asymptote (Δ) confondue avec la partie oblique et rectiligne de la courbe G(N) du filtre (Fig. 4). Cette
  asymptote coupe l'axe de fréquence en N = N_h. La bande passante du filtre est : **[0 - 1 kHz]**. » (Fig.4 : asymptote
  bleue partant de (10³ Hz ; 0 dB), flèche « N_h ».) c- « Tout signal dont la fréquence N appartient à la bande passante
  du filtre sera transmis pratiquement sans atténuation appréciable. Dans notre cas, le filtre est transparent pour le
  signal (S₁) et opaque pour le signal (S₂). »

### Tests rapides des acquis (p.186) — aucune réponse imprimée

- **Ex. 1 — Items « vrai ou faux »** (VERBATIM) : « Evaluer les propositions suivantes par vrai ou faux. 1°) Un filtre
  électrique est un exemple de quadripôle. 2°) Le filtrage est une opération de traitement d'un signal, indépendamment
  de sa fréquence. 3°) Un filtre électrique supprime toutes les fréquences qui sont supérieures à sa fréquence de coupure
  haute. 4°) La bande passante d'un filtre RC est l'intervalle de fréquences [0,N_h]. 5°) La fonction de transfert d'un
  filtre est l'inverse de sa transmittance T. 6°) Un filtre RC transmet, sans atténuation, les signaux de fréquences
  élevées. 7°) La fréquence de coupure d'un filtre RC correspond à une transmittance : T = T₀/2 [sic, sans √ — vu au zoom
  200 dpi]. 8°) La valeur maximale de la fonction de transfert d'un filtre passif est égale à 1. 9°) La bande passante
  d'un filtre correspond à un gain G ≤ G0 - 3dB. 10°) Un filtre passif assure le filtrage et l'amplification du signal
  d'entrée. »
- **Ex. 2 — QCM** (VERBATIM) : « Préciser pour chacune des questions suivantes, la(ou les) proposition(s) juste(s).
  1°) Un filtre électrique RC est un quadripôle qui transmet un signal électrique : a-en modifiant uniquement sa forme,
  b-en amplifiant son amplitude, c-sans atténuation, si sa fréquence est faible. 2°) La bande passante d'un filtre est
  l'intervalle de fréquences pour lequel : a- le gain G est maximal, b- le gain G est supérieur ou égal à G₀ - 3 dB, c- le
  gain G est inférieur ou égal à G₀ - 3 dB. 3°) La valeur de la transmittance T d'un filtre RC pour les fréquences
  élevées vaut : a- T = 0, b- T = T₀/√2, c- T = 1. 4°) Pour les fréquences élevées, la courbe de réponse en gain d'un
  filtre RC est confondue avec une asymptote oblique de pente : a- p = - 20 dB / décade, b- p = - 6 dB / décade, c- p =
  20 dB / décade. 5°) Le gain G d'un filtre pour une transmittance T = T₀/2 [sic ? sans √ — vu au zoom] est : a- G = 0,
  b- G = G₀ - 3 dB, c- G = G₀ - 6 dB. » (Avec T₀/2 la bonne réponse est c ; si T₀/√2 était voulu, b. Item ambigu.)

### Exercices d'application (p.187) — aucune réponse imprimée (p.262 passe de « Chapitre 6 » à « Chapitre 8 »)

- **Ex. 3** — filtre alimenté par une tension sinusoïdale de N réglable, **U_Em = 4,00 V** ; tableau (vu sur l'image) :
  N (Hz) 10 / 100 / 200 / 500 / 10³ / 2.10³ / 5.10³ ; U_Sm (V) 3,96 / 3,92 / 3,56 / 2,84 / 1,80 / 0,80 / 0,40 ; ligne T
  vide. 1°) a- rappeler l'expression de T ; b- donner l'expression de G. 2°) a- reproduire et compléter le tableau ;
  b- représenter sur papier semi-logarithmique G = f(N). 3°) Déterminer graphiquement : la (ou les) fréquence(s) de
  coupure à −3 dB ; la pente de l'asymptote, confondue à la courbe G(N), pour les fréquences élevées.
  (Contrôle : T = 0,99 ; 0,98 ; 0,89 ; 0,71 ; 0,45 ; 0,20 ; 0,10 → G ≈ −0,09 ; −0,18 ; −1,0 ; −3,0 ; −6,9 ; −14 ; −20 dB ;
  N_h ≈ 500 Hz ; pente ≈ −20 dB/décade entre 10³ et 10⁴ attendue — les points 2.10³ → 5.10³ donnent −6 dB sur 0,4
  décade, cohérent.)
- **Ex. 4** — courbe de réponse en gain G = h(N) (Fig.1 « Courbes de réponse en gain » : semi-log, repères 10, 100, 10³,
  10⁴ ; G de 0 à −8 dB ; plateau 0 dB jusque vers 300 Hz ; −3 dB atteint vers ≈ 10³ Hz, lecture au zoom). 1°) Justifier
  qu'il s'agit d'un filtre passif. 2°) Effet du filtrage sur l'amplitude pour les faibles et les hautes fréquences.
  3°) Déterminer N_h et en déduire la largeur de la bande passante. 4°) Pente de l'asymptote pour les fréquences
  élevées ? 5°) Pour N₁ = 1 kHz, calculer T et en déduire U_Sm ; on donne **U_Em = 4√2 V**. (Attendu : G₀ = 0 → passif ;
  N_h ≈ 1 kHz ; −20 dB/décade ; T ≈ 0,71, U_Sm ≈ 4 V.)

### Exercice de synthèse (p.187–188)

- **Ex. 5** — montage Fig.1 « Filtre RC » (R série, C en parallèle sur la sortie, interrupteur K puis charge R₁ en
  parallèle sur la sortie u_S) ; GBF d'amplitude « Um U_m = 4 V » [sic, doublon] et fréquence réglable. **A- K ouvert**
  (sans charge), réponse = courbe 1 de la Fig.2 (« Courbes de réponse en gain » : semi-log 10² → 10⁴ ; courbe (1) plateau
  0 dB, coude vers 10³ Hz ; courbe (2) plateau ≈ −6 dB (zoom 200 dpi ; graduations étiquetées 0, −4, −8, −12, pas de 2 dB),
  coude plus haut (≈ 2–3.10³ Hz) ; les deux courbes se rejoignent sur la même asymptote oblique) : 1°) U_Sm pour les basses fréquences ;
  2°) N_h et bande passante ; 3°) pente p de l'asymptote aux hautes fréquences ; 4°) U_Sm pour N = N_h. **B- K fermé**
  (avec charge), courbe 2 : 1°) T₀' et nouvelle fréquence de coupure N'_h ; 2°) pente p' ; 3°) « Préciser, l'effet de la
  charge sur le fonctionnement d'un filtre passif. » (Attendu : charge → G₀' ≈ −6 dB soit T₀' ≈ 0,5, N'_h plus élevée, même pente −20 dB/déc.)

### Document scientifique (p.188)

- **Ex. 6 « Bloc multiprises »** (VERBATIM) : « Les surtensions du secteur, les parasites radioélectriques et les effets
  de la foudre sont des perturbations qui peuvent nuire au fonctionnement d'appareils électriques tels que: ordinateur,
  imprimante, modem, photocopieur, téléphone, répondeur, téléviseur, magnétoscope… Pour assurer le bon fonctionnement de
  ces appareils et éviter les perturbations, on utilise les blocs multiprises ou filtres secteur (Fig. 1). Ce sont des
  excellents systèmes de filtrage contre les perturbations. Les filtres secteur sont conçus pour atténuer les signaux
  électriques de fréquences supérieures à 50 Hz (fréquence du secteur). L'origine des perturbations enregistrées sur le
  courant du secteur 230 V / 50 Hz proviennent de l'utilisation d'appareils électriques tels que : les tubes
  fluorescents, les lampes, les moteurs électriques… D'après: www.hellopro.fr » Questions : « 1°) Préciser les
  différentes perturbations qui peuvent nuire au fonctionnement d'appareils électriques. 2°) Préciser la plage de
  fréquences pour laquelle le filtre secteur est opaque. 3°) Le filtre secteur est un exemple de filtre passif. Justifier
  cette affirmation. » (Photo « Fig.1: Bloc multiprises ».)

### En savoir plus (p.189)

- **« Les filtres répartiteurs des enceintes acoustiques »** — haut-parleurs spécialisés : grave (« en dessous de
  650 Hz »), médium (« de 650 à 3000 Hz »), aigu (« plus de 3000 Hz ») ; « filtre d'aiguillage ou filtre répartiteur »
  interposé entre l'amplificateur et chaque haut-parleur, barrage pour les fréquences > 650 Hz vers le grave, etc. ;
  conclusion (VERBATIM) : « Les filtres répartiteurs, dans une enceinte acoustique, permettent donc de sélectionner les
  composantes sinusoïdales du signal fourni par l'amplification et de les répartir en trois domaines de fréquences avant
  de les transmettre aux haut-parleurs adéquats. » Photos « Haut-parleur de grave-médium », « Filtre répartiteur d'une
  enceinte acoustique ».

### Écart avec la référence (aucune référence textuelle ; voisin bac-info § 2.6)

- **Pas de reprise textuelle** (similarité ≈ 0,05 avec 223471 ch.6) : même découpage notionnel (filtrage, schéma,
  transmittance, gain, courbe de réponse, bande passante à −3 dB, applications) mais rédaction, expériences et exercices
  propres. **Différence avec la section Info en une ligne** : l'expérience introductive est un **quadripôle RC**
  (R = 620 Ω, C = 1 µF, sortie sur C ; filtre passe-bas, N_h ≈ 257 Hz) au lieu du RLC série de 223471, et le chapitre
  ajoute **filtre linéaire / passif**, **T₀ = 1 pour un filtre passif**, **asymptote −20 dB/décade, octave et décade**,
  mais **omet** l'expression théorique U_Sm/U_Em du RLC, la « sélectivité » et le tableau d'exemples T ↔ G imprimé (posé
  en question).
- **Inspiration de forme** : chapitre publié `content/physique-bac-info/06-generalites-sur-les-filtres` (même notion ;
  exemples et données à remplacer par ceux de 223451).

### Bornes de scope (chapitre 7, section Sciences techniques)

- ✅ **INCLUS** : filtrage, filtre = quadripôle, schéma en convention récepteur (u_E, u_S, i_E, i_S) ; filtre linéaire ;
  filtre passif (dipôles passifs linéaires, T₀ = 1) ; transmittance T = U_Sm/U_Em = U_S/U_E ; signification T = 1, < 1,
  > 1 ; gain G = 20 log T en dB, grandeur sans dimension ; courbes de réponse T = f(N), G = h(N), échelle
  semi-logarithmique ; passant / non passant (opaque) ; T ≥ T₀/√2 ⇔ G ≥ G₀ − 3 dB (démonstration par 10 log 2) ;
  fréquences de coupure N_b, N_h ; bande passante à −3 dB [N_b, N_h], [0, N_h] pour le RC ; lecture graphique de N_h
  (par −3 dB ou par l'asymptote) ; asymptote −20 dB/décade du RC ; octave, décade ; applications (voiture, secteur 50 Hz,
  ECG, radio, enceintes) ; en exercices : tableau U_Sm(N) → T, G, tracé semi-log, effet d'une charge sur un filtre
  passif, U_Sm à N = N_h.
- ⛔ **EXCLU** (dans ce chapitre) : expression théorique de T(N) (vient au chapitre 8) ; sélectivité et facteur de
  qualité (chapitre 8) ; filtres actifs (chapitre 8) ; fonction de transfert complexe, diagramme de Bode en phase
  (seulement mentionné : « on se limitera, principalement, à la courbe de réponse en gain ») ; ordre d'un filtre ;
  calcul en dB/octave (seule la décade est exploitée ; QCM 4 propose −6 dB/décade comme distracteur).

### Lecture

- **Pages lues en L1** : 172 à 189 (les 18 pages), 262 (réponses : aucune colonne « Chapitre 7 »).
- **Pages vues sur l'image** (100 dpi) : 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 262 ;
  zooms 200 dpi : p.186 (V/F 7° et QCM 5° « T₀/2 »), p.187 (courbe de l'ex. 4), p.188 (courbes de l'ex. 5). Non vues : 172, 173 (objectifs et
  ouverture, couche texte propre hors légende en arc), 189 (prose).
- **Écarts texte/image** : p.173 légende en arc illisible en L1 (recomposée) ; p.177 fractions U_Sm/U_Em éclatées sur
  plusieurs lignes ; p.179–181 « T₀/√2 » rendu « T 0 / 2 » (√ perdu) ; p.176 et p.187 « 10³, 10⁴ » rendus « 103, 104 » ;
  p.186 V/F 7° et QCM 5° « T₀/2 » : sur l'image il n'y a **pas** de radical (contrairement à QCM 3b qui a √2) ; p.187
  « U_Em = 4 2 V » = 4√2 V ; courbes (Fig.2, 4, 5 ; ex. résolu ; ex. 4–5) absentes de L1.
- **Coquilles [sic]** : p.175 « b et2c », « Cette opération est appelé filtrage », « comme le montre les figures » ;
  p.174–176 Fig.2e absente (2d → 2f) ; p.178 « correspond des valeurs » ; p.180 « le gain maximale » ; p.182 « se
  superpose des parasites » ; p.184 « on fait varier la tension N du générateur » ; p.185 « la sortie et aux bornes »,
  « le l'oscillogramme 1 », « ou le gain G est supérieur ou égale » ; p.186 V/F 7° et QCM 5° « T₀/2 » ; p.187 « Um
  U_m = 4 V ».
- **Doutes [?]** :
  - [?] C1 — **V/F 7° et QCM 5° (p.186)** : « T = T₀/2 » sans radical — coquille probable pour T₀/√2 (le QCM 5 a alors
    deux lectures : b si √2, c si /2). À trancher par l'auteur (ne pas en faire une mission sans reformuler).
  - [?] C2 — **Ex. 5 (p.188)** : courbe 2, plateau ≈ −6 dB lu au zoom ; N_h (courbe 1) ≈ 1–1,5 kHz et N'_h (courbe 2)
    ≈ 2–3 kHz : lectures graphiques approximatives (pas de réponse imprimée).
- **Aucune réponse imprimée** pour les exercices du chapitre 7 (p.262 : colonnes « Chapitre 3, 4, 5, 6, 8 » ; vu sur
  l'image).


## 2.8 Chapitre 8 — Exemples de filtres électriques (manuel 223451, p.190–227)

**Plage vérifiée** : objectifs/prérequis p.190 ; ouverture n° 8 p.191 ; cours p.192–216 ; L'essentiel p.217 ; Exercices
p.218–225 (résolu p.218–220 ; tests rapides p.221 ; application 3–5 p.222 ; 6 p.223 ; synthèse 7–10 p.223–225 ;
document scientifique 11 p.225) ; En savoir plus p.226 ; Fiche technique p.227 (bandeau erroné « Evolution de systèmes ◆
Oscillations électriques forcées en régime sinusoïdal » [sic]). Bandeau : « Les filtres ◆ Exemples de filtres
électriques ». **Aucune référence textuelle** (similarité ≈ 0,05 avec 223471 ch.7) → **transcription complète**.

**Objectifs (p.190, VERBATIM)** — « Réaliser un filtre électrique (passe-bas, passe-haut et passe-bande). » · « Etablir
l'expression de la fonction de transfert T d'un filtre électrique. » · « Calculer le gain d'un filtre électrique. » ·
« Tracer la courbe de réponse T = f(N) ou G = h(N) d'un filtre électrique. » · « Déterminer la (ou les) fréquence(s) de
coupure et la bande passante d'un filtre. » · « Distinguer un filtre électrique actif d'un filtre électrique passif. »

**Prérequis (p.190)** — SAVOIR : Définir un quadripôle. · Caractériser une grandeur sinusoïdale par sa période, son
amplitude et sa phase initiale. · Ecrire la relation entre la valeur maximale et la valeur efficace d'une tension
sinusoïdale. · Rappeler l'expression du facteur de surtension Q d'un circuit RLC série. · Définir, en décibels, le gain
d'un filtre. · Définir la fréquence de coupure d'un filtre électrique. · Définir la bande passante d'un filtre. SAVOIR
FAIRE : Distinguer entre l'entrée et la sortie d'un filtre électrique. · Visualiser simultanément deux tensions
électriques à l'oscilloscope. · Mesurer à l'aide d'un oscilloscope la valeur maximale et le déphasage de deux tensions
sinusoïdales. · Appliquer la loi des mailles. · Appliquer la loi des nœuds. · Utiliser les propriétés d'un amplificateur
opérationnel idéal. · Faire une construction de Fresnel.

**Page d'ouverture (p.191)** — « EXEMPLES DE FILTRES ELECTRIQUES », n° 8 ; photo d'un égaliseur ; légende en arc
(recomposée) : « Un égaliseur (équaliseur en anglais) ou bien correcteur, est un outil utilisé aussi pour
l'enregistrement sonore, le mixage ou la sonorisation, afin d'augmenter ou de diminuer le volume sonore de certaines
bandes de fréquences d'un son. » Texte (VERBATIM) : « ■ Les filtres sont indissociables de l'acoustique, de la
radiophonie et de plusieurs autres domaines. ■ Les filtres sont utilisés dans la conception des chaines Hifi, des
émetteurs, des récepteurs et des tables de mixage, etc. ■ Dans le domaine des asservissements, les filtres utilisés sont
appelés des correcteurs. Comment fonctionnent ces filtres en acoustique ? »

**Plan** — titre p.192 « EXEMPLES DE FILTRES ÉLECTRIQUES » ; introduction · **1** Filtre passe-bas passif (1.1 Étude
expérimentale, p.192–193 ; 1.2 Fréquence de coupure et bande passante d'un filtre passe-bas, p.194–195 ; 1.3 Étude
théorique, p.195–197 : mise en équation, équation différentielle en u_S, fonction de transfert T, gain, fréquence de
coupure et bande passante, déphasage, conclusion) · **2** Filtre passe-bas actif (2.1 Étude expérimentale, p.198–199 ;
2.2 Déphasage et fréquence, p.199 ; 2.3 Facteurs dont dépend la fréquence de coupure d'un filtre actif, p.200–203 ;
2.4 Étude théorique, p.203–206) · **3** Filtre passe-haut (3.1 Étude expérimentale, p.206–208 ; 3.2 Étude théorique,
p.208–211) · **4** Filtre passe-bande (4.1 Étude expérimentale, p.212–213 ; 4.2 Bande passante et fréquences de coupure,
p.213–214 ; 4.3 Caractéristiques d'un filtre passe-bande, p.214 ; 4.4 Sélectivité d'un filtre, p.214–216) ·
**5** Applications des filtres (p.216) · L'essentiel (p.217) · Exercices : résolu (p.218–220) ; Tests rapides (1 V/F,
2 QCM, p.221) ; Exercices d'application (3–6, p.222–223) ; Exercices de synthèse (7–10, p.223–225) ; Document
scientifique (11, p.225) · En savoir plus « Egaliseur et égalisation » (p.226) · Fiche technique « Détermination des
fréquences de coupure d'un filtre électrique » (p.227).

### Cours — Activités

- **Introduction (p.192, VERBATIM)** — « Dans une enceinte acoustique, chaque haut-parleur est spécialisé dans la
  reproduction d'une bande de fréquences particulière. Pour pouvoir sélectionner la bande fréquentielle adaptée à chaque
  haut-parleur, on utilise différents types de filtres. Parmi ces filtres, il y a ceux qui laissent passer les fréquences
  basses en s'opposant au passage des fréquences élevées. D'autres filtres sont transparents pour les signaux de hautes
  fréquences. Comment faut-il choisir le filtre adéquat ? Peut-on expliquer les différentes réponses, en gain, de deux
  filtres ayant les mêmes composants ? »
- **§1.1 Passe-bas passif — étude expérimentale (p.192–193)** — **R = 318 Ω, C = 0,47 µF** ; filtre RC (Fig.1 « Filtre RC
  excité par une tension sinusoïdale » : GBF – K – E – R – S, C entre S et M, S → « Voie Y₂ ») ; u_E(t) = U_Em sin(2πNt +
  φ_E), **U_Em = 5 V** ; on relève U_Sm pour chaque N. Oscillogrammes, mêmes sensibilités : Fig.2a N₁ = 50 Hz (courbes
  confondues), Fig.2b N₂ = 500 Hz ((2) légèrement plus petite, en retard), Fig.2c N₃ = 5 kHz ((2) ≈ 1/5 de (1), en retard
  ≈ quart de période). Fig.3 « Courbe de réponse en gain du quadripôle RC » (semi-log, 1 Hz → ≈ 2.10⁴ Hz ; G = 0 jusqu'à
  ≈ 300 Hz, −3 dB vers 10³ Hz, −12 dB vers 4 kHz). Questions (VERBATIM) : « 1°) A l'aide des oscillogrammes des figures 2b
  et 2c : - vérifier que u_S(t) est en retard de phase par rapport à u_E(t), - comparer la valeur de U_Sm à celle de U_Em.
  2°) Par exploitation de la courbe de réponse G(N) de la figure 3 : a- déterminer graphiquement, la fréquence de coupure
  N_C du filtre. En déduire la largeur de sa bande passante. b- Justifier le comportement du filtre pour les hautes
  fréquences. » Constatations : voir Encadrés.
- **§1.2 Influence de C puis de R (p.194–195)** — **Expérience 1** : R = 318 Ω, **C₁ = 0,47 µF** et **C₂ = 0,90 µF** →
  Fig.4a, 4b (courbes semi-log). Questions : « 1°) Déterminer, graphiquement, les fréquences de coupures [sic] N_h1 et N_h2
  obtenues respectivement avec C₁ et C₂. 2°) Préciser l'effet de la variation de la capacité C sur la largeur de la bande
  passante d'un filtre RC. » Constatations : **N_h1 = 1060 Hz** (C₁), **N_h2 = 552 Hz** (C₂). **Expérience 2** :
  C₁ = 0,47 µF, **R₁ = 500 Ω** et **R₂ = 1 kΩ** → Fig.5a, 5b. Questions : « 1°) Déterminer, graphiquement, les
  fréquences de coupures N'_h1 et N'_h2 du filtre obtenues respectivement avec R₁ et R₂. 2°) Préciser l'effet de variation
  de la valeur de la résistance R du conducteur ohmique sur la largeur de la bande passante du filtre. » Constatations :
  **N'_h1 = 670 Hz** (R₁), **N'_h2 = 340 Hz** (R₂). (Contrôle 1/(2πRC) : 1065 ; 556 ; 677 ; 339 Hz — cohérent.)
- **§1.3 Étude théorique (p.195–197)** — Fig.6 « Schéma d'un filtre RC » (i, u_R, u_C = u_S) ; Fig.7 « Construction de
  Fresnel » (OA horizontal U_Em, OA₁ = U_Sm sous l'axe, A₁A = 2πNRCU_Sm, angle droit en A₁, Δφ = φ_S − φ_E < 0). Voir
  Encadrés.
- **§2.1 Passe-bas actif — étude expérimentale (p.198–199)** — montage Fig.8 « Quadripôle avec un A.O.P » : GBF – K – **R₂**
  vers l'entrée inverseuse (−) ; **R₁ ∥ C₁** entre la sortie et l'entrée (−) ; entrée (+) à la masse M ; Y₁ sur u_E, Y₂
  sur u_S. **C₁ = 0,47 µF, R₁ = 318 Ω, R₂ = 180 Ω**, A.O. μA 741. **Expérience 1** : Fig.9a N₁ = 600 Hz, Fig.9b
  N₂ = 800 Hz, Fig.9c N₃ = 2 kHz (mêmes sensibilités ; à 600 et 800 Hz u_S plus ample que u_E). **Expérience 2** : U_Em
  constante, Fig.10 « Courbe de réponse en gain du quadripôle » (semi-log ; plateau G₀ ≈ 5 dB ; chute au-delà de 10³ Hz ;
  −8 dB vers 5 kHz). Questions (VERBATIM) : « 1°) Par exploitation des oscillogrammes des figures 9a, 9b et 9c : a- montrer
  que le quadripôle considéré est linéaire, b- comparer les amplitudes des tensions u_E(t) et u_S(t), pour les fréquences
  faibles (N < 1kHz), c- préciser le signe du déphasage Δφ = φ_S - φ_E. 2°) A l'aide de la courbe de réponse de la figure
  10, déterminer la valeur maximale G₀ de G et en déduire la valeur maximale T₀ de T. 3°) Préciser le comportement du
  quadripôle pour les faibles et les grandes fréquences. »
- **§2.2 Déphasage et fréquence (p.199)** — Fig.11 « Variation du déphasage Δφ = f(N) » (φ_S − φ_E en degrés, de 180°
  (basses fréquences) à ≈ 90° (10⁵ Hz) ; 135° à N_h repérée vers 10³ Hz). Voir Encadrés.
- **§2.3 Facteurs dont dépend N_h (p.200–203)** — **Expérience 1** : montage Fig.8, R₁ = 318 Ω, R₂ = 180 Ω, C réglable,
  « A.O.P supposé idéal » ; **C₁ = 0,47 µF** et **C₂ = 0,94 µF** ; « on réalise deux filtres passe-bas passifs [sic :
  actifs] (Fig.12) » (Fig.12 = schéma du montage avec C variable, légendé « Variation du déphasage Δφ = f(N) » [sic]) ;
  Fig.13a, 13b. Questions : « 1°) Par exploitation graphique des figures 13.a et 13.b, déterminer, pour chaque filtre: a-
  le gain maximal G₀ et la fréquence de coupure haute N_h, b- déduire la valeur de la bande passante, c- la pente de
  l'asymptote oblique de la courbe de réponse. 2°) Préciser l'effet de l'augmentation de la valeur de la capacité C sur la
  fréquence de coupure N_h d'un filtre passe-bas actif. » Constatations : **N_h1 = 1060 Hz, G₀ = 5 dB** (C₁) ;
  **N_h2 = 530 Hz, G₀ = 5 dB** (C₂). Remarque : pente « (- 20 dB) par décade pour les valeurs C₁ et C₂ de C ».
  **Expérience 2** : Fig.14 « Filtre passe-bas actif » (R réglable **en entrée**), R₁ = 318 Ω, C₁ = 0,47 µF ;
  **R₂ = 180 Ω** et **R'₂ = 318 Ω** ; Fig.15a, 15b. Questions : « 1°) … a- le gain maximal G₀ et la fréquence de coupure
  N_h, b- déduire la largeur de la bande passante du filtre. 2°) La valeur de N_h dépend-elle de la valeur de la
  résistance R du filtre ? 3°) Préciser, l'effet de la variation de la valeur de la résistance R sur le gain maximal G₀
  du filtre. » Constatations : R₂ : **N_h1 = 1060 Hz, G₀ = 5 dB** ; R'₂ : **N_h2 = 1060 Hz, G₀ = 0 dB**. **Expérience 3** :
  Fig.16 « Filtre passe-bas actif avec R réglable » (R réglable **en parallèle avec C₁** dans la rétroaction),
  R₂ = 180 Ω, C₁ = 0,47 µF ; **R₁ = 318 Ω** et **R'₁ = 636 Ω** ; Fig.17a, 17b (17b : plateau 11 dB). Questions :
  « 1°) Déterminer, par exploitation des figures 17.a, 17.b et pour chaque filtre : a- le gain maximal G₀, b- la
  fréquence de coupure N_h et la bande passante. 2°) Préciser l'effet de la variation de la valeur de la résistance R,
  placée en parallèle avec le condensateur de capacité C : a- sur le gain maximal G₀ du filtre, b- sur la valeur de la
  fréquence de coupure N_h. 4°) [sic : pas de 3°] En se basant sur les résultats des expériences 1, 2 et 3, préciser les
  facteurs dont dépend la fréquence de coupure haute N_h d'un filtre actif passe-bas. » Constatations : R₁ :
  **N_h1 = 1060 Hz, G₀ = 5 dB** ; R'₁ : **N_h2 = 532 Hz, G₀ = 11 dB**. (Contrôle : 20 log(318/180) = 4,94 dB ;
  20 log(636/180) = 10,96 dB ; 1/(2π·636·0,47.10⁻⁶) = 532 Hz — cohérent.)
- **§2.4 Étude théorique (p.203–206)** — Fig.18 « Filtre passe-bas actif » (nœud A à l'entrée inverseuse : i₂ arrive par
  R₂, i₁ dans R₁, i_C dans C₁ ; ε entre les entrées ; sortie S) ; Fig.19 « Construction de Fresnel » (OA = U_Em à
  φ_E + π, OA₁ = (R₂/R₁)U_Sm, A₁A = 2πNR₂C₁U_Sm). Voir Encadrés.
- **§3.1 Passe-haut — étude expérimentale (p.206–208)** — Fig.20 « Quadripôle CR excité par une tension sinusoïdale » :
  GBF – K – E – **C** – S, **R** entre S et M ; **C = 0,47 µF, R = 318 Ω** ; **Expérience 1** : U_Em = 5 V ; Fig.21a
  N₁ = 700 Hz ((2) plus petite, en avance), Fig.21b [légendée « Fig.21.a » sic] N₂ = 1200 Hz ((2) un peu plus petite,
  en avance). **Expérience 2** : Fig.22 « Courbe de réponse en gain du filtre CR » (semi-log ; montée de −10 dB vers
  ≈ 300 Hz à 0 dB au-delà de 10⁴ Hz) ; Fig.23 « Variation du déphasage Δφ = f(N) » (de 90° aux basses fréquences à 0°
  vers 10⁵ Hz ; 45° vers 10³ Hz). Questions (VERBATIM) : « 1°) Par exploitation des oscillogrammes des figures 21a et
  21b : a- montrer que le quadripôle considéré est linéaire, b- comparer les amplitudes des tensions u_E(t) et u_S(t) pour
  les fréquences N₁ et N₂, c- préciser le signe du déphasage Δφ = φ_S - φ_E, où φ_S est la phase initiale de u_S(t).
  2°) A l'aide de la courbe de réponse de la figure 22 : a- préciser le comportement du quadripôle CR pour les basses et
  les hautes fréquences, b- déterminer la valeur maximale G₀ de G et en déduire la valeur maximale T₀ de T. »
  Fig.24 « courbes G(N) de deux filtres RC et CR » (mêmes R, C : courbes symétriques se croisant vers −3 dB à ≈ 10³ Hz ;
  (1) = passe-bas, (2) = passe-haut).
- **§3.2 Étude théorique (p.208–211)** — Fig.25 « Schéma d'un circuit CR » ; Fig.26 « Construction de Fresnel » (OA₁ =
  U_Sm horizontal, A₁A = U_Sm/(2πNRC) vers le bas, OA = U_Em). Voir Encadrés.
- **§4.1 Passe-bande — étude expérimentale (p.212–213)** — Fig.27 « Circuit RLC série » : GBF – K – E – C – bobine (L, r)
  – S, R entre S et M, sortie u_S aux bornes de R (S → y_A) ; **C = 0,47 µF, L = 0,2 H, r = 12 Ω, R = 50 Ω**. Remarque :
  « La figure 27 représente le montage d'un circuit RLC série soumis à une tension excitatrice sinusoïdale (chapitre 6)
  [sic : chapitre 4 de ce manuel, « Oscillations électriques forcées »]. » **Expérience** : **U_Em = 2 V**, on relève la
  tension efficace U_R → Fig.28 « Courbe de réponse d'un quadripôle RLC » (I en 10⁻³ A ; graduations imprimées
  « 5, 15, 10, 20 » de bas en haut [sic, ordre]; pic ≈ 20 mA vers 520 Hz ; N de 425 à 660 Hz). Questions (VERBATIM) :
  « 1°) Par exploitation de la figure 28 : a- décrire, brièvement, l'allure de la courbe de réponse I = f(N). b- déduire
  que le quadripôle RLC est un filtre électrique. c- compléter le tableau suivant : N en Hz 450 / 475 / 500 / 525 / 550 /
  575 / 600 / 650 ; lignes I en mA, U_S en V, T [vides]. 2°) Tracer la courbe T = h (N). 3°) a- Déterminer les fréquences
  pour lesquelles on a : T = T₀/√2, b- Déduire de ce qui précède la nature de ce filtre. »
- **§4.2 (p.213–214)** — Fig.29 « Courbe de réponse T = f(N) » (T₀ ≈ 0,8 à N₀ ≈ 520 Hz ; ligne T₀/√2 ≈ 0,57 ; N_b ≈
  495 Hz, N_h ≈ 545 Hz ; flèche « ΔN = N_h − N_b »). Voir Encadrés.
- **§4.4 Sélectivité — expérience (p.214–215)** — montage Fig.27 avec **R₁ = 50 Ω, R₂ = 200 Ω, R₃ = 800 Ω** → Fig.30a
  (pic aigu T₀ ≈ 0,8 à ≈ 520 Hz), 30b (T₀ ≈ 0,94, plus large), 30c (T₀ ≈ 0,98, très aplatie ; N de 400 à 650 Hz).
  Questions (VERBATIM) : « 1°) Exprimer la largeur de la bande passante ΔN = N_h - N_b en fonction de N₀ et Q. 2°) Par
  exploitation des courbes de réponse, déterminer graphiquement pour chaque valeur de R, la fréquence propre N₀ et la
  largeur de la bande passante ΔN = N_h - N_b. 3°) Calculer le rapport N₀/N [sic, pour N₀/ΔN], pour chaque valeur de R.
  4°) Préciser l'effet de la valeur de la résistance sur le rapport N₀/N [sic]. » Constatations : voir Encadrés.
  (Contrôle : ΔN = (R + r)/(2πL) = 49 ; 169 ; 646 Hz ; T₀ = R/(R + r) = 0,81 ; 0,94 ; 0,985 — cohérent avec 495–545 et
  288–935 Hz.)
- **§5 Applications (p.216)** — photo d'un filtre « ADSL ». Voir Encadrés.

### Cours — Encadrés (VERBATIM, vérifiés sur l'image)

> **Constatations §1.1 (p.193)** — « La tension d'entrée u_E(t) est transmise, à travers le filtre, avec conservation de
> la forme et de la fréquence. Ainsi, le filtre RC est linéaire. D'autre part, le filtre est passant pour les faibles
> fréquences (N < 1000 Hz). Par contre, il est non passant pour les fréquences élevées (N > 1 kHz). En effet, d'après la
> figure 3 on a le gain G qui vérifie : G ≥ G₀ - 3 dB pour N < 1000 Hz. Par conséquent, dans cette plage de fréquences,
> le signal d'entrée est transmis sans atténuation appréciable car on a : U_Sm ≥ U_Em/√2. » **Remarque** : « Aux hautes
> fréquences, u_S(t) est en quadrature retard de phase par rapport à u_E(t). » **Conclusion** (encadré) : « Le filtre RC
> est appelé filtre passe-bas, car il est passant pour les faibles fréquences et non passant pour les grandes
> fréquences. Un filtre passe-bas est caractérisé par sa fréquence de coupure haute N_h. »

> **Constatations §1.2 (p.194–195)** — « Avec la même valeur de R = 318 Ω, la fréquence de coupure N_h1 du filtre est
> égale à 1060Hz pour C₁= 0,47 µF. Cette fréquence prend la valeur N_h2 = 552 Hz pour une valeur de C₂= 0,90 µF. Ainsi,
> l'augmentation de la valeur de la capacité C du condensateur fait diminuer la fréquence de coupure haute N_h du
> filtre. » · « Avec la même valeur C₁ = 0,47µF de la capacité C, la fréquence de coupure N'_h1 = 670 Hz pour R₁ = 500 Ω.
> Cette fréquence prend la valeur N'_h2 = 340 Hz pour une valeur de R₂ = 1kΩ. Ainsi, l'augmentation de la valeur de la
> résistance R du conducteur ohmique fait diminuer la fréquence de coupure haute N_h du filtre. » **Conclusion**
> (encadré) : « L'augmentation de la valeur de la résistance R du conducteur ohmique ou de la capacité C du condensateur
> a pour effet la diminution de la fréquence de coupure haute N_h du filtre RC, et par suite la diminution de la largeur
> de sa bande passante. »

> **§1.3 Étude théorique — passe-bas RC (p.195–197)** — « **Mise en équation** L'application de la loi des mailles au
> schéma du circuit de la figure 6, donne: u_R(t) + u_S(t) - u_E(t) = 0. Par suite : u_R(t) + u_S(t) = u_E(t), avec
> u_S(t) = u_C(t). D'autre part on a: • u_C(t) = q(t)/C où q(t) est la charge du condensateur, • u_R(t) = R i(t) avec
> i(t) = dq/dt et q(t) = C. u_C(t). • u_R(t) = RC du_S/dt. **Equation différentielle en u_S** En exprimant u_R(t) en
> fonction de u_S(t), on a : **RC du_S/dt + u_S = u_E (1)**. La tension d'entrée étant sinusoïdale et de la forme :
> u_E(t) = U_Em sin (2πNt + φ_E), l'équation différentielle (1) admet une solution particulière de la forme:
> u_S(t) = U_Sm sin (2πNt + φ_S ). **Fonction de transfert T** Pour établir l'expression de la fonction de transfert T du
> filtre, on fait recours à la construction de Fresnel. Pour cela, on associe, aux termes : u_S(t), RC du_S/dt et u_E(t)
> respectivement les vecteurs de Fresnel : OA₁, OA₂ et OA. On obtient ainsi : OA₁ [ U_Sm , φ_S ], OA₂ [ 2πNRCU_Sm ,
> φ_S + π/2 ] et OA [ U_Em , φ_S ] [sic : φ_E ; la Fig.7 porte bien φ_E], avec OA₁ + OA₂ = OA. Ce qui donne la
> construction de Fresnel de la figure 7. Par application du théorème de Pythagore à la construction de Fresnel on
> obtient : U_Em² = U_Sm² + (2πNRC)²U_Sm². Par suite: U_Sm²/U_Em² = 1/(1+(2πNRC)²). Ainsi, la transmittance
> **T = U_Sm/U_Em = 1/√(1+(2πNRC)²). (2)** » **Remarque** : « Aux très basses fréquences, le terme 2πNRC tend vers zéro,
> par suite : T ≈ 1, c'est la valeur maximale T₀ de T. » « **Gain du filtre** Sachant que le gain G du filtre est:
> G = 20 log T, par exploitation de la relation (2), on obtient: G = 20 log[1/√(1+(2πNRC)²)], ce qui donne :
> **G = -10 log [ 1 + (2πNRC)²] . (3)** » **Remarque** : « Aux très basses fréquences le gain G du filtre RC atteint sa
> valeur maximale: G₀ ≈ 0. »
> « **Fréquence de coupure et bande passante** Le filtre RC est passant pour toute fréquence N tel que: **G ≥ G₀ - 3 dB**,
> avec **G₀** la valeur maximale de **G**. D'où : -10 log [ 1 + (2πNRC)²] ≥ - 3 dB. Par suite : log [ 1 + (2πNRC)²] ≤ 0,3.
> Ainsi : [ 1 + (2πNRC)²] ≤ 10^0,3 , d'où : 2πNRC ≤ √(10^0,3 - 1). Par conséquent, le filtre RC est passant pour toute
> fréquence N telle que : **N ≤ 1/(2πRC)**. Cette fréquence limite notée **N_h = 1/(2πRC)** est appelée la fréquence de
> coupure haute du filtre. Le filtre RC est passant pour les signaux dont la fréquence N est comprise entre zéro et N_h.
> Par suite, la bande passante de ce filtre passe-bas est : **[0, N_h]**. » **Remarque** : « On peut déterminer la valeur
> de la fréquence de coupure d'un filtre ainsi que sa bande passante en se basant sur l'expression de la fonction de
> transfert T. »
> « **Déphasage de la tension de sortie par rapport à la tension d'entrée** Aux hautes fréquences, le déphasage entre les
> signaux de sortie et d'entrée du filtre est appréciable. Les oscillogrammes des figures 2 et 7 confirment ce fait. D'une
> manière générale, la tension de sortie u_S(t) évolue, toujours, en retard de phase par rapport à la tension d'entrée
> u_E(t). Par exploitation de la figure 7, on obtient : tgΔφ = -2πNRC, avec Δφ = φ_S - φ_E. Par suite on a :
> **tgΔφ = - N/N_h . (4)** Ainsi, le déphasage Δφ dépend de la fréquence N. En effet, pour: - les faibles fréquences , on
> a : Δφ ≈ 0, - les fréquences élevées, N >> N_h, on a: Δφ = - π/2 rad, - la fréquence N = N_h, le déphasage
> Δφ = φ_S - φ_E = - π/4 rad. »
> **Conclusion** (encadré) : « Le quadripôle RC, est un filtre passe-bas passif caractérisé par : - une transmittance
> **T = T₀/√(1 + (2πNRC)²)** avec **T₀ = 1**, - un gain **G = - 10 log [ 1 + (2πNRC)²]**, - une fréquence de coupure
> haute : **N_h = 1/(2πRC)**, - une bande passante : **[0, N_h ]**. »

> **Interprétation §2.1 (p.199)** — « Le quadripôle constitué de dipôles passifs: R₁, R₂ et C₁, autour d'un amplificateur
> opérationnel, est linéaire. En effet, à partir d'une tension sinusoïdale u_E(t) de fréquence N appliquée à l'entrée de
> quadripôle, on obtient une tension sinusoïdale de même fréquence. Pour les fréquences inférieures à 1060 Hz le
> quadripôle est passant. En effet on a : **G ≥ G₀ - 3 dB**, avec **G₀** la valeur maximale du gain G du quadripôle. Par
> contre, pour les fréquences supérieures à 1060 Hz, le quadripôle est non passant. Ainsi, le comportement de ce
> quadripôle, pour les faibles et les hautes fréquences (Fig.10), justifie qu'il s'agit d'un filtre passe-bas de
> fréquence de coupure haute N_h. Ce filtre est dit actif car il renferme, en plus des composants passifs (R et C), un
> amplificateur opérationnel comme composant actif. Les figures 9 et 10 confirment qu'un filtre passe-bas actif peut
> assurer, à coté de la filtration, l'amplification du signal d'entrée. En effet, on note un gain **G** de valeur
> maximale : **G₀ = 5 dB**, par conséquent, une transmittance de valeur maximale : **T₀ > 1**. »
> **Conclusion** (encadré) : « Le quadripôle constitué de deux conducteurs ohmiques de résistances respectives R₁ et R₂
> et d'un condensateur de capacité C, autour d'un amplificateur opérationnel, convenablement polarisé, est un filtre
> passe-bas actif. Le filtrage moyennant un filtre passe-bas actif peut être accompagné d'une amplification de la tension
> d'entrée (G₀ > 1) [sic : T₀ > 1 ou G₀ > 0]. »

> **§2.2 Déphasage et fréquence (p.199)** — « La courbe de la figure 11, traduit l'évolution du déphasage Δφ = φ_S - φ_E
> en fonction de la fréquence N du signal d'entrée d'un filtre passe-bas actif. A partir de cette courbe, on peut
> préciser que : • u_S(t) est en avance de phase par rapport à u_E(t), • Δφ = φ_S - φ_E = 180°, pour les faibles
> fréquences, • Δφ = φ_S - φ_E ≈ 90° pour les fréquences élevées, • Δφ = φ_S - φ_E = 135° pour N = N_h. »

> **§2.3 Constatations (p.200–203)** — « Pour les mêmes valeurs de R₁ et R₂, et pour une valeur C₁ = 0,47 µF, on a une
> fréquence de coupure haute N_h1 = 1060 Hz et un gain maximal G₀ = 5 dB. Cependant, la fréquence de coupure haute prend
> la valeur N_h2 = 530 Hz pour une valeur C₂ = 0,94 µF de C, tandis que G₀ garde la valeur 5 dB. Ainsi, une augmentation
> de la valeur de C fait diminuer la valeur de la fréquence N_h du filtre sans pour autant affecter le gain maximal G₀. »
> Remarque : « La valeur de la pente de l'asymptote oblique de la courbe de réponse reste constante et égale à (- 20 dB)
> par décade pour les valeurs C₁ et C₂ de C. » · « Pour une valeur R₂ = 180 Ω de R, on a une fréquence de coupure
> N_h1 = 1060 Hz et un gain maximal G₀ = 5 dB. Cependant, pour une valeur R'₂ = 318 Ω de R, la fréquence de coupure haute
> N_h reste inchangée (N_h2 = 1060 Hz). Par contre, le gain maximal G₀ = 0 dB. Ainsi, une augmentation de la valeur de la
> résistance R ne fait que diminuer le gain maximal G₀ du filtre sans changer la valeur de sa fréquence de coupure N_h. »
> · « Pour une valeur R₁ = 318 Ω de R, on a une fréquence de coupure N_h1 = 1060 Hz et un gain maximal G₀ = 5 dB.
> Cependant, pour une valeur R'₁ = 636 Ω de R, on a une fréquence de coupure N_h2 = 532 Hz et un gain maximal
> G₀ = 11 dB. Ainsi, l'augmentation de la valeur de la résistance R, a pour effet une diminution de la valeur de la
> fréquence de coupure haute N_h du filtre et une augmentation de la valeur du gain maximal G₀. »
> **Conclusion** (encadré) : « La fréquence de coupure N_h d'un filtre passe-bas actif dépend de la valeur du dipôle RC,
> parallèle, rebouclé sur l'entrée inverseuse de l'amplificateur opérationnel. Le gain maximal G₀ d'un filtre actif est
> indépendant de la valeur de la capacité du condonsateur [sic]. Toutefois, ce gain G₀ dépend des valeurs des
> résistances des conducteurs ohmiques qui constituent le filtre. »

> **§2.4 Étude théorique — passe-bas actif (p.203–206)** — « La figure 18 représente le schéma d'un filtre passe-bas actif
> alimenté par une tension sinusoïdale: u_E(t) = U_Em sin(2πNt + φ_E). On se propose de déterminer l'expression de la
> fonction de transfert T de ce filtre. L'amplificateur opérationnel utilisé est supposé idéal. Ainsi, on a : i₊ = i₋ = 0
> et ε = 0. D'après la loi des nœuds au point A, on peut écrire : i₂ = i₁ + i_C + i₋ avec i₋ = 0, d'où : **i₂ = i₁ + i_C
> (1)** D'autre part, on a: • u_C = q/C₁ • u_R1 = R₁ . i₁ , • u_R2 = R₂ . i₂ , • i_C = dq/dt. En tenant compte de la
> relation : u_C = q/C₁, l'expression de i_C devient : i_C = C₁ du_C/dt. Pour la maille d'entrée (EAME), on peut écrire:
> u_E - u_R2 + ε = 0, avec ε = 0. On a donc : u_E = u_R2 , par suite : **i₂ = u_R2/R₂ (2)** Pour la maille de sortie
> (SAMS) comportant R₁, on peut écrire : u_S + u_R1 + ε = 0. Avec ε = 0, on a ainsi : u_S = - u_R1 , par suite :
> **i₁ = - u_S/R₁ (3)** Pour la maille de sortie (SAMS) comportant C₁, on peut écrire : u_S + u_C + ε = 0. Avec ε = 0, on
> a : u_S = - u_C , par suite : **i_C = - C₁ du_S/dt . (4)** En remplaçant les expressions (2), (3) et (4) dans l'équation
> (1), on obtient : **u_E/R₂ = - u_S/R₁ - C₁ du_S/dt (5)** En multipliant l'équation (5) par - (R₂), on aura :
> **(R₂/R₁) u_S + R₂C₁ du_S/dt = - u_E (6)** Etant donné que u_E(t) = U_Em sin (2πNt + φ_E), l'équation (6) admet une
> solution particulière de la forme : u_S(t) = U_Sm sin (2πNt + φ_S). Afin de déterminer l'expression de la fonction de
> transfert (ou la transmittance) T du filtre, on exprime u_S et u_E, dans l'équation (6), en fonction du temps et on fait
> recours à la construction de Fresnel. Ainsi, on aura : (R₂/R₁)U_Sm sin(2πNt + φ_S) + 2πNR₂C₁U_Sm sin(2πNt + φ_S + π/2)
> = U_Em sin(2πNt + φ_E + π). Aux termes (R₂/R₁)u_S, R₂C₁ du_S/dt et (-u_E) on associe respectivement les vecteurs de
> Fresnel : OA₁, OA₂ et OA. Ainsi : OA₁ [ (R₂/R₁) U_Sm, φ_S ] , OA₂ [ 2πNR₂C₁U_sm, φ_S + π/2 ] , OA [ U_Em , φ_E + π ].
> Avec : OA₁ + OA₂ = OA , on obtient la construction de Fresnel de la figure 19. **Expression de la transmittance T** Le
> triangle OA₁A est rectangle en A₁, d'après Pythagore on a : U_Em² = (R₂/R₁)² U_Sm² + (2πNR₂C₁)² U_Sm², ce qui donne :
> U_Em = √((R₂/R₁)² + (2πNR₂C₁)²) .U_Sm ; T = U_Sm/U_Em = 1/√((R₂/R₁)² + (2πNR₂C₁)²). D'où : **T = (R₁/R₂) .
> 1/√(1 + (2πNR₁C₁)²) (7)** Pour les faibles fréquences, on néglige le terme 2πNR₁C₁ devant l'unité. Ainsi, la
> transmittance T du filtre atteint sa valeur maximale : **T₀ = R₁/R₂**. Par conséquent, l'expression de T prend la
> forme : **T = T₀/√(1 + (2πNR₁C₁)²) (8)** **Expression du gain G** A partir de l'expression de la transmittance T, on
> peut déduire celle du gain G du filtre. Sachant que G = 20 logT et en remplaçant T par son expression (8), on aura :
> G = 20 logT₀ - 10 log [1 + (2πNR₁C₁)²]. **(9)** L'expression de la valeur maximale G₀ de G est : G₀ = 20 log T₀, avec,
> T₀ = R₁/R₂. Ainsi, G peut se mettre sous la forme : **G = G₀ - 10 log [ 1 + (2πNR₁C₁)² ]. (10)** »
> **Remarque** : « Le rapport R₁/R₂ peut être supérieur à l'unité et par suite,on peut avoir un gain maximal G₀ positif. »
> « **Fréquence de coupure et bande passante** Le filtre est passant pour toute fréquence N telle que : T ≥ T₀/√2 ou bien
> G ≥ G₀ - 3 dB. Or, G = G₀ - 10 log [1 + (2πNR₁C₁)²], d'où: G₀ - 10 log [1 + (2πNR₁C₁)²] ≥ G₀ - 3 dB. Par suite:
> 10 log [1 + (2πNR₁C₁)²] ≤ 3, par suite : 2πNR₁C₁ ≤ 1. Ce qui implique : **N ≤ 1/(2πR₁C₁)**. Ainsi, le filtre est passant
> pour toute fréquence **N ≤ N_h** avec **N_h = 1/(2πR₁C₁)**. **N_h** est appelée la fréquence de coupure haute du
> filtre. L'étude théorique permet de confirmer qu'il s'agit bien d'un filtre passe-bas actif dont la bande passante à
> 3 dB, est : **[ 0 , N_h]**. »
> **Conclusion** (encadré) : « Avec des composants passifs (R,C) et un amplificateur opérationnel, convenablement
> polarisé, on peut réaliser un filtre passe-bas actif caractérisé par: - une transmittance T = T₀/√(1+(2πNR₁C₁)²), - un
> gain G = G₀ - 10 log [1 + (2πNR₁C₁)²], avec G₀ = 20 log (R₁/R₂), - une fréquence de coupure haute N_h = 1/(2πR₁C)
> [sic, C₁], avec R₁ la résistance du conducteur ohmique rebouclé sur l'entrée inverseuse de l'A.O.P. Contrairement à un
> filtre passif, un filtre actif peut assurer un filtrage accompagné d'une amplification du signal d'entrée. »

> **§3 Passe-haut — introduction (p.206)** — « On sait qu'un quadripôle RC est un filtre passe-bas passif. Cependant,
> qu'en est-il d'un quadripôle CR ? Un tel quadripôle est-il un filtre électrique ? »
> **Interprétation §3.1 (p.208)** — « Le quadripôle CR est linéaire. En effet, à partir d'une tension d'entrée
> sinusoïdale u_E(t) de fréquence N, on obtient à travers ce quadripôle, une tension de sortie u_S(t) sinusoïdale et de
> même fréquence N. D'autre part, le comportement du quadripôle CR pour les faibles et les hautes fréquences justifie bien
> qu'il s'agit d'un filtre électrique. L'exploitation de la courbe de réponse en gain (fig.22), confirme que le gain G du
> quadripôle dépend de la fréquence N du signal d'entrée. Le gain G du filtre CR est maximal (G₀ = 0 dB) pour les
> fréquences élevées (N ≥ 10⁴ Hz). Cependant, pour les faibles fréquences (N < 10³ Hz), le gain G du filtre est inférieur
> à: G₀ - 3 dB. Ainsi, le filtre CR est passant pour les hautes fréquences et il est transparent [sic : opaque] pour les
> basses fréquences. Un tel filtre est dit filtre passif passe-haut. Il est caractérisé par une fréquence de coupure
> basse N_b et une bande passante : [N_b, ∞ [. Pour un filtre passe-haut, la tension de sortie u_S(t) est en avance de
> phase par rapport à u_E(t). Aux hautes fréquences, ce déphasage Δφ = φ_S - φ_E tend vers zéro (Fig. 23). »
> **Remarques** : « • A la fréquence de coupure la valeur du déphasage Δφ = 45°. • La fréquence de coupure haute N_h d'un
> filtre RC passe-bas est égale à la fréquence de coupure basse N_b d'un filtre CR passe-haut, dans le cas ou les deux
> filtres sont réalisés avec les mêmes composants R et C (Fig.24). »

> **§3.2 Étude théorique — passe-haut CR (p.208–211)** — « La figure 25 représente le schéma simplifié d'un filtre
> passe-haut. On désigne par u_E(t) = U_Em sin (2πNt + φ_E) la tension d'entrée du filtre, et par u_s(t) sa tension de
> sortie. On se propose de déterminer l'expression de la transmittance T d'un tel filtre. Par application de la loi des
> mailles on a : u_R(t) + u_c(t) - u_E(t) = 0 (1) D'autre par [sic] on a : • u_s = Ri, • i = u_s/R, (2) • u_c = q/C, (3)
> • q = ∫ i.dt (4) A partir de la relation (2) on obtient: q = (1/R)∫u_S dt. (5) Ainsi, la tension u_C aux bornes du
> condensateur s'écrit : u_c = (1/RC)∫u_S dt . (6) Afin d'établir l'équation différentielle, on exprime l'équation (1) en
> fonction de u_s, on obtient : **u_S + (1/RC)∫u_S dt = u_E (7)** Comme u_E(t) = U_Em sin (2πNt + φ_E), l'équation
> différentielle (7) admet une solution particulière de la forme : u_s(t) = U_sm sin (2πNt + φ_s). (8) En remplaçant u_s
> par son expression (8), l'équation différentielle (7) devient : **U_sm sin(2πNt + φ_s) + [U_sm/(2πNRC)] sin(2πNt + φ_s
> - π/2) = U_Em sin (2πNt + φ_E). (9)** » [encadré] « **Expression de la transmittance T** … on associe respectivement les
> vecteurs de Fresnel : OA₁ [ U_sm, φ_s ], OA₂ [ U_sm/(2πNRC), φ_s - π/2 ] et OA [ U_Em, φ_E ]. On obtient la
> construction de Fresnel de la figure 26, avec OA₁ + OA₂ = OA. Pour le triangle OA₁A, rectangle en A₁, on peut écrire:
> (U_Em)² = (U_Sm)² + (U_Sm/(2πNRC))² ce qui donne : U_Em = √(1 + (1/(2πNRC))²) .U_Sm D'où: T = U_Sm/U_Em =
> 1/√(1 + 1/(2πNRC)²). Aux hautes fréquences, la transmittance T prend sa valeur maximale T₀ = 1. Par conséquent,
> l'expression de T peut se mettre sous la forme : **T = T₀/√(1 + 1/(2πNRC)²), avec T₀ = 1. (10)** **Expression du gain**
> Sachant que G = 20 logT, l'exploitation de l'expression (10) donne : G = 20 log [1/√(1 + 1/(2πNRC)²)]. L'expression
> simplifiée du gain est : **G = - 10 log (1 + 1/(2πNRC)²) (11)** L'expression (11), permet de confirmer que pour toute
> valeur de N le gain G du filtre CR prend une valeur négative ou nulle (G ≤ 0). Aux hautes fréquences, il atteint sa
> valeur maximale (G₀ = 0). **Bande passante** La bande passante à 3 dB de ce filtre est telle que : G ≥ G₀ - 3 dB.
> Ainsi : log(1 + 1/(2πNRC)²) ≤ 0,3, d'où N ≥ 1/(2πRC). Par conséquent, le filtre est passant pour toute fréquence
> N ≥ N_b, avec **N_b = 1/(2πRC)**. N_b est appelée la fréquence de coupure basse du filtre passe-haut CR. Par suite, la
> bande passante de ce filtre est : **[ N_b,∞ [**. **Déphasage de u_S(t) par rapport à u_E (t)** D'après la construction
> de Fresnel, le déphasage Δφ = φ_S - φ_E est positif (0 < Δφ < 90°). Ainsi, pour un filtre passe-haut, la tension de
> sortie u_s(t) évolue en avance de phase par rapport à la tension d'entrée u_E(t). En effet, par exploitation de la
> figure 26, on obtient : tg Δφ = ‖A₁A‖/‖OA₁‖. Ainsi : **tg Δφ = 1/(2πNRC) = N_b/N**, avec N_b = 1/(2πRC). »
> **Conclusion** (encadré) : « Le quadripôle CR est un filtre passe-haut passif. Il est caractérisé par : - une
> transmittance T = T₀/√(1 + 1/(2πNRC)²), avec T₀ = 1, - un gain G = -10.log(1 + 1/(2πNRC)²), - une fréquence de coupure
> basse : N_b = 1/(2πRC). La tension de sortie d'un filtre passif passe-haut est toujours en avance de phase par rapport à
> sa tension d'entrée. »

> **§4 Passe-bande — introduction (p.212)** — « On sait qu'un quadripôle CR est un filtre passe-haut passif. Cependant,
> quel serait l'effet de l'insertion d'une bobine sur la réponse d'un tel filtre. »
> **Interprétation §4.1 (p.213)** — « La courbe de réponse I = f(N) du quadripôle RLC atteint sa valeur maximale pour une
> fréquence N égale à la fréquence propre N₀ du circuit; c'est la résonance d'intensité. Dans un quadripôle RLC et pour
> une tension d'entrée U_Em constante, l'intensité efficace I du courant et par suite l'amplitude U_Sm de la tension de
> sortie varient en fonction de la fréquence N (fig.28). Ainsi, le quadripôle RLC se comporte comme un filtre. Ce filtre
> est passant pour les fréquences proches de N₀ (centrées sur N₀). Cependant, pour les faibles et les grandes fréquences,
> il est non passant. Par conséquent, un tel filtre est appelé : filtre passe-bande. »
> **§4.2 (p.213–214)** — « En se basant sur le fait que U_R = R.I, d'une part et que T = U_Sm/U_Em, d'autre part, on
> obtient la courbe de réponse T= f(N) du filtre RLC, donnée par la figure 29. Le filtre RLC est caractérisé par deux
> fréquences de coupure notés [sic] N_b et N_h pour lesquelles la transmittance est : T = T₀/√2. Les fréquences N_b et N_h
> sont respectivement les fréquences de coupure basse et haute du filtre. Par conséquent, le filtre RLC est appelé filtre
> passe-bande, car il est passant dans le domaine de fréquences limité par N_b et N_h. Par suite, sa bande passante est :
> **[ N_b, N_h ]**. » **Remarque** : « La détermination des valeurs des fréquences de coupure et celle de la bande
> passante d'un filtre passe-bande peut se faire par exploitation de la courbe de réponse I = f(N). »
> **§4.3 Caractéristiques d'un filtre passe-bande (p.214)** — « Un filtre RLC passe-bande est caractérisé par : • une
> transmittance **T = T₀/√(1 + Q²(N/N₀ − N₀/N)²)** avec **T₀ = R/(R + r)** et r la r [sic] résistance de la bobine, • une
> fréquence propre: **N₀ = 1/(2π√(LC))**, • une fréquence de coupure basse: **N_b = (N₀/2Q)[-1 + √(1 + 4Q²)]**, • une
> fréquence de coupure haute: **N_h = (N₀/2Q)[1 + √(1 + 4Q²)]**. Dans ces expressions, Q est le facteur de surtension du
> circuit. La transmittance T du filtre est maximale pour N = N₀ et a pour expression : T₀ = R/(R + r). Par conséquent
> T ≤ 1 pour toute valeur de N. Ainsi, le filtre RLC passe-bande est généralement un atténuateur de tension. »
> **Constatations §4.4 (p.215)** — « La courbe de réponse T = f(N) du filtre RLC, pour une fréquence N₀ = 520 Hz et une
> résistance R₁ = 50 Ω, est étroite. Ainsi, le filtre est passant dans un domaine étroit de fréquences (N_b = 495 Hz,
> N_h = 545 Hz). La résonance d'intensité, dans ce cas, est dite aigue et le filtre est dit sélectif. Cependant, pour la
> même fréquence N₀ et pour une résistance R₃ = 800 Ω, la courbe de réponse T = f(N) du filtre est aplatie. Dans ce cas,
> le filtre est caractérisé par une bande passante dont la largeur est grande par rapport à N₀ (N_b = 288 Hz,
> N_h = 935Hz). Par suite, le filtre est dit non sélectif. »
> **Définition** (encadré) : « Un filtre électrique passe-bande est dit sélectif lorsque la largeur de sa bande passante
> ΔN = N_h - N_b est nettement petite par rapport à sa fréquence propre N₀ : **ΔN << N₀**. »
> Suite (p.215) : « A partir des expressions de N_b et N_h en fonction de N₀ et Q, on montre que : **ΔN = N₀/Q**, avec ΔN
> la largeur de la bande passante et N₀ la fréquence propre du filtre. Pour N₀ donné, on peut confirmer que la largeur de
> la bande passante du filtre est d'autant plus étroite que le terme Q est grand. Par conséquent, le filtre est plus
> sélectif. En effet, pour Q >> 1, on a : ΔN << N₀ En conclusion, le facteur de surtension Q, appelé aussi facteur de
> qualité du filtre, caractérise l'acuité de la résonance. En effet pour : • Q >> 1, le circuit est sélectif et la
> résonance est aigue, • Q ≈ 1, le circuit n'est pas sélectif et la résonance est floue. »
> **Remarque (p.216)** : « Le facteur de qualité Q d'un filtre passe-bande à [sic] pour expression:
> **Q = 2πN₀L/R_t = 1/(2πN₀R_tC)**. R_t est la résistance totale du filtre RLC. »
> **Conclusion** (encadré, p.216) : « Le quadripôle RLC série, monté de façon que la tension de sortie soit aux bornes du
> résistor, est un filtre passe-bande. Il est caractérisé par une fréquence de coupure basse N_b et une fréquence de
> coupure haute N_h. Ce filtre est passant dans un domaine de fréquences limité par N_b et N_h. La largeur de sa bande
> passante est : ΔN = N_h - N_b. Un filtre électrique est sélectif lorsque la valeur du facteur de qualité Q est grande
> devant l'unité. Pour une valeur de Q inférieure ou égale à l'unité le filtre est non sélectif, et ne privilégie aucune
> fréquence. »

> **§5 Applications (p.216)** — « Les applications des filtres électriques sont nombreuses et multiples dans plusieurs
> domaines. En effet, en acoustique, en télécommunication, en électronique et en mécanique les filtres électriques font
> partie des fonctions très employées. On cite essentiellement l'émission et la réception radio ou télévision, la
> correction audio ou vidéo, l'analyse des spectres, l'antiparasitage, la distortiométrie et la production de signaux.
> Sans filtre ADSL (liaison numérique à débit asymétrique), le téléphone reçoit directement toutes les fréquences. Ainsi,
> sur la même ligne téléphonique, peuvent passer, simultanément, une conversation téléphonique (basses fréquences
> audibles) et le signal IP (Internet Protocol) provenant d'un serveur de sites web, à haut débit. Le filtre ADSL va
> séparer les fréquences et ne donner au téléphone que les fréquences qui le concerne, c'est-à-dire les fréquences basses.
> De même, il ne va donner au modem ADSL que les fréquences hautes. En acoustique, les filtres passe-bas et passe-haut
> sont utilisés comme atténuateurs des composantes graves et aigües d'un signal audio. Les filtres passe-bande sont
> utilisés pour éliminer le bruit d'un signal. En radiocommunication, un filtre passe-bande permet de sélectionner la
> fréquence radio écoutée. On l'utilise aussi pour la sélection des vibrations sonores à détecter par un microphone. En
> Hi Fi, les filtres sont à la base des égaliseurs et des tables de mixage pour la correction, la diminution ou
> l'augmentation du volume sonore de certaines bandes de fréquences d'un son. De même, la reproduction fidèle des sons,
> grâce à l'emploi de plusieurs haut-parleurs différents (puisqu'un seul ne peut reproduire que les sons compris dans un
> domaine restreint de fréquences), devient possible à l'aide des filtres qui séparent les fréquences correspondant, par
> exemple, aux graves, aux médiums, aux aigus. Ces fréquences peuvent être amenées facilement à des haut-parleurs
> distincts. »

> **L'essentiel (p.217, VERBATIM, vu sur l'image)** — « ■ Les filtres passifs sont caractérisés par une transmittance
> T ≤ 1 et un gain G ≤ 0, ∀ N. ■ Un filtre actif peut avoir un gain positif et assurer une amplification du signal
> d'entrée. ■ Un filtre passe-bas est passant pour les fréquences inférieures à sa fréquence de coupure haute N_h. ■ Le
> filtre RC est un filtre passe-bas passif, caractérisé par : - une transmittance **T = 1/√(1 + (2πNRC)²)**, - une
> fréquence de coupure haute **N_h = 1/(2πRC)**. ■ Un filtre passe-bas actif est caractérisé par : - une transmittance
> **T = T₀/√(1+(2πNR₁C₁)²)** avec **T₀ = R₁/R₂** - une fréquence de coupure haute : **N_h = 1/(2πR₁C)**. ■ Un filtre
> passe-haut élimine les fréquences inférieure [sic] à sa fréquence de coupure basse N_b. ■ Le filtre CR est un filtre
> passe-haut passif caractérisé par : - une transmittance : **T = T₀/√(1 + 1/(2πNRC)²)**, avec T₀ = 1, - une fréquence de
> coupure basse : **N_b = 1/(2πRC)**. ■ Un filtre passe-bande est caractérisé par une fréquence de coupure basse N_b et
> une fréquence de coupure haute N_h. ■ La largeur de la bande passante d'un filtre passe-bande est : **ΔN = N_h - N_b**.
> ■ Un filtre électrique est sélectif pour: **ΔN << N₀**. »

### Exercice résolu (p.218–220)

- **Énoncé** : filtre CR (Fig.1 : GBF – K – E – C – S ; R entre S et M) ; **u_E(t) = U_Em sin(2πNt + π/2)**, amplitude
  constante ; **R = 320 Ω, C = 0,47 µF**. 1°) Etablir l'équation différentielle régissant u_S(t). 2°) a- Déterminer
  l'expression de la transmittance T et du gain G à -3 dB [sic] du filtre ; b- montrer qu'il s'agit d'un filtre
  passe-haut. 3°) **U_Em = 2 V**, courbe de réponse en gain Fig.2 (semi-log ; −10 dB vers 300 Hz, 0 dB au-delà de
  ≈ 5.10³ Hz) ; déterminer graphiquement : a- G₀ et T₀ ; b- N_b et justifier sa nature. 4°) Pour N = 10³ Hz, U_Sm et φ_S.
  5°) Effet de l'augmentation de R sur la réponse du filtre.
- **Solution (VERBATIM pour les résultats)** : 1°) loi des mailles (Fig.3) → **u_S + (1/RC)∫u_S dt = u_E**. 2°) Fresnel
  (Fig.4) → **T = 1/√(1 + 1/(2πNRC)²)** ; **G = -10 log(1 + 1/(2πNRC)²)** ; aux faibles N le terme 1/(2πNRC)² est grand
  → T → 0 ; aux grandes N → T → 1 : « il s'agit d'un filtre opaque (non passant) pour les faibles fréquences et
  transparent (passant) pour les fréquences élevées, c'est un filtre est [sic] passe-haut. » 3°) a- **G₀ = 0 dB, T₀ = 1** ;
  b- **N_b = 1020 Hz** (« pour les faibles fréquences on a un gain G < G₀ - 3 dB. Par contre pour N > N_b, le gain G
  vérifie : G > G₀ - 3 dB »). 4°) « Pour N = 10³ Hz, on a un gain G pratiquement égale à -3 dB. Ainsi, 20 log T = -3 dB.
  Cela donne : **T = U_Sm/U_Em = 0,71**. De cette expression, on tire : **U_Sm = T. U_Em = 1,42 V** . On a :
  φ_S = Δφ + π/2, d'autre part, tg(Δφ) = tg(φ_S - φ_E) = 1/(2πNRC). **tg(Δφ) = 1,06 => Δφ = 46,6° d'où φ_S = 136,6°.** »
  5°) N_b = 1/(2πRC) : « une augmentation de R a pour effet la diminution de la valeur de la fréquence de coupure N_b. Par
  suite, une augmentation de la largeur de la bande passante du filtre. » (Contrôle : 1/(2π·320·0,47.10⁻⁶) = 1058 Hz ; la
  lecture graphique 1020 Hz est voisine.)

### Tests rapides des acquis (p.221) — aucune réponse imprimée

- **Ex. 1 — Vrai ou faux** (VERBATIM) : « 1°) Les quadripôles dont la fonction de transfert dépend de la fréquence sont
  appelés filtres. 2°) Le filtre RC est un filtre passant pour les signaux de faibles fréquences. 3°) La fréquence de
  coupure d'un filtre correspond à la fréquence où l'atténuation du signal d'entrée atteint 3 dB. 4°) La fréquence de
  coupure N_h d'un filtre passe-bas est indépendante de la valeur de sa capacité C. 5°) Le filtrage, moyennant un filtre
  actif est assuré, toujours, avec une amplification de la tension d'entrée. 6°) La tension de sortie u_S(t), d'un filtre
  passif passe-haut CR, est toujours en avance de phase par rapport à sa tension d'entrée u_E(t). 7°) Un filtre est dit
  sélectif lorsque la largeur de sa bande passante est comparable à sa fréquence propre N₀. 8°) La bande passante, d'un
  filtre passe-bande, est d'autant plus étroite que le facteur de qualité Q du circuit est petit. »
- **Ex. 2 — QCM** (VERBATIM, formules vues sur l'image) : « 1°) Un filtre électrique est passant si l'amplitude U_Sm de la
  tension de sortie est : a- U_Sm > U_Em/√2 b- U_Sm > U_Em/2 c- (U_Sm)² > (U_Em)²/√2. 2°) La transmittance T d'un filtre
  RC a pour expression : a- T = 1/√(1 + (2πNRC)²) b- T = 1/√(1 + 2πNRC) c- T = 1/√(1 + (1/(2πNRC))²). 3°) Le déphasage
  Δφ = φ_S - φ_E, dans le cas d'un filtre passe-bas actif et pour N = N_h, vaut : a- Δφ = - 90°, b- Δφ = 135°, c- Δφ =
  180°. 4°) Un filtre électrique est sélectif pour : a- ΔN >> N₀, b- N₀/φ [sic, pour N₀/ΔN] >> 1, c- Q >> 1. »

### Exercices d'application (p.222–223) — réponses p.262–263 (« Chapitre 8 »)

- **Ex. 3** — filtre RC (R série, C en sortie) ; u_E(t) = U_Em sin(2πNt) ; **R = 1,6 kΩ, C = 0,1 µF**. 1°) a- sachant que
  le filtre est linéaire, écrire u_S(t) ; b- établir l'équation différentielle ; c- en déduire T ; d- en déduire G.
  2°) a- compléter le tableau N (Hz) 10 / 100 / 200 / 500 / 10³ / 10⁴ / 10⁵ ; G (dB) ; b- tracer G = f(N) ; c- déterminer
  graphiquement la fréquence de coupure et la largeur de la bande passante ; d- justifier la nature du filtre. 3°) Δφ de
  u_S par rapport à u_E et expression de u_S(t). **Réponses (p.262)** : « 1°) a- u_S(t) = U_Sm sin(2πNt +φ_S), 2°) b-
  T = 1/√(1 + (2πNRC)²), c- G = - 10.log(1 + 1/(2πNRC)²) [sic : expression du passe-haut imprimée pour un RC passe-bas],
  c- N_h= 995Hz, 3°) Δφ = -63,6° » [numérotation « 1°) a- / 2°) b- / c- / c- » sic ; Δφ = −63,6° correspond à
  tgΔφ = −2 soit N = 2 N_h ≈ 2 kHz : fréquence non précisée dans l'énoncé — [?] C3].
- **Ex. 4** — filtre Fig.1 (C série, R en sortie = CR) ; **R = 1 kΩ, C = 10 nF** ; tension sinusoïdale d'amplitude
  constante, N réglable. 1°) nature du filtre ; 2°) équation différentielle ; 3°) T et sa valeur aux fréquences élevées ;
  4°) fréquence de coupure N_C et bande passante ; 5°) allure de G = f(N). **Réponses (p.262)** : « 1°) Filtre
  passe-haut, 2°) T = 1/√(1 + 1/(2πNRC)²), T tend vers 0 (N = 0), T = 1 pour N très grand, 3°) N_b = 15,9 Hz [sic :
  1/(2π·10³·10⁻⁸) = 15,9 kHz], [N_b, ∞ [ ».
- **Ex. 5** — filtre actif (Fig. : R₂ en entrée vers (−), R₁ ∥ C en rétroaction, (+) à la masse) ; u_E(t) = U_Em sin(2πNt),
  **U_Em = 2 V**, N réglable ; u_S(t) = U_Sm sin(2πNt + φ) ; A.O. idéal polarisé à ± 15 V. 1°) équation différentielle ;
  2°) construction de Fresnel ; 3°) T ; 4°) a- montrer que **G = 20 log(R₁/R₂) − 10 log(1 + (2πNR₁C)²)** ; b- comportement
  aux faibles et hautes fréquences ; 5°) a- expression et valeur de G₀ ; on donne **R₂ = 2R₁** ; b- condition sur G pour
  que le filtre soit passant ; c- calculer N_h pour **R₂ = 318 Ω et C = 0,47 µF**. **Pas de réponse imprimée.** (Calcul :
  G₀ = 20 log ½ = −6 dB ; R₁ = 159 Ω → N_h = 1/(2πR₁C) ≈ 2,13 kHz.)
- **Ex. 6** — circuit RLC (C, bobine L de résistance négligeable, R, générateur U = 2 V efficace, N réglable) ; graphique
  I (mA) = f(N) (N de 125 à 175 Hz ; pic **I₀ = 100 mA à 140 Hz** ; 20 mA vers 125 et 175 Hz). 1°) phénomène à
  N = 140 Hz, justifier ; 2°) R et L pour **C = 4 µF**, sans démonstration ; 3°) a- bande passante graphiquement ; b- Q.
  **Réponses (p.262)** : « 1°) I_m est maximale, 2°) R = 20 Ω, L= 0,32 H, 3°) a- N_b = 136 Hz, N_h = 146 Hz, b- Q = 14. »

### Exercices de synthèse (p.223–225) — réponses p.263

- **Ex. 7** — circuit série AB (L de résistance négligeable, C, R) ; U_E = 5 V efficace constante ; I passe par un
  maximum **I₀ = 20 mA** pour N₀ ; « en dehors de ce cas particulier, il existe toujours deux valeurs de la fréquence pour
  lesquelles l'intensité I du courant est la même. » 1°) a- interpréter, préciser le phénomène ; b- justifier qu'il
  s'agit d'un filtre passe-bande. 2°) **I = 14 mA pour N₁ = 900 Hz et N₂ = 2500 Hz** : a- justifier que N₁ et N₂ sont les
  fréquences de coupure ; largeur de la bande passante ; b- N₀ et Q. 3°) a- R et L ; b- C ; c- méthode pour augmenter la
  sélectivité. **Réponses (p.263)** : « 1°) a- Résonance d'intensité, b- l'intensité i par la suite u_R sont fonction de
  la fréquence. 2°) a- I= I₀/√2 , ΔN = 1600Hz, b- N₀ ≈ N₀/2 [sic ; sans doute (N₁ + N₂)/2] = 1,7kHz, Q = 1,06 3°) a-
  R= 250 Ω, L= 24,8 mH, b- C = 346 nF. » [?] C4 : la moyenne arithmétique (1,7 kHz) n'est qu'une approximation ; la
  relation exacte N₀ = √(N_b N_h) donne 1,5 kHz (Q ≈ 0,94 ; C ≈ 455 nF).
- **Ex. 8** — bobine (L, r), **R = 60 Ω**, condensateur C en série ; U_E = 6 V efficace, N réglable de 20 à 300 Hz ;
  courbe U_R = f(N) (pic ≈ 5,5 V vers 160–165 Hz ; graduations U_R 1 → 7 V, N 50 → 250 Hz). 1°) N₀ graphiquement ;
  2°) R₀ = R + r, en déduire r ; 3°) justifier le passe-bande, largeur ; 4°) Q, tension efficace aux bornes du
  condensateur à la résonance ; 5°) L et C ; 6°) nouvelle allure de U_R = f(N) si on augmente R. **Réponses (p.263)** :
  « 1°) N₀ =165 Hz, 2°) I= 92mA, R₀= 65,2 Ω, r = 5,2 Ω, 3°) ΔN = 10 Hz, 4°) Q= 16,5;U_C= 99 V 5°) L= 1,04 H, C = 883 nF. »
- **Ex. 9 (« D'après bac 2008 »)** — filtre CR (C réglable, R) ; u_E(t) = U_Em sin(2πNt), u_S(t) = U_Sm sin(2πNt + φ) ;
  courbe G(N) Fig.2 (semi-log 1 kHz → 1 MHz ; G de −14 à 0 dB ; plateau 0 dB au-delà de ≈ 10 kHz ; −3 dB lu au zoom vers
  ≈ 1,6 kHz). 1°) a- définir un filtre électrique ; b- actif ou passif ? passe-haut ou passe-bas ? 2°) a- condition pour
  qu'un filtre soit passant ; b- N_c graphiquement et bande passante ; c- signaux (S₁) N₁ = 1 kHz et (S₂) N₂ = 2 kHz :
  lequel est transmis ? 3°) a- montrer que **N_C = 1/(2πRC)** ; b- calculer N_C pour **R = 10 kΩ et C = 10 nF** ;
  c- valeur limite C₀ de C permettant la transmission des deux signaux. **Pas de réponse imprimée.** (Calcul :
  N_C ≈ 1,59 kHz ; S₂ transmis, S₁ non ; C₀ = 1/(2πR·1 kHz) ≈ 15,9 nF, C ≥ C₀.)
- **Ex. 10** — circuit série AB (L, C, R) ; u_E(t) = u_Em sin(2πNt + φ_u) ; i(t) = I_m sin(2πNt). **Partie A** : 1°) u_L(t)
  et u_C(t) ; 2°) équation différentielle en i(t) ; 3°) construction de Fresnel ; 4°) I_m et Δφ = φ_u − φ_i. **Partie B** :
  **U = 20 V ; L = 0,5 H ; R = 50 Ω ; C = 10 µF** ; 1°) N₀ (impédance minimale) ; 2°) a- I₀ ; b- U_b aux bornes de la
  bobine ; 3°) Q ; 4°) a- allure de I = f(N) ; b- montrer qu'il existe N₁, N₂ avec I = I₀/√2, les nommer ; 5°) ΔN ;
  6°) dipôle à remplacer pour doubler ΔN sans modifier N₀. **Réponses (p.263, imprimées sous un titre « Chapitre 9 »
  mal placé [sic])** : « A. 1°) u_L(t) = U_Lm sin(2πNt+ π/2 ), u_C(t) = U_Cm sin(2πNt - π/2 ), B. 1°) N₀ =71Hz, 2°) a-
  I₀= 400 mA, b- U_b = 89 V, 3°) Q= 4,46, 5°) ΔN = 16 Hz, 6°) le conducteur ohmique de resistance R =100 Ω ».

### Document scientifique (p.225)

- **Ex. 11** (VERBATIM) : « Un filtre passif se caractérise par l'usage exclusif de composants passifs (bobines,
  résistances, condensateurs). Par conséquent, le gain d'un tel filtre ne peut excéder l'unité. Toute fois, il ne peut
  qu'atténuer en partie les signaux sans les amplifier. Les réalisations les plus simples sont basées sur des circuits RC,
  RL, LC ou circuit RLC. Les filtres passifs sont rarement sujet à des phénomènes de saturation, d'où par exemple leur
  usage dans les enceintes des haut-parleurs. Toutefois, un même circuit peut difficilement couvrir à lui seul une très
  large gamme de fréquences car le choix d'un type de bobine ou de condensateur dépend de la fréquence. En effet, une
  bobine est constituée d'un fil et est donc très conductrice en basse fréquence. Par contre, elle s'oppose au passage des
  hautes fréquences. Les condensateurs font l'inverse (isolant en basse fréquence, conducteur en haute fréquence). »
  Questions : « 1°) A partir du texte, indiquer les caractéristiques d'un filtre passif. 2°) Décrire le comportement d'une
  bobine d'inductance L, pour les faibles et les hautes fréquences. 3°) Justifier le fait que les filtres actifs sont
  sujets à des phénomènes de saturation. » (« le gain … ne peut excéder l'unité » : confusion gain / transmittance [sic].)

### En savoir plus (p.226) et Fiche technique (p.227)

- **« Egaliseur et égalisation » (d'après MacMusic.org)** — fréquences audibles 20 Hz – 20 kHz (perte des aigus avec
  l'âge) ; découpage non normalisé : graves 20–150 Hz, bas-médiums 150–800 Hz, hauts-médiums 800 Hz–4 kHz, aigus
  4000–20000 Hz ; l'égaliseur (correcteur) atténue ou amplifie certaines fréquences ou modifie le timbre (salle de
  spectacle, studio de mixage, violon, caisse claire, voix, contrebasse/grosse caisse, défauts d'un micro) ; égaliseurs
  « shelving » (graves/aigus) des chaînes hifi et autoradios.
- **Fiche technique « Détermination des fréquences de coupure d'un filtre électrique » (d'après : Génie électronique,
  VERBATIM pour l'essentiel)** — « Les fréquences de coupure d'un filtre peuvent se mesurer à l'aide d'un décibel-mètre
  (c'est un voltmètre électronique pour lequel il existe une échelle et des calibres en décibels en regard d'une échelle
  et des calibres en volts), il suffit dans ce cas de mesurer les fréquences pour lesquelles le gain est égal au gain
  maximal G₀ moins 3 dB. Elles peuvent se mesurer également à l'aide d'un voltmètre ou de l'oscilloscope. En effet, si la
  tension d'entrée U_Em est maintenue constante, les fréquences de coupure s'obtiennent pour : **U_Sm = (U_Sm)max/√2**. On
  peut, par exemple, ajuster l'amplitude crête à crête de la tension de sortie maximale (au milieu de la bande passante)
  sur sept carreaux de l'oscilloscope, les fréquences de coupure s'obtiennent, alors, lorsque l'amplitude crête à crête
  de la tension de sortie prend, sur l'écran de l'oscilloscope, une distance de cinq carreaux **(7/√2 ≈ 5)**. » Choix des
  points de mesure : balayer toute la plage pour évaluer T₀ ou G₀ et situer les coupures ; déterminer avec précision les
  fréquences où T = T₀/√2 (ou G = G₀ − 3 dB) ; ajouter des points pour tracer la courbe.

### Écart avec la référence (aucune référence textuelle ; voisin bac-info § 2.7)

- **Pas de reprise textuelle** (similarité ≈ 0,05 avec 223471 ch.7) ; mêmes quatre filtres (passe-bas RC, passe-bas
  actif inverseur, passe-haut CR, passe-bande RLC), mêmes valeurs de composants de base (R = 318 Ω, C = 0,47 µF ;
  L = 0,2 H, r ≈ 12 Ω) mais expériences, figures, rédaction et exercices propres. **Différence avec la section Info en une
  ligne** : notation **R₂ (entrée) / R₁ (rétroaction)** pour le passe-bas actif (au lieu de R₀/R₁), équation du CR écrite
  sous **forme intégrale u_S + (1/RC)∫u_S dt = u_E** (et non dérivée), passe-bande avec **T₀ = R/(R + r)** et formules de
  N_b, N_h données sans démonstration, **Q = 2πN₀L/R_t** ; **absents** : fréquence réduite x, ordre d'un filtre, déphasage
  du passe-bande, −6 dB/octave ; **en plus** : étude expérimentale de l'influence de C, R₂ et R₁ sur le passe-bas actif
  (trois expériences), courbe de phase du passe-bas actif (180° → 90°, 135° à N_h), fiche technique de mesure des
  coupures (7 carreaux → 5).
- **Inspiration de forme** : chapitre publié `content/physique-bac-info/07-exemples-de-filtres` (même architecture ;
  données et notations à remplacer par celles de 223451, notamment R₁/R₂ du filtre actif).

### Bornes de scope (chapitre 8, section Sciences techniques)

- ✅ **INCLUS** : passe-bas passif RC (montage, oscillogrammes, courbes semi-log, N_h et influence de R et C, équation
  RC du_S/dt + u_S = u_E, T par Fresnel, G = −10 log[1 + (2πNRC)²], N_h = 1/(2πRC) démontrée par log(…) ≤ 0,3, bande
  [0, N_h], tgΔφ = −N/N_h, Δφ = −π/4 à N_h, −π/2 aux hautes fréquences) ; passe-bas actif inverseur (A.O. idéal, i₊ = i₋ = 0,
  ε = 0, loi des nœuds, équation (R₂/R₁)u_S + R₂C₁ du_S/dt = −u_E, T = (R₁/R₂)/√(1 + (2πNR₁C₁)²), T₀ = R₁/R₂,
  G = G₀ − 10 log[…], N_h = 1/(2πR₁C₁), influence de C, R₂ (G₀ seulement) et R₁ (G₀ et N_h), Δφ de 180° à 90°, 135° à N_h,
  amplification possible) ; passe-haut passif CR (équation intégrale, T = 1/√(1 + 1/(2πNRC)²), G ≤ 0, N_b = 1/(2πRC),
  bande [N_b, ∞[, tgΔφ = N_b/N, 0 < Δφ < 90°, 45° à N_b, N_h(RC) = N_b(CR)) ; passe-bande RLC série, sortie sur R
  (résonance d'intensité, T₀ = R/(R + r), T(N) en Q, N₀ = 1/(2π√LC), N_b et N_h en fonction de N₀ et Q, ΔN = N₀/Q,
  sélectivité ΔN << N₀ ⇔ Q >> 1, Q = 2πN₀L/R_t = 1/(2πN₀R_tC), influence de R) ; filtres passifs T ≤ 1, G ≤ 0 ;
  applications (ADSL, hi-fi, radio, égaliseurs) ; mesure pratique des coupures (décibelmètre, 7/√2 ≈ 5 carreaux) ; en
  exercices : lecture de I(N) ou U_R(N) pour R, L, C, Q, U_C = QU à la résonance, valeur limite d'un composant pour
  transmettre deux signaux, filtre actif avec R₂ = 2R₁ (G₀ = −6 dB).
- ⛔ **EXCLU** : démonstration des formules de N_b, N_h du passe-bande (« on montre que » ; données) ; déphasage du
  passe-bande ; ordre d'un filtre, fréquence réduite, dB/octave ; filtres passe-haut et passe-bande actifs, filtres RL, LC
  (cités dans le texte de l'ex. 11 seulement) ; nombres complexes ; diagrammes de Bode asymptotiques au-delà de « l'asymptote
  oblique de pente −20 dB/décade » ; décomposition spectrale ; régime transitoire.

### Lecture

- **Pages lues en L1** : 190 à 227 (les 38 pages), 262–263 (réponses).
- **Pages vues sur l'image** (100–110 dpi) : 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207,
  208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 227, 262, 263 ; zoom 200 dpi :
  p.224 (courbe de l'ex. 9). Non vues : 190, 191 (objectifs, ouverture), 226 (prose « En savoir plus »).
- **Écarts texte/image** : toutes les fractions, racines et exposants éclatés en L1 (p.196–197, 204–206, 209–211, 214–215,
  217, 219–221) ; p.204 équation de Fresnel du passe-bas actif illisible en L1 (π, φ perdus) ; p.214 formules de N_b, N_h
  rendues « N = N0 -1+ 1+ 4Q2 / b 2Q » ; p.221 QCM 1c « (U_Sm)² > (U_Em)²/√2 » et QCM 4b « N₀/φ » reconstruits sur
  l'image ; p.262 réponses ex. 3 et 4 en fractions éclatées ; p.212 graduations de la Fig.28 dans l'ordre « 20, 10, 15,
  5 » (L1) = image ; courbes (Fig.3, 4, 5, 10, 11, 13, 15, 17, 22, 23, 24, 28, 29, 30 ; ex. 6, 8, 9) absentes de L1.
- **Coquilles [sic]** : p.196 OA [U_Em, φ_S] (pour φ_E) ; p.199 « (G₀ > 1) » ; p.200 « deux filtres passe-bas passifs »
  (actifs) et légende Fig.12 « Variation du déphasage » sur un schéma ; « G = (N) » ; p.202 questions 1°, 2°, 4° (pas de
  3°) ; p.203 « condonsateur » ; p.206 et 217 « N_h = 1/(2πR₁C) » (C₁) ; p.207 légende de la Fig.21b imprimée « Fig.21.a » ;
  p.208 « il est transparent pour les basses fréquences » (opaque) ; p.209 « D'autre par » ; p.212 « (chapitre 6) »
  (forcées = chapitre 4 dans ce manuel) ; Fig.28 graduations « 5, 15, 10, 20 » ; p.214 « notés », « r la r résistance » ;
  p.215 questions 3°–4° « N₀/N » (N₀/ΔN), « aigue » ; p.216 « à pour expression », « qui le concerne » ; p.217
  « inférieure » ; p.218 « gain G à -3 dB » ; p.220 « c'est un filtre est passe-haut » ; p.221 QCM 4b « N₀/φ » ;
  p.225 « Toute fois », « sujet », gain/transmittance ; p.227 bandeau « Oscillations électriques forcées » ; p.262 ex. 3
  « G = −10 log(1 + 1/(2πNRC)²) » pour un passe-bas, ex. 4 « N_b = 15,9 Hz » (15,9 kHz) ; p.263 « N₀ ≈ N₀/2 », titre
  « Chapitre 9 » placé avant les réponses de l'ex. 10 du chapitre 8.
- **Doutes [?]** :
  - [?] C3 — **Ex. 3 réponse « Δφ = −63,6° »** : l'énoncé ne fixe pas de fréquence pour 3°) ; −63,6° correspond à
    N ≈ 2 kHz (tgΔφ = −2). À préciser avant d'en faire une mission.
  - [?] C4 — **Ex. 7 réponse N₀ ≈ 1,7 kHz, Q = 1,06, C = 346 nF** : obtenues avec N₀ ≈ (N₁ + N₂)/2 ; avec la relation exacte
    N₀ = √(N_b N_h) = 1,5 kHz, Q ≈ 0,94, C ≈ 455 nF. Le cours (p.214) ne donne pas N₀ = √(N_bN_h) ; ΔN = N₀/Q reste vrai.
  - [?] C5 — **Ex. 4 réponse « N_b = 15,9 Hz »** : coquille d'unité (15,9 kHz).
- **Contrôles (cohérents)** : ex. 6 (R = 2/0,1 = 20 Ω ; L = 1/(4π²·140²·4.10⁻⁶) = 0,32 H ; Q = 140/10 = 14) ; ex. 8
  (R₀ = 6/0,092 = 65,2 Ω ; Q = 165/10 = 16,5 ; U_C = 16,5 × 6 = 99 V ; L = 1,04 H ; C = 883 nF) ; ex. 10 (N₀ = 71,2 Hz ;
  I₀ = 0,4 A ; U_b = Lω₀I₀ = 89 V ; Q = 4,47 ; ΔN = 15,9 Hz ; R = 100 Ω double ΔN) ; ex. résolu (Δφ = 46,6°, φ_S = 136,6°) ;
  §4.4 (ΔN = (R + r)/2πL) ; §2.3 (G₀ = 20 log(R₁/R₂)).

<!-- RAPPORT -->
- **Pages lues (L1)** : 172–227 (56 pages, chapitres 7 et 8), 261–263 (réponses).
- **Pages vues en image** : ch.7 — 174–188 (15 p.) ; ch.8 — 192–225 et 227 (35 p.) ; réponses 262, 263 ; zooms 200 dpi
  p.186, 187, 188, 224. Non vues en image : 172, 173, 189, 190, 191, 226 (objectifs, ouvertures, lectures en prose).
- **Écarts substantiels avec la référence** : aucune référence textuelle (rédaction propre, similarité ≈ 0,05) ; transcription
  complète. Différences de fond avec bac-info notées en une ligne par chapitre (§ « Écart »).
- **Réponses** : chapitre 7 — **aucune** (p.262 saute de « Chapitre 6 » à « Chapitre 8 ») ; chapitre 8 — ex. 3, 4, 6
  (p.262), 7, 8 (p.263 col. gauche), 10 (p.263, sous un titre « Chapitre 9 » mal placé) ; pas de réponse pour 1, 2, 5, 9, 11.
- **Doutes [?]** : C1 (« T₀/2 » sans radical, V/F 7° et QCM 5° du ch.7), C2 (lectures graphiques ex. 5 ch.7), C3 (fréquence
  de la réponse Δφ = −63,6°, ex. 3 ch.8), C4 (N₀ ≈ (N₁+N₂)/2 dans la réponse de l'ex. 7), C5 (N_b = 15,9 Hz pour 15,9 kHz).
- **Temps passé** : ≈ 1 h 15 (lecture L1, 54 pages en image, rédaction).
