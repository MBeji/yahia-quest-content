# 🔌 Transformateur, secteur et redressement — de la centrale au chargeur

> 💡 « La prise donne 220 V alternatifs ; le téléphone réclame quelques volts continus. Il y a un long chemin entre les deux. »

Dans un chargeur, il y a de quoi **abaisser** la tension, puis de quoi **imposer un seul sens** au courant. (N'en ouvre jamais un : même débranché, il peut garder une tension dangereuse.) Ce chapitre suit ce chemin en huit notions : le transformateur, son rapport, ses intensités, sa puissance, le courant du secteur, ses dangers, puis le redressement par une et par quatre diodes. On suppose connus, pour une tension alternative sinusoïdale, la période, la fréquence N, l'amplitude Um, la valeur efficace U = Um / √2 et, pour un conducteur ohmique, U = R·I et 𝒫 = U·I.

## 🧲 Le transformateur : deux circuits sans fil commun

On branche à la prise un petit boîtier : à sa sortie, on ne trouve plus que 12 V. Entre l'entrée et la sortie, aucun fil ne passe.
Comment la sortie peut-elle alors recevoir une tension ?

::: definition
**Transformateur** — c'est un quadripôle (quatre bornes) formé de deux circuits électriques **isolés l'un de l'autre** : le **primaire** (indice 1), relié à la source, et le **secondaire** (indice 2), relié à l'utilisation. Chacun est une bobine de fil de cuivre isolé, enroulée sur une armature en fer.
Il ne fonctionne qu'en tension **variable** : on l'emploie avec une tension alternative sinusoïdale.
:::

::: figure Les deux bobines partagent la jambe centrale de l'armature mais ne se touchent pas ; à droite, le symbole : deux cercles sécants
<svg viewBox="0 0 340 215"><title>Constitution d'un transformateur abaisseur et son symbole normalisé</title><path d="M40 30 H190 V180 H40 Z M62 52 V158 H100 V52 Z M130 52 V158 H168 V52 Z" fill="#94a3b8" fill-opacity="0.45" fill-rule="evenodd" stroke="#0f172a" stroke-width="1.6"/><path d="M97 58 L133 61" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 63 L133 66" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 68 L133 71" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 73 L133 76" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 78 L133 81" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 83 L133 86" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 88 L133 91" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 93 L133 96" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 98 L133 101" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 103 L133 106" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 58 L14 58" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M133 106 L133 112 L14 112" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M97 122 L133 127" fill="none" stroke="#b91c1c" stroke-width="3.6"/><path d="M97 131 L133 136" fill="none" stroke="#b91c1c" stroke-width="3.6"/><path d="M97 140 L133 145" fill="none" stroke="#b91c1c" stroke-width="3.6"/><path d="M97 149 L133 154" fill="none" stroke="#b91c1c" stroke-width="3.6"/><path d="M133 127 L215 127" fill="none" stroke="#b91c1c" stroke-width="3.6"/><path d="M97 149 L97 171 L215 171" fill="none" stroke="#b91c1c" stroke-width="3.6"/><circle cx="14" cy="58" r="3" fill="#0f172a"/><circle cx="14" cy="112" r="3" fill="#0f172a"/><circle cx="215" cy="127" r="3" fill="#0f172a"/><circle cx="215" cy="171" r="3" fill="#0f172a"/><text x="6" y="205" font-size="11" font-weight="700" fill="#1d4ed8" text-anchor="start">primaire : fil fin, long</text><text x="334" y="205" font-size="11" font-weight="700" fill="#b91c1c" text-anchor="end">secondaire : gros fil</text><text x="115" y="22" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">armature en fer</text><circle cx="266" cy="85" r="20" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="294" cy="85" r="20" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M250 73 H228" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M250 97 H228" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M310 73 H332" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M310 97 H332" fill="none" stroke="#0f172a" stroke-width="1.8"/><text x="280" y="132" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">symbole normalisé</text></svg>
:::

Dans un transformateur qui abaisse la tension, le primaire compte **beaucoup plus de spires**, d'un fil très fin, et le secondaire est fait d'un gros fil.

Primaire alimenté en alternatif, le secondaire donne une tension de **même forme et même fréquence**, mais d'amplitude différente.

::: figure Sur le même écran : les deux sinusoïdes ont la même période, 20 ms ; seule l'amplitude change (valeurs d'illustration)
<svg viewBox="0 0 340 240"><title>Tensions au primaire et au secondaire d'un transformateur abaisseur</title><path d="M42 28 H298.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-dasharray="3 4"/><text x="36" y="32" font-size="11" fill="#0f172a" text-anchor="end">6</text><path d="M42 64 H298.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-dasharray="3 4"/><text x="36" y="68" font-size="11" fill="#0f172a" text-anchor="end">3</text><path d="M42 136 H298.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-dasharray="3 4"/><text x="36" y="140" font-size="11" fill="#0f172a" text-anchor="end">−3</text><path d="M42 172 H298.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-dasharray="3 4"/><text x="36" y="176" font-size="11" fill="#0f172a" text-anchor="end">−6</text><path d="M106.0 97 V103" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M170.0 97 V103" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M234.0 97 V103" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M298.0 97 V103" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="170.0" y="192" font-size="11" fill="#0f172a" text-anchor="middle">20</text><path d="M170.0 175 V180" fill="none" stroke="#0f172a" stroke-width="1"/><text x="298.0" y="192" font-size="11" fill="#0f172a" text-anchor="middle">40</text><path d="M298.0 175 V180" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M42 175 H298.0" fill="none" stroke="#0f172a" stroke-width="1"/><text x="304.0" y="192" font-size="12" font-weight="700" fill="#0f172a" text-anchor="start"></text><text x="106.0" y="192" font-size="11" fill="#0f172a" text-anchor="middle">10</text><text x="234.0" y="192" font-size="11" fill="#0f172a" text-anchor="middle">30</text><path d="M42 100 L312.0 100" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M312.0 100.0 L303.0 104.5 L303.0 95.5 Z" fill="#0f172a"/><path d="M42 175 L42 10" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M42.0 10.0 L46.5 19.0 L37.5 19.0 Z" fill="#0f172a"/><text x="48" y="14" font-size="12" font-weight="700" fill="#0f172a" text-anchor="start">u (V)</text><text x="190" y="208" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">t (ms)</text><path d="M42 100 L46 86 L50 72.4 L54 60 L58 49.1 L62 40.1 L66 33.5 L70 29.4 L74 28 L78 29.4 L82 33.5 L86 40.1 L90 49.1 L94 60 L98 72.4 L102 86 L106 100 L110 114 L114 127.6 L118 140 L122 150.9 L126 159.9 L130 166.5 L134 170.6 L138 172 L142 170.6 L146 166.5 L150 159.9 L154 150.9 L158 140 L162 127.6 L166 114 L170 100 L174 86 L178 72.4 L182 60 L186 49.1 L190 40.1 L194 33.5 L198 29.4 L202 28 L206 29.4 L210 33.5 L214 40.1 L218 49.1 L222 60 L226 72.4 L230 86 L234 100 L238 114 L242 127.6 L246 140 L250 150.9 L254 159.9 L258 166.5 L262 170.6 L266 172 L270 170.6 L274 166.5 L278 159.9 L282 150.9 L286 140 L290 127.6 L294 114 L298 100" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><path d="M42 100 L46 93 L50 86.2 L54 80 L58 74.5 L62 70.1 L66 66.7 L70 64.7 L74 64 L78 64.7 L82 66.7 L86 70.1 L90 74.5 L94 80 L98 86.2 L102 93 L106 100 L110 107 L114 113.8 L118 120 L122 125.5 L126 129.9 L130 133.3 L134 135.3 L138 136 L142 135.3 L146 133.3 L150 129.9 L154 125.5 L158 120 L162 113.8 L166 107 L170 100 L174 93 L178 86.2 L182 80 L186 74.5 L190 70.1 L194 66.7 L198 64.7 L202 64 L206 64.7 L210 66.7 L214 70.1 L218 74.5 L222 80 L226 86.2 L230 93 L234 100 L238 107 L242 113.8 L246 120 L250 125.5 L254 129.9 L258 133.3 L262 135.3 L266 136 L270 135.3 L274 133.3 L278 129.9 L282 125.5 L286 120 L290 113.8 L294 107 L298 100" fill="none" stroke="#b91c1c" stroke-width="2.2" stroke-dasharray="6 3"/><path d="M70 226 H100" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><text x="106" y="230" font-size="11" font-weight="700" fill="#1d4ed8" text-anchor="start">u<tspan font-size="9" dy="3">1</tspan><tspan dy="-3"> (primaire)</tspan></text><path d="M200 226 H230" fill="none" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="6 3"/><text x="236" y="230" font-size="11" font-weight="700" fill="#b91c1c" text-anchor="start">u<tspan font-size="9" dy="3">2</tspan><tspan dy="-3"> (secondaire)</tspan></text></svg>
:::

