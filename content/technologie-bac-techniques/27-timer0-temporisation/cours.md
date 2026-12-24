# ⏱️ Le Timer0 en temporisateur : faire compter le temps au microcontrôleur

> 💡 « On active l'alarme, et on dispose de quelques secondes pour sortir. Qui compte ces secondes ? »

Le support est un **système d'alarme**. Quand on active la veille, l'opérateur a **30 s** pour quitter le local sans déclencher la sirène, et un voyant « mode_veille » clignote pendant ce temps. Le PIC 16F876A possède un module qui sait mesurer une durée : le **Timer0**. Ce chapitre apprend à le configurer et à le surveiller.

> 🗡️ Les programmes sont en **MikroC**. Les interruptions et le registre INTCON sont présentés au chapitre 26 ; ici, on ne fait que **tester et effacer** un indicateur dans la boucle, sans interruption.

## 🔢 Un compteur qui tient sur 8 bits

L'alarme doit attendre 30 s. Un microcontrôleur ne sait pas « attendre » une durée : il sait **compter des impulsions**.
Jusqu'où le Timer0 peut-il compter, et que se passe-t-il quand il arrive au bout ?

::: definition Le Timer0, TMR0 et le débordement
Le **Timer0** est un module intégré au PIC. Son compteur, le registre **TMR0**, est sur **8 bits** : il prend les valeurs de **0 à 255** (256 valeurs, compteur modulo 256). L'impulsion qui suit 255 le ramène à **0** : c'est le **débordement**. Il met alors à 1 l'indicateur **T0IF**, le bit 2 du registre **INTCON**.
:::

::: figure TMR0 grimpe, retombe à 0 et lève T0IF ; c'est le programme qui rabaisse l'indicateur
<svg viewBox="0 0 422 192"><title>TMR0 monte de 0 à 255 puis revient à 0 ; T0IF passe à 1 à chaque débordement et le programme le remet à 0</title><line x1="50" y1="100" x2="50" y2="18" stroke="#0f172a" stroke-width="1.4" stroke-linecap="round"/><line x1="50" y1="100" x2="390" y2="100" stroke="#0f172a" stroke-width="1.4" stroke-linecap="round"/><text x="44" y="34" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">255</text><text x="44" y="104" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="12" y="66" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">TMR0</text><polyline points="50 100 160 30 160 100 270 30 270 100 380 30 380 100" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><line x1="50" y1="30" x2="390" y2="30" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="4 4"/><polyline points="50 160 160 160 160 135 182 135 182 160 270 160 270 135 292 135 292 160 380 160 380 135 402 135 402 160 405 160" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="12" y="151" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T0IF</text><line x1="160" y1="100" x2="160" y2="135" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="270" y1="100" x2="270" y2="135" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="380" y1="100" x2="380" y2="135" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><text x="160" y="14" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">débordement</text><line x1="160" y1="18" x2="160" y2="28" stroke="#0f172a" stroke-width="1" stroke-linecap="round"/><text x="171" y="182" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">remis à 0 par le programme</text><line x1="182" y1="160" x2="182" y2="171" stroke="#0f172a" stroke-width="1" stroke-linecap="round"/><text x="386" y="116" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">temps</text></svg>
:::

::: exemple Suivre TMR0 et T0IF
1. **Départ.** TMR0 = 0 et T0IF = 0 : le compteur part d'une valeur connue.
2. **Après 255 impulsions.** TMR0 = 255, T0IF vaut toujours 0 : la dernière valeur n'est pas encore un débordement.
3. **Après la 256e impulsion.** TMR0 revient à 0 et T0IF passe à 1 : un cycle complet est terminé.
4. **Ensuite.** Le comptage continue depuis 0, même si T0IF reste à 1.

:::

::: piege Le débordement n'a pas lieu à 255
On croit que « 255 » est la fin du cycle, parce que c'est la plus grande valeur. Le débordement est le **passage de 255 à 0** : un cycle parti de 0 demande **256** impulsions, pas 255.
:::

