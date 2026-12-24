# 📜 Résumé : le GRAFCET synchronisé

- **Franchissement** : étape amont active (transition validée) **et** réceptivité vraie ; aval activé, amont désactivé. Trois points de vue d'un même GRAFCET : phrase (partie opérative), préactionneur et capteur (partie commande), broche (codé microcontrôleur).
- **Divergences** : OU, une transition par branche, une seule suivie ; ET, une transition puis un trait double, toutes les branches, et la convergence attend la plus lente.
- **Temporisation et compteur** : t1/n/d est vrai d secondes après l'activation de l'étape n ; C:=C+1 compte **une fois** par franchissement.
- **GCT et GT** : appel (Xi du GCT), exécution, réponse (étape d'attente du GT), initialisation (Xi du GCT).
- **Sécurité et conduite** : GS > GC > GCT > GT ; un forçage descend, jamais ne remonte ; GC {10} : seule l'étape 10 active. Arrêt d'urgence : actionneurs hors énergie.
- **Équations** : A(Xn) = somme des « amont · réceptivité » ; D(Xn) = étape(s) aval (produit après une divergence en ET) ; Xn = A + Xn · /D.
- **Programme** : une variable par étape, une condition par transition, une affectation par sortie (avec un OU si plusieurs étapes), une fonction par tâche ; TRIS à 1 = entrée.
