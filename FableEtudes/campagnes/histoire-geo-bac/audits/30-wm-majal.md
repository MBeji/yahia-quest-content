# Audit — 30-wm-majal (G11, manuel 206422P01 p. 134-142 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 10 MAJOR, 9 MINOR.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant toute clé et avant d'ouvrir le chapitre ; 30 réponses sur 30 conformes. Une hésitation (défi Q2, option a) et un recouvrement d'options (pratique Q2).
Pages lues à l'image : tome 1, p. 111, 118, 119 et 134 à 142 ; tome 2, p. 143, 144 et 313 à 317.
Chapitre livré : `build --check`, `qa --strict` et `check-figures` sans erreur ; clé la plus longue 1/22 (5 %), la plus courte 1/22 (5 %).
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; mêmes taux de clé (5 % et 5 %) ; 9 notions de 41 à 52 lignes ; `build --check`, `qa --strict`, `check-figures` et `tranche --strict` sans erreur. Après application : `prettier` sur les JSON.
**Non vérifié** : `check-overflow.mjs` ne démarre pas ici (navigateur attendu absent). Le 390 px a été contrôlé par une page Playwright à moi, qui n'est pas le rendu de l'application.

## Les vérifications demandées

- **Croquis** : comparés un à un à la carte agrandie. Trois sont faux ou trompeurs (climats, territoire, transports), et le contour commun est faux au sud-est (M1 à M4). Les flèches et zones de l'organisation de l'espace, les positions des métropoles et les barres de l'énergie sont conformes. Les SVG de remplacement restent des tracés à l'œil, calés sur trois repères (nord-ouest, Maine, Floride) : exacts pour les positions relatives, pas pour les limites fines.
- **Nombre de figures** : huit suffisent (m8).
- **Discordances** : toutes réelles à l'image. 7.1 (2009) et 7.7 (2007) : bien dites, deux années. Les autres manquent de la conduite à tenir (M6, M8, M9). Aucune n'est dans une question, un retenir ou le résumé.
- **Calculs refaits, justes** : 18.3 ; 44.6 ; 10.1 ; 25.7 ; 77.8 ; 20.2 et 22.5 ; 2.6 ; 43 + 27 + 30 = 100 ; barres proportionnelles.
- **« شرح منّا »** : aucun terme ainsi marqué n'a d'entrée au glossaire. Une définition est attribuée à tort à une légende, une autre est coupée (m3).
- **Jugement ou déterminisme** : rien d'ajouté ; « إرغام المكسيك » et « الإمبراطورية الأمريكية » sont cités et attribués.
- **Statistiques** : datées, sauf les parts du trafic (m5) ; « اليوم » à deux endroits (m7, m9).
- **Consignes** p. 137 et 139 : servies, sauf la consigne 2 de la p. 137 (M5) et une omission sur la consigne 1 de la p. 139 (m6).
- **390 px** : 9 SVG et 4 tableaux, puis les 7 SVG et 4 tableaux corrigés : aucun débordement.
- **Chapitres 19 à 29** : énoncés des questions des chapitres 19 à 29 lus, aucun doublon ; « حزام الشمس » défini de la même façon. Les cours des chapitres 19 à 29 ont été cherchés par mots-clés (États-Unis, serveurs, façades, chiffres communs), non relus ligne à ligne. `G12.md` : pas d'empiètement, la mégalopole n'est que nommée.

## BLOCKER

Aucun.

## MAJOR

### M1 — figure des climats fausse (notion I-2, p. 135) et non commentée (règles 32 et 63). Le croquis étend le climat montagnard jusqu'au littoral du nord de la Californie, que la carte colorie en méditerranéen : il contredit la clé du quiz Q4. Les cyclones y viennent du sud-est par deux flèches, dont une à l'est de la Floride ; la carte n'en a qu'une, du golfe vers le nord-est. Aucune phrase ne nomme les six climats, pourtant interrogés. SVG retracé, avec Mississippi et Colorado, et lecture ajoutée.

`cours.md`, remplacer toute la ligne du SVG n° 3 du fichier par :

```svg
<svg viewBox="0 0 340 282"><path d="M41 17 L60 25 L75 30 L104 36 L137 41 L172 43 L173 38 L176 39 L179 46 L188 48 L192 46 L197 49 L212 43 L232 55 L243 69 L243 91 L254 87 L262 78 L278 67 L287 54 L297 51 L302 37 L308 29 L311 29 L315 37 L321 42 L318 50 L310 58 L309 63 L315 70 L308 75 L303 82 L297 95 L291 105 L289 115 L290 123 L286 135 L277 142 L268 152 L262 162 L262 170 L265 180 L270 192 L275 202 L274 213 L268 216 L262 211 L257 201 L253 195 L252 186 L245 180 L232 181 L222 180 L212 185 L210 191 L205 193 L196 189 L185 190 L175 192 L165 198 L158 206 L156 220 L147 216 L141 208 L136 197 L128 189 L121 192 L112 190 L105 177 L99 167 L90 167 L76 168 L54 157 L38 151 L33 145 L24 129 L20 117 L19 105 L15 97 L16 77 L20 57 L27 43 L30 29 L33 19 Z" fill="#a5d8da"/><path d="M47 5 L47 19 L40 37 L30 55 L18 69 L28 81 L32 93 L70 89 Z" fill="#f3bb7c"/><path d="M22 99 L51 96 L75 100 L101 107 L133 112 L118 92 L105 66 L97 37 L96 3 L29 2 L5 75 Z" fill="#f3bb7c"/><path d="M22 99 L51 96 L75 100 L101 107 L133 112 L148 120 L162 131 L170 147 L160 158 L160 175 L168 192 L158 224 L105 224 L13 174 L29 148 L26 122 Z" fill="#f5e6d3"/><path d="M18 69 L28 81 L32 93 L38 115 L45 155 L30 165 L0 125 L0 69 Z" fill="#c7b9d5"/><path d="M47 5 L47 19 L40 37 L30 55 L18 69 L0 69 L0 5 Z" fill="#5aa7d3"/><path d="M170 147 L182 153 L195 149 L208 135 L222 132 L234 138 L243 147 L253 145 L268 130 L287 117 L318 118 L312 224 L162 224 L168 192 L160 175 L160 158 Z" fill="#d391bc"/><path d="M0 0 L340 0 L340 228 L0 228 Z M33 19 L30 29 L27 43 L20 57 L16 77 L15 97 L19 105 L20 117 L24 129 L33 145 L38 151 L54 157 L76 168 L90 167 L99 167 L105 177 L112 190 L121 192 L128 189 L136 197 L141 208 L147 216 L156 220 L158 206 L165 198 L175 192 L185 190 L196 189 L205 193 L210 191 L212 185 L222 180 L232 181 L245 180 L252 186 L253 195 L257 201 L262 211 L268 216 L274 213 L275 202 L270 192 L265 180 L262 170 L262 162 L268 152 L277 142 L286 135 L290 123 L289 115 L291 105 L297 95 L303 82 L308 75 L315 70 L309 63 L310 58 L318 50 L321 42 L315 37 L311 29 L308 29 L302 37 L297 51 L287 54 L278 67 L262 78 L254 87 L243 91 L243 69 L232 55 L212 43 L197 49 L192 46 L188 48 L179 46 L176 39 L173 38 L172 43 L137 41 L104 36 L75 30 L60 25 L41 17 Z" fill="#ffffff"/><path d="M41 17 L60 25 L75 30 L104 36 L137 41 L172 43 L173 38 L176 39 L179 46 L188 48 L192 46 L197 49 L212 43 L232 55 L243 69 L243 91 L254 87 L262 78 L278 67 L287 54 L297 51 L302 37 L308 29 L311 29 L315 37 L321 42 L318 50 L310 58 L309 63 L315 70 L308 75 L303 82 L297 95 L291 105 L289 115 L290 123 L286 135 L277 142 L268 152 L262 162 L262 170 L265 180 L270 192 L275 202 L274 213 L268 216 L262 211 L257 201 L253 195 L252 186 L245 180 L232 181 L222 180 L212 185 L210 191 L205 193 L196 189 L185 190 L175 192 L165 198 L158 206 L156 220 L147 216 L141 208 L136 197 L128 189 L121 192 L112 190 L105 177 L99 167 L90 167 L76 168 L54 157 L38 151 L33 145 L24 129 L20 117 L19 105 L15 97 L16 77 L20 57 L27 43 L30 29 L33 19 Z" fill="none" stroke="#475569" stroke-width="1"/><path d="M192 55 L205 43 L212 41 L222 45 L233 55 L222 57 L212 54 L200 57 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M224 61 L216 65 L215 80 L217 90 L221 89 L223 73 L229 62 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M231 58 L240 56 L254 64 L249 69 L245 81 L240 75 L236 65 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M243 92 L252 85 L262 78 L264 81 L254 90 L247 93 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M265 73 L276 67 L280 64 L279 70 L268 75 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M173 52 L181 66 L191 75 L198 92 L194 103 L200 116 L207 130 L199 145 L196 165 L193 176 L197 191" fill="none" stroke="#0284c7" stroke-width="1.5"/><path d="M93 80 L89 102 L76 122 L52 128 L46 143 L44 152" fill="none" stroke="#0284c7" stroke-width="1.5"/><text x="120" y="27" text-anchor="middle" font-size="11" fill="#64748b">كندا</text><text x="78" y="190" text-anchor="middle" font-size="11" fill="#64748b">المكسيك</text><text x="196" y="212" text-anchor="middle" font-size="11" fill="#1d4ed8">خليج المكسيك</text><text x="28" y="177" text-anchor="middle" font-size="11" fill="#1d4ed8">المحيط</text><text x="28" y="190" text-anchor="middle" font-size="11" fill="#1d4ed8">الهادي</text><text x="312" y="155" text-anchor="middle" font-size="11" fill="#1d4ed8">المحيط</text><text x="312" y="168" text-anchor="middle" font-size="11" fill="#1d4ed8">الأطلنطي</text><text x="178" y="113" text-anchor="middle" font-size="11" fill="#0369a1">ميسيسيبي</text><text x="103" y="128" text-anchor="middle" font-size="11" fill="#0369a1">كولورادو</text><path d="M234 223 Q240 209 249 203" fill="none" stroke="#db2777" stroke-width="4"/><path d="M256 198 L245 199 L251 208 Z" fill="#db2777"/><rect x="318" y="231" width="14" height="11" fill="#a5d8da" stroke="#475569"/><text x="276" y="240" text-anchor="middle" font-size="11" fill="#0f172a">قارّي رطب</text><rect x="208" y="231" width="14" height="11" fill="#d391bc" stroke="#475569"/><text x="160" y="240" text-anchor="middle" font-size="11" fill="#0f172a">شبه مداري رطب</text><rect x="100" y="231" width="14" height="11" fill="#5aa7d3" stroke="#475569"/><text x="66" y="240" text-anchor="middle" font-size="11" fill="#0f172a">محيطي</text><rect x="318" y="249" width="14" height="11" fill="#f3bb7c" stroke="#475569"/><text x="268" y="258" text-anchor="middle" font-size="11" fill="#0f172a">جبلي جافّ وبارد</text><rect x="208" y="249" width="14" height="11" fill="#f5e6d3" stroke="#475569"/><text x="180" y="258" text-anchor="middle" font-size="11" fill="#0f172a">قاحل</text><rect x="100" y="249" width="14" height="11" fill="#c7b9d5" stroke="#475569"/><text x="66" y="258" text-anchor="middle" font-size="11" fill="#0f172a">متوسّطي</text><path d="M314 272 L326 272" fill="none" stroke="#db2777" stroke-width="4"/><path d="M334 272 L326 268 L326 276 Z" fill="#db2777"/><text x="264" y="276" text-anchor="middle" font-size="11" fill="#0f172a">أعاصير مدارية</text></svg>
```