::: propriete Impulsions restantes avant débordement
Le compteur déborde au passage de 255 à 0, quelle que soit la valeur de départ. Parti de 0, il lui faut 256 impulsions ; parti de 255, une seule. Ensuite, chaque nouveau groupe de 256 impulsions produit un nouveau débordement.
:::

::: verifie
TMR0 vaut 250 et T0IF vaut 0. Il arrive 10 impulsions. Que vaut TMR0, et que vaut T0IF ?
---
6 impulsions mènent au débordement (250 → 255 puis 0), il en reste 4 : **TMR0 = 4** et **T0IF = 1**.
:::

::: retenir
TMR0 compte de 0 à 255 ; au passage de 255 à 0, il déborde et met T0IF à 1.
:::

## 🔀 Temporisateur ou compteur ?

Le même TMR0 peut compter deux choses : des secondes qui passent, ou des évènements.
D'où viennent les impulsions dans chaque cas ?

::: definition Les deux modes du Timer0
- **Mode temporisateur** : TMR0 compte l'**horloge interne**, tirée de l'oscillateur (quartz sur OSC1/OSC2) et divisée par 4. Les impulsions sont régulières : leur nombre représente une **durée**.
- **Mode compteur** : TMR0 compte les impulsions venues de l'extérieur sur la broche **RA4/T0CKI** (un capteur, par exemple) : leur nombre représente des **évènements**.
:::

Le bit **T0CS** choisit l'horloge (0 : oscillateur, 1 : RA4/T0CKI). Le bit **T0SE** choisit, en mode compteur, le front compté (0 : montant, 1 : descendant). Le mode compteur est traité au chapitre 32 ; la suite concerne le **temporisateur**.

::: figure La chaîne du Timer0 : T0CS choisit la source des impulsions et PSA fait passer ou non par le prédiviseur
<svg viewBox="0 0 462 154"><title>Chaîne du Timer0 : horloge interne ou broche RA4, prédiviseur facultatif, compteur TMR0 puis indicateur T0IF</title><rect x="8" y="24" width="92" height="30" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="54" y="43" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OSC1/OSC2</text><rect x="122" y="24" width="34" height="30" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="139" y="43" font-size="12" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">÷ 4</text><line x1="100" y1="39" x2="119.0" y2="39.0" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="122.0 39.0 116.6 41.6 116.6 36.4" fill="#0f172a"/><line x1="156" y1="39" x2="179.0" y2="39.0" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="182.0 39.0 176.6 41.6 176.6 36.4" fill="#0f172a"/><rect x="8" y="92" width="92" height="30" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="54" y="111" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">RA4/T0CKI</text><rect x="120" y="92" width="44" height="30" fill="#fef3c7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="142" y="111" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">front</text><line x1="100" y1="107" x2="117.0" y2="107.0" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="120.0 107.0 114.6 109.6 114.6 104.4" fill="#0f172a"/><line x1="164" y1="107" x2="180.4" y2="81.5" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="182.0 79.0 181.3 85.0 176.9 82.1" fill="#0f172a"/><text x="142" y="140" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T0SE</text><line x1="142" y1="122" x2="142" y2="129" stroke="#0f172a" stroke-width="1" stroke-linecap="round"/><rect x="182" y="28" width="26" height="62" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="192" y="43" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="192" y="81" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="196" y="108" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T0CS</text><line x1="196" y1="90" x2="196" y2="97" stroke="#0f172a" stroke-width="1" stroke-linecap="round"/><polyline points="208 59 230 59" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="246" y="14" width="92" height="30" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="292" y="33" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">prédiviseur</text><polyline points="230 59 230 29" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><line x1="230" y1="29" x2="243.0" y2="29.0" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="246.0 29.0 240.6 31.6 240.6 26.4" fill="#0f172a"/><text x="292" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">PS2 PS1 PS0</text><rect x="352" y="28" width="26" height="70" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="362" y="43" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="362" y="89" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="366" y="116" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">PSA</text><line x1="366" y1="98" x2="366" y2="105" stroke="#0f172a" stroke-width="1" stroke-linecap="round"/><line x1="338" y1="29" x2="349.6" y2="37.3" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="352.0 39.0 346.1 38.0 349.1 33.7" fill="#0f172a"/><polyline points="230 59 230 85" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><line x1="230" y1="85" x2="349.0" y2="85.0" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="352.0 85.0 346.6 87.6 346.6 82.4" fill="#0f172a"/><line x1="378" y1="63" x2="395.0" y2="63.0" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="398.0 63.0 392.6 65.6 392.6 60.4" fill="#0f172a"/><rect x="398" y="46" width="56" height="34" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="426" y="67" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">TMR0</text><line x1="426" y1="80" x2="426.0" y2="115.0" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="426.0 118.0 423.4 112.6 428.6 112.6" fill="#0f172a"/><rect x="398" y="118" width="56" height="28" fill="#fee2e2" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="426" y="136" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T0IF</text></svg>
:::

