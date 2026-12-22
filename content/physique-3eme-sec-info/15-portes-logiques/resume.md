# 📜 Résumé : Les portes logiques

- **Signal logique** : deux niveaux, 0 et 1 ; en entrée, on compare la tension à Ur ≈ E/2 (modèle du manuel).
- **Porte logique** : une ou plusieurs entrées, une sortie ; décrite par sa table de vérité, son symbole et ses chronogrammes.
- **OUI** : s = e ; **NON** : s = non e (noté aussi ē).
- **ET** : s = e1 · e2, 1 si toutes les entrées valent 1 (interrupteurs en série). **OU** : s = e1 + e2, 1 si une au moins vaut 1 (dérivation).
- **NON-ET** : 0 seulement si tout est à 1. **NON-OU** : 1 seulement si tout est à 0.
- **OU exclusif** (deux entrées) : s = e1 ⊕ e2, 1 si les entrées diffèrent.
- **Transfert** : deux paliers, 0 V et E, saut en Ur ; l'entrée fixée décide s'il y a saut.
- **Logigramme** : calculer les sorties intermédiaires ; équivalence = même table sur toutes les lignes.
- **Briques** : NON-ET ou NON-OU aux entrées reliées = NON ; NON-ET puis NON = ET.
- **Circuits intégrés** : transistors, diodes et résistors intégrés dans un boîtier ; TTL 5 V, CMOS 3 V à 18 V.
- **Multiplexeur à 2 entrées** : S = A0 · E1 + (non A0) · E0.
