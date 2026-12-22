# 🧭 Le champ magnétique

> 💡 «Ton téléphone affiche un cap sans satellite ni fil : il mesure une grandeur présente partout autour de toi, invisible, et pourtant fléchée.»

Le chapitre précédent a montré **qui** exerce une action magnétique. Celui-ci dit **comment la décrire** en chaque point, avec un vecteur, puis l'applique à la Terre et à la boussole. Prérequis : les pôles d'un aimant, la somme de deux vecteurs, le théorème de Pythagore et les rapports sin, cos, tan dans un triangle rectangle.

## 🧲 Mettre en évidence un champ magnétique

Une bobine est posée sur la table, une aiguille aimantée à côté d'elle. On ferme le circuit : l'aiguille pivote, sans que rien ne la touche.
Qu'est-ce qui a changé à l'endroit où se trouve l'aiguille ?

::: definition
**Champ magnétique** — Une région de l'espace est le siège d'un **champ magnétique** si une aiguille aimantée y est soumise à des forces magnétiques. Les **sources** d'un champ magnétique sont les **aimants** et les **courants électriques**.
:::

L'aiguille sert de **détecteur** : on note son orientation sans la source, puis avec la source.

::: exemple Le courant de la bobine crée-t-il un champ ?

1. Circuit ouvert, on repère la direction de repos de l'aiguille : c'est la référence.
2. Circuit fermé, l'aiguille prend une autre direction : une force magnétique nouvelle agit sur elle.
3. Circuit rouvert, elle revient à sa référence : la seule chose qui avait changé est le courant.
4. Conclusion : le **courant** de la bobine crée un champ magnétique à l'endroit de l'aiguille.

:::

::: piege
**Erreur : « l'aiguille n'a pas bougé, donc il n'y a aucune source ».** Cela tente parce que le mouvement est le signe visible. Mais une source dont le champ, au niveau de l'aiguille, a la même direction et le même sens que celui qui l'oriente déjà ne la fait pas tourner. On change la position ou l'orientation de la source avant de conclure.
:::

::: verifie À toi : le bon coupable
Une aiguille s'est écartée de sa direction de repos près d'un bureau où sont posés un casque audio et une règle en plastique. Comment trouver le responsable ?

---

On éloigne les objets un par un : celui dont le départ laisse l'aiguille revenir à sa direction de repos est la source. Un casque contient des aimants ; la règle en plastique n'est ni un aimant ni parcourue par un courant.
:::

::: retenir
Une aiguille aimantée qui subit une action magnétique révèle un champ magnétique, créé par des aimants ou des courants.
:::

## 🎯 Le vecteur champ magnétique B⃗

On promène la même aiguille autour d'un aimant droit. En chaque position elle s'arrête, mais jamais tout à fait de la même façon.
Quelle grandeur, définie en chaque point, traduit cette orientation ?

::: definition
**Vecteur champ magnétique B⃗** — En un point M, B⃗ a pour **direction** celle de l'équilibre stable d'une aiguille aimantée placée en M, pour **sens** celui qui va du **pôle sud au pôle nord de l'aiguille**, et pour valeur ‖B⃗‖, en **tesla** (T), mesurée avec un **teslamètre**.
:::

Les champs rencontrés sont souvent petits : 1 mT (millitesla) = 10⁻³ T et 1 µT (microtesla) = 10⁻⁶ T.

::: figure Au point M, l'aiguille s'est immobilisée : B⃗ suit son axe, du pôle s vers le pôle n (la flèche, décalée pour la lisibilité, représente B⃗ en M)
<svg viewBox="0 0 340 160"><title>Un aimant droit et une aiguille aimantée en M ; le vecteur B suit l'axe de l'aiguille, du pôle s vers le pôle n</title><rect x="40" y="120" width="55" height="28" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.8"/><rect x="95" y="120" width="55" height="28" fill="#fecaca" stroke="#0f172a" stroke-width="1.8"/><text x="67.5" y="139" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="122.5" y="139" text-anchor="middle" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><line x1="182.1" y1="105" x2="280" y2="0.8" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="231.4" y1="52.5" x2="264.3" y2="17.5" stroke="#0f6e56" stroke-width="3"/><polygon points="269.1,12.4 265.8,21.7 260,16.2" fill="#0f6e56"/><polygon points="226.6,57.6 218.6,73.4 211.4,66.6" fill="#dc2626" stroke="#0f172a" stroke-width="1"/><polygon points="203.4,82.4 218.6,73.4 211.4,66.6" fill="#e2e8f0" stroke="#0f172a" stroke-width="1"/><circle cx="215" cy="70" r="2" fill="#0f172a"/><text x="187.8" y="85.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><text x="218.5" y="51.3" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text><text x="219" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="282.1" y="18.4" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

La droite en pointillés donne la direction de B⃗, et la flèche verte son sens : du pôle s vers le pôle n de l'aiguille.

::: exemple Décrire B⃗ en un point à partir d'un relevé

1. Une aiguille au point M s'immobilise suivant la droite est-ouest : la **direction** de B⃗ est est-ouest.
2. Son pôle nord est du côté ouest : le **sens** va du sud au nord de l'aiguille, donc vers l'ouest.
3. Le teslamètre affiche 3,5 mT : ‖B⃗‖ = 3,5 mT = 3,5·10⁻³ T.
4. B⃗(M) est alors entièrement connu : direction, sens, valeur.

