# 🚀 Dérivabilité — mesurer la pente à un instant précis

> 💡 «Un compteur de vitesse ne donne pas une moyenne sur tout le trajet : il dit ce qui se passe maintenant.»

## ⏱️ Taux d'accroissement et nombre dérivé

Un mobile a parcouru d(t) = t² + 2t mètres au bout de t secondes.
Entre les dates t₁ et t₂, sa vitesse moyenne est (d(t₂) − d(t₁))/(t₂ − t₁). Mais quelle est sa vitesse **à** la date 1 ?

::: definition
Soit f définie sur un intervalle ouvert contenant x₀. Pour h ≠ 0, le **taux d'accroissement** de f entre x₀ et x₀ + h est

t(h) = (f(x₀ + h) − f(x₀))/h

f est **dérivable en x₀** si la fonction x ↦ (f(x) − f(x₀))/(x − x₀) admet une limite **finie** en x₀. Cette limite est le **nombre dérivé** de f en x₀, noté f'(x₀). On a aussi : f'(x₀) = lim h→0 (f(x₀ + h) − f(x₀))/h.

:::

| t                     | 0,9 | 0,99 | 1,01 | 1,1 |
| --------------------- | --- | ---- | ---- | --- |
| (d(t) − d(1))/(t − 1) | 3,9 | 3,99 | 4,01 | 4,1 |

Les vitesses moyennes se rapprochent de 4 : la **vitesse instantanée** à la date 1 est 4 m/s.

::: exemple Prouver que d est dérivable en 1

1. On calcule d(1) = 3, car le taux compare d(t) à cette valeur.
2. Pour t ≠ 1, d(t) − d(1) = t² + 2t − 3 = (t − 1)(t + 3) : on factorise pour faire apparaître t − 1.
3. Le quotient vaut alors t + 3, ce qui supprime le 0/0.
4. Sa limite en 1 est 4, finie : d est dérivable en 1 et d'(1) = 4.

:::

::: piege Remplacer h par 0 tout de suite
**Erreur : écrire t(0) = 0/0 et conclure.** 0/0 n'est pas un résultat. On simplifie d'abord par h (ou par x − x₀), puis on passe à la limite.
:::

::: methode
Calculer f(x₀ + h) − f(x₀), diviser par h, simplifier, puis chercher la limite quand h tend vers 0. Si la limite est infinie ou n'existe pas, f n'est pas dérivable en x₀.
:::

::: verifie
Que vaut f'(2) si, pour tout h ≠ 0, le taux d'accroissement de f entre 2 et 2 + h est 5 − h² ?

---

Quand h tend vers 0, h² tend vers 0 : le taux tend vers 5, donc f'(2) = 5.
:::

::: retenir
f'(x₀) est la limite finie du taux d'accroissement en x₀.
:::

## 🧰 Nombres dérivés des fonctions usuelles

Faut-il revenir à la limite pour chaque fonction et chaque point ?
Non : quelques résultats, démontrés une fois, servent partout.

::: propriete
a, b, c sont trois réels donnés.

| fonction          | dérivable en     | nombre dérivé en x₀ |
| ----------------- | ---------------- | ------------------- |
| x ↦ ax² + bx + c  | tout réel x₀     | 2ax₀ + b            |
| x ↦ ax + b        | tout réel x₀     | a                   |
| x ↦ c (constante) | tout réel x₀     | 0                   |
| x ↦ √x            | tout réel x₀ > 0 | 1/(2√x₀)            |
| x ↦ 1/x           | tout réel x₀ ≠ 0 | −1/x₀²              |

:::

::: exemple Démontrer le résultat de x ↦ 1/x

1. Pour x ≠ x₀, 1/x − 1/x₀ = (x₀ − x)/(x x₀) : on réduit au même dénominateur.
2. On divise par x − x₀ : le quotient vaut −1/(x x₀), car x₀ − x = −(x − x₀).
3. Quand x tend vers x₀ ≠ 0, il tend vers −1/x₀².

:::

::: exemple Calculer f'(4) pour f(x) = √(x + 5)

1. f(4) = 3. Cette fonction n'est pas dans le tableau : on revient à la définition.
2. On multiplie et divise par la même expression, avec + au lieu de − au milieu, √(x + 5) + 3, car (√(x + 5) − 3)(√(x + 5) + 3) = x + 5 − 9 = x − 4.
3. Pour x ≠ 4, le quotient (√(x + 5) − 3)/(x − 4) vaut donc 1/(√(x + 5) + 3).
4. Quand x tend vers 4, il tend vers 1/6 : f'(4) = 1/6.

:::

Une limite peut ainsi se **reconnaître** : lim x→4 (√x − 2)/(x − 4) est le nombre dérivé de x ↦ √x en 4, donc 1/(2√4) = 1/4.

::: piege Confondre f(x₀) et f'(x₀)
**Erreur : pour f(x) = √x, annoncer f'(9) = 3.** 3 est la valeur f(9), une ordonnée. Le nombre dérivé est 1/(2√9) = 1/6.
:::

::: verifie
Calculer f'(3) pour f(x) = x² − 4x + 1.

---

Avec a = 1 et b = −4, f'(3) = 2 × 1 × 3 − 4 = 2.
:::

::: retenir
ax² + bx + c : 2ax₀ + b ; √x : 1/(2√x₀) ; 1/x : −1/x₀².
:::

## 📐 Tangente à une courbe

Sur la courbe, on joint un point fixe A à un point M, puis on fait glisser M vers A.
Vers quelle droite la sécante (AM) se dirige-t-elle ?

::: figure Les sécantes (AM) se rapprochent de la droite T quand M se rapproche de A
<svg viewBox="0 0 300 260"><title>Une courbe, deux sécantes passant par A et la tangente en A</title><line x1="16" y1="206" x2="284" y2="206" stroke="#0f172a" stroke-width="1.6"/><line x1="69.6" y1="244" x2="69.6" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,206 277,202.5 277,209.5" fill="#0f172a"/><polygon points="69.6,16 66.1,23 73.1,23" fill="#0f172a"/><line x1="16" y1="203" x2="16" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="123.2" y1="203" x2="123.2" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="123.2" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="176.8" y1="203" x2="176.8" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="176.8" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="230.4" y1="203" x2="230.4" y2="209" stroke="#0f172a" stroke-width="1.3"/><text x="230.4" y="220" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="66.6" y1="244" x2="72.6" y2="244" stroke="#0f172a" stroke-width="1.3"/><text x="63.6" y="248" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="66.6" y1="168" x2="72.6" y2="168" stroke="#0f172a" stroke-width="1.3"/><text x="63.6" y="172" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="66.6" y1="130" x2="72.6" y2="130" stroke="#0f172a" stroke-width="1.3"/><text x="63.6" y="134" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="66.6" y1="92" x2="72.6" y2="92" stroke="#0f172a" stroke-width="1.3"/><text x="63.6" y="96" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="66.6" y1="54" x2="72.6" y2="54" stroke="#0f172a" stroke-width="1.3"/><text x="63.6" y="58" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="280" y="199" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="77.6" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,187 19.7,189.5 23.4,191.9 27.1,194.1 30.9,196.1 34.6,197.9 38.3,199.5 42,201 45.7,202.2 49.4,203.3 53.2,204.2 56.9,204.9 60.6,205.5 64.3,205.8 68,206 71.7,206 75.5,205.8 79.2,205.4 82.9,204.8 86.6,204.1 90.3,203.2 94,202 97.8,200.8 101.5,199.3 105.2,197.6 108.9,195.8 112.6,193.8 116.3,191.6 120.1,189.2 123.8,186.6 127.5,183.8 131.2,180.9 134.9,177.8 138.6,174.5 142.4,171 146.1,167.3 149.8,163.5 153.5,159.4 157.2,155.2 160.9,150.8 164.7,146.3 168.4,141.5 172.1,136.5 175.8,131.4 179.5,126.1 183.2,120.6 186.9,114.9 190.7,109.1 194.4,103 198.1,96.8 201.8,90.4 205.5,83.8 209.2,77 213,70.1 216.7,62.9 220.4,55.6 224.1,48.1 227.8,40.4 231.5,32.6 235.3,24.5 239,16.3" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="85.1,241.1 87.3,237.9 89.5,234.8 91.7,231.7 93.9,228.5 96.1,225.4 98.3,222.2 100.6,219.1 102.8,216 105,212.8 107.2,209.7 109.4,206.6 111.6,203.4 113.8,200.3 116,197.2 118.2,194 120.5,190.9 122.7,187.8 124.9,184.6 127.1,181.5 129.3,178.4 131.5,175.2 133.7,172.1 135.9,168.9 138.1,165.8 140.4,162.7 142.6,159.5 144.8,156.4 147,153.3 149.2,150.1 151.4,147 153.6,143.9 155.8,140.7 158,137.6 160.3,134.5 162.5,131.3 164.7,128.2 166.9,125.1 169.1,121.9 171.3,118.8 173.5,115.7 175.7,112.5 177.9,109.4 180.2,106.2 182.4,103.1 184.6,100 186.8,96.8 189,93.7 191.2,90.6 193.4,87.4 195.6,84.3 197.8,81.2 200,78 202.3,74.9 204.5,71.8 206.7,68.6 208.9,65.5 211.1,62.4 213.3,59.2 215.5,56.1 217.7,53 219.9,49.8 222.2,46.7 224.4,43.5 226.6,40.4 228.8,37.3 231,34.1 233.2,31 235.4,27.9 237.6,24.7 239.8,21.6 242.1,18.5" fill="none" stroke="#1d4ed8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><circle cx="230.4" cy="35" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><text x="222.4" y="29" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₁</text><polyline points="69.6,244 71.8,241.6 74,239.3 76.2,236.9 78.4,234.6 80.7,232.2 82.9,229.9 85.1,227.5 87.3,225.2 89.5,222.8 91.7,220.5 93.9,218.1 96.1,215.8 98.3,213.4 100.6,211.1 102.8,208.7 105,206.4 107.2,204 109.4,201.7 111.6,199.3 113.8,197 116,194.6 118.2,192.3 120.5,189.9 122.7,187.6 124.9,185.2 127.1,182.9 129.3,180.5 131.5,178.2 133.7,175.8 135.9,173.5 138.1,171.1 140.4,168.8 142.6,166.4 144.8,164.1 147,161.7 149.2,159.4 151.4,157 153.6,154.7 155.8,152.3 158,150 160.3,147.6 162.5,145.2 164.7,142.9 166.9,140.5 169.1,138.2 171.3,135.8 173.5,133.5 175.7,131.1 177.9,128.8 180.2,126.4 182.4,124.1 184.6,121.7 186.8,119.4 189,117 191.2,114.7 193.4,112.3 195.6,110 197.8,107.6 200,105.3 202.3,102.9 204.5,100.6 206.7,98.2 208.9,95.9 211.1,93.5 213.3,91.2 215.5,88.8 217.7,86.5 219.9,84.1 222.2,81.8 224.4,79.4 226.6,77.1 228.8,74.7 231,72.4 233.2,70 235.4,67.7 237.6,65.3 239.8,63 242.1,60.6 244.3,58.3 246.5,55.9" fill="none" stroke="#1d4ed8" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/><circle cx="176.8" cy="130" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><text x="168.8" y="124" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₂</text><polyline points="48.2,240.2 51.1,238.1 54.1,236 57,233.9 60,231.8 62.9,229.8 65.8,227.7 68.8,225.6 71.7,223.5 74.7,221.4 77.6,219.3 80.6,217.2 83.5,215.1 86.5,213 89.4,210.9 92.4,208.8 95.3,206.8 98.3,204.7 101.2,202.6 104.2,200.5 107.1,198.4 110.1,196.3 113,194.2 116,192.1 118.9,190 121.9,187.9 124.8,185.9 127.8,183.8 130.7,181.7 133.7,179.6 136.6,177.5 139.5,175.4 142.5,173.3 145.4,171.2 148.4,169.1 151.3,167.1 154.3,165 157.2,162.9 160.2,160.8 163.1,158.7 166.1,156.6 169,154.5 172,152.4 174.9,150.3 177.9,148.2 180.8,146.1 183.8,144.1 186.7,142 189.7,139.9 192.6,137.8 195.6,135.7 198.5,133.6 201.5,131.5 204.4,129.4 207.4,127.3 210.3,125.2 213.2,123.2 216.2,121.1 219.1,119 222.1,116.9 225,114.8 228,112.7 230.9,110.6 233.9,108.5 236.8,106.4 239.8,104.3 242.7,102.3 245.7,100.2 248.6,98.1 251.6,96 254.5,93.9 257.5,91.8 260.4,89.7 263.4,87.6 266.3,85.5 269.3,83.5 272.2,81.4 275.2,79.3 278.1,77.2 281.1,75.1 284,73" fill="none" stroke="#b45309" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="123.2" cy="187" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="129.2" y="201" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="279.9" y="98.4" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text></svg>
:::