::: exemple Reconnaître les bobines à l'ohmmètre
Le transformateur est **débranché** : on n'utilise jamais un ohmmètre sur un appareil relié au secteur.
1. Entre les deux bornes d'un côté, on lit 50 Ω : c'est une bobine, ici le primaire, au fil long et fin.
2. Entre les deux bornes de l'autre côté, on lit 2,5 Ω : c'est le secondaire, au gros fil.
3. Entre une borne du primaire et une du secondaire, la résistance est pratiquement infinie : les deux circuits sont bien isolés.
:::

::: piege
**Erreur : brancher un transformateur sur une batterie pour obtenir une tension au secondaire.** En courant continu, rien n'apparaît au secondaire ; le primaire s'échauffe anormalement et peut s'abîmer. Le transformateur est aussi construit pour une fréquence bien déterminée.
:::

::: methode
**Sécurité.** Ne branche jamais le **secondaire** d'un transformateur directement sur le secteur.
:::

::: verifie À toi : primaire sur une pile (valeurs d'illustration)
On relie le primaire d'un transformateur à une pile de 9 V et un voltmètre au secondaire. Que lit-on, une fois le montage établi ?

---

0 V : la pile donne une tension continue, et un transformateur ne transmet rien en continu. (Ne fais pas l'essai : le primaire peut s'abîmer et donner une secousse quand on débranche la pile.)
:::

::: retenir
Primaire et secondaire sont isolés ; le transformateur transmet une tension alternative en gardant sa forme et sa fréquence.
:::

## ⚖️ Le rapport de transformation η

Le manuel propose d'alimenter le primaire avec des tensions de plus en plus grandes, et de mesurer chaque fois la tension au secondaire.
Que reste-t-il constant quand les deux tensions changent ?

::: definition
**Rapport de transformation** — le quotient de la tension efficace au secondaire par la tension efficace au primaire est constant :
η = U₂ / U₁
Si η < 1, le transformateur est **abaisseur** ; si η > 1, il est **élévateur**.
:::

Ce rapport vaut aussi pour les amplitudes : U₂m / U₁m = η. Le transformateur est **réversible** : si l'on échange les rôles des deux bobines, le nouveau rapport est η′ = 1 / η.

::: exemple Un transformateur 220 V / 12 V
Les nombres inscrits donnent les tensions efficaces nominales : 220 V au primaire, 12 V au secondaire.
1. η = 12 / 220 ≈ 0,0545 ; η < 1, c'est un abaisseur.
2. Sous 8,0 V au primaire (GBF à 50 Hz), U₂ = η × U₁ = 0,0545 × 8,0 ≈ 0,44 V, soit environ 440 mV.
3. Ordre de grandeur : la tension a bien été divisée par environ 18.
:::

::: propriete
**Tensions nominales.** Retourner un transformateur ne permet pas de dépasser la tension prévue pour chaque bobine : la bobine « 12 V » ne doit pas recevoir plus de 12 V.
:::

::: piege
**Erreur : calculer η = U₁ / U₂.** Le rapport est toujours **secondaire sur primaire**. Un abaisseur doit donner un η plus petit que 1 : si tu trouves 18, tu as inversé le quotient.
:::

::: verifie À toi : retourner le transformateur
Le même transformateur 220 V / 12 V est alimenté par son bobinage « 12 V », sous 3,0 V efficaces. Quelle tension obtient-on à l'autre bobinage ?

---

η′ = 220 / 12 ≈ 18,3. U = 18,3 × 3,0 = 55 V : une tension déjà dangereuse.
:::

::: retenir
η = U₂ / U₁ ; abaisseur si η < 1, élévateur si η > 1 ; retourné, le transformateur a le rapport 1 / η.
:::

## 🔋 À vide et en charge : les intensités

Un transformateur reste branché au secteur, secondaire non relié. Puis on allume la lampe au secondaire.
Le courant au primaire est-il le même dans les deux cas ?

::: definition
**À vide** : le secondaire est en circuit ouvert ; l'intensité au primaire est alors pratiquement nulle.
**En charge** : le secondaire alimente un récepteur.
À vide, la tension U₂ est bien présente au secondaire, mais aucun courant I₂ ne circule.
En charge sur un conducteur ohmique, les intensités efficaces sont en rapport **inverse** des tensions :
I₂ / I₁ = U₁ / U₂ = 1 / η
:::

::: figure L'interrupteur K₂ met le secondaire en charge : la lampe L et le rhéostat Rh reçoivent le courant I₂ mesuré par A₂
<svg viewBox="0 0 340 200"><title>Transformateur alimentant une lampe et un rhéostat au secondaire</title><path d="M40 55 H62" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M88 55 H100" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M128 55 H137" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M40 55 V95" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M40 125 V165 H137" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="110" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M32 110 Q36 102 40 110 T48 110" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="62" cy="55" r="3" fill="#0f172a"/><circle cx="88" cy="55" r="3" fill="#0f172a"/><path d="M62 55 L85 43" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="114" cy="55" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="114" y="59" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">A<tspan font-size="9" dy="3">1</tspan></text><text x="75" y="34" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">K<tspan font-size="9" dy="3">1</tspan></text><circle cx="153" cy="110" r="26" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="187" cy="110" r="26" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M137 55 V89.5" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M137 165 V130.5" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M203 55 V89.5" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M203 165 V130.5" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M203 55 H214" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="214" cy="55" r="3" fill="#0f172a"/><circle cx="238" cy="55" r="3" fill="#0f172a"/><path d="M214 55 L236 43" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M238 55 H250" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="263" cy="55" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="263" y="59" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">A<tspan font-size="9" dy="3">2</tspan></text><path d="M276 55 H305 V88" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="305" cy="101" r="13" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M296 92 L314 110" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M314 92 L296 110" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M305 114 V128" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M298 128 h14 v26 h-14 Z" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M286 156 L322 128" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M322.0 128.0 L317.7 137.1 L312.1 130.0 Z" fill="#0f172a"/><path d="M305 154 V165 H203" fill="none" stroke="#0f172a" stroke-width="1.8"/><text x="226" y="34" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">K<tspan font-size="9" dy="3">2</tspan></text><text x="327" y="104" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">L</text><text x="280" y="148" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">Rh</text><text x="90" y="190" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">primaire</text><text x="255" y="190" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">secondaire</text></svg>
:::

Un élévateur de tension est donc un **abaisseur d'intensité**, et inversement. La loi est légèrement faussée (quelques pour cent) par la résistance des bobinages.

::: exemple Que demande le primaire ? (valeurs d'illustration)
Transformateur 220 V / 12 V ; au secondaire, un résistor R = 6,0 Ω ; pertes négligées.
1. I₂ = U₂ / R = 12 / 6,0 = 2,0 A.
2. η = 12 / 220, et I₁ = η × I₂ = (12 / 220) × 2,0 ≈ 0,11 A.
3. Le primaire reçoit donc une intensité bien plus petite que le secondaire, ce qui explique son fil fin.
:::

::: piege
**Erreur : écrire I₂ / I₁ = η.** Le rapport des intensités est l'**inverse** de celui des tensions.
:::

::: verifie À toi : relever le courant primaire (valeurs d'illustration)
Un abaisseur a η = 0,10. Au secondaire, en charge sur un résistor, on mesure I₂ = 1,5 A. Que vaut I₁ ?

---

I₁ = η × I₂ = 0,10 × 1,5 = 0,15 A (pertes négligées).
:::

::: retenir
À vide, I₁ ≈ 0 ; en charge sur un résistor, I₂ / I₁ = 1 / η.
:::

## ⚡ La puissance traverse le transformateur

Un élévateur donne une tension bien plus grande que celle qu'il reçoit.
Donne-t-il pour autant plus de puissance ?

::: definition
**Puissance et rendement** — sur une charge ohmique, le primaire reçoit 𝒫₁ = U₁·I₁ et le secondaire fournit 𝒫₂ = U₂·I₂. Le transformateur transmet la puissance avec un excellent rendement :
𝒫₁ ≈ 𝒫₂
Le **rendement** est ρ = 𝒫₂ / 𝒫₁, rarement inférieur à 0,9.
:::

Les pertes viennent de l'effet Joule dans le cuivre des bobines et de l'échauffement de l'armature ; 𝒫₂ est donc toujours un peu inférieure à 𝒫₁. Le rendement est d'autant plus proche de 1 que le transformateur est puissant, donc gros. La puissance transmise ne peut pas dépasser celle pour laquelle il est construit.

Le produit U·I ne mesure la puissance réellement consommée que pour une charge purement ohmique ; sinon 𝒫 = k·U·I, avec k < 1. C'est pourquoi on écrit U·I en **volt-ampères (VA)** et 𝒫 en **watts (W)**.

::: exemple Mesurer un rendement (valeurs d'illustration)
On relève, sur charge ohmique, U₁ = 220 V, I₁ = 0,25 A, U₂ = 24 V, I₂ = 2,1 A.
1. 𝒫₁ = 220 × 0,25 = 55 W.
2. 𝒫₂ = 24 × 2,1 = 50,4 W.
3. ρ = 50,4 / 55 ≈ 0,92 : la différence, 4,6 W, est perdue en chaleur.
:::

::: piege
**Erreur : croire qu'un élévateur multiplie la puissance.** Il augmente la tension et, dans la même proportion, diminue l'intensité : la puissance reste à peu près la même.
:::

::: verifie À toi : la limite d'une plaque (valeurs d'illustration)
Un transformateur marqué « 220V/12V * 10W » alimente un résistor sous 12 V. Quelle intensité maximale peut-on tirer du secondaire ?

---

I = 𝒫 / U = 10 / 12 ≈ 0,83 A.
:::

::: retenir
𝒫₁ ≈ 𝒫₂ et ρ = 𝒫₂ / 𝒫₁ ≤ 1 : un transformateur ne crée pas de puissance.
:::

## 🏭 Le courant du secteur et son voyage

Un transformateur relié à la prise envoie son secondaire sur un oscilloscope : la trace est une sinusoïde dont un motif dure 0,02 s.
Qu'est-ce qui arrive dans nos maisons ?

::: definition
**La tension du secteur** est une tension alternative sinusoïdale de fréquence **50 Hz** (T = 0,02 s). Sa valeur efficace est de l'ordre de **220 V** ; elle varie un peu selon l'heure. Les installations industrielles utilisent souvent 380 V.
:::

Les alternateurs des centrales produisent 50 Hz sous 20 kV efficaces. On **élève** la tension à 225 kV ou 400 kV pour réduire le plus possible les pertes dans les lignes de transport, puis on l'**abaisse** par étapes, jusqu'à 220 V.

::: figure Entre deux niveaux de tension, il y a toujours un transformateur
<svg viewBox="0 0 340 246"><title>Du réseau de la centrale à la prise : un transformateur entre deux niveaux de tension</title><path d="M70 8 h200 v26 h-200 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><text x="170.0" y="25" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">centrale : alternateur, 20 kV</text><path d="M100 34 L100 76" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M100.0 76.0 L95.5 67.0 L104.5 67.0 Z" fill="#0f6e56"/><circle cx="100" cy="48" r="0.1" fill="none" stroke="#94a3b8" stroke-width="0"/><text x="118" y="59" font-size="11" font-weight="700" fill="#0f6e56" text-anchor="start">transformateur élévateur</text><path d="M70 76 h200 v26 h-200 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><text x="170.0" y="93" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">transport : 225 ou 400 kV</text><path d="M100 102 L100 144" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M100.0 144.0 L95.5 135.0 L104.5 135.0 Z" fill="#0f6e56"/><circle cx="100" cy="116" r="0.1" fill="none" stroke="#94a3b8" stroke-width="0"/><text x="118" y="127" font-size="11" font-weight="700" fill="#0f6e56" text-anchor="start">transformateur abaisseur</text><path d="M70 144 h200 v26 h-200 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><text x="170.0" y="161" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">distribution : 20 kV</text><path d="M100 170 L100 212" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M100.0 212.0 L95.5 203.0 L104.5 203.0 Z" fill="#0f6e56"/><circle cx="100" cy="184" r="0.1" fill="none" stroke="#94a3b8" stroke-width="0"/><text x="118" y="195" font-size="11" font-weight="700" fill="#0f6e56" text-anchor="start">transformateur abaisseur</text><path d="M70 212 h200 v26 h-200 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><text x="170.0" y="229" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">habitations : 220 V</text></svg>
:::

::: exemple L'amplitude à la prise
Le professeur relève U = 218 V à une prise, avec un voltmètre à cordons de sécurité (mesure à ne pas refaire toi-même).
1. La tension est sinusoïdale : Um = U × √2.
2. Um = 218 × 1,414 ≈ 308 V.
3. La prise monte donc, à chaque alternance, à environ 308 V en valeur absolue.
:::

::: piege
**Erreur : croire que la prise donne une tension constante de 220 V.** Elle est alternative : 220 V est la valeur efficace, et la tension change de sens 100 fois par seconde.
:::

::: verifie À toi : le premier transformateur du réseau
Un transformateur reçoit 20 kV au primaire et délivre 225 kV au secondaire. Que vaut η ? Est-il élévateur ?

---

η = 225 / 20 ≈ 11 ; η > 1 : c'est un élévateur.
:::

::: retenir
Secteur : sinusoïdal, 50 Hz, 220 V efficaces ; on élève la tension pour la transporter, puis on l'abaisse.
:::

## 🛡️ Prise, dangers et protection

Le professeur pose la pointe d'un tournevis-testeur dans un trou d'une prise, puis dans l'autre : la lampe témoin s'allume d'un côté, pas de l'autre.
Pourquoi les deux bornes ne sont-elles pas équivalentes ? (Démonstration du manuel, réservée au professeur : ne la refais jamais toi-même.)

::: definition
**La prise** a deux bornes femelles et une borne mâle. La borne A est la **phase** (fil noir, rouge ou autre), la borne B est le **neutre** (bleu). La broche mâle est la **terre** (jaune, ou jaune et vert), reliée à une barre métallique enfoncée dans le sol.
La tension du secteur est disponible entre la phase et le neutre : environ 220 V. Entre la phase et la terre, on lit presque la même chose ; entre le neutre et la terre, **zéro**, car le neutre est aussi relié à la terre au poste.
:::

**Électrocution.** Le corps est conducteur, surtout humide. Quelques dizaines de mA peuvent suffire à tuer (100 mA au maximum, selon le manuel), et un courant plus fort est encore plus dangereux. Les tensions dites sans danger ne dépassent pas 50 V, et seulement 25 V si le corps est humide : 220 V est très au-dessus. On est en danger en touchant à la fois la phase et le neutre (ou la terre), mais aussi la **phase seule** : le courant passe de la main aux pieds et se referme par le sol. Un oiseau posé sur un seul fil ne ferme aucun circuit ; une personne ne peut pas l'imiter, car elle touche presque toujours le sol, un mur ou un autre objet conducteur.

**Ne touche jamais une borne, même celle du neutre.** Rien n'indique à coup sûr où est la phase : les fils peuvent avoir été inversés, et un neutre coupé peut se trouver sous tension.

::: figure Une main sur la phase, les pieds au sol : le courant traverse le corps et revient au neutre par la terre
<svg viewBox="0 0 340 232"><title>Électrocution par contact avec la phase seule : le circuit se ferme par le sol</title><path d="M20 40 H320" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><path d="M20 70 H320" fill="none" stroke="#b91c1c" stroke-width="2.4"/><text x="310" y="32" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="end">neutre</text><text x="310" y="86" font-size="12" font-weight="700" fill="#b91c1c" text-anchor="end">phase</text><path d="M45 40 V62 A8 8 0 0 1 45 78 V168" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><path d="M45 168 V176" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M33 176 H57" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M37 181 H53" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M41 186 H49" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="45" cy="40" r="3" fill="#1d4ed8"/><path d="M70 190 H320" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M80 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M98 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M116 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M134 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M152 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M170 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M188 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M206 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M224 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M242 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M260 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M278 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M296 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M314 190 l-8 9" fill="none" stroke="#94a3b8" stroke-width="1.2"/><circle cx="220" cy="103" r="10" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M220 113 V150" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M220 150 L205 190" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M220 150 L235 190" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M220 122 L246 100 L250 70" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M220 122 L198 142" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="250" cy="70" r="3" fill="#b91c1c"/><path d="M264 98 L264 155" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M264.0 155.0 L259.5 146.0 L268.5 146.0 Z" fill="#0f6e56"/><text x="276" y="130" font-size="11" font-weight="700" fill="#0f6e56" text-anchor="start">courant</text><path d="M186 208 L100 208" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M100.0 208.0 L109.0 203.5 L109.0 212.5 Z" fill="#0f6e56"/><text x="143" y="224" font-size="11" font-weight="700" fill="#0f6e56" text-anchor="middle">retour par le sol</text></svg>
:::

**Incendie.** Un court-circuit (contact direct phase–neutre), un contact phase–terre ou une intensité excessive (plusieurs appareils de puissance sur une même prise) échauffent les conducteurs et font des étincelles.

**Se protéger.** Conducteurs isolés et assez gros, prises à caches, et :

| Protection | Ce qu'elle surveille |
| ---------- | -------------------- |
| fusible ou coupe-circuit | les courts-circuits, sur chaque prise ou groupe |
| disjoncteur | les surcharges ; c'est l'interrupteur général |
| disjoncteur différentiel + prise de terre | un courant de fuite vers la terre |

La **masse** d'un appareil est sa carcasse métallique ; le troisième fil du cordon la relie à la terre, si bien qu'elle ne peut pas rester à une tension par rapport au sol. Le différentiel compare les intensités dans les deux conducteurs : s'il en manque une partie (partie vers la terre), il coupe. Sa **sensibilité** est la plus petite différence qui déclenche la coupure ; elle ne doit pas dépasser 30 mA.

::: figure Un fil dénudé touche la carcasse en P : le fil de terre évacue le courant de fuite et le différentiel coupe
<svg viewBox="0 0 340 195"><title>Fuite à la carcasse : le courant part à la terre et le disjoncteur différentiel coupe</title><path d="M12 50 H60" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M12 100 H60" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><text x="12" y="42" font-size="12" font-weight="700" fill="#b91c1c" text-anchor="start">phase</text><text x="12" y="118" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="start">neutre</text><path d="M60 32 H122 V118 H60 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><text x="91" y="72" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">différentiel</text><text x="91" y="88" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">30 mA</text><path d="M122 50 H146" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M146 43 h30 v14 h-30 Z" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M146 50 H176" fill="none" stroke="#b91c1c" stroke-width="1.4"/><path d="M176 50 H230" fill="none" stroke="#b91c1c" stroke-width="2.4"/><text x="161" y="34" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">fusible</text><path d="M122 100 H250" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><path d="M230 30 H310 V140 H230 Z" fill="none" stroke="#0f172a" stroke-width="2.2"/><text x="270" y="22" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">carcasse métallique</text><path d="M230 50 H310" fill="none" stroke="#b91c1c" stroke-width="2.4"/><circle cx="310" cy="50" r="3" fill="#b91c1c"/><text x="322" y="55" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">P</text><path d="M250 82 h24 v36 h-24 Z" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M262 50 V82" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M250 100 H262" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><path d="M300 140 V170" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M300 170 V178" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M288 178 H312" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M292 183 H308" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M296 188 H304" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M318 142 L318 180" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M318.0 180.0 L313.5 171.0 L322.5 171.0 Z" fill="#0f6e56"/><text x="288" y="164" font-size="11" font-weight="700" fill="#0f6e56" text-anchor="end">fil de terre</text></svg>
:::

::: exemple Le différentiel doit-il couper ? (valeurs d'illustration)
Différentiel 30 mA. La phase porte 2,040 A, le neutre ramène 2,000 A.
1. Différence : 2,040 − 2,000 = 0,040 A = 40 mA.
2. 40 mA > 30 mA : une partie du courant s'échappe vers la terre.
3. Le différentiel coupe.
:::

::: piege
**Erreur : croire que le disjoncteur ordinaire protège les personnes.** Il coupe en cas de surcharge, à des intensités bien plus grandes que celles qui peuvent tuer. Le différentiel, avec la prise de terre, réduit le risque en cas de fuite vers la terre, sans le supprimer. Si l'on touche à la fois la phase et le neutre, le courant peut revenir presque entier par le neutre, et le différentiel peut ne pas couper.
:::

::: methode
**À éviter.** Toucher un appareil branché avec les mains mouillées, le dépanner sans le débrancher, laisser des fils dénudés à portée des enfants, poser une barre de fer près d'une ligne extérieure, laisser traîner un câble branché sur un carrelage mouillé.
Un interrupteur ouvert ne suffit pas : l'appareil peut garder une borne reliée à la phase. Avant toute intervention sur l'installation, on ouvre le disjoncteur général, et c'est le travail d'un adulte compétent. Si quelqu'un reste accroché à un fil, ne le touche pas : coupe d'abord le courant, puis appelle les secours.
:::

::: verifie À toi : une fuite faible (valeurs d'illustration)
Un différentiel de 30 mA mesure 1,512 A dans la phase et 1,500 A dans le neutre. Coupe-t-il ?

---

Non : la différence est de 12 mA, inférieure à 30 mA. La fuite existe pourtant : l'installation est à faire réparer.
:::

::: retenir
La phase seule peut électrocuter ; fusible et disjoncteur protègent l'installation ; terre et différentiel (≤ 30 mA) protègent les personnes d'une fuite vers la terre, pas d'un contact phase–neutre.
:::

## ➡️ Une diode : le redressement monoalternance

On place dans un circuit, en série, une LED et un résistor alimentés par un GBF réglé à 1 Hz.
La LED reste-t-elle allumée tout le temps ?

::: definition
**Redressement monoalternance** — une diode insérée en série dans un circuit soumis à une tension alternative bloque le courant durant **une alternance sur deux**. Le courant est périodique, ne circule que dans un seul sens : c'est un courant **redressé monoalternance**.
:::

::: figure La diode laisse passer une alternance et bloque l'autre : aux bornes de R, une arche, puis zéro
<svg viewBox="0 0 340 380"><title>Montage à une diode et tension aux bornes de R : seules les alternances positives restent</title><path d="M50 40 H250 V98 M250 142 V180 H50 V126 M50 96 V40" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="50" cy="111" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M42 111 Q46 103 50 111 T58 111" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M142.0 48.0 L142.0 32.0 L158.0 40.0 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M158.0 48.0 L158.0 32.0" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M242 98 h16 v44 h-16 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="150" y="22" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">diode</text><text x="272" y="124" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">R</text><text x="20" y="148" font-size="11" font-weight="700" fill="#0f172a" text-anchor="start">GBF</text><path d="M192 40 L222 40" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M222.0 40.0 L213.0 44.5 L213.0 35.5 Z" fill="#0f6e56"/><text x="210" y="32" font-size="12" font-weight="700" fill="#0f6e56" text-anchor="middle">i</text><path d="M50 290 L312.0 290" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M312.0 290.0 L303.0 294.5 L303.0 285.5 Z" fill="#0f172a"/><path d="M50 348 L50 228" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M50.0 228.0 L54.5 237.0 L45.5 237.0 Z" fill="#0f172a"/><text x="58" y="232" font-size="12" font-weight="700" fill="#0f172a" text-anchor="start">u (V)</text><text x="312.0" y="308" font-size="12" font-weight="700" fill="#0f172a" text-anchor="end">t</text><path d="M50 290 L53.9 281.8 L57.8 273.9 L61.6 266.7 L65.5 260.3 L69.4 255.1 L73.2 251.2 L77.1 248.8 L81 248 L84.9 248.8 L88.8 251.2 L92.6 255.1 L96.5 260.3 L100.4 266.7 L104.2 273.9 L108.1 281.8 L112 290 L115.9 298.2 L119.8 306.1 L123.6 313.3 L127.5 319.7 L131.4 324.9 L135.2 328.8 L139.1 331.2 L143 332 L146.9 331.2 L150.8 328.8 L154.6 324.9 L158.5 319.7 L162.4 313.3 L166.2 306.1 L170.1 298.2 L174 290 L177.9 281.8 L181.8 273.9 L185.6 266.7 L189.5 260.3 L193.4 255.1 L197.2 251.2 L201.1 248.8 L205 248 L208.9 248.8 L212.8 251.2 L216.6 255.1 L220.5 260.3 L224.4 266.7 L228.2 273.9 L232.1 281.8 L236 290 L239.9 298.2 L243.8 306.1 L247.6 313.3 L251.5 319.7 L255.4 324.9 L259.2 328.8 L263.1 331.2 L267 332 L270.9 331.2 L274.8 328.8 L278.6 324.9 L282.5 319.7 L286.4 313.3 L290.2 306.1 L294.1 298.2 L298 290" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="5 3"/><path d="M50 290 L53.9 281.8 L57.8 273.9 L61.6 266.7 L65.5 260.3 L69.4 255.1 L73.2 251.2 L77.1 248.8 L81 248 L84.9 248.8 L88.8 251.2 L92.6 255.1 L96.5 260.3 L100.4 266.7 L104.2 273.9 L108.1 281.8 L112 290 L115.9 290 L119.8 290 L123.6 290 L127.5 290 L131.4 290 L135.2 290 L139.1 290 L143 290 L146.9 290 L150.8 290 L154.6 290 L158.5 290 L162.4 290 L166.2 290 L170.1 290 L174 290 L177.9 281.8 L181.8 273.9 L185.6 266.7 L189.5 260.3 L193.4 255.1 L197.2 251.2 L201.1 248.8 L205 248 L208.9 248.8 L212.8 251.2 L216.6 255.1 L220.5 260.3 L224.4 266.7 L228.2 273.9 L232.1 281.8 L236 290 L239.9 290 L243.8 290 L247.6 290 L251.5 290 L255.4 290 L259.2 290 L263.1 290 L267 290 L270.9 290 L274.8 290 L278.6 290 L282.5 290 L286.4 290 L290.2 290 L294.1 290 L298 290" fill="none" stroke="#b91c1c" stroke-width="2.8"/><path d="M50 366 H76" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-dasharray="5 3"/><text x="82" y="370" font-size="11" font-weight="700" fill="#0f172a" text-anchor="start">entrée u</text><path d="M176 366 H202" fill="none" stroke="#b91c1c" stroke-width="2.8"/><text x="208" y="370" font-size="11" font-weight="700" fill="#b91c1c" text-anchor="start">aux bornes de R</text></svg>
:::

Le courant obtenu n'est pas continu : il est fortement **ondulé**. La diode utilisée ainsi s'appelle un **redresseur**. Une LED supporte seulement quelques dizaines de mA ; les diodes de redressement en supportent bien davantage, jusqu'à plusieurs centaines d'ampères dans l'industrie.

::: exemple Les durées sur l'écran (valeurs d'illustration)
Une tension sinusoïdale de fréquence N = 40 Hz alimente la diode et R.
1. Période : T = 1 / 40 = 0,025 s = 25 ms.
2. Le courant passe pendant une alternance : 12,5 ms.
3. Il est nul pendant l'autre alternance : 12,5 ms. Le motif se répète 40 fois par seconde.
:::

::: piege
**Erreur : dire que la diode « transforme l'alternatif en continu ».** Elle ne fait que supprimer une alternance : la tension reste variable et s'annule à chaque période.
:::

::: verifie À toi : retourner la diode
Que voit-on aux bornes de R si l'on retourne la diode, sans rien changer d'autre ?

---

La diode laisse passer l'alternance qu'elle bloquait : on voit uniquement les alternances négatives, séparées par des paliers à zéro.
:::

::: retenir
Une diode en série : une alternance passe, l'autre est bloquée ; courant de sens constant mais ondulé.
:::

## 🔁 Le pont de Graëtz : redresser les deux alternances

Avec une seule diode, la moitié du temps se perd.
Peut-on faire passer le courant dans le même sens pendant les deux alternances ?

::: definition
**Redressement double alternance** — quatre diodes montées en **pont** permettent de redresser les deux alternances d'une tension alternative : le courant dans R garde toujours le même sens. Les bornes A et B reçoivent la tension alternative ; les bornes P (+) et N (−) donnent la sortie.
:::

::: figure Pont de Graëtz : quand V_A > V_B, le courant passe par D₁, puis R de P vers N, puis D₂ (diodes colorées)
<svg viewBox="0 0 340 240"><title>Pont de Graëtz à quatre diodes : entrées A et B, sorties P et N</title><path d="M150 40 H290 V98" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M150 210 H290 V142" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M282 98 h16 v44 h-16 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="312" y="124" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">R</text><path d="M150 40 V210" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M220 40 V210" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M158.0 86.0 L142.0 86.0 L150.0 70.0 Z" fill="#ffffff" stroke="#0f6e56" stroke-width="1.8"/><path d="M158.0 70.0 L142.0 70.0" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M158.0 180.0 L142.0 180.0 L150.0 164.0 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M158.0 164.0 L142.0 164.0" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M228.0 86.0 L212.0 86.0 L220.0 70.0 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M228.0 70.0 L212.0 70.0" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M228.0 180.0 L212.0 180.0 L220.0 164.0 Z" fill="#ffffff" stroke="#0f6e56" stroke-width="1.8"/><path d="M228.0 164.0 L212.0 164.0" fill="none" stroke="#0f6e56" stroke-width="2.4"/><circle cx="150" cy="40" r="3" fill="#0f172a"/><circle cx="220" cy="40" r="3" fill="#0f172a"/><circle cx="150" cy="210" r="3" fill="#0f172a"/><circle cx="220" cy="210" r="3" fill="#0f172a"/><circle cx="150" cy="105" r="3" fill="#0f172a"/><circle cx="220" cy="145" r="3" fill="#0f172a"/><path d="M50 105 H150" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M50 145 H142" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M142 145 A8 8 0 0 1 158 145" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M158 145 H220" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M50 105 V110 M50 140 V145" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="50" cy="125" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M42 125 Q46 117 50 125 T58 125" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="138" y="99" font-size="12" font-weight="700" fill="#0f172a" text-anchor="end">A</text><text x="232" y="149" font-size="12" font-weight="700" fill="#0f172a" text-anchor="start">B</text><text x="185" y="30" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">P</text><text x="185" y="230" font-size="12" font-weight="700" fill="#0f172a" text-anchor="middle">N</text><text x="134" y="82" font-size="12" font-weight="700" fill="#0f172a" text-anchor="end">D<tspan font-size="9" dy="3">1</tspan></text><text x="236" y="82" font-size="12" font-weight="700" fill="#0f172a" text-anchor="start">D<tspan font-size="9" dy="3">3</tspan></text><text x="236" y="176" font-size="12" font-weight="700" fill="#0f172a" text-anchor="start">D<tspan font-size="9" dy="3">2</tspan></text><text x="134" y="176" font-size="12" font-weight="700" fill="#0f172a" text-anchor="end">D<tspan font-size="9" dy="3">4</tspan></text><path d="M268 62 L268 92" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M268.0 92.0 L263.5 83.0 L272.5 83.0 Z" fill="#0f6e56"/><text x="258" y="80" font-size="12" font-weight="700" fill="#0f6e56" text-anchor="end">i</text><text x="16" y="180" font-size="11" font-weight="700" fill="#0f172a" text-anchor="start">GBF</text></svg>
:::

| Situation | Chemin du courant |
| --------- | ----------------- |
| V_A > V_B | A, D₁, P, R, N, D₂, B |
| V_B > V_A | B, D₃, P, R, N, D₄, A |

Dans les deux cas, le courant va **de P vers N** dans R. Le GBF suivi du pont se comporte comme un générateur dont le pôle (+) est en P. Dans le commerce, le pont est un boîtier à deux entrées « ~ » et deux sorties « + » et « − ».

::: figure Les deux alternances sont redressées : les arches se suivent sans palier nul (entrée de 50 Hz, valeurs d'illustration)
<svg viewBox="0 0 340 115"><title>Tension redressée double alternance : une arche toutes les 10 ms pour une entrée de 50 Hz</title><path d="M50 90 L312.0 90" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M312.0 90.0 L303.0 94.5 L303.0 85.5 Z" fill="#0f172a"/><path d="M50 100 L50 16" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M50.0 16.0 L54.5 25.0 L45.5 25.0 Z" fill="#0f172a"/><text x="58" y="20" font-size="12" font-weight="700" fill="#0f172a" text-anchor="start">u<tspan font-size="9" dy="3">R</tspan><tspan dy="-3"> (V)</tspan></text><text x="312.0" y="108" font-size="11" font-weight="700" fill="#0f172a" text-anchor="end">t (ms)</text><path d="M50 90 L52.1 84.3 L54.1 78.6 L56.2 73 L58.3 67.6 L60.3 62.5 L62.4 57.7 L64.5 53.2 L66.5 49.1 L68.6 45.5 L70.7 42.4 L72.7 39.8 L74.8 37.7 L76.9 36.2 L78.9 35.3 L81 35 L83.1 35.3 L85.1 36.2 L87.2 37.7 L89.3 39.8 L91.3 42.4 L93.4 45.5 L95.5 49.1 L97.5 53.2 L99.6 57.7 L101.7 62.5 L103.7 67.6 L105.8 73 L107.9 78.6 L109.9 84.3 L112 90 L114.1 84.3 L116.1 78.6 L118.2 73 L120.3 67.6 L122.3 62.5 L124.4 57.7 L126.5 53.2 L128.5 49.1 L130.6 45.5 L132.7 42.4 L134.7 39.8 L136.8 37.7 L138.9 36.2 L140.9 35.3 L143 35 L145.1 35.3 L147.1 36.2 L149.2 37.7 L151.3 39.8 L153.3 42.4 L155.4 45.5 L157.5 49.1 L159.5 53.2 L161.6 57.7 L163.7 62.5 L165.7 67.6 L167.8 73 L169.9 78.6 L171.9 84.3 L174 90 L176.1 84.3 L178.1 78.6 L180.2 73 L182.3 67.6 L184.3 62.5 L186.4 57.7 L188.5 53.2 L190.5 49.1 L192.6 45.5 L194.7 42.4 L196.7 39.8 L198.8 37.7 L200.9 36.2 L202.9 35.3 L205 35 L207.1 35.3 L209.1 36.2 L211.2 37.7 L213.3 39.8 L215.3 42.4 L217.4 45.5 L219.5 49.1 L221.5 53.2 L223.6 57.7 L225.7 62.5 L227.7 67.6 L229.8 73 L231.9 78.6 L233.9 84.3 L236 90 L238.1 84.3 L240.1 78.6 L242.2 73 L244.3 67.6 L246.3 62.5 L248.4 57.7 L250.5 53.2 L252.5 49.1 L254.6 45.5 L256.7 42.4 L258.7 39.8 L260.8 37.7 L262.9 36.2 L264.9 35.3 L267 35 L269.1 35.3 L271.1 36.2 L273.2 37.7 L275.3 39.8 L277.3 42.4 L279.4 45.5 L281.5 49.1 L283.5 53.2 L285.6 57.7 L287.7 62.5 L289.7 67.6 L291.8 73 L293.9 78.6 L295.9 84.3 L298 90" fill="none" stroke="#b91c1c" stroke-width="2.8"/><text x="112.0" y="108" font-size="11" fill="#0f172a" text-anchor="middle">10</text><path d="M112.0 90 v4" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="174.0" y="108" font-size="11" fill="#0f172a" text-anchor="middle">20</text><path d="M174.0 90 v4" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="236.0" y="108" font-size="11" fill="#0f172a" text-anchor="middle">30</text><path d="M236.0 90 v4" fill="none" stroke="#0f172a" stroke-width="1.2"/></svg>
:::

Un **adaptateur** associe un transformateur, qui abaisse la tension, et un pont, qui la redresse. La sortie du pont reste ondulée, alors qu'un adaptateur du commerce donne une trace presque plate : il faut pour cela un composant de plus, un condensateur, qui n'est pas étudié ici. Pour charger une batterie ou alimenter un bac à électrolyse, un courant de **sens constant** suffit, sans qu'il soit parfaitement continu. C'est pourquoi l'alternateur d'une voiture est muni d'un redresseur.

::: exemple Suivre le courant à 2 Hz (valeurs d'illustration)
Un GBF de 2 Hz alimente un pont fait de quatre LED.
1. Période d'entrée : T = 0,50 s ; une alternance dure 0,25 s.
2. Pendant la première, D₁ et D₂ s'allument ; pendant la suivante, D₃ et D₄.
3. Dans R, le courant va toujours de P vers N.
:::

::: piege
**Erreur : croire qu'un pont change le sens du courant dans R à chaque alternance.** Ce sont les diodes qui changent ; le sens dans R reste le même.
:::

::: verifie À toi : compter les arches (valeurs d'illustration)
Un pont reçoit une tension sinusoïdale de fréquence 2 Hz. Combien d'arches de courant traversent R en une seconde ?

---

Une arche par alternance, donc deux par période : 2 × 2 = 4 arches.
:::

::: retenir
Pont de quatre diodes : deux diodes conduisent à chaque alternance, et le courant garde le même sens dans R.
:::

> 🏆 Tu sais désormais abaisser une tension, lire la plaque d'un transformateur, te méfier de la phase et redresser un courant.