:::

::: piege
**Erreur : lire le sens de B⃗ du pôle nord vers le pôle sud de l'aiguille.** Cela tente parce que « du nord vers le sud » est la formule des lignes de champ à l'extérieur d'un aimant. Elle parle des pôles de l'**aimant**, pas de ceux de l'aiguille : dans l'aiguille, B⃗ va du sud au nord.
:::

::: verifie À toi : deux points, deux aiguilles
Près d'un aimant, les aiguilles placées en M et en N prennent des directions différentes. Le vecteur B⃗ est-il le même en M et en N ?

---

Non : la direction de l'aiguille donne celle de B⃗. Deux directions différentes signifient B⃗(M) ≠ B⃗(N), même si les valeurs mesurées étaient égales.
:::

::: retenir
B⃗ se lit sur l'aiguille : sa direction, son sens du pôle sud vers le pôle nord, et sa valeur en tesla au teslamètre.
:::

## 🌀 Lignes de champ et spectre magnétique

On pose une plaque de verre sur un aimant droit, on la saupoudre de limaille de fer et on la tapote. Les grains sautillent puis dessinent des courbes.
Que racontent ces courbes sur B⃗ ?

::: definition
**Ligne de champ, spectre** — Une **ligne de champ** est une courbe telle qu'en chacun de ses points le vecteur B⃗ lui est **tangent**. L'ensemble des lignes est le **spectre magnétique** ; la limaille le matérialise. À l'extérieur d'un aimant droit, les lignes sont orientées **du pôle nord vers le pôle sud**.
:::

