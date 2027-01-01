# ⚖️ Position relative et signe : la balance des tarifs

> 💡 « Une courbe au-dessus, une autre au-dessous : au croisement, l'avantage change de camp. »

## 🔎 Lire une inéquation sur un graphique

Un kiosque à jus loue sa place 30 DT la journée et gagne 1,5 DT par verre vendu. Son résultat du jour, en DT, est B(x) = 1,5x − 30 : un **bénéfice** s'il est positif, une **perte** s'il est négatif.
Sans calcul, combien de verres faut-il pour gagner au moins 15 DT ?

::: definition
k est un réel et C_f est la courbe de f.

- **Résoudre graphiquement f(x) = k**, c'est lire les abscisses des points de C_f d'ordonnée k. Ce sont les **antécédents** de k.
- **Résoudre graphiquement f(x) ≤ k**, c'est lire les abscisses des points de C_f dont l'ordonnée est inférieure ou égale à k. De même avec ≥, < et >.

:::

::: figure Le résultat B(x) ; la droite en tirets a pour ordonnée 15
<svg viewBox="0 0 340 230"><title>Droite représentant B(x) = 1,5x − 30</title><line x1="32" y1="121.7" x2="308" y2="121.7" stroke="#0f172a" stroke-width="1.6"/><line x1="32" y1="198" x2="32" y2="32" stroke="#0f172a" stroke-width="1.6"/><polygon points="308,121.7 301,118.2 301,125.2" fill="#0f172a"/><polygon points="32,32 28.5,39 35.5,39" fill="#0f172a"/><line x1="92" y1="118.7" x2="92" y2="124.7" stroke="#0f172a" stroke-width="1.3"/><text x="92" y="135.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="152" y1="118.7" x2="152" y2="124.7" stroke="#0f172a" stroke-width="1.3"/><text x="152" y="135.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"> </text><line x1="212" y1="118.7" x2="212" y2="124.7" stroke="#0f172a" stroke-width="1.3"/><text x="212" y="135.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><line x1="272" y1="118.7" x2="272" y2="124.7" stroke="#0f172a" stroke-width="1.3"/><text x="272" y="135.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><line x1="29" y1="189" x2="35" y2="189" stroke="#0f172a" stroke-width="1.3"/><text x="26" y="193" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−30</text><line x1="29" y1="88.1" x2="35" y2="88.1" stroke="#0f172a" stroke-width="1.3"/><text x="26" y="92.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="29" y1="54.4" x2="35" y2="54.4" stroke="#0f172a" stroke-width="1.3"/><text x="26" y="58.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="304" y="114.7" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">verres</text><text x="40" y="40" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DT</text><line x1="32" y1="88.1" x2="296" y2="88.1" stroke="#1d4ed8" stroke-width="1.8" stroke-dasharray="4 3"/><line x1="212" y1="121.7" x2="212" y2="88.1" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="32" y1="189" x2="302" y2="37.6" stroke="#0f6e56" stroke-width="2.8"/><circle cx="152" cy="121.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="212" cy="88.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="161" y="136.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text></svg>
:::

::: exemple Le résultat du kiosque