`cours.md`, remplacer :

```text
- **تعدّد المناخات** سببه حسب النصّ
```

par :

```text
يقرأ الرسم : قارّي رطب من الشمال الشرقي إلى الوسط الشمالي ؛ شبه مداري رطب بالجنوب الشرقي ؛ جبلي جافّ وبارد داخل الشمال الغربي ؛ قاحل بالجنوب الغربي ؛ محيطي في أقصى الشمال الغربي ؛ متوسّطي على ساحل كاليفورنيا. والسهم للأعاصير المدارية الآتية من الجنوب نحو فلوريدا.

- **تعدّد المناخات** سببه حسب النصّ
```

### M2 — figure du territoire fausse (II-1, p. 137) : l'État de New York, la Pennsylvanie et le Vermont y sont hors de la couleur des treize colonies, alors que la carte les y met. SVG retracé d'après les limites d'États.

`cours.md`, remplacer toute la ligne du SVG n° 6 du fichier par :

```svg
<svg viewBox="0 0 340 288"><path d="M41 21 L60 29 L75 34 L104 40 L137 45 L172 47 L173 42 L176 43 L179 50 L188 52 L192 50 L197 53 L212 47 L232 59 L243 73 L243 95 L254 91 L262 82 L278 71 L287 58 L297 55 L302 41 L308 33 L311 33 L315 41 L321 46 L318 54 L310 62 L309 67 L315 74 L308 79 L303 86 L297 99 L291 109 L289 119 L290 127 L286 139 L277 146 L268 156 L262 166 L262 174 L265 184 L270 196 L275 206 L274 217 L268 220 L262 215 L257 205 L253 199 L252 190 L245 184 L232 185 L222 184 L212 189 L210 195 L205 197 L196 193 L185 194 L175 196 L165 202 L158 210 L156 224 L147 220 L141 212 L136 201 L128 193 L121 196 L112 194 L105 181 L99 171 L90 171 L76 172 L54 161 L38 155 L33 149 L24 133 L20 121 L19 109 L15 101 L16 81 L20 61 L27 47 L30 33 L33 23 Z" fill="#fef9d9"/><path d="M85 3 L84 32 L78 40 L80 53 L83 68 L96 66 L98 91 L123 94 L123 103 L118 103 L117 126 L142 127 L141 155 L154 162 L177 164 L178 195 L176 224 L293 224 L285 173 L256 184 L219 183 L194 184 L196 163 L207 135 L194 109 L201 96 L195 83 L182 61 L181 43 L183 0 Z" fill="#fde68a"/><path d="M183 0 L181 43 L182 61 L195 83 L201 96 L194 109 L207 135 L196 163 L194 184 L235 183 L231 150 L245 146 L252 136 L244 133 L254 127 L263 120 L268 107 L258 107 L257 89 L258 62 L231 0 Z" fill="#fbcf85"/><path d="M258 62 L257 89 L258 107 L268 107 L263 120 L254 127 L244 133 L252 136 L245 146 L231 150 L235 183 L257 184 L275 177 L332 134 L336 5 L271 8 Z" fill="#f59e0b"/><path d="M0 0 L340 0 L340 230 L0 230 Z M33 23 L30 33 L27 47 L20 61 L16 81 L15 101 L19 109 L20 121 L24 133 L33 149 L38 155 L54 161 L76 172 L90 171 L99 171 L105 181 L112 194 L121 196 L128 193 L136 201 L141 212 L147 220 L156 224 L158 210 L165 202 L175 196 L185 194 L196 193 L205 197 L210 195 L212 189 L222 184 L232 185 L245 184 L252 190 L253 199 L257 205 L262 215 L268 220 L274 217 L275 206 L270 196 L265 184 L262 174 L262 166 L268 156 L277 146 L286 139 L290 127 L289 119 L291 109 L297 99 L303 86 L308 79 L315 74 L309 67 L310 62 L318 54 L321 46 L315 41 L311 33 L308 33 L302 41 L297 55 L287 58 L278 71 L262 82 L254 91 L243 95 L243 73 L232 59 L212 47 L197 53 L192 50 L188 52 L179 50 L176 43 L173 42 L172 47 L137 45 L104 40 L75 34 L60 29 L41 21 Z" fill="#ffffff"/><path d="M41 21 L60 29 L75 34 L104 40 L137 45 L172 47 L173 42 L176 43 L179 50 L188 52 L192 50 L197 53 L212 47 L232 59 L243 73 L243 95 L254 91 L262 82 L278 71 L287 58 L297 55 L302 41 L308 33 L311 33 L315 41 L321 46 L318 54 L310 62 L309 67 L315 74 L308 79 L303 86 L297 99 L291 109 L289 119 L290 127 L286 139 L277 146 L268 156 L262 166 L262 174 L265 184 L270 196 L275 206 L274 217 L268 220 L262 215 L257 205 L253 199 L252 190 L245 184 L232 185 L222 184 L212 189 L210 195 L205 197 L196 193 L185 194 L175 196 L165 202 L158 210 L156 224 L147 220 L141 212 L136 201 L128 193 L121 196 L112 194 L105 181 L99 171 L90 171 L76 172 L54 161 L38 155 L33 149 L24 133 L20 121 L19 109 L15 101 L16 81 L20 61 L27 47 L30 33 L33 23 Z" fill="none" stroke="#475569" stroke-width="1"/><path d="M192 59 L205 47 L212 45 L222 49 L233 59 L222 61 L212 58 L200 61 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M224 65 L216 69 L215 84 L217 94 L221 93 L223 77 L229 66 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M231 62 L240 60 L254 68 L249 73 L245 85 L240 79 L236 69 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M243 96 L252 89 L262 82 L264 85 L254 94 L247 97 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M265 77 L276 71 L280 68 L279 74 L268 79 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><text x="120" y="31" text-anchor="middle" font-size="11" fill="#64748b">كندا</text><text x="72" y="196" text-anchor="middle" font-size="11" fill="#64748b">المكسيك</text><text x="205" y="216" text-anchor="middle" font-size="11" fill="#1d4ed8">خليج المكسيك</text><text x="28" y="181" text-anchor="middle" font-size="11" fill="#1d4ed8">المحيط</text><text x="28" y="194" text-anchor="middle" font-size="11" fill="#1d4ed8">الهادي</text><text x="312" y="159" text-anchor="middle" font-size="11" fill="#1d4ed8">المحيط</text><text x="312" y="172" text-anchor="middle" font-size="11" fill="#1d4ed8">الأطلنطي</text><path d="M290 99 L263 106" stroke="#9f1239" stroke-width="2" fill="none"/><path d="M263 106 L270 108 L268 101 Z" fill="#9f1239"/><path d="M259 107 L239 118" stroke="#9f1239" stroke-width="2" fill="none"/><path d="M239 118 L246 118 L242 112 Z" fill="#9f1239"/><path d="M235 120 L214 130" stroke="#9f1239" stroke-width="2" fill="none"/><path d="M214 130 L221 131 L218 125 Z" fill="#9f1239"/><path d="M211 132 L189 135" stroke="#9f1239" stroke-width="2" fill="none"/><path d="M189 135 L196 137 L195 130 Z" fill="#9f1239"/><path d="M185 135 L170 144" stroke="#9f1239" stroke-width="2" fill="none"/><path d="M170 144 L177 144 L174 138 Z" fill="#9f1239"/><circle cx="290" cy="99" r="3.5" fill="#ffffff" stroke="#9f1239"/><text x="298" y="92" text-anchor="middle" font-size="11" fill="#9f1239">1790</text><circle cx="259" cy="107" r="3.5" fill="#ffffff" stroke="#9f1239"/><text x="255" y="99" text-anchor="middle" font-size="11" fill="#9f1239">1850</text><circle cx="235" cy="120" r="3.5" fill="#ffffff" stroke="#9f1239"/><text x="235" y="112" text-anchor="middle" font-size="11" fill="#9f1239">1880</text><circle cx="211" cy="132" r="3.5" fill="#ffffff" stroke="#9f1239"/><text x="211" y="148" text-anchor="middle" font-size="11" fill="#9f1239">1940</text><circle cx="185" cy="135" r="3.5" fill="#ffffff" stroke="#9f1239"/><text x="185" y="127" text-anchor="middle" font-size="11" fill="#9f1239">1990</text><circle cx="167" cy="146" r="3.5" fill="#ffffff" stroke="#9f1239"/><text x="167" y="162" text-anchor="middle" font-size="11" fill="#9f1239">2000</text><text x="55" y="102" text-anchor="middle" font-size="12" fill="#0f172a">الغرب</text><text x="138" y="78" text-anchor="middle" font-size="12" fill="#0f172a">غرب</text><text x="138" y="91" text-anchor="middle" font-size="12" fill="#0f172a">الميسيسيبي</text><text x="130" y="186" text-anchor="middle" font-size="11" fill="#0f172a">تكساس</text><rect x="318" y="235" width="14" height="11" fill="#f59e0b" stroke="#475569"/><text x="250" y="244" text-anchor="middle" font-size="11" fill="#0f172a">المستعمرات الـ13 المؤسِّسة</text><rect x="150" y="235" width="14" height="11" fill="#fbcf85" stroke="#475569"/><text x="84" y="244" text-anchor="middle" font-size="11" fill="#0f172a">بين الأبلاش والميسيسيبي</text><rect x="318" y="253" width="14" height="11" fill="#fde68a" stroke="#475569"/><text x="246" y="262" text-anchor="middle" font-size="11" fill="#0f172a">غرب الميسيسيبي وفلوريدا</text><rect x="150" y="253" width="14" height="11" fill="#fef9d9" stroke="#475569"/><text x="118" y="262" text-anchor="middle" font-size="11" fill="#0f172a">الغرب</text><text x="170" y="280" text-anchor="middle" font-size="11" fill="#0f172a">ألاسكا : شراء سنة 1867 ؛ هاواي : 1959 (خارج الرسم)</text></svg>
```

### M3 — figure des transports trompeuse (II-2, p. 138) : « هيوستن » est écrit contre le triangle de Corpus Christi et le port de Houston reste sans nom ; Atlanta, hub intérieur, est dessinée sur la côte ; le Minnesota passe de « très dense » à « dense » ; la tache « dense » à l'ouest des Appalaches manque ; l'axe fluvial des Grands Lacs, enseigné par le cours, est absent. SVG retracé, et lecture complétée.

