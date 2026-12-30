**Verdict : PEUT PARTIR avec les 13 fichiers corrigés. En l'état du dépôt : NE PART PAS** (MAJOR ci-dessous).

J'ai re-résolu 73 questions des 11 missions et 29 questions du chapitre 12 : **0 clé fausse**. Les énoncés des 11 exercices et le corrigé 2025 (pages 2 et 3) sont relus sur image. Pour les autres sujets cités au chapitre 12, une partie des données et citations n'est vérifiée que sur la transcription. Tous les barèmes dits officiels sont imprimés au corrigé 2025.

Fichiers prêts : `/tmp/claude-0/s/838869618967/scratchpad/audit-physique-c/cp/`
- `09-spectre-atomique/` : cours.md, exercices 16, 17, 20
- `11-reactions-nucleaires/` : cours.md, resume.md, exercices 22, 23
- `12-rediger-sa-copie/` : cours.md, quiz.json, exercices 02, 03, 04

## BLOCKER
Aucun.

## MAJOR (corrigés dans `cp/`)
**Missions**
- **11/22 (2024P)** : le titre et une option de Q4 donnaient la clé de Q1 (« fission »). Les deux sont reformulés.
- **Cours 11** : W = ΣE_ℓ(produits) − ΣE_ℓ(réactifs) manquait bien aux cours 10 et 11. J'ajoute une propriété, un exemple (D–T : 17,58 MeV, égal au bilan de masse) et une ligne au « retenir » et au résumé. L'ajout n'utilise que la définition de E_ℓ, au programme ; il est limité aux réactions qui conservent protons et neutrons.

**Cours 12**
- **§ 2, figure 2025** : la courbe 𝒞₂ n'était pas tangente à la droite. Je la redessine : la droite passe par (0 ; 1,4) et (4,2 ; 6,2), la courbe lui est tangente. Le contact tombe à 3,2 V, étiqueté 3,1 (lecture du sujet) ; la légende dit « à 0,1 V près ».
- **§ 3** : 11,1 × √2 = 15,7 V, et non 15,6.
- **Justifications tombées sans preuve**, ajoutées :
  - § 2 étapes 4 à 6 ; § 3 étape 4 ;
  - § 4 étapes 1, 4, 5, 6 ; § 5 étapes 2 et 4 ;
  - § 6 étapes 2 (équation finale), 5 et 6.
- **Fausses citations** entre guillemets (« à toi » 2023C et 2021P onde) : passées au style indirect.
- **§ 7** : citation mal découpée et donnée 1 u = 931,5 MeV·c⁻² absente.
- **§ 1, « à toi »** : le schéma exigé par la grille manquait. Il est dessiné.

**Exercices 12 qui rejouaient une mission, un exemple ou une copie du cours**, remplacés ou changés de données :
- quiz Q3 et Q4 ;
- boss Q3 ;
- révision Q1, Q2 et Q6 ;
- défi Q3, Q4 et Q6, plus Q5 (même réponse que Q2).

## MINOR (corrigés)
- **09/16 Q5** : les valeurs arrondies affichées sortaient de la tolérance. L'énoncé demande de garder tous les chiffres.
- **09/20 Q3** : « d'après le texte » sans texte.
- **11/23 Q8** : 0,02766 × 931,5 = 25,77. La valeur officielle 25,76 est citée et acceptée.
- **Cours 12, § 3** : une étiquette de la figure de Fresnel touchait sa voisine.

## Décisions
- **2022P 1-a** : « discontinu » est maintenu, car il manque des radiations au spectre observé. L'énoncé précise « observé par les astronomes » et une phrase du cours 09 fait le raccord.
- **2020C 2-b₂** : question ajoutée (Q9). La mission passe à 10 questions, sans fuite.
- **r** : 13,3 Ω est gardé (1,3/0,098 = 13,27), avec la mention « corrigé officiel 13,2 ». Les deux donnent e₁ ≈ −2,28 V.

## Contrôles
- Sur une copie temporaire : `content:check`, `qa --strict` (0 erreur), `figures:check` et prettier sont verts.
- `check-overflow` n'est pas concluant : sa calibration échoue ici (police). J'ai regardé à la place le cours 12 et l'ajout du cours 11 à 390 px, ainsi que les figures des missions : aucun débordement.
- `lot-lint` : 67 signalements ; ceux que j'ai vus sont tous « ligne-formule » (affichage de droite à gauche), sans objet en français.
- **Non lancés** : la mesure des paires proches (`--tranche`) sur les nouvelles questions, et `content:catalogue`, à relancer puisqu'une question s'ajoute.

Je n'ai rien modifié dans le dépôt. Deux fichiers SVT non suivis (`08-reflexe-myotatique`, exercices 18 et 19) y sont apparus pendant l'audit ; ils ne viennent pas de moi.
