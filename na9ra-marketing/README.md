# na9ra-marketing

Harness de campagne pour **Na9ra Nal3ab** (www.na9ranal3ab.tn) : trois skills Claude pour faire connaître la plateforme aux parents sur Facebook et Instagram.

Dépôt privé : il décrit la tactique de la Page et contient ses identifiants (Page, compte publicitaire, projet Supabase, groupes). Ne pas le rendre public.

## Les skills

| Skill | Rôle |
|---|---|
| `na9ra-campagne` | Point d'entrée : modes, règles communes, couverture de la plateforme, cibles, liens suivis, mesure |
| `na9ra-tournee-groupes` | Répondre aux demandes des parents dans les groupes Facebook, au nom de la Page |
| `na9ra-contenu-et-boost` | Créer, programmer et booster les publications ; messagerie de la Page |

## Lancer

Depuis le PC, Chrome ouvert, Facebook basculé sur la Page Na9ra Nal3ab, interface en français.

1. Ouvrir Claude Code dans ce dossier, avec l'extension Claude in Chrome connectée.
2. Lancer `/na9ra-campagne` suivi du mode :
   - `express` : messagerie, tournée des groupes, contrôle du calendrier, mini-bilan (20 min)
   - `créatif` : nouvelle série de posts à partir des demandes réelles, brouillons à valider, programmation
   - `pub` : réglage d'un boost, arrêt avant le paiement
   - `bilan` : visites, tests de niveau, comptes créés, puis trois décisions

Connecteurs utiles : Metricool (statistiques des posts) et Supabase en lecture seule (tests de niveau, comptes).

## Garde-fous

- Toujours au nom de la Page ; aucun faux témoignage, aucun profil personnel.
- Publications et visuels : brouillons validés par Mohamed avant programmation.
- Dépense : montant donné par Mohamed dans la conversation ; la carte, c'est lui qui la saisit.
- Commentaires dans les groupes : 6 avec lien par session, 10 par jour ; arrêt au premier « Refusé ».

## Faire évoluer

Quand une session apprend quelque chose de durable (groupe ouvert ou fermé, matière ajoutée, format qui marche, plafond à revoir), modifier le `SKILL.md` concerné et committer.