`cours.md`, remplacer toute la ligne du SVG n° 7 du fichier par :

```svg
<svg viewBox="0 0 340 290"><path d="M41 21 L60 29 L75 34 L104 40 L137 45 L172 47 L173 42 L176 43 L179 50 L188 52 L192 50 L197 53 L212 47 L232 59 L243 73 L243 95 L254 91 L262 82 L278 71 L287 58 L297 55 L302 41 L308 33 L311 33 L315 41 L321 46 L318 54 L310 62 L309 67 L315 74 L308 79 L303 86 L297 99 L291 109 L289 119 L290 127 L286 139 L277 146 L268 156 L262 166 L262 174 L265 184 L270 196 L275 206 L274 217 L268 220 L262 215 L257 205 L253 199 L252 190 L245 184 L232 185 L222 184 L212 189 L210 195 L205 197 L196 193 L185 194 L175 196 L165 202 L158 210 L156 224 L147 220 L141 212 L136 201 L128 193 L121 196 L112 194 L105 181 L99 171 L90 171 L76 172 L54 161 L38 155 L33 149 L24 133 L20 121 L19 109 L15 101 L16 81 L20 61 L27 47 L30 33 L33 23 Z" fill="#e8e2f0"/><path d="M152 9 L153 47 L159 61 L162 66 L147 93 L140 123 L142 143 L157 166 L157 177 L167 192 L165 224 L329 224 L330 9 Z" fill="#b193c6"/><path d="M162 64 L174 69 L182 88 L182 118 L174 138 L160 158 L147 153 L140 133 L144 103 L152 83 Z" fill="#d5b3d6"/><path d="M208 128 L231 118 L251 114 L258 126 L251 143 L236 153 L216 160 L206 153 Z" fill="#d5b3d6"/><path d="M210 197 L229 185 L241 177 L275 173 L290 224 L206 224 Z" fill="#d5b3d6"/><path d="M280 9 L289 58 L300 59 L305 69 L306 80 L330 93 L330 9 Z" fill="#d5b3d6"/><path d="M51 9 L47 23 L42 39 L32 51 L14 53 L19 9 Z" fill="#b193c6"/><path d="M9 80 L27 82 L26 103 L34 123 L44 143 L44 158 L29 158 L4 108 Z" fill="#b193c6"/><path d="M0 0 L340 0 L340 230 L0 230 Z M33 23 L30 33 L27 47 L20 61 L16 81 L15 101 L19 109 L20 121 L24 133 L33 149 L38 155 L54 161 L76 172 L90 171 L99 171 L105 181 L112 194 L121 196 L128 193 L136 201 L141 212 L147 220 L156 224 L158 210 L165 202 L175 196 L185 194 L196 193 L205 197 L210 195 L212 189 L222 184 L232 185 L245 184 L252 190 L253 199 L257 205 L262 215 L268 220 L274 217 L275 206 L270 196 L265 184 L262 174 L262 166 L268 156 L277 146 L286 139 L290 127 L289 119 L291 109 L297 99 L303 86 L308 79 L315 74 L309 67 L310 62 L318 54 L321 46 L315 41 L311 33 L308 33 L302 41 L297 55 L287 58 L278 71 L262 82 L254 91 L243 95 L243 73 L232 59 L212 47 L197 53 L192 50 L188 52 L179 50 L176 43 L173 42 L172 47 L137 45 L104 40 L75 34 L60 29 L41 21 Z" fill="#ffffff"/><path d="M41 21 L60 29 L75 34 L104 40 L137 45 L172 47 L173 42 L176 43 L179 50 L188 52 L192 50 L197 53 L212 47 L232 59 L243 73 L243 95 L254 91 L262 82 L278 71 L287 58 L297 55 L302 41 L308 33 L311 33 L315 41 L321 46 L318 54 L310 62 L309 67 L315 74 L308 79 L303 86 L297 99 L291 109 L289 119 L290 127 L286 139 L277 146 L268 156 L262 166 L262 174 L265 184 L270 196 L275 206 L274 217 L268 220 L262 215 L257 205 L253 199 L252 190 L245 184 L232 185 L222 184 L212 189 L210 195 L205 197 L196 193 L185 194 L175 196 L165 202 L158 210 L156 224 L147 220 L141 212 L136 201 L128 193 L121 196 L112 194 L105 181 L99 171 L90 171 L76 172 L54 161 L38 155 L33 149 L24 133 L20 121 L19 109 L15 101 L16 81 L20 61 L27 47 L30 33 L33 23 Z" fill="none" stroke="#475569" stroke-width="1"/><path d="M192 59 L205 47 L212 45 L222 49 L233 59 L222 61 L212 58 L200 61 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M224 65 L216 69 L215 84 L217 94 L221 93 L223 77 L229 66 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M231 62 L240 60 L254 68 L249 73 L245 85 L240 79 L236 69 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M243 96 L252 89 L262 82 L264 85 L254 94 L247 97 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M265 77 L276 71 L280 68 L279 74 L268 79 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M189 79 L197 88 L195 103 L201 123 L213 138 L206 158 L201 182 L205 192" fill="none" stroke="#0284c7" stroke-width="3"/><path d="M180 105 L182 121 L201 126" fill="none" stroke="#0284c7" stroke-width="3"/><path d="M213 134 L226 121 L241 115 L254 116 L258 103 L263 91 L273 88" fill="none" stroke="#0284c7" stroke-width="3"/><path d="M194 61 L209 54 L226 57 L239 67 L243 81" fill="none" stroke="#0284c7" stroke-width="3"/><path d="M303 98 L309 108 L297 108 Z" fill="#0ea5e9" stroke="#0f172a"/><path d="M302 125 L308 135 L296 135 Z" fill="#0ea5e9" stroke="#0f172a"/><path d="M248 202 L254 212 L242 212 Z" fill="#0ea5e9" stroke="#0f172a"/><path d="M214 195 L220 205 L208 205 Z" fill="#0ea5e9" stroke="#0f172a"/><path d="M182 198 L188 208 L176 208 Z" fill="#0ea5e9" stroke="#0f172a"/><path d="M164 211 L170 221 L158 221 Z" fill="#0ea5e9" stroke="#0f172a"/><path d="M28 153 L34 163 L22 163 Z" fill="#0ea5e9" stroke="#0f172a"/><circle cx="293" cy="89" r="7" fill="#ffffff" stroke="#0f172a"/><circle cx="293" cy="89" r="4" fill="#db2777" stroke="#0f172a"/><circle cx="215" cy="96" r="7" fill="#ffffff" stroke="#0f172a"/><circle cx="215" cy="96" r="4" fill="#db2777" stroke="#0f172a"/><circle cx="179" cy="155" r="7" fill="#ffffff" stroke="#0f172a"/><circle cx="179" cy="155" r="4" fill="#db2777" stroke="#0f172a"/><circle cx="36" cy="141" r="7" fill="#ffffff" stroke="#0f172a"/><circle cx="36" cy="141" r="4" fill="#db2777" stroke="#0f172a"/><circle cx="249" cy="162" r="5" fill="#db2777" stroke="#0f172a"/><text x="120" y="31" text-anchor="middle" font-size="11" fill="#64748b">كندا</text><text x="72" y="199" text-anchor="middle" font-size="11" fill="#64748b">المكسيك</text><text x="230" y="226" text-anchor="middle" font-size="11" fill="#1d4ed8">خليج المكسيك</text><text x="28" y="181" text-anchor="middle" font-size="11" fill="#1d4ed8">المحيط</text><text x="28" y="194" text-anchor="middle" font-size="11" fill="#1d4ed8">الهادي</text><text x="312" y="162" text-anchor="middle" font-size="11" fill="#1d4ed8">المحيط</text><text x="312" y="175" text-anchor="middle" font-size="11" fill="#1d4ed8">الأطلنطي</text><text x="279" y="107" text-anchor="middle" font-size="11" fill="#0f172a">نيويورك</text><text x="190" y="92" text-anchor="middle" font-size="11" fill="#0f172a">شيكاغو</text><text x="153" y="159" text-anchor="middle" font-size="11" fill="#0f172a">دالاس</text><text x="70" y="142" text-anchor="middle" font-size="11" fill="#0f172a">لوس أنجلس</text><text x="238" y="153" text-anchor="middle" font-size="11" fill="#0f172a">أطلنطا</text><text x="222" y="184" text-anchor="middle" font-size="11" fill="#0f172a">نيو أورليانس</text><text x="166" y="196" text-anchor="middle" font-size="11" fill="#0f172a">هيوستن</text><text x="313" y="147" text-anchor="middle" font-size="11" fill="#0f172a">نورفولك</text><text x="150" y="121" text-anchor="middle" font-size="11" fill="#0369a1">الميسيسيبي</text><rect x="318" y="235" width="14" height="11" fill="#b193c6" stroke="#475569"/><text x="270" y="244" text-anchor="middle" font-size="11" fill="#0f172a">طرقات كثيفة جدّا</text><rect x="202" y="235" width="14" height="11" fill="#d5b3d6" stroke="#475569"/><text x="180" y="244" text-anchor="middle" font-size="11" fill="#0f172a">كثيفة</text><rect x="128" y="235" width="14" height="11" fill="#e8e2f0" stroke="#475569"/><text x="88" y="244" text-anchor="middle" font-size="11" fill="#0f172a">ضعيفة نسبيا</text><circle cx="325" cy="261" r="7" fill="#ffffff" stroke="#0f172a"/><circle cx="325" cy="261" r="4" fill="#db2777" stroke="#0f172a"/><text x="262" y="265" text-anchor="middle" font-size="11" fill="#0f172a">عقدة متعدّدة الوسائط</text><circle cx="190" cy="261" r="5" fill="#db2777" stroke="#0f172a"/><text x="150" y="265" text-anchor="middle" font-size="11" fill="#0f172a">مطار محوري</text><path d="M325 274 L331 284 L319 284 Z" fill="#0ea5e9" stroke="#0f172a"/><text x="284" y="283" text-anchor="middle" font-size="11" fill="#0f172a">ميناء رئيسي</text><path d="M184 279 L200 279" fill="none" stroke="#0284c7" stroke-width="3"/><text x="136" y="283" text-anchor="middle" font-size="11" fill="#0f172a">محور نهري رئيسي</text></svg>
```

`cours.md`, remplacer :

```text
الرسم لا يبيّن السكك والمحاور الطرقية والمطارات الكبرى. وفي خريطة الكتاب عقد عالمية بنيويورك وشيكاغو ودالاس ولوس أنجلس، وموانئ منها نورفولك وتامبا وكوربوس كريستي ولونغ بيتش.
```

par :