1. Ici x ≥ 0, car x compte des verres.
2. B(x) = 15 : le point d'ordonnée 15 a pour abscisse 30. L'antécédent de 15 est donc 30.
3. « Au moins 15 » s'écrit B(x) ≥ 15 : les points placés au niveau de la droite en tirets, ou plus haut, ont une abscisse x ≥ 30. Il faut au moins 30 verres.
4. Le kiosque est en perte quand B(x) < 0, donc pour x ∈ [0 ; 20[. En 20, le résultat est nul : on exclut 20.

:::

::: piege Répondre avec des ordonnées
**Erreur : « B(x) ≥ 15 a pour solutions [15 ; +∞[ ».** Cela tente car 15 est écrit dans l'inéquation. Or 15 est une ordonnée, en dinars. Une solution est une valeur de x : on descend lire sur l'axe des abscisses.
:::

::: figure Une courbe C_f tracée sur [0 ; 8] et la droite d'ordonnée 2
<svg viewBox="0 0 330 210"><title>Courbe de f et droite horizontale d&#x27;ordonnée 2</title><line x1="18" y1="174.6" x2="312" y2="174.6" stroke="#0f172a" stroke-width="1.6"/><line x1="36.4" y1="192" x2="36.4" y2="18" stroke="#0f172a" stroke-width="1.6"/><polygon points="312,174.6 305,171.1 305,178.1" fill="#0f172a"/><polygon points="36.4,18 32.9,25 39.9,25" fill="#0f172a"/><line x1="67" y1="171.6" x2="67" y2="177.6" stroke="#0f172a" stroke-width="1.3"/><text x="67" y="188.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="97.6" y1="171.6" x2="97.6" y2="177.6" stroke="#0f172a" stroke-width="1.3"/><text x="97.6" y="188.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="128.2" y1="171.6" x2="128.2" y2="177.6" stroke="#0f172a" stroke-width="1.3"/><text x="128.2" y="188.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="158.9" y1="171.6" x2="158.9" y2="177.6" stroke="#0f172a" stroke-width="1.3"/><text x="158.9" y="188.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="189.5" y1="171.6" x2="189.5" y2="177.6" stroke="#0f172a" stroke-width="1.3"/><text x="189.5" y="188.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="220.1" y1="171.6" x2="220.1" y2="177.6" stroke="#0f172a" stroke-width="1.3"/><text x="220.1" y="188.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="250.8" y1="171.6" x2="250.8" y2="177.6" stroke="#0f172a" stroke-width="1.3"/><text x="250.8" y="188.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="281.4" y1="171.6" x2="281.4" y2="177.6" stroke="#0f172a" stroke-width="1.3"/><text x="281.4" y="188.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="33.4" y1="145.6" x2="39.4" y2="145.6" stroke="#0f172a" stroke-width="1.3"/><text x="30.4" y="149.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="33.4" y1="116.6" x2="39.4" y2="116.6" stroke="#0f172a" stroke-width="1.3"/><text x="30.4" y="120.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="33.4" y1="87.6" x2="39.4" y2="87.6" stroke="#0f172a" stroke-width="1.3"/><text x="30.4" y="91.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="33.4" y1="58.6" x2="39.4" y2="58.6" stroke="#0f172a" stroke-width="1.3"/><text x="30.4" y="62.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="308" y="167.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="44.4" y="26" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="36.4" y1="116.6" x2="305.9" y2="116.6" stroke="#1d4ed8" stroke-width="1.8" stroke-dasharray="4 3"/><line x1="67" y1="174.6" x2="67" y2="116.6" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="250.8" y1="174.6" x2="250.8" y2="116.6" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="36.4" y1="145.6" x2="128.2" y2="58.6" stroke="#0f6e56" stroke-width="2.8"/><line x1="128.2" y1="58.6" x2="189.5" y2="58.6" stroke="#0f6e56" stroke-width="2.8"/><line x1="189.5" y1="58.6" x2="281.4" y2="145.6" stroke="#0f6e56" stroke-width="2.8"/><circle cx="67" cy="116.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="250.8" cy="116.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="36.4" cy="145.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="281.4" cy="145.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="158.9" y="49.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C<tspan dy="3" font-size="10">f</tspan></text></svg>
:::

::: exemple Une réponse en deux morceaux

1. L'ordonnée 2 est atteinte en deux points, d'abscisses 1 et 7.
2. f(x) ≤ 2 : la courbe est à ce niveau ou plus bas à gauche de 1 **et** à droite de 7. S = [0 ; 1] ∪ [7 ; 8].
3. f(x) > 2 : S = ]1 ; 7[, car 1 et 7 donnent l'égalité, refusée par >.

:::

::: propriete
Avec ≤ ou ≥, les abscisses où f(x) = k sont des solutions : crochet fermé. Avec < ou >, elles n'en sont pas : crochet ouvert. Le crochet est toujours ouvert du côté de −∞ et de +∞.
:::

::: verifie À toi : le palier
Sur la même courbe, tracée sur [0 ; 8], résous f(x) = 4, puis f(x) < 4.

---

Tous les points du palier ont pour ordonnée 4 : f(x) = 4 a pour solutions tous les réels de [3 ; 5]. Partout ailleurs la courbe est plus bas : f(x) < 4 donne [0 ; 3[ ∪ ]5 ; 8].
:::

::: retenir
On compare des ordonnées, mais on répond avec des abscisses.
:::

## 📉 Position relative de deux courbes

Un restaurateur suit pendant 10 semaines le prix du kilo de poivrons chez deux grossistes : f(x) chez Nord, g(x) chez Sud (valeurs d'illustration).
À quelles semaines Nord est-il le plus cher ?

::: definition
C_f et C_g sont les courbes de deux fonctions f et g, et I est un intervalle.

- C_f est **au-dessus** de C_g sur I si et seulement si, pour tout réel x de I, f(x) > g(x).
- C_f est **au-dessous** de C_g sur I si et seulement si, pour tout réel x de I, f(x) < g(x).

:::

::: figure C_f est la ligne brisée (Nord), C_g le segment (Sud)
<svg viewBox="0 0 340 270"><title>Courbes de f et de g, prix chez deux grossistes</title><line x1="26" y1="244" x2="26" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="52.2" y1="244" x2="52.2" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="78.4" y1="244" x2="78.4" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="104.5" y1="244" x2="104.5" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="130.7" y1="244" x2="130.7" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="156.9" y1="244" x2="156.9" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="183.1" y1="244" x2="183.1" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="209.3" y1="244" x2="209.3" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="235.5" y1="244" x2="235.5" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="261.6" y1="244" x2="261.6" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="287.8" y1="244" x2="287.8" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="314" y1="244" x2="314" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="244" x2="314" y2="244" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="219.8" x2="314" y2="219.8" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="195.6" x2="314" y2="195.6" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="171.3" x2="314" y2="171.3" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="147.1" x2="314" y2="147.1" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="122.9" x2="314" y2="122.9" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="98.7" x2="314" y2="98.7" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="74.4" x2="314" y2="74.4" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="50.2" x2="314" y2="50.2" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="26" x2="314" y2="26" stroke="#cbd5e1" stroke-width="0.8"/><line x1="26" y1="244" x2="314" y2="244" stroke="#0f172a" stroke-width="1.6"/><line x1="26" y1="244" x2="26" y2="26" stroke="#0f172a" stroke-width="1.6"/><polygon points="314,244 307,240.5 307,247.5" fill="#0f172a"/><polygon points="26,26 22.5,33 29.5,33" fill="#0f172a"/><line x1="52.2" y1="241" x2="52.2" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="52.2" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="78.4" y1="241" x2="78.4" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="78.4" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="104.5" y1="241" x2="104.5" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="104.5" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="130.7" y1="241" x2="130.7" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="130.7" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="156.9" y1="241" x2="156.9" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="156.9" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="183.1" y1="241" x2="183.1" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="183.1" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="209.3" y1="241" x2="209.3" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="209.3" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="235.5" y1="241" x2="235.5" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="235.5" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="261.6" y1="241" x2="261.6" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="261.6" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="287.8" y1="241" x2="287.8" y2="247" stroke="#0f172a" stroke-width="1.3"/><text x="287.8" y="258" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="23" y1="219.8" x2="29" y2="219.8" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="223.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="23" y1="195.6" x2="29" y2="195.6" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="199.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="23" y1="171.3" x2="29" y2="171.3" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="175.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="23" y1="147.1" x2="29" y2="147.1" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="151.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="23" y1="122.9" x2="29" y2="122.9" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="126.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="23" y1="98.7" x2="29" y2="98.7" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="102.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="23" y1="74.4" x2="29" y2="74.4" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="78.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="23" y1="50.2" x2="29" y2="50.2" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="54.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="310" y="237" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">semaines</text><text x="34" y="34" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DT</text><line x1="78.4" y1="244" x2="78.4" y2="171.3" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="235.5" y1="244" x2="235.5" y2="98.7" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="26" y1="122.9" x2="78.4" y2="171.3" stroke="#0f6e56" stroke-width="2.8"/><line x1="78.4" y1="171.3" x2="156.9" y2="171.3" stroke="#0f6e56" stroke-width="2.8"/><line x1="156.9" y1="171.3" x2="287.8" y2="50.2" stroke="#0f6e56" stroke-width="2.8"/><line x1="26" y1="195.6" x2="287.8" y2="74.4" stroke="#b45309" stroke-width="2.6"/><circle cx="78.4" cy="171.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="235.5" cy="98.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="61.6" y="135.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C<tspan dy="3" font-size="10">f</tspan></text><text x="124.7" y="137.1" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C<tspan dy="3" font-size="10">g</tspan></text></svg>
:::

À une même abscisse x, le point de C_f a pour ordonnée f(x) et celui de C_g a pour ordonnée g(x) : le plus haut des deux donne le prix le plus élevé.

::: exemple Comparer les deux grossistes

1. Les courbes se coupent aux abscisses 2 et 8 : l'équation f(x) = g(x) a deux solutions, 2 et 8.
2. Ces abscisses découpent [0 ; 10] en trois intervalles : on regarde dans chacun quelle courbe est la plus haute.
3. Sur [0 ; 2[ et sur ]8 ; 10], C_f est au-dessus : f(x) > g(x), Nord est plus cher.
4. Sur ]2 ; 8[, C_f est au-dessous : l'ensemble des solutions de f(x) < g(x) est ]2 ; 8[.

:::

::: piege Confondre « qui descend » et « au-dessous »
**Erreur : « sur [0 ; 2[, C_f descend, donc elle est au-dessous de C_g ».** Cela tente car les deux mots parlent de hauteur. Or « descend » décrit le sens de variation d'une seule fonction. Ici f décroît et reste quand même la plus grande.
:::

::: propriete
L'axe des abscisses est la courbe de la fonction nulle. Donc, sur un intervalle I :

- C_f est au-dessus de l'axe des abscisses si et seulement si f(x) > 0 pour tout x de I ;
- C_f est au-dessous de l'axe des abscisses si et seulement si f(x) < 0 pour tout x de I.

Cas limite : en un point commun, f(x) = g(x). Aucune des deux courbes n'y est au-dessus de l'autre.
:::

::: verifie À toi : une courbe et l'axe
h est définie sur [0 ; 6]. Sa courbe coupe l'axe des abscisses en 1 et en 4 seulement. Elle est au-dessous de l'axe entre ces deux points, et au-dessus ailleurs. Résous h(x) < 0, puis h(x) ≥ 0.

---

Au-dessous de l'axe veut dire h(x) < 0 : S = ]1 ; 4[. Pour h(x) ≥ 0, on prend les parties au-dessus et on garde 1 et 4, où h(x) = 0 : S = [0 ; 1] ∪ [4 ; 6].
:::

::: retenir
La courbe la plus haute donne la plus grande image ; la comparaison peut changer à chaque croisement.
:::

## 🧮 Problèmes qui mènent à une inéquation

Une vendeuse loue un stand 90 DT. Elle achète des foulards 15 DT pièce et les revend avec un bénéfice de 20 % du prix d'achat.
Combien de foulards doit-elle vendre pour un bénéfice total d'au moins 100 DT ?

::: exemple Le stand de foulards

1. Inconnue : n, le nombre de foulards vendus, un entier naturel.
2. Un foulard rapporte 20 % de 15 DT, soit 3 DT. Le stand coûte 90 DT, une seule fois : le bénéfice total est 3n − 90.
3. « Au moins 100 » s'écrit 3n − 90 ≥ 100, donc 3n ≥ 190, puis n ≥ 190/3 ≈ 63,3.
4. n est entier : elle doit vendre au moins 64 foulards. Avec 63, le bénéfice serait 99 DT, pas assez.

:::

::: exemple Un coefficient négatif
Un dépôt contient 500 kg de riz et en vend 12 kg par jour. À partir de quand reste-t-il moins de 140 kg ?

1. Après x jours, il reste 500 − 12x. On résout 500 − 12x < 140.
2. On retranche 500 des deux côtés : −12x < −360. Le sens ne change pas.
3. On divise par −12, négatif : le sens s'inverse, x > 30. Il reste moins de 140 kg après plus de 30 jours.

:::

::: piege Oublier d'inverser
**Erreur : −12x < −360, donc x < 30.** Cela tente car diviser par un nombre positif ne change rien. Un essai suffit à voir la faute : pour x = 0, le dépôt est plein.
:::

::: propriete
On peut ajouter ou retrancher un même nombre aux deux membres d'une inégalité, et les multiplier ou les diviser par un même nombre **strictement positif** : son sens ne change pas.

Si on multiplie ou divise par un nombre **strictement négatif**, son sens s'inverse. On ne divise jamais par 0.
:::

::: exemple Un encadrement
Un carton de 12 savons se vend 2 DT de plus que le prix de ses savons, et son prix total varie entre 32 et 38 DT. Si p est le prix d'un savon :

1. 32 ≤ 12p + 2 ≤ 38. On agit sur les trois membres à la fois.
2. On retranche 2, puis on divise par 12 : 30 ≤ 12p ≤ 36, donc 2,5 ≤ p ≤ 3.

Le prix d'un savon est dans [2,5 ; 3]. Avec un coefficient négatif, les deux inégalités s'inverseraient.
:::

::: verifie À toi : des tasses
Une artisane paie 130 DT d'atelier par mois et gagne 7 DT par tasse. Combien de tasses au minimum pour un bénéfice d'au moins 250 DT ?

---

7n − 130 ≥ 250 donne 7n ≥ 380, donc n ≥ 380/7 ≈ 54,3. Comme n est entier, il faut au moins 55 tasses : on prend l'entier qui suit, car 54 tasses ne suffisent pas.
:::

::: retenir
Traduire, isoler l'inconnue, inverser le sens si on divise par un négatif, puis revenir à la question.
:::

## 💼 Comparer deux offres

Une imprimerie propose deux formules. Formule A : 0,12 DT par page. Formule B : 9 DT par mois, puis 0,075 DT par page.
À partir de combien de pages par mois la formule B devient-elle la moins chère ?

::: figure Prix A(x) et B(x) pour x pages : les droites se coupent en (200 ; 24)
<svg viewBox="0 0 340 220"><title>Prix des formules A et B selon le nombre de pages</title><line x1="30" y1="190" x2="310" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="30" y1="190" x2="30" y2="30" stroke="#0f172a" stroke-width="1.6"/><polygon points="310,190 303,186.5 303,193.5" fill="#0f172a"/><polygon points="30,30 26.5,37 33.5,37" fill="#0f172a"/><line x1="96.7" y1="187" x2="96.7" y2="193" stroke="#0f172a" stroke-width="1.3"/><text x="96.7" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><line x1="163.3" y1="187" x2="163.3" y2="193" stroke="#0f172a" stroke-width="1.3"/><text x="163.3" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200</text><line x1="230" y1="187" x2="230" y2="193" stroke="#0f172a" stroke-width="1.3"/><text x="230" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">300</text><line x1="296.7" y1="187" x2="296.7" y2="193" stroke="#0f172a" stroke-width="1.3"/><text x="296.7" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400</text><line x1="27" y1="160" x2="33" y2="160" stroke="#0f172a" stroke-width="1.3"/><text x="24" y="164" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="27" y1="110" x2="33" y2="110" stroke="#0f172a" stroke-width="1.3"/><text x="24" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">24</text><line x1="27" y1="60" x2="33" y2="60" stroke="#0f172a" stroke-width="1.3"/><text x="24" y="64" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">39</text><text x="306" y="183" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pages</text><text x="38" y="38" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DT</text><line x1="163.3" y1="190" x2="163.3" y2="110" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="30" y1="110" x2="163.3" y2="110" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="30" y1="190" x2="283.3" y2="38" stroke="#0f6e56" stroke-width="2.8"/><line x1="30" y1="160" x2="296.7" y2="60" stroke="#b45309" stroke-width="2.8"/><circle cx="163.3" cy="110" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="238" y="54" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="294" y="80.5" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: exemple Choisir sa formule

1. Pour x pages par mois : A(x) = 0,12x et B(x) = 0,075x + 9, en DT.
2. On étudie la différence, pour ne plus avoir qu'un signe à chercher : A(x) − B(x) = 0,045x − 9.
3. Elle est nulle pour x = 9/0,045 = 200 : les deux prix sont égaux, 24 DT.
4. Elle est positive si x > 200 : alors A(x) > B(x), et B est la moins chère. Si x < 200, c'est A.

:::

::: piege Choisir la droite la plus haute
**Erreur : « après 200 pages, la droite A est au-dessus, donc A est la meilleure formule ».** Cela tente car « au-dessus » sonne comme « mieux ». Pour un **prix à payer**, la droite la plus basse est la plus avantageuse. Pour un salaire, c'est la plus haute.
:::

::: methode Comparer f(x) et g(x)

1. Écrire f(x) et g(x) dans la même unité, pour la même variable.
2. Calculer f(x) − g(x). Si la différence est positive, C_f est au-dessus de C_g ; si elle est négative, C_f est au-dessous.
3. Chercher la valeur où elle s'annule : c'est le **seuil**.
4. Conclure selon la question : prix, salaire, distance.

Cas limites : si f et g ont le même coefficient et des départs différents, il n'y a pas de seuil et la même offre gagne toujours. Si l'une est donnée par intervalles, on compare intervalle par intervalle.
:::

::: exemple Deux véhicules
Quand une voiture part à 90 km/h, un camion a déjà 50 km d'avance sur la même route et roule à 70 km/h.

1. Après t heures : d₁(t) = 90t pour la voiture, d₂(t) = 70t + 50 pour le camion, distances comptées depuis le départ de la voiture.
2. d₁(t) − d₂(t) = 20t − 50, nul pour t = 2,5.
3. Le camion est devant si 0 ≤ t < 2,5. La voiture le rattrape après 2 h 30, à 225 km, puis passe devant.

:::

::: verifie À toi : deux contrats
Contrat 1 : 600 DT par mois. Contrat 2 : 450 DT par mois, plus 10 % de la partie des ventes au-delà de 3000 DT. Pour des ventes de x DT, quand le contrat 2 rapporte-t-il plus ?

---

Si x ≤ 3000, le contrat 2 donne 450 DT, moins que 600. Si x > 3000, il donne 450 + 0,1(x − 3000) = 0,1x + 150. On résout 0,1x + 150 > 600 : x > 4500. Le contrat 2 rapporte plus dès que les ventes dépassent 4500 DT.
:::

::: retenir
On étudie le signe de la différence ; pour un prix on veut le plus bas, pour un salaire le plus haut.
:::

## 🧾 Signe de ax + b

Nour a 180 DT sur son compte. Un abonnement lui prend 12 DT par jour : son solde est S(x) = −12x + 180 après x jours.
Quand le solde est-il positif, quand est-il négatif ? Peut-on donner une règle pour toutes les expressions ax + b ?

::: figure S(x) = −12x + 180 : au-dessus de l'axe avant 15, au-dessous après
<svg viewBox="0 0 340 220"><title>Droite représentant S(x) = −12x + 180</title><line x1="32" y1="139.6" x2="308" y2="139.6" stroke="#0f172a" stroke-width="1.6"/><line x1="32" y1="188" x2="32" y2="32" stroke="#0f172a" stroke-width="1.6"/><polygon points="308,139.6 301,136.1 301,143.1" fill="#0f172a"/><polygon points="32,32 28.5,39 35.5,39" fill="#0f172a"/><line x1="92" y1="136.6" x2="92" y2="142.6" stroke="#0f172a" stroke-width="1.3"/><text x="92" y="153.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="152" y1="136.6" x2="152" y2="142.6" stroke="#0f172a" stroke-width="1.3"/><text x="152" y="153.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="212" y1="136.6" x2="212" y2="142.6" stroke="#0f172a" stroke-width="1.3"/><text x="212" y="153.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"> </text><line x1="272" y1="136.6" x2="272" y2="142.6" stroke="#0f172a" stroke-width="1.3"/><text x="272" y="153.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="29" y1="107.3" x2="35" y2="107.3" stroke="#0f172a" stroke-width="1.3"/><text x="26" y="111.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><line x1="29" y1="75" x2="35" y2="75" stroke="#0f172a" stroke-width="1.3"/><text x="26" y="79" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">120</text><line x1="29" y1="42.8" x2="35" y2="42.8" stroke="#0f172a" stroke-width="1.3"/><text x="26" y="46.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">180</text><text x="304" y="132.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">jours</text><text x="40" y="40" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DT</text><line x1="32" y1="42.8" x2="284" y2="178.3" stroke="#0f6e56" stroke-width="2.8"/><circle cx="212" cy="139.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="92" y="115.4" text-anchor="middle" font-size="22" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="240" y="178.9" text-anchor="middle" font-size="22" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="203" y="154.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text></svg>
:::

::: exemple Le solde de Nour

1. −12x + 180 = 0 donne x = 180/12 = 15 : le solde est nul au bout de 15 jours.
2. a = −12 est négatif, la fonction est donc strictement décroissante : elle est positive avant 15, négative après.
3. On résume dans un **tableau de signe** :

| x          | −∞  |     | 15  |     | +∞  |
| ---------- | --- | --- | --- | --- | --- |
| −12x + 180 |     | +   | 0   | −   |     |

4. Retour au compte : x ≥ 0, donc le solde est positif sur [0 ; 15[ et négatif après le 15e jour.

:::

::: piege Commencer toujours par « − »
**Erreur : écrire « − » puis « + » dans tous les tableaux.** Cela tente car c'est l'ordre des nombres sur un axe. C'est vrai seulement si a > 0. Un essai tranche : pour x = 0, −12x + 180 vaut 180, donc on écrit « + » à gauche de 15.
:::

::: propriete
a et b sont deux réels, avec a ≠ 0. La valeur qui annule ax + b est −b/a.

| x      | −∞  |               | −b/a |              | +∞  |
| ------ | --- | ------------- | ---- | ------------ | --- |
| ax + b |     | signe de (−a) | 0    | signe de (a) |     |

En effet ax + b = a(x + b/a), et x + b/a est négatif avant −b/a, positif après. Cas limite : si a = 0, ax + b garde partout le signe de b.
:::

::: exemple Sans contexte : 4x + 10

1. 4x + 10 = 0 donne x = −10/4 = −5/2 : attention au signe de −b/a.
2. a = 4 est positif : 4x + 10 est négatif si x < −5/2 et positif si x > −5/2.

:::

::: verifie À toi : l'ordre des termes
Donne le signe de 7 − 2x selon les valeurs de x.

---

7 − 2x = −2x + 7, donc a = −2. Il s'annule pour x = 7/2. Comme a est négatif, 7 − 2x est positif si x < 7/2, puis négatif si x > 7/2.
:::

::: retenir
ax + b a le signe de a à droite de −b/a, et le signe contraire à gauche.
:::

## 📦 Signe d'un produit

Un fabricant enlève un carré de 2 cm de côté à chaque coin d'une feuille de carton carrée. x est la longueur du bord, en cm, entre deux coins enlevés. L'aire de carton qui reste doit dépasser 240 cm².
Quelles feuilles peut-il choisir ?

::: figure Le côté de la feuille mesure x + 4 ; la partie colorée est le carton qui reste
<svg viewBox="0 0 340 240"><title>Feuille carrée dont les quatre coins de 2 cm sont enlevés</title><rect x="75" y="12" width="190" height="190" fill="#a7f3d0" stroke="#0f172a" stroke-width="2"/><rect x="75" y="12" width="34" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="75" y="168" width="34" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="231" y="12" width="34" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="231" y="168" width="34" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="4 3"/><text x="92.0" y="222" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">2</text><text x="170.0" y="222" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">x</text><text x="248.0" y="222" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">2</text><line x1="75" y1="205" x2="75" y2="211" stroke="#0f172a" stroke-width="1.3"/><line x1="109" y1="205" x2="109" y2="211" stroke="#0f172a" stroke-width="1.3"/><line x1="231" y1="205" x2="231" y2="211" stroke="#0f172a" stroke-width="1.3"/><line x1="265" y1="205" x2="265" y2="211" stroke="#0f172a" stroke-width="1.3"/><text x="273" y="34.0" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a">2</text><text x="273" y="112.0" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a">x</text><text x="273" y="190.0" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a">2</text></svg>
:::

::: exemple Le choix de la feuille

1. Aire restante : (x + 4)² − 4 × 2² = x² + 8x. On veut x² + 8x − 240 > 0.
2. On développe (x − 12)(x + 20) : on trouve x² + 8x − 240. L'inéquation devient (x − 12)(x + 20) > 0, et chaque facteur est du type ax + b.
3. On étudie chaque facteur, puis le produit, colonne par colonne :

| x                | −∞  |     | −20 |     | 12  |     | +∞  |
| ---------------- | --- | --- | --- | --- | --- | --- | --- |
| x − 12           |     | −   |     | −   | 0   | +   |     |
| x + 20           |     | −   | 0   | +   |     | +   |     |
| (x − 12)(x + 20) |     | +   | 0   | −   | 0   | +   |     |

4. Dans ℝ, S = ]−∞ ; −20[ ∪ ]12 ; +∞[. Mais x est une longueur, donc x > 12 : le côté x + 4 doit dépasser 16 cm.

:::

::: piege Exiger deux facteurs positifs
**Erreur : « un produit est positif seulement si les deux facteurs le sont ».** Cela tente car 3 × 5 > 0. Or deux facteurs négatifs donnent aussi un produit positif : c'est la première colonne du tableau.
:::

::: propriete
Pour chercher le signe d'un produit, on peut chercher le signe de chaque facteur et appliquer la **règle de signe** : deux facteurs de même signe donnent un produit positif, deux facteurs de signes contraires un produit négatif. Le produit est nul dès qu'un facteur est nul.
:::

::: exemple Factoriser d'abord : x² − 10x + 25 ≥ (x − 5)(3x + 1)

1. On passe tout à gauche, pour comparer à 0. Comme x² − 10x + 25 = (x − 5)², on met x − 5 en facteur : (x − 5)[(x − 5) − (3x + 1)] ≥ 0, soit (x − 5)(−2x − 6) ≥ 0.
2. Le produit s'annule en 5 et en −3. Avant −3, les facteurs ont les signes − et + ; entre −3 et 5, − et − ; après 5, + et −.
3. Le produit est positif entre −3 et 5, et l'égalité est permise : S = [−3 ; 5].

Diviser les deux membres par x − 5 serait faux : on ne connaît pas son signe.
:::

::: verifie À toi : une différence de deux carrés
Résous dans ℝ : (3x − 1)² < 4.

---

On compare à 0, puis on factorise avec a² − b² = (a − b)(a + b) : (3x − 1)² − 2² = (3x − 3)(3x + 1). Les facteurs s'annulent en 1 et en −1/3. Le produit est négatif entre ces deux valeurs, où les signes sont contraires : S = ]−1/3 ; 1[.
:::

::: retenir
Comparer à 0, factoriser, dresser le tableau de signe, lire les colonnes.
:::

## ➗ Signe d'un quotient

Un atelier gagne 6 DT par sac et paie 240 DT de frais fixes. Son **bénéfice moyen** par sac, pour x sacs vendus, est (6x − 240)/x.
Peut-on le calculer pour tout x ? Quand est-il positif ou nul ?

::: exemple Le bénéfice moyen

1. Pour x = 0, on diviserait par 0 : le quotient n'existe pas. 0 est une **valeur interdite**, marquée par une double barre ‖.
2. Le numérateur 6x − 240 s'annule en 40. On étudie les deux signes, comme pour un produit :

| x            | −∞  |     | 0   |     | 40  |     | +∞  |
| ------------ | --- | --- | --- | --- | --- | --- | --- |
| 6x − 240     |     | −   |     | −   | 0   | +   |     |
| x            |     | −   | 0   | +   |     | +   |     |
| (6x − 240)/x |     | +   | ‖   | −   | 0   | +   |     |

3. Dans ℝ, (6x − 240)/x ≥ 0 donne S = ]−∞ ; 0[ ∪ [40 ; +∞[ : 40 est gardé, 0 est exclu.
4. x compte des sacs vendus, donc x > 0 : le bénéfice moyen est positif ou nul à partir de 40 sacs.

:::

::: piege Fermer le crochet sur la valeur interdite
**Erreur : S = ]−∞ ; 0] ∪ [40 ; +∞[.** Cela tente car l'inéquation contient ≥, et on ferme alors tous les crochets. Or en 0 le quotient n'existe pas : il ne peut être ni positif, ni nul.
:::

::: propriete
Le signe d'un quotient se cherche comme celui d'un produit : on étudie le numérateur et le dénominateur, puis on applique la règle de signe.

- Le quotient est nul quand le **numérateur** est nul (et le dénominateur non nul).
- Il n'existe pas quand le **dénominateur** est nul : cette valeur est toujours exclue, même avec ≤ ou ≥.

:::

::: exemple Un dénominateur de coefficient négatif : (x + 3)/(4 − 2x) ≤ 0

1. Le numérateur s'annule en −3. Le dénominateur s'annule en 2, valeur interdite.
2. Avant −3 : − sur +, quotient négatif. Entre −3 et 2 : + sur +, positif. Après 2 : + sur −, négatif.
3. S = ]−∞ ; −3] ∪ ]2 ; +∞[.

On ne multiplie pas les deux membres par 4 − 2x : son signe dépend de x, on ne saurait pas s'il faut inverser.
:::

::: verifie À toi : inégalité stricte
Résous dans ℝ : (2x − 1)/(x + 5) < 0.

---

Le numérateur s'annule en 1/2, le dénominateur en −5, qui est interdit. Les deux ont des signes contraires seulement entre −5 et 1/2. L'inégalité est stricte, donc 1/2 est exclu aussi : S = ]−5 ; 1/2[.
:::

::: retenir
Même tableau que pour un produit, avec une double barre et un crochet ouvert à la valeur interdite.
:::

## 📏 |a| et la courbe de x ↦ |ax + b|

Une cliente commande 4 kg de dattes à 3 DT le kilo. Le marchand pose x kg sur la balance : trop ou pas assez, l'erreur vaut f(x) = |3x − 12| DT.
Comment écrire f(x) sans les barres, et à quoi ressemble sa courbe ?

::: definition
a est un réel.

- |a| = a équivaut à a ≥ 0.
- |a| = −a équivaut à a ≤ 0.

:::

::: figure f(x) = |3x − 12| : deux demi-droites partent du point (4 ; 0)
<svg viewBox="0 0 330 230"><title>Courbe de f(x) = |3x − 12| : deux demi-droites</title><line x1="18" y1="198.6" x2="312" y2="198.6" stroke="#0f172a" stroke-width="1.6"/><line x1="33.5" y1="212" x2="33.5" y2="18" stroke="#0f172a" stroke-width="1.6"/><polygon points="312,198.6 305,195.1 305,202.1" fill="#0f172a"/><polygon points="33.5,18 30,25 37,25" fill="#0f172a"/><line x1="64.4" y1="195.6" x2="64.4" y2="201.6" stroke="#0f172a" stroke-width="1.3"/><text x="64.4" y="212.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="95.4" y1="195.6" x2="95.4" y2="201.6" stroke="#0f172a" stroke-width="1.3"/><text x="95.4" y="212.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="126.3" y1="195.6" x2="126.3" y2="201.6" stroke="#0f172a" stroke-width="1.3"/><text x="126.3" y="212.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="157.3" y1="195.6" x2="157.3" y2="201.6" stroke="#0f172a" stroke-width="1.3"/><text x="157.3" y="212.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="188.2" y1="195.6" x2="188.2" y2="201.6" stroke="#0f172a" stroke-width="1.3"/><text x="188.2" y="212.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="219.2" y1="195.6" x2="219.2" y2="201.6" stroke="#0f172a" stroke-width="1.3"/><text x="219.2" y="212.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="250.1" y1="195.6" x2="250.1" y2="201.6" stroke="#0f172a" stroke-width="1.3"/><text x="250.1" y="212.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="281.1" y1="195.6" x2="281.1" y2="201.6" stroke="#0f172a" stroke-width="1.3"/><text x="281.1" y="212.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="30.5" y1="158.5" x2="36.5" y2="158.5" stroke="#0f172a" stroke-width="1.3"/><text x="27.5" y="162.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="30.5" y1="118.3" x2="36.5" y2="118.3" stroke="#0f172a" stroke-width="1.3"/><text x="27.5" y="122.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="30.5" y1="78.2" x2="36.5" y2="78.2" stroke="#0f172a" stroke-width="1.3"/><text x="27.5" y="82.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="30.5" y1="38.1" x2="36.5" y2="38.1" stroke="#0f172a" stroke-width="1.3"/><text x="27.5" y="42.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><text x="308" y="191.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="41.5" y="26" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="23.3" y1="24.7" x2="157.3" y2="198.6" stroke="#0f6e56" stroke-width="2.8"/><line x1="157.3" y1="198.6" x2="290.3" y2="26" stroke="#0f6e56" stroke-width="2.8"/><line x1="33.5" y1="118.3" x2="219.2" y2="118.3" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="219.2" y1="198.6" x2="219.2" y2="118.3" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="33.5" cy="38.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="157.3" cy="198.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="219.2" cy="118.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

::: exemple L'erreur de pesée

1. On étudie le signe du contenu : 3x − 12 est négatif si x < 4, nul en 4, positif si x > 4.
2. Si x ≤ 4, le contenu est négatif ou nul : f(x) = −(3x − 12) = −3x + 12.
3. Si x ≥ 4, il est positif ou nul : f(x) = 3x − 12.
4. Deux demi-droites suffisent : l'une passe par (0 ; 12), l'autre par (6 ; 6), et elles partent de (4 ; 0). La courbe ne passe jamais sous l'axe des abscisses.

:::

::: piege Enlever les barres sans regarder le signe
**Erreur : écrire |3x − 12| = 3x − 12 pour tout x.** Cela tente car |5| = 5. Mais pour x = 1, 3x − 12 = −9 alors que |−9| = 9. Un contenu négatif se change en son opposé, et le signe « − » porte sur toute la parenthèse.
:::

::: methode Représenter x ↦ |ax + b|, avec a ≠ 0

1. Trouver la valeur −b/a qui annule ax + b : c'est l'abscisse du point de départ des deux demi-droites.
2. Écrire ax + b là où il est positif, −(ax + b) là où il est négatif.
3. Placer un point de chaque côté et tracer les deux demi-droites.

Cas limite : si a < 0, c'est la partie **gauche** qui garde ax + b. Par exemple |6 − 2x| = 6 − 2x si x ≤ 3, et 2x − 6 si x ≥ 3.
:::

::: verifie À toi : avec un coefficient négatif
Écris |5 − 4x| sans les barres.

---

5 − 4x s'annule en 5/4, et son coefficient −4 est négatif : il est positif avant 5/4, négatif après. Donc |5 − 4x| = 5 − 4x si x ≤ 5/4, et −(5 − 4x) = 4x − 5 si x ≥ 5/4.
:::

::: retenir
D'abord le signe du contenu, ensuite l'écriture sans barres : un morceau de chaque côté de −b/a.
:::

> 🏆 Deux courbes, un seuil, un tableau de signe : la balance des tarifs penche désormais du bon côté.