::: figure Spectre d'un aimant droit : les lignes partent du pôle N et arrivent au pôle S ; elles sont serrées en P (près d'un pôle) et écartées en Q
<svg viewBox="0 0 340 220"><title>Spectre d'un aimant droit, pôle nord à gauche : les lignes sortent du pôle nord et entrent au pôle sud ; elles sont serrées près de P, écartées en Q</title><path d="M137.7 112.6 L141.5 113.6 L145.4 114.5 L149.3 115.4 L153.2 116.2 L157.2 116.9 L161.1 117.4 L165.1 117.8 L169.1 117.9 L173.1 117.9 L177.1 117.6 L181.1 117.2 L185 116.5 L189 115.8 L192.9 114.9 L196.8 114 L200.6 113 L202.6 112.5" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="170.1,117.9 163.1,121.4 163.1,114.4" fill="#0f172a"/><path d="M135.1 117.1 L138 119.8 L140.9 122.5 L144 125.1 L147.2 127.5 L150.5 129.8 L153.9 131.7 L157.6 133.4 L161.4 134.7 L165.3 135.5 L169.3 135.9 L173.3 135.7 L177.2 135 L181 133.9 L184.7 132.4 L188.3 130.5 L191.6 128.4 L194.9 126 L198 123.5 L201 120.8 L203.9 118.1 L205.3 116.7" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="163.3,135.2 155.7,137.1 157.2,130.3" fill="#0f172a"/><path d="M130.6 119.7 L131.7 123.5 L132.9 127.3 L134.3 131.1 L135.8 134.8 L137.5 138.4 L139.4 141.9 L141.5 145.3 L143.9 148.5 L146.5 151.5 L149.4 154.3 L152.6 156.7 L156 158.8 L159.7 160.4 L163.5 161.6 L167.4 162.2 L171.4 162.3 L175.4 161.8 L179.3 160.8 L183 159.3 L186.5 157.4 L189.7 155 L192.7 152.4 L195.4 149.4 L197.8 146.2 L200 142.9 L202 139.4 L203.7 135.8 L205.3 132.1 L206.7 128.4 L207.9 124.6 L209.1 120.8 L209.6 118.8" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="145.2,150.1 137.9,147.1 143.2,142.5" fill="#0f172a"/><path d="M125.4 119.7 L124.5 123.5 L123.6 127.4 L122.8 131.4 L122.1 135.3 L121.5 139.3 L121.1 143.2 L120.8 147.2 L120.6 151.2 L120.6 155.2 L120.8 159.2 L121.1 163.2 L121.7 167.2 L122.4 171.1 L123.3 175 L124.5 178.8 L125.8 182.6 L127.4 186.3 L129.2 189.8 L131.2 193.3 L133.5 196.6 L136 199.7 L138.7 202.7 L141.6 205.4 L144.7 207.9 L148.1 210.1 L151.6 212 L151.6 212" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="120.6,153.2 117.1,146.2 124.1,146.2" fill="#0f172a"/><path d="M120.9 117.1 L118.1 119.9 L115.4 122.8 L112.7 125.8 L110 128.7 L107.3 131.7 L104.7 134.8 L102.2 137.9 L99.7 141 L97.3 144.2 L94.9 147.4 L92.6 150.7 L90.3 154 L88.1 157.3 L86 160.7 L84 164.1 L82 167.6 L80 171.1 L78.2 174.6 L76.4 178.2 L74.7 181.8 L73 185.5 L71.4 189.1 L69.9 192.8 L68.5 196.6 L67.2 200.3 L65.9 204.1 L64.7 208 L63.6 211.8 L63.6 211.8" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="98.5,142.6 100,134.9 105.5,139.2" fill="#0f172a"/><path d="M118.3 112.6 L114.5 113.6 L110.6 114.7 L106.8 115.8 L102.9 116.9 L99.1 118 L95.3 119.1 L91.4 120.3 L87.6 121.5 L83.8 122.6 L80 123.9 L76.2 125.1 L72.4 126.3 L68.6 127.6 L64.8 128.9 L61 130.2 L57.2 131.5 L53.5 132.9 L49.7 134.2 L45.9 135.6 L42.2 137 L38.4 138.4 L34.7 139.8 L31 141.3 L27.3 142.8 L23.6 144.3 L19.9 145.8 L16.2 147.3 L12.5 148.8 L8.8 150.4 L8.8 150.4" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="85.7,122 91.3,116.6 93.4,123.3" fill="#0f172a"/><path d="M118.3 107.4 L114.5 106.4 L110.6 105.3 L106.8 104.2 L102.9 103.1 L99.1 102 L95.3 100.9 L91.4 99.7 L87.6 98.5 L83.8 97.4 L80 96.1 L76.2 94.9 L72.4 93.7 L68.6 92.4 L64.8 91.1 L61 89.8 L57.2 88.5 L53.5 87.1 L49.7 85.8 L45.9 84.4 L42.2 83 L38.4 81.6 L34.7 80.2 L31 78.7 L27.3 77.2 L23.6 75.7 L19.9 74.2 L16.2 72.7 L12.5 71.2 L8.8 69.6 L8.8 69.6" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="85.7,98 93.4,96.7 91.3,103.4" fill="#0f172a"/><path d="M120.9 102.9 L118.1 100.1 L115.4 97.2 L112.7 94.2 L110 91.3 L107.3 88.3 L104.7 85.2 L102.2 82.1 L99.7 79 L97.3 75.8 L94.9 72.6 L92.6 69.3 L90.3 66 L88.1 62.7 L86 59.3 L84 55.9 L82 52.4 L80 48.9 L78.2 45.4 L76.4 41.8 L74.7 38.2 L73 34.5 L71.4 30.9 L69.9 27.2 L68.5 23.4 L67.2 19.7 L65.9 15.9 L64.7 12 L63.6 8.2 L63.6 8.2" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="98.5,77.4 105.5,80.8 100,85.1" fill="#0f172a"/><path d="M125.4 100.3 L124.5 96.5 L123.6 92.6 L122.8 88.6 L122.1 84.7 L121.5 80.7 L121.1 76.8 L120.8 72.8 L120.6 68.8 L120.6 64.8 L120.8 60.8 L121.1 56.8 L121.7 52.8 L122.4 48.9 L123.3 45 L124.5 41.2 L125.8 37.4 L127.4 33.7 L129.2 30.2 L131.2 26.7 L133.5 23.4 L136 20.3 L138.7 17.3 L141.6 14.6 L144.7 12.1 L148.1 9.9 L151.6 8 L151.6 8" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="120.6,66.8 124.1,73.8 117.1,73.8" fill="#0f172a"/><path d="M130.6 100.3 L131.7 96.5 L132.9 92.7 L134.3 88.9 L135.8 85.2 L137.5 81.6 L139.4 78.1 L141.5 74.7 L143.9 71.5 L146.5 68.5 L149.4 65.7 L152.6 63.3 L156 61.2 L159.7 59.6 L163.5 58.4 L167.4 57.8 L171.4 57.7 L175.4 58.2 L179.3 59.2 L183 60.7 L186.5 62.6 L189.7 65 L192.7 67.6 L195.4 70.6 L197.8 73.8 L200 77.1 L202 80.6 L203.7 84.2 L205.3 87.9 L206.7 91.6 L207.9 95.4 L209.1 99.2 L209.6 101.2" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="145.2,69.9 143.2,77.5 137.9,72.9" fill="#0f172a"/><path d="M135.1 102.9 L138 100.2 L140.9 97.5 L144 94.9 L147.2 92.5 L150.5 90.2 L153.9 88.3 L157.6 86.6 L161.4 85.3 L165.3 84.5 L169.3 84.1 L173.3 84.3 L177.2 85 L181 86.1 L184.7 87.6 L188.3 89.5 L191.6 91.6 L194.9 94 L198 96.5 L201 99.2 L203.9 101.9 L205.3 103.3" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="163.3,84.8 157.2,89.7 155.7,82.9" fill="#0f172a"/><path d="M137.7 107.4 L141.5 106.4 L145.4 105.5 L149.3 104.6 L153.2 103.8 L157.2 103.1 L161.1 102.6 L165.1 102.2 L169.1 102.1 L173.1 102.1 L177.1 102.4 L181.1 102.8 L185 103.5 L189 104.2 L192.9 105.1 L196.8 106 L200.6 107 L202.6 107.5" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="170.1,102.1 163.1,105.6 163.1,98.6" fill="#0f172a"/><path d="M331.2 150.4 L327.5 148.8 L323.8 147.3 L320.1 145.8 L316.4 144.3 L312.7 142.8 L309 141.3 L305.3 139.8 L301.6 138.4 L297.8 137 L294.1 135.6 L290.3 134.2 L286.5 132.9 L282.8 131.5 L279 130.2 L275.2 128.9 L271.4 127.6 L267.6 126.3 L263.8 125.1 L260 123.9 L256.2 122.6 L252.4 121.5 L248.6 120.3 L244.7 119.1 L240.9 118 L237.1 116.9 L233.2 115.8 L229.4 114.7 L225.5 113.6 L221.7 112.6 L221.7 112.6" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="299.7,137.7 307.5,136.9 305,143.5" fill="#0f172a"/><path d="M276.4 211.8 L275.3 208 L274.1 204.1 L272.8 200.3 L271.5 196.6 L270.1 192.8 L268.6 189.1 L267 185.5 L265.3 181.8 L263.6 178.2 L261.8 174.6 L260 171.1 L258 167.6 L256 164.1 L254 160.7 L251.9 157.3 L249.7 154 L247.4 150.7 L245.1 147.4 L242.7 144.2 L240.3 141 L237.8 137.9 L235.3 134.8 L232.7 131.7 L230 128.7 L227.3 125.8 L224.6 122.8 L221.9 119.9 L219.1 117.1 L219.1 117.1" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="264.5,180 270.7,184.8 264.3,187.8" fill="#0f172a"/><path d="M188.4 212 L191.9 210.1 L195.3 207.9 L198.4 205.4 L201.3 202.7 L204 199.7 L206.5 196.6 L208.8 193.3 L210.8 189.8 L212.6 186.3 L214.2 182.6 L215.5 178.8 L216.7 175 L217.6 171.1 L218.3 167.2 L218.9 163.2 L219.2 159.2 L219.4 155.2 L219.4 151.2 L219.2 147.2 L218.9 143.2 L218.5 139.3 L217.9 135.3 L217.2 131.4 L216.4 127.4 L215.5 123.5 L214.6 119.7 L214.6 119.7" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="211.7,188.1 211.7,195.9 205.5,192.7" fill="#0f172a"/><path d="M188.4 8 L191.9 9.9 L195.3 12.1 L198.4 14.6 L201.3 17.3 L204 20.3 L206.5 23.4 L208.8 26.7 L210.8 30.2 L212.6 33.7 L214.2 37.4 L215.5 41.2 L216.7 45 L217.6 48.9 L218.3 52.8 L218.9 56.8 L219.2 60.8 L219.4 64.8 L219.4 68.8 L219.2 72.8 L218.9 76.8 L218.5 80.7 L217.9 84.7 L217.2 88.6 L216.4 92.6 L215.5 96.5 L214.6 100.3 L214.6 100.3" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="211.7,31.9 205.5,27.3 211.7,24.1" fill="#0f172a"/><path d="M276.4 8.2 L275.3 12 L274.1 15.9 L272.8 19.7 L271.5 23.4 L270.1 27.2 L268.6 30.9 L267 34.5 L265.3 38.2 L263.6 41.8 L261.8 45.4 L260 48.9 L258 52.4 L256 55.9 L254 59.3 L251.9 62.7 L249.7 66 L247.4 69.3 L245.1 72.6 L242.7 75.8 L240.3 79 L237.8 82.1 L235.3 85.2 L232.7 88.3 L230 91.3 L227.3 94.2 L224.6 97.2 L221.9 100.1 L219.1 102.9 L219.1 102.9" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="264.5,40 264.3,32.2 270.7,35.2" fill="#0f172a"/><path d="M331.2 69.6 L327.5 71.2 L323.8 72.7 L320.1 74.2 L316.4 75.7 L312.7 77.2 L309 78.7 L305.3 80.2 L301.6 81.6 L297.8 83 L294.1 84.4 L290.3 85.8 L286.5 87.1 L282.8 88.5 L279 89.8 L275.2 91.1 L271.4 92.4 L267.6 93.7 L263.8 94.9 L260 96.1 L256.2 97.4 L252.4 98.5 L248.6 99.7 L244.7 100.9 L240.9 102 L237.1 103.1 L233.2 104.2 L229.4 105.3 L225.5 106.4 L221.7 107.4 L221.7 107.4" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round"/><polygon points="299.7,82.3 305,76.5 307.5,83.1" fill="#0f172a"/><rect x="112" y="96" width="58" height="28" fill="#fecaca" stroke="#0f172a" stroke-width="1.8"/><rect x="170" y="96" width="58" height="28" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.8"/><text x="141" y="115" text-anchor="middle" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="199" y="115" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><circle cx="100" cy="110" r="3.5" fill="#c2410c"/><text x="100" y="100" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><circle cx="30" cy="110" r="3.5" fill="#c2410c"/><text x="30" y="100" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text></svg>
:::