::: definition
Soit f dérivable en x₀. La **tangente** à la courbe (C) au point M₀(x₀ ; f(x₀)) est la droite passant par M₀ de coefficient directeur (la **pente**) f'(x₀). Une équation est :

y = f'(x₀)(x − x₀) + f(x₀)

:::

::: figure En S la tangente est horizontale, en A elle a pour pente 2
<svg viewBox="0 0 280 280"><title>Courbe avec une tangente horizontale et une tangente oblique</title><line x1="16" y1="181.3" x2="264" y2="181.3" stroke="#0f172a" stroke-width="1.6"/><line x1="98.7" y1="264" x2="98.7" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="264,181.3 257,177.8 257,184.8" fill="#0f172a"/><polygon points="98.7,16 95.2,23 102.2,23" fill="#0f172a"/><line x1="16" y1="178.3" x2="16" y2="184.3" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="195.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="57.3" y1="178.3" x2="57.3" y2="184.3" stroke="#0f172a" stroke-width="1.3"/><text x="57.3" y="195.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="140" y1="178.3" x2="140" y2="184.3" stroke="#0f172a" stroke-width="1.3"/><text x="140" y="195.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="181.3" y1="178.3" x2="181.3" y2="184.3" stroke="#0f172a" stroke-width="1.3"/><text x="181.3" y="195.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="222.7" y1="178.3" x2="222.7" y2="184.3" stroke="#0f172a" stroke-width="1.3"/><text x="222.7" y="195.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="95.7" y1="264" x2="101.7" y2="264" stroke="#0f172a" stroke-width="1.3"/><text x="92.7" y="268" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="95.7" y1="222.7" x2="101.7" y2="222.7" stroke="#0f172a" stroke-width="1.3"/><text x="92.7" y="226.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="95.7" y1="140" x2="101.7" y2="140" stroke="#0f172a" stroke-width="1.3"/><text x="92.7" y="144" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="95.7" y1="98.7" x2="101.7" y2="98.7" stroke="#0f172a" stroke-width="1.3"/><text x="92.7" y="102.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="95.7" y1="57.3" x2="101.7" y2="57.3" stroke="#0f172a" stroke-width="1.3"/><text x="92.7" y="61.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="260" y="174.3" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="106.7" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="49.1,22.6 52.1,35.7 55.1,48.4 58.2,60.6 61.2,72.4 64.2,83.7 67.3,94.6 70.3,105.1 73.3,115.1 76.3,124.6 79.4,133.8 82.4,142.4 85.4,150.6 88.5,158.4 91.5,165.8 94.5,172.7 97.6,179.1 100.6,185.1 103.6,190.7 106.7,195.8 109.7,200.4 112.7,204.7 115.8,208.4 118.8,211.8 121.8,214.7 124.8,217.1 127.9,219.1 130.9,220.7 133.9,221.8 137,222.4 140,222.7 143,222.4 146.1,221.8 149.1,220.7 152.1,219.1 155.2,217.1 158.2,214.7 161.2,211.8 164.2,208.4 167.3,204.7 170.3,200.4 173.3,195.8 176.4,190.7 179.4,185.1 182.4,179.1 185.5,172.7 188.5,165.8 191.5,158.4 194.6,150.6 197.6,142.4 200.6,133.8 203.7,124.6 206.7,115.1 209.7,105.1 212.7,94.6 215.8,83.7 218.8,72.4 221.8,60.6 224.9,48.4 227.9,35.7 230.9,22.6" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="98.7" y1="222.7" x2="181.3" y2="222.7" stroke="#1d4ed8" stroke-width="2"/><polyline points="140,264 141.3,261.3 142.7,258.6 144,255.9 145.4,253.3 146.7,250.6 148.1,247.9 149.4,245.2 150.7,242.5 152.1,239.8 153.4,237.1 154.8,234.4 156.1,231.8 157.5,229.1 158.8,226.4 160.2,223.7 161.5,221 162.8,218.3 164.2,215.6 165.5,213 166.9,210.3 168.2,207.6 169.6,204.9 170.9,202.2 172.2,199.5 173.6,196.8 174.9,194.1 176.3,191.5 177.6,188.8 179,186.1 180.3,183.4 181.6,180.7 183,178 184.3,175.3 185.7,172.7 187,170 188.4,167.3 189.7,164.6 191,161.9 192.4,159.2 193.7,156.5 195.1,153.8 196.4,151.2 197.8,148.5 199.1,145.8 200.5,143.1 201.8,140.4 203.1,137.7 204.5,135 205.8,132.4 207.2,129.7 208.5,127 209.9,124.3 211.2,121.6 212.5,118.9 213.9,116.2 215.2,113.5 216.6,110.9 217.9,108.2 219.3,105.5 220.6,102.8 221.9,100.1 223.3,97.4 224.6,94.7 226,92.1 227.3,89.4 228.7,86.7 230,84 231.3,81.3 232.7,78.6 234,75.9 235.4,73.2 236.7,70.6 238.1,67.9 239.4,65.2 240.8,62.5 242.1,59.8 243.4,57.1 244.8,54.4 246.1,51.8 247.5,49.1" fill="none" stroke="#b45309" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="140" cy="222.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="136" y="240.7" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><circle cx="181.3" cy="181.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="189.3" y="195.3" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text></svg>
:::

::: exemple La tangente à la courbe de f(x) = x² − 2x au point d'abscisse 2

1. f(2) = 0 : c'est l'ordonnée du point de contact A(2 ; 0).
2. f'(x₀) = 2x₀ − 2, donc f'(2) = 2 : c'est la pente.
3. y = 2(x − 2) + 0, soit y = 2x − 4.

:::

::: propriete
Si f'(x₀) = 0, la tangente est **horizontale** (parallèle à l'axe des abscisses) : ici au point S(1 ; −1). Deux tangentes parallèles ont la même pente.
:::