::: exemple Quel mode pour l'alarme ?
1. **Le besoin** : laisser 30 s à l'opérateur. C'est une durée, pas un nombre d'évènements.
2. **La source** : une horloge régulière, donc l'horloge interne.
3. **Le réglage** : T0CS = 0, mode temporisateur.

:::

::: piege « Compteur » ne veut pas dire « mode compteur »
TMR0 compte toujours quelque chose, dans les deux modes. Le mot **mode compteur** désigne seulement le cas où les impulsions viennent de RA4/T0CKI.
:::

::: methode Choisir le mode
- On mesure ou on impose une **durée** : temporisateur (T0CS = 0).
- On dénombre des **passages**, des pièces, des tours : compteur (T0CS = 1).
- Cas limite : un capteur branché sur RA4 avec T0CS = 0 n'est pas compté, le Timer0 n'écoute que son horloge interne.

:::

::: verifie
Un tapis transporte des boîtes devant une cellule reliée à RA4. On veut savoir combien de boîtes sont passées. Quel mode, et quelle valeur de T0CS ?
---
On dénombre des évènements venus de l'extérieur : **mode compteur**, **T0CS = 1**.
:::

::: retenir
T0CS = 0 : temporisateur (horloge interne Fosc/4) ; T0CS = 1 : compteur (impulsions sur RA4).
:::

## 🎛️ Le registre OPTION_REG et le prédiviseur

Avec un quartz de 4 MHz, TMR0 avancerait toutes les microsecondes et déborderait en 256 µs : bien trop vite pour une alarme.
Comment le ralentir ?

::: definition Prédiviseur et OPTION_REG
Le **prédiviseur** divise la fréquence des impulsions avant TMR0 : avec une valeur **DIV**, TMR0 n'avance qu'une fois toutes les DIV impulsions. Le registre **OPTION_REG** choisit le mode, le front et le prédiviseur.
:::

| Bit | 7 | 6 | 5 | 4 | 3 | 2, 1, 0 |
|---|---|---|---|---|---|---|
| Nom | /RBPU | INTEDG | T0CS | T0SE | PSA | PS2 PS1 PS0 |