Chaque flèche de la figure donne le sens de B⃗ sur la ligne qu'elle porte.

Une ligne particulière, non tracée ici, est confondue avec l'axe de l'aimant : P et Q sont dessus.

::: exemple Comparer le champ en P et en Q de la figure

1. P est près du pôle N : les lignes y sont resserrées. Q est loin : elles sont écartées.
2. Des lignes resserrées indiquent un champ plus intense : ‖B⃗(P)‖ > ‖B⃗(Q)‖.
3. Sur la ligne de l'axe, qui part du pôle N vers la gauche, B⃗ est dirigé vers la gauche en P comme en Q.
4. Une aiguille posée en P se placerait donc le long de l'axe, pôle nord vers la gauche.

:::

::: piege
**Erreur : dessiner deux lignes de champ qui se croisent.** Au croisement, B⃗ aurait deux tangentes, donc deux directions pour une seule aiguille : c'est impossible. Les lignes de champ ne se coupent pas.
:::

::: verifie À toi : entre deux lignes
Sur un spectre, aucune ligne n'est tracée en un point précis. Le champ y est-il nul ?

---

Non. Les lignes de champ existent dans tout l'espace où règne le champ : on n'en trace que quelques-unes pour la lisibilité.
:::

::: retenir
Les lignes de champ sont tangentes à B⃗, ne se coupent pas, vont du pôle N au pôle S à l'extérieur de l'aimant et se resserrent là où le champ est intense.
:::