Si f est continue en x₀ et si le quotient (f(x) − f(x₀))/(x − x₀) tend vers +∞ (ou vers −∞) en x₀, alors f n'est **pas** dérivable en x₀, mais (C) admet en M₀ une **tangente verticale**.

::: figure La courbe traverse O avec une tangente verticale
<svg viewBox="0 0 300 199.5"><title>Courbe traversant l&#x27;origine avec une tangente verticale</title><line x1="16" y1="99.8" x2="284" y2="99.8" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="183.5" x2="150" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,99.8 277,96.2 277,103.2" fill="#0f172a"/><polygon points="150,16 146.5,23 153.5,23" fill="#0f172a"/><line x1="16" y1="96.8" x2="16" y2="102.8" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="113.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><line x1="49.5" y1="96.8" x2="49.5" y2="102.8" stroke="#0f172a" stroke-width="1.3"/><text x="49.5" y="113.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="83" y1="96.8" x2="83" y2="102.8" stroke="#0f172a" stroke-width="1.3"/><text x="83" y="113.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="116.5" y1="96.8" x2="116.5" y2="102.8" stroke="#0f172a" stroke-width="1.3"/><text x="116.5" y="113.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="183.5" y1="96.8" x2="183.5" y2="102.8" stroke="#0f172a" stroke-width="1.3"/><text x="183.5" y="113.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="217" y1="96.8" x2="217" y2="102.8" stroke="#0f172a" stroke-width="1.3"/><text x="217" y="113.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="250.5" y1="96.8" x2="250.5" y2="102.8" stroke="#0f172a" stroke-width="1.3"/><text x="250.5" y="113.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="147" y1="166.8" x2="153" y2="166.8" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="170.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="147" y1="133.2" x2="153" y2="133.2" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="137.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="147" y1="66.2" x2="153" y2="66.2" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="70.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="147" y1="32.8" x2="153" y2="32.8" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="36.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="280" y="92.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="158" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,166.8 16.4,166.6 16.9,166.5 17.3,166.4 17.8,166.3 18.2,166.2 18.7,166.1 19.1,166 19.6,165.9 20,165.7 20.5,165.6 20.9,165.5 21.4,165.4 21.8,165.3 22.3,165.2 22.7,165.1 23.1,164.9 23.6,164.8 24,164.7 24.5,164.6 24.9,164.5 25.4,164.4 25.8,164.2 26.3,164.1 26.7,164 27.2,163.9 27.6,163.8 28.1,163.7 28.5,163.5 29,163.4 29.4,163.3 29.8,163.2 30.3,163.1 30.7,163 31.2,162.8 31.6,162.7 32.1,162.6 32.5,162.5 33,162.4 33.4,162.2 33.9,162.1 34.3,162 34.8,161.9 35.2,161.8 35.7,161.6 36.1,161.5 36.5,161.4 37,161.3 37.4,161.2 37.9,161 38.3,160.9 38.8,160.8 39.2,160.7 39.7,160.5 40.1,160.4 40.6,160.3 41,160.2 41.5,160.1 41.9,159.9 42.4,159.8 42.8,159.7 43.2,159.6 43.7,159.4 44.1,159.3 44.6,159.2 45,159 45.5,158.9 45.9,158.8 46.4,158.7 46.8,158.5 47.3,158.4 47.7,158.3 48.2,158.2 48.6,158 49.1,157.9 49.5,157.8 49.9,157.6 50.4,157.5 50.8,157.4 51.3,157.3 51.7,157.1 52.2,157 52.6,156.9 53.1,156.7 53.5,156.6 54,156.5 54.4,156.3 54.9,156.2 55.3,156.1 55.8,155.9 56.2,155.8 56.6,155.7 57.1,155.5 57.5,155.4 58,155.3 58.4,155.1 58.9,155 59.3,154.9 59.8,154.7 60.2,154.6 60.7,154.5 61.1,154.3 61.6,154.2 62,154 62.5,153.9 62.9,153.8 63.3,153.6 63.8,153.5 64.2,153.3 64.7,153.2 65.1,153.1 65.6,152.9 66,152.8 66.5,152.6 66.9,152.5 67.4,152.4 67.8,152.2 68.3,152.1 68.7,151.9 69.2,151.8 69.6,151.6 70,151.5 70.5,151.4 70.9,151.2 71.4,151.1 71.8,150.9 72.3,150.8 72.7,150.6 73.2,150.5 73.6,150.3 74.1,150.2 74.5,150 75,149.9 75.4,149.7 75.9,149.6 76.3,149.4 76.7,149.3 77.2,149.1 77.6,149 78.1,148.8 78.5,148.7 79,148.5 79.4,148.4 79.9,148.2 80.3,148.1 80.8,147.9 81.2,147.8 81.7,147.6 82.1,147.4 82.6,147.3 83,147.1 83.4,147 83.9,146.8 84.3,146.7 84.8,146.5 85.2,146.3 85.7,146.2 86.1,146 86.6,145.8 87,145.7 87.5,145.5 87.9,145.4 88.4,145.2 88.8,145 89.3,144.9 89.7,144.7 90.1,144.5 90.6,144.4 91,144.2 91.5,144 91.9,143.9 92.4,143.7 92.8,143.5 93.3,143.3 93.7,143.2 94.2,143 94.6,142.8 95.1,142.7 95.5,142.5 96,142.3 96.4,142.1 96.8,141.9 97.3,141.8 97.7,141.6 98.2,141.4 98.6,141.2 99.1,141.1 99.5,140.9 100,140.7 100.4,140.5 100.9,140.3 101.3,140.1 101.8,139.9 102.2,139.8 102.7,139.6 103.1,139.4 103.5,139.2 104,139 104.4,138.8 104.9,138.6 105.3,138.4 105.8,138.2 106.2,138 106.7,137.8 107.1,137.7 107.6,137.5 108,137.3 108.5,137.1 108.9,136.9 109.4,136.7 109.8,136.4 110.2,136.2 110.7,136 111.1,135.8 111.6,135.6 112,135.4 112.5,135.2 112.9,135 113.4,134.8 113.8,134.6 114.3,134.3 114.7,134.1 115.2,133.9 115.6,133.7 116.1,133.5 116.5,133.2 116.9,133 117.4,132.8 117.8,132.6 118.3,132.3 118.7,132.1 119.2,131.9 119.6,131.6 120.1,131.4 120.5,131.2 121,130.9 121.4,130.7 121.9,130.5 122.3,130.2 122.8,130 123.2,129.7 123.6,129.5 124.1,129.2 124.5,129 125,128.7 125.4,128.4 125.9,128.2 126.3,127.9 126.8,127.6 127.2,127.4 127.7,127.1 128.1,126.8 128.6,126.6 129,126.3 129.5,126 129.9,125.7 130.3,125.4 130.8,125.1 131.2,124.8 131.7,124.5 132.1,124.2 132.6,123.9 133,123.6 133.5,123.3 133.9,123 134.4,122.6 134.8,122.3 135.3,122 135.7,121.6 136.2,121.3 136.6,120.9 137,120.6 137.5,120.2 137.9,119.8 138.4,119.5 138.8,119.1 139.3,118.7 139.7,118.3 140.2,117.9 140.6,117.5 141.1,117 141.5,116.6 142,116.2 142.4,115.7 142.9,115.2 143.3,114.7 143.7,114.2 144.2,113.7 144.6,113.2 145.1,112.6 145.5,112 146,111.4 146.4,110.7 146.9,110 147.3,109.2 147.8,108.4 148.2,107.5 148.7,106.5 149.1,105.2 149.6,103.6 150,99.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150,99.8 150.4,95.9 150.9,94.3 151.3,93 151.8,92 152.2,91.1 152.7,90.3 153.1,89.5 153.6,88.8 154,88.1 154.5,87.5 154.9,86.9 155.4,86.4 155.8,85.8 156.3,85.3 156.7,84.8 157.1,84.3 157.6,83.8 158,83.3 158.5,82.9 158.9,82.5 159.4,82 159.8,81.6 160.3,81.2 160.7,80.8 161.2,80.4 161.6,80 162.1,79.6 162.5,79.3 163,78.9 163.4,78.6 163.8,78.2 164.3,77.9 164.7,77.5 165.2,77.2 165.6,76.9 166.1,76.5 166.5,76.2 167,75.9 167.4,75.6 167.9,75.3 168.3,75 168.8,74.7 169.2,74.4 169.7,74.1 170.1,73.8 170.5,73.5 171,73.2 171.4,73 171.9,72.7 172.3,72.4 172.8,72.1 173.2,71.9 173.7,71.6 174.1,71.3 174.6,71.1 175,70.8 175.5,70.5 175.9,70.3 176.4,70 176.8,69.8 177.2,69.5 177.7,69.3 178.1,69 178.6,68.8 179,68.6 179.5,68.3 179.9,68.1 180.4,67.9 180.8,67.6 181.3,67.4 181.7,67.2 182.2,66.9 182.6,66.7 183.1,66.5 183.5,66.2 183.9,66 184.4,65.8 184.8,65.6 185.3,65.4 185.7,65.2 186.2,64.9 186.6,64.7 187.1,64.5 187.5,64.3 188,64.1 188.4,63.9 188.9,63.7 189.3,63.5 189.8,63.3 190.2,63.1 190.6,62.8 191.1,62.6 191.5,62.4 192,62.2 192.4,62 192.9,61.8 193.3,61.7 193.8,61.5 194.2,61.3 194.7,61.1 195.1,60.9 195.6,60.7 196,60.5 196.5,60.3 196.9,60.1 197.3,59.9 197.8,59.7 198.2,59.5 198.7,59.4 199.1,59.2 199.6,59 200,58.8 200.5,58.6 200.9,58.4 201.4,58.3 201.8,58.1 202.3,57.9 202.7,57.7 203.2,57.6 203.6,57.4 204,57.2 204.5,57 204.9,56.8 205.4,56.7 205.8,56.5 206.3,56.3 206.7,56.2 207.2,56 207.6,55.8 208.1,55.6 208.5,55.5 209,55.3 209.4,55.1 209.9,55 210.3,54.8 210.7,54.6 211.2,54.5 211.6,54.3 212.1,54.1 212.5,54 213,53.8 213.4,53.7 213.9,53.5 214.3,53.3 214.8,53.2 215.2,53 215.7,52.8 216.1,52.7 216.6,52.5 217,52.4 217.4,52.2 217.9,52.1 218.3,51.9 218.8,51.7 219.2,51.6 219.7,51.4 220.1,51.3 220.6,51.1 221,51 221.5,50.8 221.9,50.7 222.4,50.5 222.8,50.4 223.3,50.2 223.7,50.1 224.1,49.9 224.6,49.8 225,49.6 225.5,49.5 225.9,49.3 226.4,49.2 226.8,49 227.3,48.9 227.7,48.7 228.2,48.6 228.6,48.4 229.1,48.3 229.5,48.1 230,48 230.4,47.9 230.8,47.7 231.3,47.6 231.7,47.4 232.2,47.3 232.6,47.1 233.1,47 233.5,46.9 234,46.7 234.4,46.6 234.9,46.4 235.3,46.3 235.8,46.2 236.2,46 236.7,45.9 237.1,45.7 237.5,45.6 238,45.5 238.4,45.3 238.9,45.2 239.3,45 239.8,44.9 240.2,44.8 240.7,44.6 241.1,44.5 241.6,44.4 242,44.2 242.5,44.1 242.9,44 243.4,43.8 243.8,43.7 244.2,43.6 244.7,43.4 245.1,43.3 245.6,43.2 246,43 246.5,42.9 246.9,42.8 247.4,42.6 247.8,42.5 248.3,42.4 248.7,42.2 249.2,42.1 249.6,42 250.1,41.9 250.5,41.7 250.9,41.6 251.4,41.5 251.8,41.3 252.3,41.2 252.7,41.1 253.2,41 253.6,40.8 254.1,40.7 254.5,40.6 255,40.5 255.4,40.3 255.9,40.2 256.3,40.1 256.8,39.9 257.2,39.8 257.6,39.7 258.1,39.6 258.5,39.5 259,39.3 259.4,39.2 259.9,39.1 260.3,39 260.8,38.8 261.2,38.7 261.7,38.6 262.1,38.5 262.6,38.3 263,38.2 263.5,38.1 263.9,38 264.3,37.9 264.8,37.7 265.2,37.6 265.7,37.5 266.1,37.4 266.6,37.3 267,37.1 267.5,37 267.9,36.9 268.4,36.8 268.8,36.7 269.3,36.5 269.7,36.4 270.2,36.3 270.6,36.2 271,36.1 271.5,36 271.9,35.8 272.4,35.7 272.8,35.6 273.3,35.5 273.7,35.4 274.2,35.3 274.6,35.1 275.1,35 275.5,34.9 276,34.8 276.4,34.7 276.9,34.6 277.3,34.4 277.7,34.3 278.2,34.2 278.6,34.1 279.1,34 279.5,33.9 280,33.8 280.4,33.6 280.9,33.5 281.3,33.4 281.8,33.3 282.2,33.2 282.7,33.1 283.1,33 283.6,32.9 284,32.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="150" y1="146.7" x2="150" y2="52.8" stroke="#b45309" stroke-width="3"/><circle cx="150" cy="99.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="158" y="113.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

