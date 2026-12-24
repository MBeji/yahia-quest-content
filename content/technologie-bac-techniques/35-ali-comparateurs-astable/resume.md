# 📜 Résumé : l'A.L.I. en comparateur et l'astable

Convention : **R2 relie la sortie à e+** ; R1 est l'autre résistance reliée à e+.

- **Saturé** — boucle ouverte ou retour sur e+ : Vd > 0 ⟹ +Vsat, Vd < 0 ⟹ −Vsat (+Vcc ou 0 en asymétrique).
- **Simple seuil** — non inverseur (Ve sur e+) : haut si Ve > Vref ; inverseur (Ve sur e−) : haut si Ve < Vref.
- **Diviseur** — V = Vcc · Rb/(Rh + Rb) ; une thermistance dans le diviseur donne une tension liée à la température.
- **Relais** — sortie haute : transistor saturé, bobine alimentée ; sortie basse : bloqué.
- **Hystérésis inverseur** — R1 à la masse : Vh et Vb = ±Vsat · R1/(R1 + R2).
- **Hystérésis non inverseur** — Ve par R1 sur e+, e− à la masse : Vh et Vb = ±Vsat · R1/R2.
- **Astable** — C entre e− et masse, R sortie vers e− : Vc entre Vb et Vh ; T = TH + TL, f = 1/T.
- **PIC16F876A** — CMCON 0x03 : deux comparateurs, sorties RA4, RA5 ; C1INV (bit 4), C2INV (bit 5).