## 📐 Le champ magnétique uniforme

Entre les deux branches d'un aimant en U, la limaille ne dessine plus des courbes : ce sont des traits droits, côte à côte.
Que vaut B⃗ d'un point à l'autre de cette zone ?

::: definition
**Champ uniforme** — Un champ magnétique est **uniforme** dans une zone de l'espace si, en tout point de cette zone, B⃗ garde **la même direction, le même sens et la même valeur**. Ses lignes y sont des droites parallèles, de même sens. Entre les branches d'un aimant en U, le champ est uniforme.
:::

::: figure Aimant en U, branche nord en haut : lignes droites, parallèles, dirigées de N vers S ; le même vecteur B⃗ en tout point de l'entrefer
<svg viewBox="0 0 340 200"><title>Aimant en U, branche nord en haut : lignes droites parallèles et équidistantes dirigées vers la branche sud</title><path d="M60 30 L250 30 Q310 30 310 100 Q310 170 250 170 L60 170 L60 132 L250 132 Q270 132 270 100 Q270 68 250 68 L60 68 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><rect x="60" y="30" width="60" height="38" fill="#fecaca" stroke="#0f172a" stroke-width="1.8"/><rect x="60" y="132" width="60" height="38" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.8"/><text x="90" y="54" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="90" y="156" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="72" y1="68" x2="72" y2="132" stroke="#0f172a" stroke-width="1.3"/><polygon points="72,106 68,98 76,98" fill="#0f172a"/><line x1="96" y1="68" x2="96" y2="132" stroke="#0f172a" stroke-width="1.3"/><polygon points="96,106 92,98 100,98" fill="#0f172a"/><line x1="120" y1="68" x2="120" y2="132" stroke="#0f172a" stroke-width="1.3"/><polygon points="120,106 116,98 124,98" fill="#0f172a"/><line x1="144" y1="68" x2="144" y2="132" stroke="#0f172a" stroke-width="1.3"/><polygon points="144,106 140,98 148,98" fill="#0f172a"/><line x1="186" y1="78" x2="186" y2="113" stroke="#0f6e56" stroke-width="3"/><polygon points="186,120 182,111 190,111" fill="#0f6e56"/><text x="202" y="105" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Les traits verticaux de la figure ont tous la flèche vers le bas : c'est le sens de B⃗, du pôle N vers le pôle S.

::: exemple Vérifier l'uniformité avec trois relevés (valeurs d'illustration)

1. En trois points éloignés des bords, un teslamètre indique 55 mT, 55 mT et 55 mT : la valeur est la même.
2. En ces points, une aiguille pointe verticalement vers le bas : même direction, même sens.
3. Les trois caractéristiques sont identiques : on peut tenir le champ pour uniforme dans cette zone.
4. Près des bords des branches, les lignes se courbent : la conclusion ne s'y étend pas.

:::

::: piege
**Erreur : déclarer un champ uniforme parce que la valeur est la même partout.** Cela tente parce que le teslamètre n'affiche qu'un nombre. Or la direction et le sens comptent aussi : il faut les contrôler avec une aiguille.
:::

::: verifie À toi : un centimètre plus haut
En un point de la zone uniforme d'un aimant en U, le teslamètre indique 40 mT. On déplace la sonde d'un centimètre, sans sortir de la zone. Que lit-on, et pourquoi ?

---

On lit encore 40 mT : dans la zone uniforme, B⃗ a partout la même valeur, la même direction et le même sens : la valeur mesurée ne change pas.
:::

::: retenir
Champ uniforme : B⃗ a partout la même direction, le même sens et la même valeur ; c'est le cas entre les branches d'un aimant en U.
:::

## ➕ Superposer deux champs magnétiques

Une aiguille en P subit l'action de deux aimants à la fois. Elle ne choisit pas l'un des deux : elle prend une direction intermédiaire.
Comment prévoir cette direction et la valeur du champ en P ?

::: propriete
**Superposition** — Les champs magnétiques se composent **vectoriellement** : B⃗ = B⃗1 + B⃗2 + … où chaque B⃗i est le champ que la source i créerait seule au même point.
:::