```text
يقرأ الرسم (دون سنة) : طرقات كثيفة جدّا في أغلب النصف الشرقي وعلى أجزاء من ساحل الهادي، كثيفة بينها، ضعيفة نسبيا في الغرب الداخلي ؛ وأربع عقد عالمية : نيويورك وشيكاغو ودالاس ولوس أنجلس. والموانئ دون اسم على الرسم : تامبا بفلوريدا، وكوربوس كريستي جنوب هيوستن، ولونغ بيتش قرب لوس أنجلس. ولا يبيّن الرسم السكك والمحاور الطرقية والمطارات الكبرى.
```

### M4 — contour commun faux au sud-est, sur les sept cartes : le littoral des Carolines est rentré d'environ 13 unités sur 340 (de l’ordre de 150 à 200 km). Dans la figure des métropoles, Atlanta devient un port. Dans celle de l'énergie, « فنزويلا » et « الشرق الأوسط » recouvrent la Floride, et trois petits champs de pétrole manquent. Relief et organisation : même contour, défauts mineurs (« المحيط الهادي » écrit sur la frontière mexicaine, « أندرياس » pour « أندريا »). Les quatre SVG ci-dessous reprennent le contour de M1-M3, à remplacer ensemble.

`cours.md`, remplacer toute la ligne du SVG n° 8 du fichier par :

```svg
<svg viewBox="0 0 340 258"><path d="M41 21 L60 29 L75 34 L104 40 L137 45 L172 47 L173 42 L176 43 L179 50 L188 52 L192 50 L197 53 L212 47 L232 59 L243 73 L243 95 L254 91 L262 82 L278 71 L287 58 L297 55 L302 41 L308 33 L311 33 L315 41 L321 46 L318 54 L310 62 L309 67 L315 74 L308 79 L303 86 L297 99 L291 109 L289 119 L290 127 L286 139 L277 146 L268 156 L262 166 L262 174 L265 184 L270 196 L275 206 L274 217 L268 220 L262 215 L257 205 L253 199 L252 190 L245 184 L232 185 L222 184 L212 189 L210 195 L205 197 L196 193 L185 194 L175 196 L165 202 L158 210 L156 224 L147 220 L141 212 L136 201 L128 193 L121 196 L112 194 L105 181 L99 171 L90 171 L76 172 L54 161 L38 155 L33 149 L24 133 L20 121 L19 109 L15 101 L16 81 L20 61 L27 47 L30 33 L33 23 Z" fill="#f8fafc"/><path d="M0 0 L340 0 L340 232 L0 232 Z M33 23 L30 33 L27 47 L20 61 L16 81 L15 101 L19 109 L20 121 L24 133 L33 149 L38 155 L54 161 L76 172 L90 171 L99 171 L105 181 L112 194 L121 196 L128 193 L136 201 L141 212 L147 220 L156 224 L158 210 L165 202 L175 196 L185 194 L196 193 L205 197 L210 195 L212 189 L222 184 L232 185 L245 184 L252 190 L253 199 L257 205 L262 215 L268 220 L274 217 L275 206 L270 196 L265 184 L262 174 L262 166 L268 156 L277 146 L286 139 L290 127 L289 119 L291 109 L297 99 L303 86 L308 79 L315 74 L309 67 L310 62 L318 54 L321 46 L315 41 L311 33 L308 33 L302 41 L297 55 L287 58 L278 71 L262 82 L254 91 L243 95 L243 73 L232 59 L212 47 L197 53 L192 50 L188 52 L179 50 L176 43 L173 42 L172 47 L137 45 L104 40 L75 34 L60 29 L41 21 Z" fill="#ffffff"/><path d="M41 21 L60 29 L75 34 L104 40 L137 45 L172 47 L173 42 L176 43 L179 50 L188 52 L192 50 L197 53 L212 47 L232 59 L243 73 L243 95 L254 91 L262 82 L278 71 L287 58 L297 55 L302 41 L308 33 L311 33 L315 41 L321 46 L318 54 L310 62 L309 67 L315 74 L308 79 L303 86 L297 99 L291 109 L289 119 L290 127 L286 139 L277 146 L268 156 L262 166 L262 174 L265 184 L270 196 L275 206 L274 217 L268 220 L262 215 L257 205 L253 199 L252 190 L245 184 L232 185 L222 184 L212 189 L210 195 L205 197 L196 193 L185 194 L175 196 L165 202 L158 210 L156 224 L147 220 L141 212 L136 201 L128 193 L121 196 L112 194 L105 181 L99 171 L90 171 L76 172 L54 161 L38 155 L33 149 L24 133 L20 121 L19 109 L15 101 L16 81 L20 61 L27 47 L30 33 L33 23 Z" fill="none" stroke="#475569" stroke-width="1"/><path d="M192 59 L205 47 L212 45 L222 49 L233 59 L222 61 L212 58 L200 61 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M224 65 L216 69 L215 84 L217 94 L221 93 L223 77 L229 66 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M231 62 L240 60 L254 68 L249 73 L245 85 L240 79 L236 69 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M243 96 L252 89 L262 82 L264 85 L254 94 L247 97 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M265 77 L276 71 L280 68 L279 74 L268 79 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><circle cx="41" cy="32" r="7" fill="#e11d48" stroke="#0f172a"/><circle cx="19" cy="110" r="7" fill="#e11d48" stroke="#0f172a"/><circle cx="34" cy="146" r="10" fill="#e11d48" stroke="#0f172a"/><circle cx="307" cy="69" r="7" fill="#e11d48" stroke="#0f172a"/><circle cx="297" cy="90" r="10" fill="#e11d48" stroke="#0f172a"/><circle cx="283" cy="109" r="7" fill="#e11d48" stroke="#0f172a"/><circle cx="274" cy="204" r="7" fill="#e11d48" stroke="#0f172a"/><circle cx="87" cy="90" r="5" fill="#f4977a" stroke="#0f172a"/><circle cx="69" cy="158" r="5" fill="#f4977a" stroke="#0f172a"/><circle cx="164" cy="169" r="5" fill="#f4977a" stroke="#0f172a"/><circle cx="176" cy="194" r="5" fill="#f4977a" stroke="#0f172a"/><circle cx="250" cy="160" r="5" fill="#f4977a" stroke="#0f172a"/><circle cx="215" cy="96" r="5" fill="#f4977a" stroke="#0f172a"/><circle cx="240" cy="91" r="5" fill="#f4977a" stroke="#0f172a"/><circle cx="263" cy="103" r="5" fill="#f4977a" stroke="#0f172a"/><circle cx="178" cy="68" r="4" fill="#cbd5e1" stroke="#0f172a"/><circle cx="121" cy="116" r="4" fill="#cbd5e1" stroke="#0f172a"/><circle cx="204" cy="120" r="4" fill="#cbd5e1" stroke="#0f172a"/><circle cx="211" cy="189" r="4" fill="#cbd5e1" stroke="#0f172a"/><circle cx="253" cy="199" r="4" fill="#cbd5e1" stroke="#0f172a"/><text x="65" y="32" text-anchor="middle" font-size="11" fill="#0f172a">سياتل</text><text x="57" y="103" text-anchor="middle" font-size="11" fill="#0f172a">سان فرانسيسكو</text><text x="70" y="135" text-anchor="middle" font-size="11" fill="#0f172a">لوس أنجلس</text><text x="319" y="102" text-anchor="middle" font-size="11" fill="#0f172a">نيويورك</text><text x="309" y="56" text-anchor="middle" font-size="11" fill="#0f172a">بوسطن</text><text x="314" y="123" text-anchor="middle" font-size="11" fill="#0f172a">واشنطن</text><text x="296" y="204" text-anchor="middle" font-size="11" fill="#0f172a">ميامي</text><text x="87" y="80" text-anchor="middle" font-size="11" fill="#0f172a">سالت ليك</text><text x="95" y="162" text-anchor="middle" font-size="11" fill="#0f172a">فينيكس</text><text x="138" y="169" text-anchor="middle" font-size="11" fill="#0f172a">دالاس</text><text x="149" y="198" text-anchor="middle" font-size="11" fill="#0f172a">هيوستن</text><text x="254" y="151" text-anchor="middle" font-size="11" fill="#0f172a">أطلنطا</text><text x="187" y="100" text-anchor="middle" font-size="11" fill="#0f172a">شيكاغو</text><text x="242" y="81" text-anchor="middle" font-size="11" fill="#0f172a">ديترويت</text><text x="251" y="120" text-anchor="middle" font-size="11" fill="#0f172a">بيتسبورغ</text><text x="160" y="61" text-anchor="middle" font-size="11" fill="#0f172a">مينيابوليس</text><text x="121" y="131" text-anchor="middle" font-size="11" fill="#0f172a">دنفر</text><text x="200" y="136" text-anchor="middle" font-size="11" fill="#0f172a">سان لويس</text><text x="213" y="181" text-anchor="middle" font-size="11" fill="#0f172a">أورليانس</text><text x="249" y="191" text-anchor="middle" font-size="11" fill="#0f172a">تامبا</text><text x="99" y="23" text-anchor="middle" font-size="11" fill="#64748b">كندا</text><text x="72" y="211" text-anchor="middle" font-size="11" fill="#64748b">المكسيك</text><circle cx="322" cy="246" r="8" fill="#e11d48" stroke="#0f172a"/><text x="270" y="250" text-anchor="middle" font-size="11" fill="#0f172a">إشعاع عالمي</text><circle cx="208" cy="246" r="5" fill="#f4977a" stroke="#0f172a"/><text x="164" y="250" text-anchor="middle" font-size="11" fill="#0f172a">وطني</text><circle cx="114" cy="246" r="4" fill="#cbd5e1" stroke="#0f172a"/><text x="70" y="250" text-anchor="middle" font-size="11" fill="#0f172a">إقليمي</text></svg>
```

`cours.md`, remplacer toute la ligne du SVG n° 4 du fichier par :