::: piege Oublier le décalage x₀
**Erreur : écrire y = 2x + 0 pour la tangente en A(2 ; 0).** La droite doit passer par A : on multiplie la pente par (x − 2), pas par x.
:::

::: verifie
Une courbe a au point d'abscisse 3 la tangente y = −2x + 7. Que valent f(3) et f'(3) ?

---

Le point de contact est sur la tangente : f(3) = −2 × 3 + 7 = 1. La pente donne f'(3) = −2.
:::

::: retenir
Tangente : y = f'(x₀)(x − x₀) + f(x₀).
:::

## 🔎 Approximation affine

Sans calculatrice, combien vaut √4,02 ?
Tout près d'un point, la courbe se confond presque avec sa tangente.

::: figure Près de M(4 ; 2), la courbe de √x et sa tangente sont presque confondues
<svg viewBox="0 0 300 200"><title>La courbe de la racine carrée et sa tangente au point d&#x27;abscisse 4</title><line x1="16" y1="184" x2="284" y2="184" stroke="#0f172a" stroke-width="1.6"/><line x1="16" y1="184" x2="16" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,184 277,180.5 277,187.5" fill="#0f172a"/><polygon points="16,16 12.5,23 19.5,23" fill="#0f172a"/><line x1="42.8" y1="181" x2="42.8" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="42.8" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="123.2" y1="181" x2="123.2" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="123.2" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="257.2" y1="181" x2="257.2" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="257.2" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="13" y1="142" x2="19" y2="142" stroke="#0f172a" stroke-width="1.3"/><text x="10" y="146" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="13" y1="100" x2="19" y2="100" stroke="#0f172a" stroke-width="1.3"/><text x="10" y="104" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="13" y1="58" x2="19" y2="58" stroke="#0f172a" stroke-width="1.3"/><text x="10" y="62" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="280" y="177" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="24" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,184 16.9,176.3 17.8,173.2 18.7,170.7 19.6,168.7 20.5,166.9 21.4,165.2 22.3,163.7 23.1,162.3 24,161 24.9,159.8 25.8,158.6 26.7,157.4 27.6,156.4 28.5,155.3 29.4,154.3 30.3,153.3 31.2,152.4 32.1,151.5 33,150.6 33.9,149.7 34.8,148.9 35.7,148 36.5,147.2 37.4,146.4 38.3,145.7 39.2,144.9 40.1,144.2 41,143.4 41.9,142.7 42.8,142 43.7,141.3 44.6,140.6 45.5,140 46.4,139.3 47.3,138.6 48.2,138 49.1,137.4 49.9,136.7 50.8,136.1 51.7,135.5 52.6,134.9 53.5,134.3 54.4,133.7 55.3,133.1 56.2,132.6 57.1,132 58,131.4 58.9,130.9 59.8,130.3 60.7,129.8 61.6,129.2 62.5,128.7 63.3,128.2 64.2,127.7 65.1,127.1 66,126.6 66.9,126.1 67.8,125.6 68.7,125.1 69.6,124.6 70.5,124.1 71.4,123.6 72.3,123.1 73.2,122.7 74.1,122.2 75,121.7 75.9,121.2 76.7,120.8 77.6,120.3 78.5,119.8 79.4,119.4 80.3,118.9 81.2,118.5 82.1,118 83,117.6 83.9,117.2 84.8,116.7 85.7,116.3 86.6,115.8 87.5,115.4 88.4,115 89.3,114.6 90.1,114.1 91,113.7 91.9,113.3 92.8,112.9 93.7,112.5 94.6,112.1 95.5,111.7 96.4,111.3 97.3,110.9 98.2,110.5 99.1,110.1 100,109.7 100.9,109.3 101.8,108.9 102.7,108.5 103.5,108.1 104.4,107.7 105.3,107.3 106.2,106.9 107.1,106.6 108,106.2 108.9,105.8 109.8,105.4 110.7,105.1 111.6,104.7 112.5,104.3 113.4,103.9 114.3,103.6 115.2,103.2 116.1,102.8 116.9,102.5 117.8,102.1 118.7,101.8 119.6,101.4 120.5,101.1 121.4,100.7 122.3,100.4 123.2,100 124.1,99.7 125,99.3 125.9,99 126.8,98.6 127.7,98.3 128.6,97.9 129.5,97.6 130.3,97.2 131.2,96.9 132.1,96.6 133,96.2 133.9,95.9 134.8,95.6 135.7,95.2 136.6,94.9 137.5,94.6 138.4,94.2 139.3,93.9 140.2,93.6 141.1,93.3 142,92.9 142.9,92.6 143.7,92.3 144.6,92 145.5,91.7 146.4,91.3 147.3,91 148.2,90.7 149.1,90.4 150,90.1 150.9,89.8 151.8,89.5 152.7,89.2 153.6,88.8 154.5,88.5 155.4,88.2 156.3,87.9 157.1,87.6 158,87.3 158.9,87 159.8,86.7 160.7,86.4 161.6,86.1 162.5,85.8 163.4,85.5 164.3,85.2 165.2,84.9 166.1,84.6 167,84.3 167.9,84 168.8,83.7 169.7,83.4 170.5,83.1 171.4,82.9 172.3,82.6 173.2,82.3 174.1,82 175,81.7 175.9,81.4 176.8,81.1 177.7,80.8 178.6,80.6 179.5,80.3 180.4,80 181.3,79.7 182.2,79.4 183.1,79.1 183.9,78.9 184.8,78.6 185.7,78.3 186.6,78 187.5,77.7 188.4,77.5 189.3,77.2 190.2,76.9 191.1,76.6 192,76.4 192.9,76.1 193.8,75.8 194.7,75.6 195.6,75.3 196.5,75 197.3,74.7 198.2,74.5 199.1,74.2 200,73.9 200.9,73.7 201.8,73.4 202.7,73.1 203.6,72.9 204.5,72.6 205.4,72.4 206.3,72.1 207.2,71.8 208.1,71.6 209,71.3 209.9,71 210.7,70.8 211.6,70.5 212.5,70.3 213.4,70 214.3,69.7 215.2,69.5 216.1,69.2 217,69 217.9,68.7 218.8,68.5 219.7,68.2 220.6,68 221.5,67.7 222.4,67.5 223.3,67.2 224.1,67 225,66.7 225.9,66.5 226.8,66.2 227.7,66 228.6,65.7 229.5,65.5 230.4,65.2 231.3,65 232.2,64.7 233.1,64.5 234,64.2 234.9,64 235.8,63.7 236.7,63.5 237.5,63.2 238.4,63 239.3,62.8 240.2,62.5 241.1,62.3 242,62 242.9,61.8 243.8,61.6 244.7,61.3 245.6,61.1 246.5,60.8 247.4,60.6 248.3,60.4 249.2,60.1 250.1,59.9 250.9,59.6 251.8,59.4 252.7,59.2 253.6,58.9 254.5,58.7 255.4,58.5 256.3,58.2 257.2,58 258.1,57.8 259,57.5 259.9,57.3 260.8,57.1 261.7,56.8 262.6,56.6 263.5,56.4 264.3,56.1 265.2,55.9 266.1,55.7 267,55.5 267.9,55.2 268.8,55 269.7,54.8 270.6,54.5 271.5,54.3 272.4,54.1 273.3,53.9 274.2,53.6 275.1,53.4 276,53.2 276.9,53 277.7,52.7 278.6,52.5 279.5,52.3 280.4,52.1 281.3,51.9 282.2,51.6 283.1,51.4 284,51.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="16,142 19.4,140.7 22.7,139.4 26.1,138.1 29.4,136.8 32.8,135.4 36.1,134.1 39.5,132.8 42.8,131.5 46.2,130.2 49.5,128.9 52.9,127.6 56.2,126.2 59.6,124.9 62.9,123.6 66.2,122.3 69.6,121 73,119.7 76.3,118.4 79.7,117.1 83,115.8 86.4,114.4 89.7,113.1 93,111.8 96.4,110.5 99.8,109.2 103.1,107.9 106.5,106.6 109.8,105.2 113.2,103.9 116.5,102.6 119.9,101.3 123.2,100 126.5,98.7 129.9,97.4 133.2,96.1 136.6,94.8 139.9,93.4 143.3,92.1 146.7,90.8 150,89.5 153.3,88.2 156.7,86.9 160.1,85.6 163.4,84.2 166.8,82.9 170.1,81.6 173.5,80.3 176.8,79 180.2,77.7 183.5,76.4 186.8,75.1 190.2,73.8 193.6,72.4 196.9,71.1 200.2,69.8 203.6,68.5 207,67.2 210.3,65.9 213.7,64.6 217,63.2 220.3,61.9 223.7,60.6 227.1,59.3 230.4,58 233.8,56.7 237.1,55.4 240.5,54.1 243.8,52.8 247.2,51.4 250.5,50.1 253.8,48.8 257.2,47.5 260.6,46.2 263.9,44.9 267.2,43.6 270.6,42.2 273.9,40.9 277.3,39.6 280.7,38.3 284,37" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><line x1="123.2" y1="184" x2="123.2" y2="100" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="123.2" cy="100" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="117.2" y="92" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="246.5" y="35.1" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tangente</text><text x="257.2" y="82.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">courbe</text></svg>
:::