(« / » se lit « barre ». Les bits 7 et 6 ne concernent pas le Timer0 ; on les laisse ici à 0. Dans un programme qui utilise aussi l'interruption INT, le bit 6 se choisit (chapitre 26).)

- **PSA = 0** : le Timer0 passe par le prédiviseur ;
- **PSA = 1** : sans prédivision, donc DIV = 1, quels que soient PS2, PS1, PS0.

| PS2 PS1 PS0 | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| DIV (si PSA = 0) | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |

::: figure La valeur 0x07 écrite dans OPTION_REG, bit par bit
<svg viewBox="0 0 400 114"><title>Les 8 bits du registre OPTION_REG et la valeur 0x07 écrite bit par bit</title><rect x="8" y="26" width="48" height="28" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="32" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">/RBPU</text><rect x="8" y="54" width="48" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="32" y="73" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="32" y="18" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><rect x="56" y="26" width="48" height="28" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="80" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">INTEDG</text><rect x="56" y="54" width="48" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="80" y="73" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="80" y="18" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><rect x="104" y="26" width="48" height="28" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="128" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T0CS</text><rect x="104" y="54" width="48" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="128" y="73" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="128" y="18" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><rect x="152" y="26" width="48" height="28" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="176" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T0SE</text><rect x="152" y="54" width="48" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="176" y="73" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="176" y="18" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><rect x="200" y="26" width="48" height="28" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="224" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">PSA</text><rect x="200" y="54" width="48" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="224" y="73" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="224" y="18" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><rect x="248" y="26" width="48" height="28" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="272" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">PS2</text><rect x="248" y="54" width="48" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="272" y="73" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="272" y="18" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><rect x="296" y="26" width="48" height="28" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="320" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">PS1</text><rect x="296" y="54" width="48" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="320" y="73" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="320" y="18" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><rect x="344" y="26" width="48" height="28" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="368" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">PS0</text><rect x="344" y="54" width="48" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="368" y="73" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="368" y="18" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="108" y1="90" x2="196" y2="90" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><text x="152" y="106" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">horloge, front</text><line x1="204" y1="90" x2="388" y2="90" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><text x="296" y="106" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">prédiviseur : 256</text><line x1="12" y1="90" x2="100" y2="90" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><text x="56" y="106" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">hors Timer0</text></svg>
:::

::: exemple Décoder OPTION_REG = 0x07
1. **En binaire** : 0x07 = 0000 0111.
2. **Bit 5** : T0CS = 0, le Timer0 compte l'horloge interne.
3. **Bit 3** : PSA = 0, le prédiviseur agit.
4. **Bits 2 à 0** : PS = 111, donc DIV = 256. TMR0 avance toutes les 256 µs au lieu de 1 µs.

:::

::: piege DIV = 1 ne s'obtient pas avec PS = 000
Avec PSA = 0, la combinaison 000 donne DIV = **2**, pas 1. Pour supprimer la prédivision, il faut **PSA = 1** : par exemple OPTION_REG = 0x08.
:::

::: methode Écrire la valeur d'OPTION_REG
1. Temporisateur : T0CS = 0 (et T0SE = 0, qui n'intervient pas).
2. DIV de 2 à 256 : PSA = 0 et PS2-PS0 lus dans la table ; la valeur vaut alors 0x00 à 0x07.
3. Sans prédiviseur : PSA = 1, soit 0x08.

:::

::: verifie
Que règle OPTION_REG = 0x04 ?
---
0000 0100 : T0CS = 0 (temporisateur), PSA = 0, PS = 100, donc **DIV = 32**.
:::

::: retenir
PSA = 0 : DIV vaut 2 à 256 selon PS2-PS0 ; PSA = 1 : DIV = 1.
:::

## 📐 La durée d'un cycle de comptage

Avec DIV = 256, combien de temps sépare deux débordements ?
Le calcul part de la fréquence de l'oscillateur.

::: definition Durée d'un cycle Tc
Avec TMR0 parti de 0, un cycle de comptage dure :

$$ Tc = (256 × DIV × 4) / Fosc $$

**Fosc** est la fréquence de l'oscillateur ; **4** vient de la division de l'horloge par 4 ; **DIV** est le prédiviseur ; **256** est le nombre de pas du compteur. Fosc en MHz donne Tc en µs.
:::

::: exemple Tc à 4 MHz avec DIV = 256
1. **Une impulsion interne** : 4 / 4 MHz = 1 µs.
2. **Un pas de TMR0** : le prédiviseur en laisse passer une sur 256, soit 256 µs.
3. **Un cycle** : 256 pas × 256 µs = **65 536 µs**, environ 65,5 ms.

:::

À Fosc = 4 MHz, la formule donne :

| DIV | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|---|---|
| Tc (µs) | 256 | 512 | 1 024 | 2 048 | 4 096 | 8 192 | 16 384 | 32 768 | 65 536 |

L'application **PIC Timer Calculator** calcule aussi Tc. En simulation, le chronomètre peut afficher une valeur un peu différente (259 µs au lieu de 256 µs pour DIV = 1, par exemple) : les instructions du programme prennent elles aussi du temps.

::: piege Oublier le « × 4 » ou le prédiviseur
Écrire Tc = 256 × DIV / Fosc donne un cycle quatre fois trop court. Écrire 256 × 4 / Fosc oublie DIV. On vérifie avec le repère 4 MHz : Tc (µs) = 256 × DIV.
:::

::: propriete Comment Tc varie
Tc est proportionnelle à DIV et inversement proportionnelle à Fosc : doubler DIV double Tc, doubler Fosc la divise par deux. Le cas extrême est DIV = 256 : c'est le cycle le plus long pour un oscillateur donné.
:::

::: verifie
Calculer Tc pour Fosc = 8 MHz et DIV = 16.
---
Tc = 256 × 16 × 4 / 8 = **2 048 µs** (Fosc en MHz, résultat en µs).
:::

::: retenir
Tc = 256 × DIV × 4 / Fosc, avec TMR0 parti de 0.
:::

## 🚩 Surveiller la fin du cycle : T0IF

Le Timer0 tourne seul, pendant que le programme exécute sa boucle.
Comment le programme apprend-il qu'un cycle vient de finir ?

::: definition Scrutation de T0IF
À chaque débordement, le matériel met **INTCON.T0IF** à 1. Le programme le **teste** dans la boucle (on parle de scrutation), puis le **remet à 0 lui-même**. Le matériel ne l'efface jamais.
:::

::: figure Effacé par le programme, T0IF redonne une impulsion à chaque cycle ; oublié, il reste à 1 après le premier débordement
<svg viewBox="0 0 400 142"><title>T0IF redescend après chaque débordement quand le programme l'efface, sinon il reste à 1</title><line x1="90" y1="14" x2="90" y2="118" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="170" y1="14" x2="170" y2="118" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="250" y1="14" x2="250" y2="118" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><polyline points="90 50 170 50 170 26 190 26 190 50 250 50 250 26 270 26 270 50 390 50" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="8" y="34" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">effacé</text><polyline points="90 106 170 106 170 82 390 82" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="8" y="98" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">non effacé</text><text x="150" y="134" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1er débordement</text><text x="265" y="134" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2e débordement</text></svg>
:::

::: exemple La séquence qui revient à chaque cycle
1. **Tester** : `if (INTCON.T0IF == 1)` : tant que le cycle n'est pas fini, le test est faux.
2. **Effacer** : `INTCON.T0IF = 0` : pour pouvoir repérer le débordement suivant.
3. **Agir** : incrémenter un compteur de cycles.

```c
if (INTCON.T0IF == 1) {
  INTCON.T0IF = 0;
  i = i + 1;
}
```

:::

::: piege Ne pas effacer T0IF
Sans INTCON.T0IF = 0, l'indicateur reste à 1 après le premier débordement. Le test est alors vrai à **chaque tour** de la boucle : le compteur de cycles s'emballe et la temporisation devient bien trop courte.
:::

::: methode Utiliser T0IF
- Au démarrage de la mesure : TMR0 = 0 et INTCON.T0IF = 0, pour un premier cycle complet.
- À chaque test vrai : effacer, puis compter.
- Cas limite : T0IF est mis à 1 même si aucune interruption n'est autorisée (chapitre 26).

:::

::: verifie
T0IF est resté à 1 d'un essai précédent au moment où l'on démarre une nouvelle mesure. Que se passe-t-il ?
---
Le premier test est vrai **immédiatement** : un cycle est compté alors qu'il ne s'est rien écoulé. Il faut effacer T0IF au départ.
:::

::: retenir
T0IF est mis à 1 par le débordement et remis à 0 par le programme.
:::

## 🔁 Des temporisations longues : compter les cycles

Un cycle dure au plus 65,536 ms à 4 MHz. Or le voyant doit rester 0,5 s allumé puis 0,5 s éteint, et l'alarme attend 30 s.
Comment dépasser un cycle ?

::: definition Nombre d'itérations
On compte les débordements dans une variable. Le **nombre d'itérations** N est :

$$ N = durée voulue / Tc $$

arrondi à l'entier **supérieur** pour que la temporisation ne soit pas plus courte que demandé. La durée obtenue est alors N × Tc.
:::

::: figure Huit cycles bout à bout font la demi-seconde du clignotement
<svg viewBox="0 0 380 100"><title>Huit cycles de comptage mis bout à bout donnent environ une demi-seconde</title><rect x="14" y="34" width="44" height="28" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="36.0" y="52" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i = 1</text><rect x="58" y="34" width="44" height="28" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="80.0" y="52" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i = 2</text><rect x="102" y="34" width="44" height="28" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="124.0" y="52" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i = 3</text><rect x="146" y="34" width="44" height="28" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="168.0" y="52" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i = 4</text><rect x="190" y="34" width="44" height="28" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="212.0" y="52" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i = 5</text><rect x="234" y="34" width="44" height="28" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="256.0" y="52" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i = 6</text><rect x="278" y="34" width="44" height="28" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="300.0" y="52" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i = 7</text><rect x="322" y="34" width="44" height="28" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="344.0" y="52" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i = 8</text><text x="36" y="22" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">65,536 ms</text><line x1="14" y1="28" x2="58" y2="28" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="14" y1="25" x2="14" y2="31" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="58" y1="25" x2="58" y2="31" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="14" y1="74" x2="366" y2="74" stroke="#0f172a" stroke-width="1.4" stroke-linecap="round"/><line x1="14" y1="68" x2="14" y2="80" stroke="#0f172a" stroke-width="1.4" stroke-linecap="round"/><line x1="366" y1="68" x2="366" y2="80" stroke="#0f172a" stroke-width="1.4" stroke-linecap="round"/><text x="190" y="92" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8 cycles = 524,288 ms ≈ 0,5 s</text></svg>
:::

::: exemple 0,5 s puis 30 s, à 4 MHz avec DIV = 256
1. **Tc** = 65 536 µs = 0,065536 s.
2. **Pour 0,5 s** : 0,5 / 0,065536 ≈ 7,63, donc **i = 8** ; durée réelle 0,524 s.
3. **Pour 30 s** : 30 / 0,065536 ≈ 457,8, donc **j = 458** ; durée réelle 30,015 s.
4. **Les types** : i monte à 8, un **char** (0 à 255) suffit ; j dépasse 255, il faut un **unsigned int** (0 à 65 535).

:::

::: piege Déclarer j en char
Un char ne dépasse pas 255 : j == 458 n'est **jamais** vrai, la temporisation ne finit pas. Le type se choisit d'après la plus grande valeur à atteindre.
:::

::: verifie
On veut environ 3 s à 4 MHz avec DIV = 256. Combien d'itérations, et quel type de variable ?
---
3 / 0,065536 ≈ 45,8, donc **46 itérations** (environ 3,01 s). 46 tient dans un **char**.
:::

::: retenir
N = durée / Tc, arrondi au-dessus ; au-delà de 255, déclarer le compteur en unsigned int.
:::

## 🧾 Le programme de la temporisation

Le voyant doit clignoter pendant que l'opérateur sort, puis rester allumé une fois le délai écoulé.
Comment assembler le réglage, le test de T0IF et les compteurs dans un seul programme ?

Voici le programme complet : le voyant clignote pendant 30 s, puis reste allumé. En simulation, le manuel ajoute un chronomètre sur RB6 et RB7 pour mesurer la durée ; on l'a retiré ici.

```c
#define icone_armer PORTA.B0
#define mode_veille PORTB.B1
char i;              // cycles entre deux bascules (0 à 8)
unsigned int j;      // cycles depuis l'armement (0 à 458)
bit tempo;           // 1 quand les 30 s sont écoulées

void main() {
  ADCON1 = 0x87;  TRISA = 0x01;  TRISB = 0x00;
  OPTION_REG = 0x07;                // temporisateur, DIV = 256
  PORTB = 0;  TMR0 = 0;  INTCON.T0IF = 0;
  i = 0;  j = 0;  tempo = 0;
  while(1) {
    if (icone_armer == 0) {         // désarmé : tout repart de zéro
      mode_veille = 0;  tempo = 0;
      TMR0 = 0;  INTCON.T0IF = 0;
      i = 0;  j = 0;
    }
    if ((icone_armer == 1) && (tempo == 0)) {
      if (INTCON.T0IF == 1) {       // un cycle vient de finir
        INTCON.T0IF = 0;
        i = i + 1;  j = j + 1;
      }
      if (i == 8) { mode_veille = !mode_veille;  i = 0; }
      if (j == 458) { tempo = 1;  mode_veille = 1;  j = 0;  i = 0; }
    }
  }
}
```

::: exemple Tracer le programme
1. **Armement** : le bloc « désarmé » ne s'exécute plus, TMR0 repart de 0 et le premier cycle est complet.
2. **j = 8** : i vaut 8, mode_veille s'inverse (≈ 0,524 s), puis i revient à 0. Le clignotement a une période voisine de 1 s.
3. **j = 456** : 57e inversion, le voyant est allumé.
4. **j = 458** : tempo passe à 1, le voyant reste allumé et le comptage s'arrête jusqu'au désarmement.

:::

::: piege Oublier de tout remettre à zéro au désarmement
Si le bloc « désarmé » ne remet pas i, j et T0IF à 0, un réarmement reprend l'ancien compte : la temporisation suivante est plus courte.
:::

::: methode Programmer une temporisation
1. Configurer **OPTION_REG** (temporisateur et prédiviseur).
2. Calculer **Tc**, puis le nombre d'itérations.
3. Initialiser TMR0, T0IF et les compteurs à 0.
4. Dans la boucle : tester T0IF, l'effacer, compter.
5. Quand le compteur atteint N : agir, puis le remettre à 0.

:::

::: verifie
Dans le programme, on veut un voyant qui change d'état toutes les 16 itérations. Quelle ligne modifier, et quelle est la nouvelle période ?
---
La ligne du test de i : **if (i == 16)**. Une inversion toutes les 16 × 65,536 ms ≈ 1,05 s, donc une période d'environ **2,1 s**. char suffit toujours.
:::

::: retenir
Configurer, initialiser, tester T0IF, l'effacer, compter, agir à N.
:::

## 🧭 Choisir le prédiviseur

Plusieurs valeurs de DIV permettent d'obtenir la même durée.
Laquelle prendre ?

::: definition Le choix de DIV
La plus grande valeur, **DIV = 256**, donne le cycle le plus long, donc le **moins d'itérations**. Une valeur plus petite donne un pas plus fin : la durée obtenue peut s'approcher davantage de la durée voulue, au prix d'un nombre plus grand d'itérations.
:::

::: exemple Une seconde à 4 MHz, deux réglages
1. **DIV = 256** : 1 / 0,065536 ≈ 15,3, donc N = 16 et la durée vaut 1,049 s.
2. **DIV = 8** : Tc = 2 048 µs ; 1 / 0,002048 ≈ 488,3, donc N = 489 et la durée vaut 1,0015 s.
3. **Bilan** : le second est plus précis mais demande un compteur unsigned int.

:::

::: piege Une « plus grande » durée d'un cycle n'est pas « plus précise »
On croit que DIV = 256 est toujours le meilleur choix parce qu'il réduit le nombre d'itérations. Il réduit le nombre de tours à compter, mais l'arrondi porte sur un cycle entier de 65,536 ms.
:::

::: methode Décider
- L'énoncé impose DIV : on l'utilise.
- Sinon, on prend en général **256**, qui garde le compteur petit.
- Si l'écart à la durée voulue est trop grand, on diminue DIV et on vérifie le type du compteur.

:::

::: verifie
Pour 2 s à 4 MHz, lequel de DIV = 256 (N = 31) et DIV = 64 (N = 123) donne une durée plus proche de 2 s ?
---
31 × 65,536 ms = 2,032 s ; 123 × 16,384 ms = 2,015 s. **DIV = 64** est plus proche, avec plus d'itérations.
:::

::: retenir
DIV grand : peu d'itérations ; DIV petit : réglage plus fin mais compteur plus grand.
:::