```svg
<svg viewBox="0 0 340 314"><text x="170" y="16" text-anchor="middle" font-size="12" fill="#0f172a">الطاقة (دون المحطّات النووية والأورانيوم)</text><path d="M41 43 L60 51 L75 56 L104 62 L137 67 L172 69 L173 64 L176 65 L179 72 L188 74 L192 72 L197 75 L212 69 L232 81 L243 95 L243 117 L254 113 L262 104 L278 93 L287 80 L297 77 L302 63 L308 55 L311 55 L315 63 L321 68 L318 76 L310 84 L309 89 L315 96 L308 101 L303 108 L297 121 L291 131 L289 141 L290 149 L286 161 L277 168 L268 178 L262 188 L262 196 L265 206 L270 218 L275 228 L274 239 L268 242 L262 237 L257 227 L253 221 L252 212 L245 206 L232 207 L222 206 L212 211 L210 217 L205 219 L196 215 L185 216 L175 218 L165 224 L158 232 L156 246 L147 242 L141 234 L136 223 L128 215 L121 218 L112 216 L105 203 L99 193 L90 193 L76 194 L54 183 L38 177 L33 171 L24 155 L20 143 L19 131 L15 123 L16 103 L20 83 L27 69 L30 55 L33 45 Z" fill="#f8fafc"/><path d="M0 0 L340 0 L340 275 L0 275 Z M33 45 L30 55 L27 69 L20 83 L16 103 L15 123 L19 131 L20 143 L24 155 L33 171 L38 177 L54 183 L76 194 L90 193 L99 193 L105 203 L112 216 L121 218 L128 215 L136 223 L141 234 L147 242 L156 246 L158 232 L165 224 L175 218 L185 216 L196 215 L205 219 L210 217 L212 211 L222 206 L232 207 L245 206 L252 212 L253 221 L257 227 L262 237 L268 242 L274 239 L275 228 L270 218 L265 206 L262 196 L262 188 L268 178 L277 168 L286 161 L290 149 L289 141 L291 131 L297 121 L303 108 L308 101 L315 96 L309 89 L310 84 L318 76 L321 68 L315 63 L311 55 L308 55 L302 63 L297 77 L287 80 L278 93 L262 104 L254 113 L243 117 L243 95 L232 81 L212 69 L197 75 L192 72 L188 74 L179 72 L176 65 L173 64 L172 69 L137 67 L104 62 L75 56 L60 51 L41 43 Z" fill="#ffffff"/><path d="M41 43 L60 51 L75 56 L104 62 L137 67 L172 69 L173 64 L176 65 L179 72 L188 74 L192 72 L197 75 L212 69 L232 81 L243 95 L243 117 L254 113 L262 104 L278 93 L287 80 L297 77 L302 63 L308 55 L311 55 L315 63 L321 68 L318 76 L310 84 L309 89 L315 96 L308 101 L303 108 L297 121 L291 131 L289 141 L290 149 L286 161 L277 168 L268 178 L262 188 L262 196 L265 206 L270 218 L275 228 L274 239 L268 242 L262 237 L257 227 L253 221 L252 212 L245 206 L232 207 L222 206 L212 211 L210 217 L205 219 L196 215 L185 216 L175 218 L165 224 L158 232 L156 246 L147 242 L141 234 L136 223 L128 215 L121 218 L112 216 L105 203 L99 193 L90 193 L76 194 L54 183 L38 177 L33 171 L24 155 L20 143 L19 131 L15 123 L16 103 L20 83 L27 69 L30 55 L33 45 Z" fill="none" stroke="#475569" stroke-width="1"/><path d="M192 81 L205 69 L212 67 L222 71 L233 81 L222 83 L212 80 L200 83 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M224 87 L216 91 L215 106 L217 116 L221 115 L223 99 L229 88 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M231 84 L240 82 L254 90 L249 95 L245 107 L240 101 L236 91 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M243 118 L252 111 L262 104 L264 107 L254 116 L247 119 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M265 99 L276 93 L280 90 L279 96 L268 101 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M100 62 L116 64 L112 74 L102 71 Z" fill="#64748b" stroke="#0f172a" stroke-width="0.8"/><path d="M86 131 L105 122 L126 125 L120 140 L90 146 Z" fill="#64748b" stroke="#0f172a" stroke-width="0.8"/><path d="M168 107 L176 106 L183 146 L177 158 L172 155 L176 131 Z" fill="#64748b" stroke="#0f172a" stroke-width="0.8"/><path d="M198 118 L207 116 L224 140 L216 146 L207 137 Z" fill="#64748b" stroke="#0f172a" stroke-width="0.8"/><path d="M255 146 L279 116 L288 112 L292 116 L270 152 L258 161 L246 161 Z" fill="#64748b" stroke="#0f172a" stroke-width="0.8"/><path d="M22 146 L33 143 L36 158 L45 161 L42 176 L27 170 Z" fill="#b45309" stroke="#0f172a" stroke-width="0.8"/><path d="M90 104 L104 101 L105 112 L93 113 Z" fill="#b45309" stroke="#0f172a" stroke-width="0.8"/><path d="M132 122 L156 122 L168 137 L156 152 L150 176 L132 188 L120 185 L123 176 L138 167 L144 146 Z" fill="#b45309" stroke="#0f172a" stroke-width="0.8"/><path d="M148 242 L150 218 L168 203 L201 194 L219 198 L216 206 L198 215 L177 221 L159 233 L158 248 Z" fill="#b45309" stroke="#0f172a" stroke-width="0.8"/><path d="M115 90 L121 88 L127 91 L126 97 L118 98 Z" fill="#b45309" stroke="#0f172a" stroke-width="0.8"/><path d="M229 106 L237 103 L238 110 L230 112 Z" fill="#b45309" stroke="#0f172a" stroke-width="0.8"/><path d="M218 146 L226 138 L234 136 L233 143 L224 151 Z" fill="#b45309" stroke="#0f172a" stroke-width="0.8"/><path d="M152 224 L177 200 L207 196 L214 203 L192 215 L164 233 L153 234 Z" fill="none" stroke="#db2777" stroke-width="2.5" stroke-dasharray="4 3"/><path d="M62 47 L51 54 L58 62 L44 66" fill="none" stroke="#0284c7" stroke-width="3"/><path d="M132 74 L150 76 L159 88 L162 98" fill="none" stroke="#0284c7" stroke-width="3"/><path d="M86 142 L72 146 L69 161 L72 182 L90 176" fill="none" stroke="#0284c7" stroke-width="3"/><path d="M210 158 L219 176 L237 176 L255 158" fill="none" stroke="#0284c7" stroke-width="3"/><path d="M262 42 L250 63" stroke="#1d4ed8" stroke-width="2.5" fill="none"/><path d="M248 66 L249 58 L255 62 Z" fill="#1d4ed8"/><text x="262" y="38" text-anchor="middle" font-size="11" fill="#1d4ed8">كندا</text><path d="M12 62 L28 76" stroke="#1d4ed8" stroke-width="2.5" fill="none"/><path d="M30 78 L22 76 L27 71 Z" fill="#1d4ed8"/><text x="16" y="58" text-anchor="middle" font-size="11" fill="#1d4ed8">ألاسكا</text><path d="M30 200 L46 186" stroke="#1d4ed8" stroke-width="2.5" fill="none"/><path d="M48 184 L45 191 L40 186 Z" fill="#1d4ed8"/><text x="52" y="214" text-anchor="middle" font-size="11" fill="#1d4ed8">الشرق الأقصى</text><path d="M202 252 L192 237" stroke="#1d4ed8" stroke-width="2.5" fill="none"/><path d="M190 235 L197 239 L191 243 Z" fill="#1d4ed8"/><text x="208" y="266" text-anchor="middle" font-size="11" fill="#1d4ed8">المكسيك</text><path d="M246 236 L236 222" stroke="#1d4ed8" stroke-width="2.5" fill="none"/><path d="M234 219 L242 222 L236 227 Z" fill="#1d4ed8"/><text x="246" y="250" text-anchor="middle" font-size="11" fill="#1d4ed8">فنزويلا</text><path d="M322 190 L306 172" stroke="#1d4ed8" stroke-width="2.5" fill="none"/><path d="M304 170 L311 173 L306 178 Z" fill="#1d4ed8"/><text x="305" y="204" text-anchor="middle" font-size="11" fill="#1d4ed8">الشرق الأوسط</text><text x="305" y="218" text-anchor="middle" font-size="11" fill="#1d4ed8">وإفريقيا</text><path d="M310 128 L335 128" stroke="#0f172a" stroke-width="2.5" fill="none"/><path d="M338 128 L331 131 L331 125 Z" fill="#0f172a"/><text x="323" y="143" text-anchor="middle" font-size="11" fill="#0f172a">فحم</text><rect x="316" y="279" width="14" height="11" fill="#64748b" stroke="none"/><text x="280" y="288" text-anchor="middle" font-size="11" fill="#0f172a">فحم حجري</text><rect x="222" y="279" width="14" height="11" fill="#b45309" stroke="none"/><text x="188" y="288" text-anchor="middle" font-size="11" fill="#0f172a">حقول نفط</text><path d="M122 284 L140 284" fill="none" stroke="#db2777" stroke-width="2.5" stroke-dasharray="4 3"/><text x="100" y="288" text-anchor="middle" font-size="11" fill="#0f172a">غاز</text><path d="M54 284 L72 284" fill="none" stroke="#0284c7" stroke-width="3"/><text x="28" y="288" text-anchor="middle" font-size="11" fill="#0f172a">كهرماء</text><path d="M316 302 L332 302" fill="none" stroke="#1d4ed8" stroke-width="2.5"/><text x="276" y="306" text-anchor="middle" font-size="11" fill="#0f172a">توريد النفط</text><path d="M192 302 L208 302" fill="none" stroke="#0f172a" stroke-width="2.5"/><text x="135" y="306" text-anchor="middle" font-size="11" fill="#0f172a">تصدير الفحم</text></svg>
```

`cours.md`, remplacer toute la ligne du SVG n° 2 du fichier par :