::: propriete
Si f est dérivable en x₀, alors f(x₀ + h) = f(x₀) + f'(x₀)h + h ζ(h), où ζ est une fonction de limite 0 en 0.

Le nombre f(x₀) + f'(x₀)h est une **approximation affine** de f(x₀ + h) quand h est proche de 0.

:::

::: exemple Valeur approchée de √4,02

1. On pose f(x) = √x et x₀ = 4, car √4 est connue et 4,02 est proche de 4.
2. f(4) = 2 et f'(4) = 1/4.
3. Avec h = 0,02 : √4,02 ≃ 2 + (1/4) × 0,02 = 2,005.

:::

Près de 0, on obtient de même les approximations (1 + x)² ≃ 1 + 2x et √(1 + x) ≃ 1 + x/2.

::: piege Utiliser la formule loin du point
**Erreur : écrire √9 ≃ 2 + 5/4 = 3,25.** h = 5 n'est pas proche de 0 : l'approximation n'est pas fiable si loin.
:::

::: verifie
Donner une valeur approchée de 3,01².

---

Avec f(x) = x², f(3) = 9 et f'(3) = 6 : 3,01² ≃ 9 + 6 × 0,01 = 9,06 (valeur exacte : 9,0601).
:::

::: retenir
f(x₀ + h) ≃ f(x₀) + f'(x₀)h, pour h proche de 0.
:::

## 🧵 Dérivabilité et continuité

Tu traces d'un seul trait la lettre V : le crayon ne quitte jamais la feuille, mais il change brusquement de direction en bas.
Une courbe sans coupure a-t-elle toujours une tangente ?

::: propriete
Si f est dérivable en x₀, alors f est continue en x₀. La réciproque est **fausse** : une fonction peut être continue en un point sans y être dérivable.
:::

::: figure Courbe continue en O, mais deux demi-tangentes de directions différentes
<svg viewBox="0 0 299 210"><title>Courbe de la valeur absolue et ses deux demi-tangentes en O</title><line x1="16" y1="149.5" x2="283" y2="149.5" stroke="#0f172a" stroke-width="1.6"/><line x1="149.5" y1="194" x2="149.5" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="283,149.5 276,146 276,153" fill="#0f172a"/><polygon points="149.5,16 146,23 153,23" fill="#0f172a"/><line x1="16" y1="146.5" x2="16" y2="152.5" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="163.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="60.5" y1="146.5" x2="60.5" y2="152.5" stroke="#0f172a" stroke-width="1.3"/><text x="60.5" y="163.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="105" y1="146.5" x2="105" y2="152.5" stroke="#0f172a" stroke-width="1.3"/><text x="105" y="163.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="194" y1="146.5" x2="194" y2="152.5" stroke="#0f172a" stroke-width="1.3"/><text x="194" y="163.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="238.5" y1="146.5" x2="238.5" y2="152.5" stroke="#0f172a" stroke-width="1.3"/><text x="238.5" y="163.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="146.5" y1="194" x2="152.5" y2="194" stroke="#0f172a" stroke-width="1.3"/><text x="143.5" y="198" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="146.5" y1="105" x2="152.5" y2="105" stroke="#0f172a" stroke-width="1.3"/><text x="143.5" y="109" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="146.5" y1="60.5" x2="152.5" y2="60.5" stroke="#0f172a" stroke-width="1.3"/><text x="143.5" y="64.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="279" y="142.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="157.5" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="24.9,24.9 26.1,26.1 27.4,27.4 28.6,28.6 29.9,29.9 31.1,31.1 32.4,32.4 33.6,33.6 34.9,34.9 36.1,36.1 37.4,37.4 38.6,38.6 39.9,39.9 41.1,41.1 42.3,42.3 43.6,43.6 44.8,44.8 46.1,46.1 47.3,47.3 48.6,48.6 49.8,49.8 51.1,51.1 52.3,52.3 53.6,53.6 54.8,54.8 56.1,56.1 57.3,57.3 58.5,58.5 59.8,59.8 61,61 62.3,62.3 63.5,63.5 64.8,64.8 66,66 67.3,67.3 68.5,68.5 69.8,69.8 71,71 72.2,72.2 73.5,73.5 74.7,74.7 76,76 77.2,77.2 78.5,78.5 79.7,79.7 81,81 82.2,82.2 83.5,83.5 84.7,84.7 86,86 87.2,87.2 88.4,88.4 89.7,89.7 90.9,90.9 92.2,92.2 93.4,93.4 94.7,94.7 95.9,95.9 97.2,97.2 98.4,98.4 99.7,99.7 100.9,100.9 102.2,102.2 103.4,103.4 104.6,104.6 105.9,105.9 107.1,107.1 108.4,108.4 109.6,109.6 110.9,110.9 112.1,112.1 113.4,113.4 114.6,114.6 115.9,115.9 117.1,117.1 118.4,118.4 119.6,119.6 120.8,120.8 122.1,122.1 123.3,123.3 124.6,124.6 125.8,125.8 127.1,127.1 128.3,128.3 129.6,129.6 130.8,130.8 132.1,132.1 133.3,133.3 134.5,134.5 135.8,135.8 137,137 138.3,138.3 139.5,139.5 140.8,140.8 142,142 143.3,143.3 144.5,144.5 145.8,145.8 147,147 148.3,148.3 149.5,149.5 150.7,148.3 152,147 153.2,145.8 154.5,144.5 155.7,143.3 157,142 158.2,140.8 159.5,139.5 160.7,138.3 162,137 163.2,135.8 164.5,134.5 165.7,133.3 166.9,132.1 168.2,130.8 169.4,129.6 170.7,128.3 171.9,127.1 173.2,125.8 174.4,124.6 175.7,123.3 176.9,122.1 178.2,120.8 179.4,119.6 180.7,118.3 181.9,117.1 183.1,115.9 184.4,114.6 185.6,113.4 186.9,112.1 188.1,110.9 189.4,109.6 190.6,108.4 191.9,107.1 193.1,105.9 194.4,104.6 195.6,103.4 196.8,102.2 198.1,100.9 199.3,99.7 200.6,98.4 201.8,97.2 203.1,95.9 204.3,94.7 205.6,93.4 206.8,92.2 208.1,90.9 209.3,89.7 210.6,88.4 211.8,87.2 213,86 214.3,84.7 215.5,83.5 216.8,82.2 218,81 219.3,79.7 220.5,78.5 221.8,77.2 223,76 224.3,74.7 225.5,73.5 226.8,72.2 228,71 229.2,69.8 230.5,68.5 231.7,67.3 233,66 234.2,64.8 235.5,63.5 236.7,62.3 238,61 239.2,59.8 240.5,58.5 241.7,57.3 242.9,56.1 244.2,54.8 245.4,53.6 246.7,52.3 247.9,51.1 249.2,49.8 250.4,48.6 251.7,47.3 252.9,46.1 254.2,44.8 255.4,43.6 256.7,42.3 257.9,41.1 259.1,39.9 260.4,38.6 261.6,37.4 262.9,36.1 264.1,34.9 265.4,33.6 266.6,32.4 267.9,31.1 269.1,29.9 270.4,28.6 271.6,27.4 272.9,26.1 274.1,24.9" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="149.5" y1="149.5" x2="92.9" y2="92.9" stroke="#b45309" stroke-width="2.4"/><polygon points="92.9,92.9 96.4,102.1 102.1,96.4" fill="#b45309"/><line x1="149.5" y1="149.5" x2="206.1" y2="92.9" stroke="#b45309" stroke-width="2.4"/><polygon points="206.1,92.9 196.9,96.4 202.6,102.1" fill="#b45309"/><circle cx="149.5" cy="149.5" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="155.5" y="165.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