::: figure Deux aimants d'axes perpendiculaires : B⃗ est la diagonale du rectangle formé par B⃗1 et B⃗2 et fait l'angle α avec B⃗1
<svg viewBox="0 0 340 235"><title>Deux aimants d'axes perpendiculaires : B1 horizontal vers la droite, B2 vertical vers le haut, B est la diagonale du rectangle et fait l'angle alpha avec B1</title><rect x="18" y="116" width="44" height="28" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.8"/><rect x="62" y="116" width="44" height="28" fill="#fecaca" stroke="#0f172a" stroke-width="1.8"/><text x="40" y="135" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="84" y="135" text-anchor="middle" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><rect x="136" y="166" width="28" height="32" fill="#fecaca" stroke="#0f172a" stroke-width="1.8"/><rect x="136" y="198" width="28" height="32" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.8"/><text x="150" y="187" text-anchor="middle" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="150" y="219" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="210" y1="130" x2="210" y2="50" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="150" y1="50" x2="210" y2="50" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="150" y1="130" x2="203" y2="130" stroke="#0f6e56" stroke-width="2.8"/><polygon points="210,130 201,134 201,126" fill="#0f6e56"/><line x1="150" y1="130" x2="150" y2="57" stroke="#0f6e56" stroke-width="2.8"/><polygon points="150,50 154,59 146,59" fill="#0f6e56"/><line x1="150" y1="130" x2="205.8" y2="55.6" stroke="#c2410c" stroke-width="3"/><polygon points="210,50 207.8,59.6 201.4,54.8" fill="#c2410c"/><path d="M174 130 A24 24 0 0 0 164.4 110.8" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="183" y="117" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="150" cy="130" r="3" fill="#0f172a"/><text x="138" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="226" y="135" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B1</text><text x="134" y="60" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B2</text><text x="224" y="48" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

L'aiguille placée en P se range suivant B⃗, la flèche orange.

::: methode Selon l'angle entre B⃗1 et B⃗2

- **Même sens** : ‖B⃗‖ = B1 + B2.
- **Sens contraires** : ‖B⃗‖ = |B1 − B2|, dans le sens du plus intense.
- **Perpendiculaires** : ‖B⃗‖ = √(B1² + B2²) et tan α = B2 / B1.
- **Valeurs égales B1, angle θ entre les vecteurs** : B⃗ est porté par la bissectrice et ‖B⃗‖ = 2 × B1 × cos(θ/2).

:::

::: exemple Deux champs perpendiculaires, B1 = 6,0 mT et B2 = 8,0 mT

1. Les deux vecteurs sont perpendiculaires : la somme est la diagonale d'un rectangle.
2. ‖B⃗‖ = √(6,0² + 8,0²) = √100 = 10 mT.
3. tan α = B2 / B1 = 8,0 / 6,0 ≈ 1,33, donc α ≈ 53° par rapport à B⃗1.

:::

::: exemple Deux champs de même valeur, 5,0 mT, qui font un angle de 40°

1. Les valeurs sont égales : B⃗ est porté par la bissectrice, à 20° de chaque vecteur.
2. ‖B⃗‖ = 2 × 5,0 × cos 20° = 10 × 0,940 ≈ 9,4 mT.
3. θ se lit entre les **vecteurs**, pas entre les axes des aimants : on trace d'abord B⃗1 et B⃗2, qui s'éloignent d'un pôle nord et vont vers un pôle sud.

:::

::: piege
**Erreur : écrire ‖B⃗‖ = 6,0 + 8,0 = 14 mT.** Cela tente parce qu'on additionne des nombres. Mais les valeurs ne s'ajoutent que si les vecteurs ont même direction et même sens ; ici le résultat est 10 mT.
:::

::: verifie À toi : face à face
En un point, B⃗1 (6,0 mT) est dirigé vers l'est et B⃗2 (8,0 mT) vers l'ouest. Donne B⃗.

---

Sens contraires : ‖B⃗‖ = 8,0 − 6,0 = 2,0 mT, dirigé vers l'ouest, sens du plus intense.
:::

::: retenir
B⃗ = B⃗1 + B⃗2 : on additionne les vecteurs, jamais les valeurs sans regarder leurs directions.
:::

## 🌍 La Terre, un aimant

Loin de tout aimant, de tout courant et de tout objet en fer, une aiguille libre prend toujours la même direction, voisine de la direction nord-sud, et y revient si on l'écarte.
D'où vient ce champ, et pointe-t-il exactement vers le nord géographique ?

::: definition
**Champ magnétique terrestre** — La Terre crée un champ magnétique, **uniforme dans une région limitée**, équivalent à celui d'un gigantesque aimant droit placé en son centre. Le **pôle sud** de cet aimant fictif est du côté du Nord : c'est pour cela qu'il attire le pôle nord des aiguilles.
:::

::: figure Ng : axe de rotation (nord géographique) ; Nm : axe de l'aimant fictif, incliné, dont le pôle S est du côté du Nord
<svg viewBox="0 0 340 245"><title>Coupe schématique de la Terre : un aimant droit fictif, incliné par rapport à l'axe de rotation, a son pôle sud du côté du Nord géographique Ng ; son axe rejoint en Nm le nord magnétique</title><circle cx="170" cy="125" r="92" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.8"/><line x1="170" y1="14" x2="170" y2="236" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="6 4"/><polygon points="146.7,77.2 168.1,71.9 180.7,122.3 159.3,127.7" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><polygon points="159.3,127.7 180.7,122.3 193.3,172.8 171.9,178.1" fill="#fecaca" stroke="#0f172a" stroke-width="1.6"/><text x="163.2" y="102.8" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="176.8" y="157.2" text-anchor="middle" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><line x1="142.9" y1="16.3" x2="157.4" y2="74.5" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="3 3"/><line x1="182.6" y1="175.5" x2="197.1" y2="233.7" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="3 3"/><text x="178" y="18" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ng</text><text x="134.9" y="24.3" text-anchor="end" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Nm</text></svg>
:::