```svg
<svg viewBox="0 0 340 282"><path d="M41 17 L60 25 L75 30 L104 36 L137 41 L172 43 L173 38 L176 39 L179 46 L188 48 L192 46 L197 49 L212 43 L232 55 L243 69 L243 91 L254 87 L262 78 L278 67 L287 54 L297 51 L302 37 L308 29 L311 29 L315 37 L321 42 L318 50 L310 58 L309 63 L315 70 L308 75 L303 82 L297 95 L291 105 L289 115 L290 123 L286 135 L277 142 L268 152 L262 162 L262 170 L265 180 L270 192 L275 202 L274 213 L268 216 L262 211 L257 201 L253 195 L252 186 L245 180 L232 181 L222 180 L212 185 L210 191 L205 193 L196 189 L185 190 L175 192 L165 198 L158 206 L156 220 L147 216 L141 208 L136 197 L128 189 L121 192 L112 190 L105 177 L99 167 L90 167 L76 168 L54 157 L38 151 L33 145 L24 129 L20 117 L19 105 L15 97 L16 77 L20 57 L27 43 L30 29 L33 19 Z" fill="#e3ead9"/><path d="M34 19 L104 35 L120 60 L141 72 L150 99 L129 126 L141 168 L132 189 L129 190 L120 192 L105 174 L99 168 L75 166 L39 150 L30 129 L24 90 L36 54 Z" fill="#f8d982" stroke="none" stroke-width="1"/><path d="M39 21 L90 32 L111 72 L116 114 L114 144 L126 180 L120 192 L105 174 L99 168 L75 166 L40 147 L36 114 L27 87 L39 57 Z" fill="#e6a957" stroke="none" stroke-width="1"/><path d="M64 28 L86 32 L105 69 L99 75 L78 51 Z" fill="#c97a2b" stroke="none" stroke-width="1"/><path d="M100 99 L116 96 L116 144 L128 177 L120 182 L108 147 L104 120 Z" fill="#c97a2b" stroke="none" stroke-width="1"/><path d="M38 27 L50 27 L38 75 L32 99 L28 72 Z" fill="#c97a2b" stroke="none" stroke-width="1"/><path d="M33 102 L48 126 L64 144 L50 144 L32 120 Z" fill="#c97a2b" stroke="none" stroke-width="1"/><path d="M296 62 L300 72 L279 102 L258 132 L242 150 L237 144 L255 117 L279 84 Z" fill="#f8d982" stroke="none" stroke-width="1"/><path d="M300 45 L308 29 L316 32 L312 40 L294 69 L270 108 L254 134 L249 126 L267 99 L286 66 Z" fill="#c97a2b" stroke="none" stroke-width="1"/><path d="M177 129 L195 117 L201 123 L186 141 L177 140 Z" fill="#f8d982" stroke="none" stroke-width="1"/><path d="M0 0 L340 0 L340 226 L0 226 Z M33 19 L30 29 L27 43 L20 57 L16 77 L15 97 L19 105 L20 117 L24 129 L33 145 L38 151 L54 157 L76 168 L90 167 L99 167 L105 177 L112 190 L121 192 L128 189 L136 197 L141 208 L147 216 L156 220 L158 206 L165 198 L175 192 L185 190 L196 189 L205 193 L210 191 L212 185 L222 180 L232 181 L245 180 L252 186 L253 195 L257 201 L262 211 L268 216 L274 213 L275 202 L270 192 L265 180 L262 170 L262 162 L268 152 L277 142 L286 135 L290 123 L289 115 L291 105 L297 95 L303 82 L308 75 L315 70 L309 63 L310 58 L318 50 L321 42 L315 37 L311 29 L308 29 L302 37 L297 51 L287 54 L278 67 L262 78 L254 87 L243 91 L243 69 L232 55 L212 43 L197 49 L192 46 L188 48 L179 46 L176 39 L173 38 L172 43 L137 41 L104 36 L75 30 L60 25 L41 17 Z" fill="#ffffff"/><path d="M41 17 L60 25 L75 30 L104 36 L137 41 L172 43 L173 38 L176 39 L179 46 L188 48 L192 46 L197 49 L212 43 L232 55 L243 69 L243 91 L254 87 L262 78 L278 67 L287 54 L297 51 L302 37 L308 29 L311 29 L315 37 L321 42 L318 50 L310 58 L309 63 L315 70 L308 75 L303 82 L297 95 L291 105 L289 115 L290 123 L286 135 L277 142 L268 152 L262 162 L262 170 L265 180 L270 192 L275 202 L274 213 L268 216 L262 211 L257 201 L253 195 L252 186 L245 180 L232 181 L222 180 L212 185 L210 191 L205 193 L196 189 L185 190 L175 192 L165 198 L158 206 L156 220 L147 216 L141 208 L136 197 L128 189 L121 192 L112 190 L105 177 L99 167 L90 167 L76 168 L54 157 L38 151 L33 145 L24 129 L20 117 L19 105 L15 97 L16 77 L20 57 L27 43 L30 29 L33 19 Z" fill="none" stroke="#475569" stroke-width="1"/><path d="M192 55 L205 43 L212 41 L222 45 L233 55 L222 57 L212 54 L200 57 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M224 61 L216 65 L215 80 L217 90 L221 89 L223 73 L229 62 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M231 58 L240 56 L254 64 L249 69 L245 81 L240 75 L236 65 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M243 92 L252 85 L262 78 L264 81 L254 90 L247 93 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M265 73 L276 67 L280 64 L279 70 L268 75 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M11 90 L16 117 L30 135 L45 150 L56 164" fill="none" stroke="#0f172a" stroke-width="3"/><path d="M144 42 L144 192" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><text x="99" y="19" text-anchor="middle" font-size="11" fill="#64748b">كندا</text><text x="28" y="186" text-anchor="middle" font-size="11" fill="#1d4ed8">المحيط</text><text x="28" y="199" text-anchor="middle" font-size="11" fill="#1d4ed8">الهادي</text><text x="312" y="156" text-anchor="middle" font-size="11" fill="#1d4ed8">الأطلنطي</text><text x="84" y="198" text-anchor="middle" font-size="11" fill="#64748b">المكسيك</text><text x="207" y="218" text-anchor="middle" font-size="11" fill="#1d4ed8">خليج المكسيك</text><text x="70" y="90" text-anchor="middle" font-size="11" fill="#0f172a">الحوض</text><text x="70" y="104" text-anchor="middle" font-size="11" fill="#0f172a">الكبير</text><text x="104" y="60" text-anchor="middle" font-size="11" fill="#0f172a">الروكي</text><text x="177" y="90" text-anchor="middle" font-size="11" fill="#0f172a">السهول</text><text x="177" y="104" text-anchor="middle" font-size="11" fill="#0f172a">الكبرى</text><text x="280" y="120" text-anchor="middle" font-size="11" fill="#0f172a">الأبلاش</text><text x="186" y="152" text-anchor="middle" font-size="11" fill="#0f172a">أوزارك</text><text x="216" y="39" text-anchor="middle" font-size="11" fill="#1d4ed8">البحيرات الكبرى</text><text x="144" y="31" text-anchor="middle" font-size="11" fill="#64748b">100° غربا</text><rect x="304" y="229" width="14" height="11" fill="#c97a2b" stroke="#475569"/><text x="248" y="238" text-anchor="middle" font-size="11" fill="#0f172a">سلاسل جبلية كبرى</text><rect x="144" y="229" width="14" height="11" fill="#e6a957" stroke="#475569"/><text x="88" y="238" text-anchor="middle" font-size="11" fill="#0f172a">هضاب</text><rect x="304" y="247" width="14" height="11" fill="#f8d982" stroke="#475569"/><text x="248" y="256" text-anchor="middle" font-size="11" fill="#0f172a">هضاب وسهول مرتفعة</text><rect x="144" y="247" width="14" height="11" fill="#e3ead9" stroke="#475569"/><text x="88" y="256" text-anchor="middle" font-size="11" fill="#0f172a">سهول</text><path d="M300 270 L322 270" fill="none" stroke="#0f172a" stroke-width="3"/><text x="235" y="274" text-anchor="middle" font-size="11" fill="#0f172a">خطّ انكسار سان أندريا</text></svg>
```

`cours.md`, remplacer toute la ligne du SVG n° 9 du fichier par :

```svg
<svg viewBox="0 0 340 320"><path d="M41 21 L60 29 L75 34 L104 40 L137 45 L172 47 L173 42 L176 43 L179 50 L188 52 L192 50 L197 53 L212 47 L232 59 L243 73 L243 95 L254 91 L262 82 L278 71 L287 58 L297 55 L302 41 L308 33 L311 33 L315 41 L321 46 L318 54 L310 62 L309 67 L315 74 L308 79 L303 86 L297 99 L291 109 L289 119 L290 127 L286 139 L277 146 L268 156 L262 166 L262 174 L265 184 L270 196 L275 206 L274 217 L268 220 L262 215 L257 205 L253 199 L252 190 L245 184 L232 185 L222 184 L212 189 L210 195 L205 197 L196 193 L185 194 L175 196 L165 202 L158 210 L156 224 L147 220 L141 212 L136 201 L128 193 L121 196 L112 194 L105 181 L99 171 L90 171 L76 172 L54 161 L38 155 L33 149 L24 133 L20 121 L19 109 L15 101 L16 81 L20 61 L27 47 L30 33 L33 23 Z" fill="#fdfae0"/><path d="M64 30 L104 39 L172 43 L177 49 L180 64 L216 115 L198 124 L141 142 L144 124 L69 142 L39 103 L45 64 Z" fill="#ffffff" stroke="none" stroke-width="1"/><path d="M64 30 L104 39 L120 64 L141 103 L144 139 L69 142 L39 103 L45 64 Z" fill="#d2ad6c" stroke="none" stroke-width="1"/><path d="M104 39 L104 20 L180 20 L183 73 L210 103 L288 115 L282 124 L240 160 L192 170 L150 157 L144 139 L141 103 L120 64 Z" fill="#a3d18c" stroke="none" stroke-width="1"/><path d="M180 20 L340 20 L340 116 L288 116 L249 112 L210 103 L183 73 Z" fill="#e0aecd" stroke="none" stroke-width="1"/><path d="M38 94 L39 103 L69 142 L33 154 L22 133 L14 109 L15 91 Z" fill="#fdf39a" stroke="none" stroke-width="1"/><path d="M132 139 L144 139 L150 157 L192 170 L192 196 L177 199 L159 211 L157 228 L147 224 L136 206 L129 194 L120 196 L108 181 L129 172 Z" fill="#fdf39a" stroke="none" stroke-width="1"/><path d="M0 0 L340 0 L340 228 L0 228 Z M33 23 L30 33 L27 47 L20 61 L16 81 L15 101 L19 109 L20 121 L24 133 L33 149 L38 155 L54 161 L76 172 L90 171 L99 171 L105 181 L112 194 L121 196 L128 193 L136 201 L141 212 L147 220 L156 224 L158 210 L165 202 L175 196 L185 194 L196 193 L205 197 L210 195 L212 189 L222 184 L232 185 L245 184 L252 190 L253 199 L257 205 L262 215 L268 220 L274 217 L275 206 L270 196 L265 184 L262 174 L262 166 L268 156 L277 146 L286 139 L290 127 L289 119 L291 109 L297 99 L303 86 L308 79 L315 74 L309 67 L310 62 L318 54 L321 46 L315 41 L311 33 L308 33 L302 41 L297 55 L287 58 L278 71 L262 82 L254 91 L243 95 L243 73 L232 59 L212 47 L197 53 L192 50 L188 52 L179 50 L176 43 L173 42 L172 47 L137 45 L104 40 L75 34 L60 29 L41 21 Z" fill="#ffffff"/><path d="M41 21 L60 29 L75 34 L104 40 L137 45 L172 47 L173 42 L176 43 L179 50 L188 52 L192 50 L197 53 L212 47 L232 59 L243 73 L243 95 L254 91 L262 82 L278 71 L287 58 L297 55 L302 41 L308 33 L311 33 L315 41 L321 46 L318 54 L310 62 L309 67 L315 74 L308 79 L303 86 L297 99 L291 109 L289 119 L290 127 L286 139 L277 146 L268 156 L262 166 L262 174 L265 184 L270 196 L275 206 L274 217 L268 220 L262 215 L257 205 L253 199 L252 190 L245 184 L232 185 L222 184 L212 189 L210 195 L205 197 L196 193 L185 194 L175 196 L165 202 L158 210 L156 224 L147 220 L141 212 L136 201 L128 193 L121 196 L112 194 L105 181 L99 171 L90 171 L76 172 L54 161 L38 155 L33 149 L24 133 L20 121 L19 109 L15 101 L16 81 L20 61 L27 47 L30 33 L33 23 Z" fill="none" stroke="#475569" stroke-width="1"/><path d="M192 59 L205 47 L212 45 L222 49 L233 59 L222 61 L212 58 L200 61 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M224 65 L216 69 L215 84 L217 94 L221 93 L223 77 L229 66 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M231 62 L240 60 L254 68 L249 73 L245 85 L240 79 L236 69 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M243 96 L252 89 L262 82 L264 85 L254 94 L247 97 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M265 77 L276 71 L280 68 L279 74 L268 79 Z" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="0.8"/><path d="M56 32 L39 76 L38 100 L60 139 L99 151 L141 156 L180 158 L216 154 L255 139 L291 120" fill="none" stroke="#db2777" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M202 100 Q150 127 87 132" stroke="#4b5563" stroke-width="4" fill="none"/><path d="M82 132 L92 127 L93 136 Z" fill="#4b5563"/><path d="M228 104 Q216 154 168 182" stroke="#4b5563" stroke-width="4" fill="none"/><path d="M164 185 L170 176 L175 184 Z" fill="#4b5563"/><path d="M260 106 Q219 130 249 176" stroke="#4b5563" stroke-width="4" fill="none"/><path d="M252 181 L242 174 L250 170 Z" fill="#4b5563"/><path d="M46 181 L49 163" stroke="#0284c7" stroke-width="2.5" fill="none"/><path d="M50 160 L52 168 L45 167 Z" fill="#0284c7"/><path d="M82 200 L74 176" stroke="#0284c7" stroke-width="2.5" fill="none"/><path d="M74 174 L79 179 L72 181 Z" fill="#0284c7"/><path d="M102 212 L99 190" stroke="#0284c7" stroke-width="2.5" fill="none"/><path d="M99 187 L103 194 L96 195 Z" fill="#0284c7"/><path d="M135 228 L140 214" stroke="#0284c7" stroke-width="2.5" fill="none"/><path d="M141 211 L142 219 L135 217 Z" fill="#0284c7"/><path d="M328 82 L315 106 L309 126" fill="none" stroke="#0284c7" stroke-width="3" stroke-dasharray="2 3"/><path d="M183 211 L210 204 L240 211" fill="none" stroke="#0284c7" stroke-width="3" stroke-dasharray="2 3"/><path d="M4 108 L6 133 L16 151" fill="none" stroke="#0284c7" stroke-width="3" stroke-dasharray="2 3"/><text x="99" y="23" text-anchor="middle" font-size="11" fill="#64748b">كندا</text><text x="64" y="218" text-anchor="middle" font-size="11" fill="#64748b">المكسيك</text><text x="219" y="226" text-anchor="middle" font-size="11" fill="#1d4ed8">خليج المكسيك</text><text x="316" y="160" text-anchor="middle" font-size="11" fill="#1d4ed8">الأطلنطي</text><text x="21" y="187" text-anchor="middle" font-size="11" fill="#1d4ed8">الهادي</text><text x="87" y="79" text-anchor="middle" font-size="12" fill="#0f172a">الغرب</text><text x="156" y="73" text-anchor="middle" font-size="11" fill="#0f172a">القلب</text><text x="156" y="86" text-anchor="middle" font-size="11" fill="#0f172a">الفلاحي</text><text x="259" y="55" text-anchor="middle" font-size="11" fill="#0f172a">الشمال الشرقي</text><text x="45" y="124" text-anchor="middle" font-size="11" fill="#0f172a">كاليفورنيا</text><text x="151" y="190" text-anchor="middle" font-size="11" fill="#0f172a">تكساس</text><rect x="316" y="231" width="14" height="11" fill="#e0aecd" stroke="#475569"/><text x="254" y="240" text-anchor="middle" font-size="11" fill="#0f172a">قلب تاريخي للقوّة</text><rect x="150" y="231" width="14" height="11" fill="#a3d18c" stroke="#475569"/><text x="88" y="240" text-anchor="middle" font-size="11" fill="#0f172a">قلب فلاحي تاريخي</text><rect x="316" y="249" width="14" height="11" fill="#d2ad6c" stroke="#475569"/><text x="254" y="258" text-anchor="middle" font-size="11" fill="#0f172a">غرب قليل الكثافة</text><rect x="150" y="249" width="14" height="11" fill="#fdfae0" stroke="#475569"/><text x="88" y="258" text-anchor="middle" font-size="11" fill="#0f172a">حزام الشمس</text><rect x="316" y="267" width="14" height="11" fill="#fdf39a" stroke="#475569"/><text x="254" y="276" text-anchor="middle" font-size="11" fill="#0f172a">أقاليم نشيطة به</text><path d="M150 272 L166 272" fill="none" stroke="#db2777" stroke-width="2.5" stroke-dasharray="6 4"/><text x="90" y="276" text-anchor="middle" font-size="11" fill="#0f172a">حدّ الحزام الشمالي</text><path d="M316 290 L332 290" fill="none" stroke="#4b5563" stroke-width="4"/><text x="256" y="294" text-anchor="middle" font-size="11" fill="#0f172a">هجرة داخلية</text><path d="M166 290 L182 290" fill="none" stroke="#0284c7" stroke-width="2.5"/><text x="94" y="294" text-anchor="middle" font-size="11" fill="#0f172a">يد عاملة مكسيكية</text><path d="M316 308 L332 308" fill="none" stroke="#0284c7" stroke-width="3" stroke-dasharray="2 3"/><text x="248" y="312" text-anchor="middle" font-size="11" fill="#0f172a">واجهة بحرية نشيطة</text></svg>
```