::: exemple Pourquoi la valeur absolue n'est pas dérivable en 0

1. u(x) = |x| est continue en 0 : |x| tend vers 0 = u(0).
2. Pour x > 0, (u(x) − u(0))/x = x/x = 1.
3. Pour x < 0, le quotient vaut −x/x = −1, car |x| = −x.
4. Les deux limites, 1 et −1, sont différentes : u n'est pas dérivable en 0.

:::

Démontrons le théorème. Pour x ≠ x₀, posons g(x) = (f(x) − f(x₀))/(x − x₀). Alors f(x) = f(x₀) + (x − x₀)g(x). Quand x tend vers x₀, g(x) tend vers f'(x₀), donc (x − x₀)g(x) tend vers 0 et f(x) tend vers f(x₀).

::: piege Conclure à partir de la continuité
**Erreur : « f est continue en x₀, donc elle y est dérivable ».** La valeur absolue prouve le contraire. En revanche, si f n'est pas continue en x₀, elle n'y est pas dérivable.
:::

::: verifie
Une fonction n'est pas continue en 5. Peut-elle être dérivable en 5 ?

---

Non : si elle était dérivable en 5, le théorème la rendrait continue en 5.
:::

::: retenir
Dérivable ⇒ continue ; l'inverse est faux.
:::

## ↔️ Dérivabilité à droite et à gauche

Une courbe est formée de deux morceaux qui se rejoignent au point A.
Chaque morceau arrive en A avec sa propre pente : comment le décrire ?

::: figure Au point A, une demi-tangente à gauche et une demi-tangente à droite
<svg viewBox="0 0 300 255.3"><title>Deux demi-tangentes de directions différentes au point A</title><line x1="16" y1="150" x2="284" y2="150" stroke="#0f172a" stroke-width="1.6"/><line x1="105.3" y1="239.3" x2="105.3" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,150 277,146.5 277,153.5" fill="#0f172a"/><polygon points="105.3,16 101.8,23 108.8,23" fill="#0f172a"/><line x1="16" y1="147" x2="16" y2="153" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="60.7" y1="147" x2="60.7" y2="153" stroke="#0f172a" stroke-width="1.3"/><text x="60.7" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="150" y1="147" x2="150" y2="153" stroke="#0f172a" stroke-width="1.3"/><text x="150" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="194.7" y1="147" x2="194.7" y2="153" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="239.3" y1="147" x2="239.3" y2="153" stroke="#0f172a" stroke-width="1.3"/><text x="239.3" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="102.3" y1="239.3" x2="108.3" y2="239.3" stroke="#0f172a" stroke-width="1.3"/><text x="99.3" y="243.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="102.3" y1="194.7" x2="108.3" y2="194.7" stroke="#0f172a" stroke-width="1.3"/><text x="99.3" y="198.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="102.3" y1="105.3" x2="108.3" y2="105.3" stroke="#0f172a" stroke-width="1.3"/><text x="99.3" y="109.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="102.3" y1="60.7" x2="108.3" y2="60.7" stroke="#0f172a" stroke-width="1.3"/><text x="99.3" y="64.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="280" y="143" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="113.3" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="42.8,62.5 44.6,67.4 46.4,72.2 48.2,76.8 49.9,81.3 51.7,85.7 53.5,89.9 55.3,94 57.1,97.9 58.9,101.7 60.7,105.3 62.5,108.8 64.2,112.2 66,115.4 67.8,118.5 69.6,121.4 71.4,124.2 73.2,126.8 75,129.3 76.7,131.7 78.5,133.9 80.3,136 82.1,137.9 83.9,139.7 85.7,141.4 87.5,142.9 89.3,144.2 91,145.4 92.8,146.5 94.6,147.4 96.4,148.2 98.2,148.9 100,149.4 101.8,149.7 103.5,149.9 105.3,150 107.1,149.9 108.9,149.7 110.7,149.4 112.5,148.9 114.3,148.2 116.1,147.4 117.8,146.5 119.6,145.4 121.4,144.2 123.2,142.9 125,141.4 126.8,139.7 128.6,137.9 130.3,136 132.1,133.9 133.9,131.7 135.7,129.3 137.5,126.8 139.3,124.2 141.1,121.4 142.9,118.5 144.6,115.4 146.4,112.2 148.2,108.8 150,105.3" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150,105.3 152.1,107.4 154.2,109.5 156.3,111.6 158.3,113.7 160.4,115.8 162.5,117.8 164.6,119.9 166.7,122 168.8,124.1 170.8,126.2 172.9,128.3 175,130.3 177.1,132.4 179.2,134.5 181.3,136.6 183.4,138.7 185.4,140.8 187.5,142.9 189.6,144.9 191.7,147 193.8,149.1 195.9,151.2 197.9,153.3 200,155.4 202.1,157.4 204.2,159.5 206.3,161.6 208.4,163.7 210.4,165.8 212.5,167.9 214.6,170 216.7,172 218.8,174.1 220.9,176.2 223,178.3 225,180.4 227.1,182.5 229.2,184.5 231.3,186.6 233.4,188.7 235.5,190.8 237.5,192.9 239.6,195 241.7,197 243.8,199.1 245.9,201.2 248,203.3 250.1,205.4 252.1,207.5 254.2,209.6 256.3,211.6 258.4,213.7 260.5,215.8 262.6,217.9 264.6,220 266.7,222.1 268.8,224.1 270.9,226.2 273,228.3 275.1,230.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="150" y1="105.3" x2="116" y2="173.3" stroke="#b45309" stroke-width="2.4"/><polygon points="116,173.3 123.6,167 116.5,163.4" fill="#b45309"/><line x1="150" y1="105.3" x2="197.4" y2="152.7" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="197.4,152.7 193.8,143.5 188.2,149.2" fill="#1d4ed8"/><circle cx="150" cy="105.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="160" y="101.3" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="119.3" y="192.7" text-anchor="start" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">à gauche</text><text x="217.1" y="130" text-anchor="start" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">à droite</text></svg>
:::