L'axe orange de la figure ne coïncide pas avec l'axe en tirets : le nord magnétique n'est pas le nord géographique. L'inclinaison du dessin est exagérée.

::: definition
**Méridiens et déclinaison** — En un lieu, le **méridien magnétique** est le plan vertical qui contient B⃗ ; le **méridien géographique** est le plan vertical qui contient la direction du nord géographique. La **déclinaison** D̂ est l'angle entre ces deux plans : **orientale** si le pôle nord de l'aiguille est à l'est du méridien géographique, **occidentale** sinon.
:::

::: exemple Nommer une déclinaison relevée sur le terrain

1. On trace au sol la direction du nord géographique, repérée grâce à l'étoile Polaire.
2. On pose une aiguille sur pivot : son pôle nord s'arrête à 2° à l'est du tracé.
3. La déclinaison du lieu est de 2°, **orientale**, parce que le pôle nord est à l'est.

:::

::: piege
**Erreur : placer le pôle nord de l'aimant terrestre sous le Nord géographique.** Cela tente parce qu'on associe « nord » à « nord ». Or deux pôles de même nom se repoussent : pour attirer le pôle nord d'une aiguille, il faut un pôle sud.
:::

::: verifie À toi : ce qu'ont en commun les deux méridiens
Quelle droite les deux méridiens d'un lieu contiennent-ils tous les deux ?

---

La verticale du lieu : ce sont deux plans verticaux. L'angle qu'ils forment est la déclinaison, mesurée dans le plan horizontal.
:::

Le champ terrestre n'est pas figé : sa valeur, sa déclinaison et son inclinaison varient avec le lieu et avec le temps.

::: retenir
La Terre agit comme un aimant dont le pôle sud est du côté du Nord ; la déclinaison D̂ sépare le méridien magnétique du méridien géographique.
:::

## 🔻 Inclinaison et composantes du champ terrestre

Une aiguille suspendue à un étrier, libre de tourner dans toutes les directions, ne reste pas horizontale : en Tunisie, son pôle nord plonge vers le sol.
Comment décrire un vecteur B⃗ qui n'est pas horizontal ?

::: definition
**Inclinaison, composantes** — L'**inclinaison** Î est l'angle entre B⃗ et le plan horizontal ; elle est **positive** si B⃗ pointe vers le sol, **négative** s'il pointe vers le ciel. On écrit B⃗ = B⃗H + B⃗V, avec B⃗H **horizontale** (dans le méridien magnétique) et B⃗V **verticale**.
:::

Dans l'hémisphère Nord, B⃗ est dirigé vers le sol.

::: figure Plan méridien magnétique en un lieu A, avec Î = 60° : B⃗H et B⃗V sont les côtés d'un rectangle dont B⃗ est la diagonale
<svg viewBox="0 0 340 200"><title>Plan méridien magnétique : B pointe sous l'horizontale de 60 degrés ; sa composante horizontale BH et sa composante verticale BV forment un rectangle avec lui</title><line x1="20" y1="35" x2="300" y2="35" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="70" y1="10" x2="70" y2="190" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="145" y1="35" x2="145" y2="164.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="70" y1="164.9" x2="145" y2="164.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="70" y1="35" x2="138" y2="35" stroke="#0f6e56" stroke-width="2.8"/><polygon points="145,35 136,39 136,31" fill="#0f6e56"/><line x1="70" y1="35" x2="70" y2="157.9" stroke="#0f6e56" stroke-width="2.8"/><polygon points="70,164.9 66,155.9 74,155.9" fill="#0f6e56"/><line x1="70" y1="35" x2="141.5" y2="158.8" stroke="#c2410c" stroke-width="3"/><polygon points="145,164.9 137,159.1 144,155.1" fill="#c2410c"/><path d="M96 35 A26 26 0 0 1 83 57.5" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="106" y="59" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Î</text><circle cx="70" cy="35" r="3" fill="#0f172a"/><text x="58" y="28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="149" y="26" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">BH</text><text x="52" y="134.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">BV</text><text x="159" y="160.9" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="270" y="26" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">horizontale</text><text x="230" y="120" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sol en bas ↓</text></svg>
:::

Dans le triangle rectangle de la figure, B⃗H est le côté adjacent à Î et B⃗V le côté opposé.

::: propriete
**Relations** — BH = ‖B⃗‖ cos Î ; BV = ‖B⃗‖ sin Î = BH tan Î ; ‖B⃗‖ = √(BH² + BV²). Ici Î désigne l'angle lu sans son signe, qui indique seulement si B⃗ plonge ou monte.
:::

Une aiguille sur **pivot vertical** ne tourne que dans un plan horizontal : elle suit B⃗H. C'est le principe de la **boussole**.

::: exemple Calculer B et BV en Tunisie (BH ≈ 2,0·10⁻⁵ T, Î ≈ 60°)

1. BH est le côté adjacent à Î : ‖B⃗‖ = BH / cos Î = 2,0·10⁻⁵ / 0,50 = 4,0·10⁻⁵ T.
2. BV est le côté opposé : BV = BH tan Î = 2,0·10⁻⁵ × 1,73 ≈ 3,5·10⁻⁵ T.
3. Contrôle : √(2,0² + 3,5²) ≈ 4,0 ✓. En Tunisie, BV dépasse BH.