### M5 — localisation des risques absente (I-2, p. 135, doc 5 ; consigne 2 de la p. 137). La pratique Q5 demande où frappent les ouragans « حسب الدرس », et son explication cite le Nord-Est neigeux : le cours ne dit ni l'un ni l'autre (règle 5).

`cours.md`, remplacer :

```text
- **الحدود** : خسائر جسيمة من موجات البرد والحرّ والأعاصير والفيضانات والزلازل (كاليفورنيا) ؛ والإفراط
```

par :

```text
- **المخاطر** (وثيقة 2004) : العواصف والأعاصير الكبرى بالجنوب الشرقي ؛ الفيضانات بالجنوب ؛ العواصف الثلجية والجليد والبليزار وقيظ الصيف بالشمال والشمال الشرقي ؛ الزلازل بكاليفورنيا، حيث ترسم خريطة التضاريس خطّ انكسار سان أندريا. ويذكر النصّ أيضا موجات البرد والحرّ، وخسائر جسيمة.
- **حدّ آخر** : الإفراط
```

### M6 — légende du doc 9 (p. 137) : le cours dit de ne pas employer les deux dates, sans dire ce qui est juste ni quoi écrire (règle 109). Interversion réelle à l'image. 1783 et 1803-1819 sont des dates établies (règle 41).

`cours.md`, remplacer :

```text
**تنبيه :** مفتاح الخريطة يكتب «1783» على لون يضمّ لويزيانا وفلوريدا، و«1803 ـ 1819» على المنطقة بين الأبلاش والميسيسيبي ؛ والنصّ يجعل شراء لويزيانا وفلوريدا بعد الاستقلال : لا تعتمد هاتين السنتين.
```

par :

```text
**تنبيه :** في مفتاح الخريطة تاريخان متبادلان : «1783» على لون لويزيانا وفلوريدا، و«1803 ـ 1819» على المنطقة بين الأبلاش والميسيسيبي. والصواب العكس، والنصّ نفسه يجعل شراء لويزيانا وفلوريدا بعد الاستقلال، ضمن التوسّع الذي يؤرّخ بدايته بسنة 1803. اكتب : 1783 للمنطقة بين الأبلاش والميسيسيبي، و1803 ـ 1819 للويزيانا وفلوريدا. وتلوّن الخريطة فيرمونت ومان (1820) بلون المستعمرات الثلاث عشرة، وليستا منها.
```

### M7 — « خطاب آل غور (1996) » (II-2 ج-د, p. 138) : 1996 est l'année de l'article qui cite le discours, non celle du discours, que le manuel ne donne pas (règle 41).

`cours.md`, remplacer :

```text
**خطاب آل غور** (1996) :
```

par :

```text
**خطاب آل غور** (ورد بمقال من سنة 1996 ؛ وتاريخ الخطاب غير مذكور) :
```

### M8 — Boston, Los Angeles, Phoenix et Wall Street (II-3 أ, p. 139, 142, 111 et 144) : écarts réels, mais le cours ne dit pas quoi écrire. Il tait aussi que le texte prête aux métropoles nationales une « capacité croissante de rayonnement mondial », ce qui réduit l'écart.

`cours.md`, remplacer :

```text
النصّ والخريطة يختلفان : الأوّل يسمّي بوسطن ولوس أنجلس «قطريتين» وفينيكس «إقليمية»، والخريطة تعطي الأوليين إشعاعا عالميا والثالثة وطنيا.
```

par :

```text
النصّ والخريطة يختلفان : الأوّل يسمّي بوسطن ولوس أنجلس «قطريتين» مع «قدرة متزايدة على الإشعاع العالمي»، وفينيكس «إقليمية» ؛ والخريطة تعطي الأوليين إشعاعا عالميا والثالثة وطنيا. اكتب : «لوس أنجلس حاضرة قطرية حسب النصّ، وذات إشعاع عالمي حسب الخريطة»، ومثّل لكلّ صنف بمدن الجدول، فالمصدران يتّفقان عليها.
```

`cours.md`, remplacer :

```text
45% لبورصة نيويورك وحدها : اذكر الرقم مع مصدره.
```

par :

```text
45% لبورصة نيويورك وحدها (كلاهما دون سنة). اكتب : «58% حسب وثيقة من سنة 2001»، ولا تستنتج من الأرقام الثلاثة تراجعا.
```

### M9 — hubs (p. 138 et 142) et 286 millions de mobiles (2009 p. 142, 2010 p. 119) : les deux versions sont données, sans conduite à tenir.

`cours.md`, remplacer :

```text
وبوسطن «مطارا كبيرا».
```

par :

```text
وبوسطن «مطارا كبيرا». مثّل للمطار المحوري بأطلنطا، فالمصدران يتّفقان عليها، وانسب بقيّة الأمثلة إلى النصّ.
```

`cours.md`, remplacer :

```text
الرقم نفسه لسنة 2010).
```

par :

```text
الرقم نفسه لسنة 2010 : اكتب «286 مليونا سنة 2009 حسب نصّ درس المجال»، ولا تستنتج أنّ العدد بقي ثابتا بين السنتين).
```

### M10 — défi Q5 : simple rappel de la phrase citée dans le cours, face à trois points forts qui s'écartent sans réfléchir (règles 9 et 55). Remplacée par une question qui croise transport et énergie.

`exercices/04-defi.json`, question 5 :

- `prompt` : يجمع تلميذ في فقرة واحدة بين حدّ شبكة النقل ودرس الطاقة. أيّ سلسلة تحترم ما يقوله النصّ؟
- option `a` : تراجع إنتاج النفط يدفع السكّان إلى ترك النقل الخاصّ، فيقلّ الاستهلاك ويقلّ التوريد — `hist.causalite.cause-consequence-inversees`
- option `b` : وفرة الفحم تغطّي حاجات النقل الخاصّ، فلا يبقى لتراجع إنتاج النفط أثر في التوريد — `hist.causalite.facteur-mal-rattache`
- option `c` : شركات النفط توسّع التوريد، فيتراجع الإنتاج داخل البلاد ثمّ يزداد التعويل على النقل الخاصّ — `hist.causalite.cause-consequence-inversees`
- option `d` : النقل الخاصّ يضخّم استهلاك الطاقة، وإنتاج النفط يتراجع، فتزداد الحاجة إلى التوريد — **clé**, sans étiquette
- `correctOption` : `d`
- `explanation` : يذكر النصّ أنّ النقل الخاصّ يسهم في تضخّم الاستهلاك، وأنّ تراجع إنتاج النفط مع تزايد الحاجات يفسّر التوريد. ولا يقول إنّ السكّان تركوا النقل الخاصّ، ولا إنّ الفحم يعوّض النفط فيه، ولا إنّ التوريد سبب تراجع الإنتاج.