::: definition
Soit f définie sur un intervalle [x₀ ; b[. f est **dérivable à droite** en x₀ si (f(x) − f(x₀))/(x − x₀) a une limite finie à droite en x₀ ; cette limite se note f'_d(x₀). De même à gauche, sur ]a ; x₀], avec f'_g(x₀).

La **demi-tangente à droite** est la demi-droite d'origine M₀, de pente f'_d(x₀), située dans le demi-plan x ≥ x₀ ; celle **à gauche**, de pente f'_g(x₀), dans le demi-plan x ≤ x₀.

:::

::: propriete
f est dérivable en x₀ **si et seulement si** elle est dérivable à droite et à gauche en x₀ avec f'_d(x₀) = f'_g(x₀).
:::

::: exemple f(x) = x² si x ≤ 1, et f(x) = 2 − x si x > 1

1. f(1) = 1, et les deux morceaux tendent vers 1 : f est continue en 1.
2. À gauche, (x² − 1)/(x − 1) = x + 1, donc f'_g(1) = 2.
3. À droite, (2 − x − 1)/(x − 1) = −1, donc f'_d(1) = −1.
4. 2 ≠ −1 : f n'est pas dérivable en 1. La courbe a deux demi-tangentes de directions différentes, d'équations y = 2x − 1 (x ≤ 1) et y = 2 − x (x ≥ 1).

:::

::: piege Comparer des pentes sans vérifier la continuité
**Erreur : lire la pente de chaque formule sans calculer le quotient avec f(x₀).** Le quotient se calcule avec la vraie valeur f(x₀). Si la courbe saute, il n'a pas de limite finie d'un des côtés.
:::

::: verifie
On sait que f'_g(4) = 3 et f'_d(4) = 3, f étant définie autour de 4. Que conclure ?

---

Les deux nombres dérivés existent et sont égaux : f est dérivable en 4 et f'(4) = 3.
:::

::: retenir
Dérivable en x₀ : f'_g(x₀) et f'_d(x₀) existent et sont égaux.
:::

## 🏹 Demi-tangentes verticales

Un demi-cercle arrive « tout droit » sur l'axe des abscisses.
Quelle pente lui donner à ses extrémités, et dans quel sens la demi-tangente pointe-t-elle ?

::: figure Aux deux extrémités du demi-cercle, les demi-tangentes sont verticales et pointent vers le haut
<svg viewBox="0 0 300 228.5"><title>Demi-cercle avec deux demi-tangentes verticales</title><line x1="16" y1="167.9" x2="284" y2="167.9" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="212.5" x2="150" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="284,167.9 277,164.4 277,171.4" fill="#0f172a"/><polygon points="150,16 146.5,23 153.5,23" fill="#0f172a"/><line x1="16" y1="164.9" x2="16" y2="170.9" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="181.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="60.7" y1="164.9" x2="60.7" y2="170.9" stroke="#0f172a" stroke-width="1.3"/><text x="60.7" y="181.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="105.3" y1="164.9" x2="105.3" y2="170.9" stroke="#0f172a" stroke-width="1.3"/><text x="105.3" y="181.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="194.7" y1="164.9" x2="194.7" y2="170.9" stroke="#0f172a" stroke-width="1.3"/><text x="194.7" y="181.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="239.3" y1="164.9" x2="239.3" y2="170.9" stroke="#0f172a" stroke-width="1.3"/><text x="239.3" y="181.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="147" y1="212.5" x2="153" y2="212.5" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="216.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="147" y1="123.2" x2="153" y2="123.2" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="127.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="147" y1="78.5" x2="153" y2="78.5" stroke="#0f172a" stroke-width="1.3"/><line x1="147" y1="33.9" x2="153" y2="33.9" stroke="#0f172a" stroke-width="1.3"/><text x="144" y="37.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="280" y="160.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="158" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="60.7,167.9 61.1,158.9 61.6,155.3 62,152.5 62.5,150.1 62.9,148 63.3,146.1 63.8,144.4 64.2,142.9 64.7,141.4 65.1,140 65.6,138.6 66,137.4 66.5,136.2 66.9,135 67.4,133.9 67.8,132.9 68.3,131.8 68.7,130.8 69.2,129.9 69.6,128.9 70,128 70.5,127.1 70.9,126.3 71.4,125.4 71.8,124.6 72.3,123.8 72.7,123 73.2,122.3 73.6,121.5 74.1,120.8 74.5,120.1 75,119.4 75.4,118.7 75.9,118 76.3,117.4 76.7,116.7 77.2,116.1 77.6,115.5 78.1,114.9 78.5,114.3 79,113.7 79.4,113.1 79.9,112.5 80.3,112 80.8,111.4 81.2,110.9 81.7,110.3 82.1,109.8 82.6,109.3 83,108.8 83.4,108.3 83.9,107.8 84.3,107.3 84.8,106.8 85.2,106.3 85.7,105.9 86.1,105.4 86.6,105 87,104.5 87.5,104.1 87.9,103.6 88.4,103.2 88.8,102.8 89.3,102.4 89.7,102 90.1,101.5 90.6,101.1 91,100.8 91.5,100.4 91.9,100 92.4,99.6 92.8,99.2 93.3,98.9 93.7,98.5 94.2,98.1 94.6,97.8 95.1,97.4 95.5,97.1 96,96.7 96.4,96.4 96.8,96.1 97.3,95.7 97.7,95.4 98.2,95.1 98.6,94.8 99.1,94.5 99.5,94.2 100,93.9 100.4,93.6 100.9,93.3 101.3,93 101.8,92.7 102.2,92.4 102.7,92.1 103.1,91.8 103.5,91.6 104,91.3 104.4,91 104.9,90.8 105.3,90.5 105.8,90.2 106.2,90 106.7,89.7 107.1,89.5 107.6,89.3 108,89 108.5,88.8 108.9,88.5 109.4,88.3 109.8,88.1 110.2,87.9 110.7,87.6 111.1,87.4 111.6,87.2 112,87 112.5,86.8 112.9,86.6 113.4,86.4 113.8,86.2 114.3,86 114.7,85.8 115.2,85.6 115.6,85.4 116.1,85.2 116.5,85.1 116.9,84.9 117.4,84.7 117.8,84.5 118.3,84.4 118.7,84.2 119.2,84 119.6,83.9 120.1,83.7 120.5,83.5 121,83.4 121.4,83.2 121.9,83.1 122.3,82.9 122.8,82.8 123.2,82.6 123.6,82.5 124.1,82.4 124.5,82.2 125,82.1 125.4,82 125.9,81.9 126.3,81.7 126.8,81.6 127.2,81.5 127.7,81.4 128.1,81.3 128.6,81.1 129,81 129.5,80.9 129.9,80.8 130.3,80.7 130.8,80.6 131.2,80.5 131.7,80.4 132.1,80.3 132.6,80.2 133,80.2 133.5,80.1 133.9,80 134.4,79.9 134.8,79.8 135.3,79.8 135.7,79.7 136.2,79.6 136.6,79.5 137,79.5 137.5,79.4 137.9,79.4 138.4,79.3 138.8,79.2 139.3,79.2 139.7,79.1 140.2,79.1 140.6,79 141.1,79 141.5,78.9 142,78.9 142.4,78.9 142.9,78.8 143.3,78.8 143.7,78.8 144.2,78.7 144.6,78.7 145.1,78.7 145.5,78.6 146,78.6 146.4,78.6 146.9,78.6 147.3,78.6 147.8,78.6 148.2,78.6 148.7,78.5 149.1,78.5 149.6,78.5 150,78.5 150.4,78.5 150.9,78.5 151.3,78.5 151.8,78.6 152.2,78.6 152.7,78.6 153.1,78.6 153.6,78.6 154,78.6 154.5,78.6 154.9,78.7 155.4,78.7 155.8,78.7 156.3,78.8 156.7,78.8 157.1,78.8 157.6,78.9 158,78.9 158.5,78.9 158.9,79 159.4,79 159.8,79.1 160.3,79.1 160.7,79.2 161.2,79.2 161.6,79.3 162.1,79.4 162.5,79.4 163,79.5 163.4,79.5 163.8,79.6 164.3,79.7 164.7,79.8 165.2,79.8 165.6,79.9 166.1,80 166.5,80.1 167,80.2 167.4,80.2 167.9,80.3 168.3,80.4 168.8,80.5 169.2,80.6 169.7,80.7 170.1,80.8 170.5,80.9 171,81 171.4,81.1 171.9,81.3 172.3,81.4 172.8,81.5 173.2,81.6 173.7,81.7 174.1,81.9 174.6,82 175,82.1 175.5,82.2 175.9,82.4 176.4,82.5 176.8,82.6 177.2,82.8 177.7,82.9 178.1,83.1 178.6,83.2 179,83.4 179.5,83.5 179.9,83.7 180.4,83.9 180.8,84 181.3,84.2 181.7,84.4 182.2,84.5 182.6,84.7 183.1,84.9 183.5,85.1 183.9,85.2 184.4,85.4 184.8,85.6 185.3,85.8 185.7,86 186.2,86.2 186.6,86.4 187.1,86.6 187.5,86.8 188,87 188.4,87.2 188.9,87.4 189.3,87.6 189.8,87.9 190.2,88.1 190.6,88.3 191.1,88.5 191.5,88.8 192,89 192.4,89.3 192.9,89.5 193.3,89.7 193.8,90 194.2,90.2 194.7,90.5 195.1,90.8 195.6,91 196,91.3 196.5,91.6 196.9,91.8 197.3,92.1 197.8,92.4 198.2,92.7 198.7,93 199.1,93.3 199.6,93.6 200,93.9 200.5,94.2 200.9,94.5 201.4,94.8 201.8,95.1 202.3,95.4 202.7,95.7 203.2,96.1 203.6,96.4 204,96.7 204.5,97.1 204.9,97.4 205.4,97.8 205.8,98.1 206.3,98.5 206.7,98.9 207.2,99.2 207.6,99.6 208.1,100 208.5,100.4 209,100.8 209.4,101.1 209.9,101.5 210.3,102 210.7,102.4 211.2,102.8 211.6,103.2 212.1,103.6 212.5,104.1 213,104.5 213.4,105 213.9,105.4 214.3,105.9 214.8,106.3 215.2,106.8 215.7,107.3 216.1,107.8 216.6,108.3 217,108.8 217.4,109.3 217.9,109.8 218.3,110.3 218.8,110.9 219.2,111.4 219.7,112 220.1,112.5 220.6,113.1 221,113.7 221.5,114.3 221.9,114.9 222.4,115.5 222.8,116.1 223.3,116.7 223.7,117.4 224.1,118 224.6,118.7 225,119.4 225.5,120.1 225.9,120.8 226.4,121.5 226.8,122.3 227.3,123 227.7,123.8 228.2,124.6 228.6,125.4 229.1,126.3 229.5,127.1 230,128 230.4,128.9 230.8,129.9 231.3,130.8 231.7,131.8 232.2,132.9 232.6,133.9 233.1,135 233.5,136.2 234,137.4 234.4,138.6 234.9,140 235.3,141.4 235.8,142.9 236.2,144.4 236.7,146.1 237.1,148 237.5,150.1 238,152.5 238.4,155.3 238.9,158.9 239.3,167.9" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="60.7" y1="167.9" x2="60.7" y2="105.3" stroke="#b45309" stroke-width="2.4"/><polygon points="60.7,105.3 56.7,114.3 64.7,114.3" fill="#b45309"/><line x1="239.3" y1="167.9" x2="239.3" y2="105.3" stroke="#b45309" stroke-width="2.4"/><polygon points="239.3,105.3 235.3,114.3 243.3,114.3" fill="#b45309"/><circle cx="60.7" cy="167.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="239.3" cy="167.9" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="157" y="75.5" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text></svg>
:::

::: definition
Soit f continue en x₀. Si (f(x) − f(x₀))/(x − x₀) tend vers +∞ ou −∞ quand x tend vers x₀ d'un seul côté, (C) admet de ce côté une **demi-tangente verticale** en M₀. f n'est pas dérivable de ce côté.
:::

Le sens se déduit du signe de la limite et du côté.

| côté     | limite du quotient | la demi-tangente va vers |
| -------- | ------------------ | ------------------------ |
| à droite | +∞                 | le haut                  |
| à droite | −∞                 | le bas                   |
| à gauche | +∞                 | le bas                   |
| à gauche | −∞                 | le haut                  |

::: exemple Le demi-cercle f(x) = √(4 − x²) au point d'abscisse 2

1. f(2) = 0, et l'on ne peut s'approcher de 2 que par la gauche.
2. Pour −2 < x < 2, f(x)/(x − 2) = −√(2 + x)/√(2 − x).
3. Quand x tend vers 2 par la gauche, ce quotient tend vers −∞.
4. Demi-tangente verticale à gauche, dirigée vers le haut.

:::

::: piege Lire le sens sur le seul signe
**Erreur : « la limite est −∞, donc la demi-tangente descend ».** À gauche, x − x₀ est négatif : un quotient négatif signifie que f(x) − f(x₀) est positif, la courbe est au-dessus de M₀.
:::

::: verifie
Que présente la courbe de x ↦ √x au point d'abscisse 0 ?

---

√x/x = 1/√x tend vers +∞ à droite : demi-tangente verticale à droite, dirigée vers le haut.
:::

::: retenir
Quotient de limite infinie : pas de nombre dérivé, une demi-tangente verticale.
:::

## 🗺️ Dérivabilité sur un intervalle

La courbe de f(x) = x² − 2|x| est lisse partout, sauf en un point.
Comment dire précisément où f est dérivable ?

::: figure En O les deux demi-tangentes n'ont pas la même direction
<svg viewBox="0 0 270 270"><title>Courbe de x² − 2 fois valeur absolue de x</title><line x1="16" y1="174.7" x2="254" y2="174.7" stroke="#0f172a" stroke-width="1.6"/><line x1="135" y1="254" x2="135" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="254,174.7 247,171.2 247,178.2" fill="#0f172a"/><polygon points="135,16 131.5,23 138.5,23" fill="#0f172a"/><line x1="16" y1="171.7" x2="16" y2="177.7" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="188.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="55.7" y1="171.7" x2="55.7" y2="177.7" stroke="#0f172a" stroke-width="1.3"/><line x1="95.3" y1="171.7" x2="95.3" y2="177.7" stroke="#0f172a" stroke-width="1.3"/><text x="95.3" y="188.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="174.7" y1="171.7" x2="174.7" y2="177.7" stroke="#0f172a" stroke-width="1.3"/><text x="174.7" y="188.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="214.3" y1="171.7" x2="214.3" y2="177.7" stroke="#0f172a" stroke-width="1.3"/><line x1="132" y1="254" x2="138" y2="254" stroke="#0f172a" stroke-width="1.3"/><text x="129" y="258" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="132" y1="214.3" x2="138" y2="214.3" stroke="#0f172a" stroke-width="1.3"/><text x="129" y="218.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="132" y1="135" x2="138" y2="135" stroke="#0f172a" stroke-width="1.3"/><text x="129" y="139" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="132" y1="95.3" x2="138" y2="95.3" stroke="#0f172a" stroke-width="1.3"/><text x="129" y="99.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="132" y1="55.7" x2="138" y2="55.7" stroke="#0f172a" stroke-width="1.3"/><text x="129" y="59.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="250" y="167.7" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="143" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,55.7 18,63.5 20,71.1 21.9,78.6 23.9,85.8 25.9,92.9 27.9,99.7 29.9,106.3 31.9,112.8 33.9,119 35.8,125.1 37.8,130.9 39.8,136.6 41.8,142 43.8,147.3 45.8,152.4 47.7,157.2 49.7,161.9 51.7,166.3 53.7,170.6 55.7,174.7 57.6,178.5 59.6,182.2 61.6,185.7 63.6,188.9 65.6,192 67.6,194.9 69.5,197.6 71.5,200.1 73.5,202.3 75.5,204.4 77.5,206.3 79.5,208 81.4,209.5 83.4,210.8 85.4,211.9 87.4,212.7 89.4,213.4 91.4,213.9 93.3,214.2 95.3,214.3 97.3,214.2 99.3,213.9 101.3,213.4 103.3,212.7 105.2,211.9 107.2,210.8 109.2,209.5 111.2,208 113.2,206.3 115.2,204.4 117.1,202.3 119.1,200.1 121.1,197.6 123.1,194.9 125.1,192 127.1,188.9 129.1,185.7 131,182.2 133,178.5 135,174.7" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="135,174.7 137,178.5 139,182.2 140.9,185.7 142.9,188.9 144.9,192 146.9,194.9 148.9,197.6 150.9,200.1 152.8,202.3 154.8,204.4 156.8,206.3 158.8,208 160.8,209.5 162.8,210.8 164.8,211.9 166.7,212.7 168.7,213.4 170.7,213.9 172.7,214.2 174.7,214.3 176.6,214.2 178.6,213.9 180.6,213.4 182.6,212.7 184.6,211.9 186.6,210.8 188.5,209.5 190.5,208 192.5,206.3 194.5,204.4 196.5,202.3 198.5,200.1 200.5,197.6 202.4,194.9 204.4,192 206.4,188.9 208.4,185.7 210.4,182.2 212.3,178.5 214.3,174.7 216.3,170.6 218.3,166.3 220.3,161.9 222.3,157.2 224.2,152.4 226.2,147.3 228.2,142 230.2,136.6 232.2,130.9 234.2,125.1 236.1,119 238.1,112.8 240.1,106.3 242.1,99.7 244.1,92.9 246.1,85.8 248,78.6 250,71.1 252,63.5 254,55.7" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="135" y1="174.7" x2="119" y2="206.6" stroke="#b45309" stroke-width="2.4"/><polygon points="119,206.6 126.6,200.3 119.5,196.8" fill="#b45309"/><line x1="135" y1="174.7" x2="151" y2="206.6" stroke="#b45309" stroke-width="2.4"/><polygon points="151,206.6 150.5,196.8 143.4,200.3" fill="#b45309"/><circle cx="135" cy="174.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="143" y="168.7" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="45.7" y="188.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><text x="224.3" y="188.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text></svg>
:::

::: definition
f est **dérivable sur un intervalle ouvert I** si elle est dérivable en tout réel de I. Sur [a ; b[ : dérivable sur ]a ; b[ et à droite en a. Sur ]a ; b] : dérivable sur ]a ; b[ et à gauche en b. Sur [a ; b] : dérivable sur ]a ; b[, à droite en a et à gauche en b.

Le **domaine de dérivabilité** D_d est l'ensemble des réels où f est dérivable.

:::

::: exemple f(x) = x² − 2|x|

1. Sur [0 ; +∞[, f(x) = x² − 2x : dérivable, avec f'_d(0) = −2.
2. Sur ]−∞ ; 0], f(x) = x² + 2x : dérivable, avec f'_g(0) = 2.
3. f'_g(0) ≠ f'_d(0) : f n'est pas dérivable en 0.
4. D_d = IR − {0}, et f est dérivable sur chacun des intervalles ]−∞ ; 0] et [0 ; +∞[.

:::

::: propriete
En notant D_f le domaine de définition, D_c le domaine de continuité et D_d le domaine de dérivabilité, on a D_d ⊂ D_c ⊂ D_f. Ainsi x ↦ √x a D_f = [0 ; +∞[ mais D_d = ]0 ; +∞[.
:::

::: piege Recoller deux intervalles
**Erreur : « f est dérivable sur ]−∞ ; 0] et sur [0 ; +∞[, donc sur IR ».** Au raccord, les pentes peuvent différer : il faut le vérifier.
:::

::: verifie
Quel est le domaine de dérivabilité de x ↦ 1/x ?

---

La fonction est dérivable en tout réel non nul : D_d = IR − {0}, comme son domaine de définition.
:::

::: retenir
Sur un intervalle fermé : dérivable à l'intérieur, et du bon côté à chaque borne.
:::

> 🏆 Pentes, tangentes et demi-tangentes : tu lis désormais une courbe point par point.