:::

::: piege
**Erreur : ajouter les composantes, ‖B⃗‖ = BH + BV.** Cela tente parce que B⃗ = B⃗H + B⃗V. L'égalité vaut pour les vecteurs ; les valeurs se composent par Pythagore : 4,0·10⁻⁵ T, et non 5,5·10⁻⁵ T.
:::

::: verifie À toi : un autre lieu
En un lieu, BH = 25 µT et Î = 50°. Calcule ‖B⃗‖.

---

‖B⃗‖ = BH / cos 50° = 25 / 0,643 ≈ 39 µT : dès que B⃗ n'est pas horizontal, la valeur totale dépasse la composante horizontale.
:::

::: retenir
B⃗ = B⃗H + B⃗V avec BH = B cos Î et BV = BH tan Î ; la boussole suit B⃗H.
:::

## 🧭 La boussole déviée par un aimant

Une boussole indique le nord magnétique. On approche un aimant par le côté, et l'aiguille s'arrête de travers.
Peut-on tirer de cet angle la valeur du champ de l'aimant ?

::: methode Mesurer Ba avec une boussole

1. Sans l'aimant, repère la direction de l'aiguille : c'est celle de B⃗H.
2. Place l'aimant pour que son champ B⃗a au niveau de l'aiguille soit **horizontal et perpendiculaire à B⃗H**.
3. Relève l'angle α entre la nouvelle position et la direction de repos.
4. Applique tan α = Ba / BH, soit Ba = BH tan α.

La relation ne vaut **que** si B⃗a est perpendiculaire à B⃗H.

:::

::: figure Vue de dessus : l'aiguille suit la somme B⃗t de B⃗H (vers le nord magnétique Nm) et de B⃗a (créé par l'aimant)
<svg viewBox="0 0 340 190"><title>Vue de dessus : BH vers le nord magnétique, champ Ba de l'aimant perpendiculaire à BH, vers la droite ; l'aiguille suit leur somme Bt, à 40 degrés de BH</title><rect x="250" y="136" width="40" height="28" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.8"/><rect x="290" y="136" width="40" height="28" fill="#fecaca" stroke="#0f172a" stroke-width="1.8"/><text x="270" y="155" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="310" y="155" text-anchor="middle" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><line x1="130" y1="50" x2="213.9" y2="50" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="213.9" y1="150" x2="213.9" y2="50" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="130" y1="150" x2="130" y2="57" stroke="#0f6e56" stroke-width="2.8"/><polygon points="130,50 134,59 126,59" fill="#0f6e56"/><line x1="130" y1="150" x2="206.9" y2="150" stroke="#0f6e56" stroke-width="2.8"/><polygon points="213.9,150 204.9,154 204.9,146" fill="#0f6e56"/><line x1="130" y1="150" x2="209.4" y2="55.4" stroke="#c2410c" stroke-width="3"/><polygon points="213.9,50 211.2,59.5 205.1,54.3" fill="#c2410c"/><path d="M130 120 A30 30 0 0 1 149.3 127" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="143" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><polygon points="144.1,133.1 134.6,153.9 125.4,146.1" fill="#dc2626" stroke="#0f172a" stroke-width="1"/><polygon points="115.9,166.9 134.6,153.9 125.4,146.1" fill="#e2e8f0" stroke="#0f172a" stroke-width="1"/><circle cx="130" cy="150" r="2" fill="#0f172a"/><text x="110" y="56" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">BH</text><text x="192" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ba</text><text x="217.9" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bt</text><line x1="40" y1="70" x2="40" y2="37" stroke="#0f172a" stroke-width="2"/><polygon points="40,30 44,39 36,39" fill="#0f172a"/><text x="40" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Nm</text></svg>
:::

La flèche orange de la figure, B⃗t = B⃗H + B⃗a, fait l'angle α avec B⃗H.

::: exemple Un aimant posé à l'est de la boussole (BH = 2,0·10⁻⁵ T)

1. L'aiguille quitte le nord magnétique et s'arrête à α = 40°.
2. Ba = BH tan α = 2,0·10⁻⁵ × 0,839 ≈ 1,7·10⁻⁵ T.
3. Le champ horizontal total vaut BH / cos α = 2,0·10⁻⁵ / 0,766 ≈ 2,6·10⁻⁵ T.

:::

::: piege
**Erreur : écrire tan α = BH / Ba.** Teste un cas limite : sans aimant, Ba = 0 et l'aiguille ne tourne pas, α = 0. Le rapport inversé donnerait un angle de 90°. Le champ qui dévie est au numérateur.
:::

::: verifie À toi : la déviation de 45°
Une boussole déviée par un champ perpendiculaire à B⃗H s'arrête à 45°. Que vaut Ba ?

---

tan 45° = 1, donc Ba = BH : le champ de l'aimant a la même valeur que la composante horizontale terrestre.
:::

::: retenir
Aimant placé avec B⃗a perpendiculaire à B⃗H : tan α = Ba / BH.
:::

> 🏆 Tu sais désormais lire un champ sur une aiguille, le composer avec un autre et retrouver celui de la Terre. Au chapitre suivant, les courants deviennent des sources dont on calculera le champ.