## MINOR

### m1 — titre du chapitre : « تنظيم المجال » n'annonce que la partie II, alors que la moitié de la leçon porte sur les atouts naturels (manuel : « دعائم القوّة (3) : حظوة طبيعية وتحكّم شامل في المجال »). Les chapitres 26 à 29 suivent la forme « الولايات المتحدة الأمريكية : … », à garder.

`chapter.json` (`title`) et titre de `cours.md`, remplacer « الولايات المتحدة الأمريكية : تنظيم المجال » par :

```text
الولايات المتحدة الأمريكية : المجال، ثراؤه والتحكّم فيه
```

### m2 — I-1 : la position centrale (p. 140), annoncée par le titre de la figure, et le constat de Dorel sur les littoraux, clé du défi Q2, ne sont pas dans le texte.

`cours.md`, remplacer :

```text
- **السواحل :** أكثر
```

par :

```text
- **الموقع :** تشرف البلاد على أنشط المحيطات وتنفتح على كلّ القارّات، فلها حسب النصّ موقع مركزي في المجال العالمي. وتلاحظ وثيقة دورال أنّ الأقاليم الساحلية هي الأكثر حيوية اقتصاديا وديمغرافيا.
- **السواحل :** أكثر
```

### m3 — Définitions et unités : molybdène étoilé au manuel mais jamais expliqué ; « ك.و.س » non développé ; définition de « عقدة نقل » attribuée à la légende, qui n'en donne que le nom ; fin de la définition officielle de « حاضرة » coupée.

`cours.md`, remplacer :

```text
المصدر : وضع العالم 2011 وإنيرداتا 2010.
```

par :

```text
المصدر : وضع العالم 2011 وإنيرداتا 2010. والموليبدان معدن يُضاف إلى الفولاذ لتقويته (شرح منّا).
```

`cours.md`, remplacer :

```text
كهرباء (مليار ك.و.س)
```

par :

```text
كهرباء (مليار كيلواط ساعة)
```

`cours.md`, remplacer :

```text
**عقدة نقل متعدّدة الوسائط** (ص 138، مفتاح الخريطة) : مركز
```

par :

```text
**عقدة نقل متعدّدة الوسائط** (التسمية من خريطة ص 138، والشرح منّا) : مركز
```

`cours.md`, remplacer :

```text
بفضل ما يتركّز بها من وظائف تقريرية.
```

par :

```text
بفضل ما يتركّز بها من وظائف تقريرية سياسية واقتصادية استراتيجية.
```

### m4 — I-3 ب : gisements en déclin non nommés (p. 141) ; la ligne sert aussi au boss Q4 corrigé.

`cours.md`, remplacer :

```text
والمحروقات السائلة أضحت مدّخراتها محدودة وإنتاج النفط تراجع.
```

par :

```text
والمحروقات السائلة أضحت مدّخراتها محدودة، وإنتاج النفط تراجع إذ لم تعد حقول الوسط القارّي وألاسكا وخليج المكسيك تستجيب للحاجات.
```

### m5 — II-2 : oléoducs sans formule à écrire ; parts du trafic sans la mention « دون ذكر السنة » (règle 66).

`cours.md`, remplacer :

```text
ملتبس الفاصل : لا تعتمده.)
```

par :

```text
ملتبس الفاصل (أهو فاصل عشري أم فاصل آلاف ؟) : اكتب «الأولى عالميا» دون الطول.)
```

`cours.md`, remplacer :

```text
- **السكك** : دور أساسي
```

par :

```text
النسب التالية من النصّ، دون ذكر السنة :

- **السكك** : دور أساسي
```

### m6 — II-1 : rapidité de l'unité territoriale omise (p. 141, consigne 1 de la p. 139) ; le piège n'oppose pas achat et admission.

`cours.md`, remplacer :

```text
1. **1776** (الاستقلال)
```

par :

```text
يقول النصّ إنّ الوحدة الترابية اكتملت بسرعة خلال النصف الأوّل من القرن التاسع عشر، وإن كان التعمير متقطّعا :

1. **1776** (الاستقلال)
```

`cours.md`, remplacer :

```text
سنة 1959 مكتوبة على هاواي في الخريطة، و1867 سنة شراء ألاسكا : ليستا من تاريخ الاستقلال.
```

par :

```text
سنة 1867 المكتوبة على ألاسكا سنة شرائها من روسيا، لا سنة انضمامها ولايةً. أمّا السنوات داخل بقيّة الولايات فنقرؤها سنوات انضمام.
```

### m7 — II-3 ب et conclusion : « اليوم » ; main-d'œuvre mexicaine dite « vers le sud » ; Nord-Est plus large que celui de la p. 118 (règle 76) ; accord fautif.

`cours.md`, remplacer :

```text
لا يعني الإقليم الأسرع نموّا اليوم :
```

par :

```text
لا يعني الإقليم الأسرع نموّا :
```

`cours.md`, remplacer :

```text
هجرة داخلية ومكسيكية نحو الجنوب.
```

par :

```text
هجرة داخلية نحو الغرب والجنوب، ويد عاملة مكسيكية نحو الجنوب الغربي وتكساس.
```

`cours.md`, remplacer :

```text
«القلب التاريخي للقوّة الأمريكية».
```

par :

```text
«القلب التاريخي للقوّة الأمريكية». وهو هنا أوسع من «الشمال الشرقي» في جدول درس الموارد البشرية (ص 118)، الذي يفرد «الوسط» بسطر.
```

`cours.md`, remplacer :

```text
توظيف مؤهّلاته الطبيعية ومواردها البشرية
```

par :

```text
توظيف مؤهّلاته الطبيعية وموارد البلاد البشرية
```

### m8 — neuf figures, c'est une de trop : les deux barres de l'énergie ne montrent que 1689 et 2172, déjà écrits dessous avec leur rapport. Les supprimer ; les sept cartes répondent chacune à un document et le schéma des façades à la consigne 1.

`cours.md` : supprimer tout le bloc `::: figure الاستهلاك يفوق الإنتاج سنة 2009` (titre, SVG n° 5, `:::`) et la ligne vide qui suit.

### m9 — Questions : quiz Q2 souffle la clé (« إلى الجنوب ») ; pratique Q2 a deux options qui se recouvrent (zinc) ; boss Q1, « البنك » pour « البنك العالمي » ; boss Q2, l'énoncé contient la clé ; boss Q4, l'option d donne la réponse du boss Q1 ; révision Q6, 2.6 % arrondi à 3 % (règle 18) ; défi Q1, « اليوم » pour un chiffre non daté ; défi Q2, deux distracteurs étrangers à la mer.

`quiz.json`, question 2 :

- `prompt` : مؤسّسة تصدّر سلعها من ميناء على خليج المكسيك. على أيّ شريك تنفتح هذه الواجهة خاصّة حسب الدرس؟

`exercices/01-pratique.json`, question 2 :

- option `d` : الموليبدان
- `explanation` : يمثّل النصّ للمعادن الأساسية الناقصة بالكروم والبوكسيت. أمّا النحاس والرصاص والزنك والموليبدان فالبلاد فيها من كبار المنتجين سنة 2009.

`exercices/02-boss.json`, question 1 :

- option `d` : استهلاك الفرد من الطاقة 7.1 طنّ معادل نفط سنة 2009 حسب البنك العالمي

`exercices/02-boss.json`, question 2 :

- `prompt` : قارن على خريطة الموارد (دون سنة) مواقع الأورانيوم بمواقع أغلب المحطّات النووية. ما الاستنتاج الذي تسمح به الخريطة؟
- `explanation` : نجوم الأورانيوم بالغرب، وأغلب المحطّات النووية بالنصف الشرقي : مواقع الخام بعيدة عن أغلب المحطّات. والخريطة ترسم الأورانيوم داخل البلاد، ورمز المحطّة نووي لا فحمي، ولا تعطي أيّ كمّية من الكهرباء.

`exercices/02-boss.json`, question 4 :

- option `d` : حقول النفط لم تعد تستجيب لحاجات البلاد
- `explanation` : استنزاف المياه والتربة ونقص المعادن وعجز حقول النفط عن تلبية الحاجات قيود. أمّا الأنهار والسهول فمؤهّلات تثبت الثراء لا القيود.

`exercices/03-revision.json`, question 6 :

- option `c` : هي نحو 2.6% من الشبكة فقط

`exercices/04-defi.json`, question 1 :

- `explanation` : الردّ على «قضت على دورها» يحتاج إلى ما تنقله السكك بعد ظهور منافسة الطرقات، وهو ما يذكره النصّ (دون ذكر السنة). طول الشبكة لا يقيس استعمالها، ودورها في التعمير من الماضي، ونسبة المسافرين بالطرقات لا تخصّ السكك.

`exercices/04-defi.json`, question 2 :

- option `c` : السواحل يتجاوز طولها 20 ألف كم، وتتخلّلها خلجان عميقة
- option `d` : البلاد تطلّ على محيطين وعلى خليج يفتح على أمريكا اللاتينية
- `explanation` : حيوية السواحل ونشاط الموانئ أثر مشاهَد للانفتاح. أمّا طول السواحل وخلجانها والإطلال على محيطين فمزايا موقع تتيح النشاط، ولا تثبت وحدها أنّه حصل.

## Anomalies du manuel

**À ajouter aux « Anomalies » de `parts/G11.md`** : doc 12, 1996 est l'année de l'article qui cite Al Gore, le discours n'est pas daté ; doc 3, une seule flèche de cyclones, du golfe vers la Floride (la fiche dit « نحو خليج المكسيك وفلوريدا ») ; doc 14, le Nord-Est comprend les Grands Lacs, alors que le tableau de la p. 118 (G09) sépare « الوسط » ; doc 10, les ports de Tampa et de Corpus Christi sont des triangles « ميناء رئيسي » que le texte de la p. 141 ne cite pas ; doc 9, les limites en pointillé ne sont pas expliquées par la légende.

## Règles nouvelles

- Un contour de pays partagé par plusieurs figures se contrôle d'abord, sur trois repères et une ville intérieure : une erreur de côte fait d'une ville intérieure un port sur toutes les cartes.
- Une question posée sur une carte se vérifie aussi sur le croquis du cours : il ne doit pas montrer autre chose que la clé.
- L'étiquette d'une ville touche son propre symbole ; un symbole voisin sans nom est nommé dans le texte.
- L'année d'une source qui cite un discours n'est pas l'année du discours.
