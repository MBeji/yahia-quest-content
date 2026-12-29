---
name: na9ra-contenu-et-boost
description: Crée, programme et booste les publications et stories Na9ra Nal3ab (Facebook et Instagram via Meta Business Suite) et traite les messages et commentaires de la Page. À utiliser pour tout post, visuel, calendrier éditorial, réponse ou boost.
---

# Publications, messagerie et boost

Les règles communes, les arguments, la carte de couverture et les leviers créatifs sont dans `na9ra-campagne` : charge-le d'abord s'il n'est pas dans le contexte. La règle qui compte ici : tout ce qui paraît sur la Page (post, story, visuel, pub) passe par un lot de brouillons que Mohamed valide, et toute dépense demande un montant donné par lui dans la conversation.

Identifiants : Page `asset_id=1233896749798073`, `business_id=27457371083915947`, compte publicitaire `286597627070455`. Dans les adresses ci-dessous, `{IDS}` vaut `asset_id=1233896749798073&business_id=27457371083915947`. Si une adresse ne répond plus, passe par les menus Contenu et Messagerie de Meta Business Suite.

## 1. Faire l'inventaire

- Ce qui est programmé : `https://business.facebook.com/latest/posts/scheduled_posts?{IDS}`, et Metricool `getScheduledPosts` (marque 8110551, fuseau Africa/Tunis).
- Metricool gratuit plafonne à 20 publications par mois ; une entrée Facebook + Instagram compte pour une. Programme donc dans Meta Business Suite, gratuit et sans plafond, mais limité à environ 4 semaines à l'avance. Garde Metricool pour les statistiques et `getBestTimeToPostByNetwork`. Passer une entrée Metricool en `draft:true` libère du quota et se défait.
- Repère les trous des 14 prochains jours et les doublons avant de créer quoi que ce soit.

## 2. Choisir quoi publier

Prends les idées dans `na9ra-campagne`, section 9, en partant de ce que les groupes ont demandé cette semaine. Un post = une cible (un niveau), une promesse, un lien. Rythme : 4 à 7 posts par semaine entre 18 h et 21 h, une story les jours de post. Mieux vaut un post juste par jour que trois génériques.

## 3. Écrire

- Arabe simple ou darija pour les parents du primaire et du collège ; français pour le lycée.
- Structure : une accroche (la question d'un parent ou une échéance), ce qu'on obtient en chiffres, la gratuité, le lien suivi, la signature.
- Vérifie chaque fait (niveau, matière, chapitre) sur le site avant de l'écrire.
- Toujours une image, sur Facebook aussi. Du 14 au 27 déc. 2026, les 14 publications Facebook parties en simple lien ont touché 0 à 5 personnes chacune ; les 14 publications avec image du 1er au 12 décembre, 6 à 74. Les vacances pèsent dans l'écart, mais le 12 décembre, le même jour, le lien a touché 7 personnes et les images 13 et 16. Le 13 décembre, un texte seul, sans lien, en a touché 21 et 33.
- Une seule publication par sujet : les 11, 12 et 13 décembre, le même texte est parti deux fois sur Facebook.

Exemple qui a servi :
> الامتحانات تبدأ يوم الإثنين. في 7 دقائق تعرف مستوى ابنك في الرياضيات: 10 أسئلة، عدد على 20، والدروس التي تحتاج إلى مراجعة قبل الامتحان. مجانًا ودون تسجيل.
> {lien avec utm_medium=page}
> Na9ra Nal3ab · نقرا نلعب

Présente le lot à Mohamed : date et heure, réseaux, texte, description du visuel, lien. Attends son accord avant de programmer.

## 4. Fabriquer le visuel

Dessine la carte dans un canvas, dans un onglet à toi ouvert sur le site (le presse-papiers exige une page en https). Formats : 1080 × 1350 pour le fil, 1080 × 1920 pour une story.

Style des cartes existantes : fond clair, barre verte à gauche, en-tête « Na9ra Nal3ab نقرا نلعب », une pastille de contexte (« سؤال الإثنين · التاسعة »), le texte principal, un encadré vert pour la réponse, l'adresse du site, une pastille « مجانًا · دون تسجيل ». Relève le vert de la marque sur le site plutôt que de l'inventer.

```js
const c = document.createElement('canvas'); c.width = 1080; c.height = 1350;
const x = c.getContext('2d'); const VERT = '…';              // couleur relevée sur le site
x.fillStyle = '#ffffff'; x.fillRect(0, 0, 1080, 1350);
x.fillStyle = VERT; x.fillRect(0, 0, 24, 1350);
x.direction = 'rtl'; x.textAlign = 'right'; x.fillStyle = '#111111';
x.font = 'bold 56px Tahoma, sans-serif';
x.fillText('Na9ra Nal3ab نقرا نلعب', 1000, 120);
// … pastille, texte principal (retour à la ligne avec measureText), encadré, adresse, pastille
document.body.innerHTML = ''; document.body.appendChild(c);
```

Regarde le résultat par capture avant de t'en servir : lettres arabes bien liées, rien qui déborde, pas de faute.

## 5. Programmer dans Meta Business Suite

1. Ouvre `https://business.facebook.com/latest/composer?{IDS}` (story : `https://business.facebook.com/latest/story_composer?{IDS}`). Vérifie que Facebook et Instagram sont cochés ; Instagram exige une image.
2. Tape le texte au clavier. Relis par capture : un collage maladroit a déjà effacé un mot.
3. Ajoute l'image par le presse-papiers (ci-dessous). Le sélecteur de fichiers du système n'est pas pilotable, et un `fetch` depuis Meta Business Suite vers un autre domaine échoue.
4. Date et heure : active l'interrupteur de programmation, puis triple-clic sur le champ date, tape `jj/mm/aaaa`, Entrée, clique le jour dans le calendrier. La mise en page bouge après ce clic : reprends une capture. Clique le segment des heures et tape `HH`, puis le segment des minutes et tape `00`.
5. Vérifie date et heure par zoom, puis clique « Programmer ». Refuse les fenêtres de boost : « Peut-être plus tard ».
6. Contrôle dans la liste des publications programmées. Pour une story, le message de succès suffit.

Technique du presse-papiers, validée le 29 nov. 2026 ; adapte le code si l'interface a changé.

```js
// (a) onglet du visuel : clique d'abord dans la page, puis
document.querySelector('canvas').toBlob(async b => {
  await navigator.clipboard.write([new ClipboardItem({ 'image/png': b })]); window.__copie = true;
});
// image déjà hébergée, ouverte seule dans son onglet :
// const b = await (await fetch(location.href)).blob(); await navigator.clipboard.write([new ClipboardItem({ [b.type]: b })]);
```

```js
// (b) onglet Meta Business Suite : capter l'image au moment du collage
window.__n9file = null;
document.addEventListener('paste', e => { const f = e.clipboardData && e.clipboardData.files[0]; if (f) window.__n9file = f; }, true);

// (c) remplacer l'ouverture du sélecteur de fichiers par cette image
const clicOrigine = HTMLInputElement.prototype.click;
HTMLInputElement.prototype.click = function () {
  if (this.type === 'file' && window.__n9file) {
    if (!this.isConnected) document.body.appendChild(this);   // un input détaché ne déclenche rien
    const dt = new DataTransfer(); dt.items.add(window.__n9file); this.files = dt.files;
    this.dispatchEvent(new Event('input', { bubbles: true })); this.dispatchEvent(new Event('change', { bubbles: true }));
    HTMLInputElement.prototype.click = clicOrigine; return;
  }
  return clicOrigine.apply(this, arguments);
};
```

(d) Mets le curseur dans la zone de texte (story : ajoute une zone de texte temporaire à la page), appuie sur `ctrl+v`, vérifie que `window.__n9file` est rempli, puis :

```js
[...document.querySelectorAll('[role=button]')].find(b => b.innerText.trim() === 'Ajouter une photo/vidéo').click();
// interrupteur de programmation :
document.querySelector('[aria-label*="finir la date"]').click();
```

Si le collage a modifié le texte du post, corrige-le avant de programmer.

## 6. Messagerie et commentaires de la Page

`https://business.facebook.com/latest/inbox/all?{IDS}` : onglets Messenger, Instagram, Commentaires Facebook (filtres « Commentaires de la Page » et « Commentaires du groupe ») et Commentaires Instagram.

- Vraie question sur la plateforme (comment ça marche, quels niveaux, est-ce payant, comment suivre son enfant) : réponds directement, dans la langue de la personne, et signe « — فريق Na9ra Nal3ab » ou « — L'équipe Na9ra Nal3ab ».
- Remerciement, autocollant, GIF : un « j'aime » ou un mot court s'il a moins de deux jours ; rien au-delà.
- Réclamation, bug, proposition de partenariat, presse, question sur les données d'un enfant ou sur un paiement : brouillon, puis accord de Mohamed. Un bug signalé est une information pour lui.
- Message hostile ou indésirable : ne réponds pas ; propose à Mohamed de le masquer.

## 7. Boost

Booste seulement un post qui a déjà prouvé quelque chose en organique (le plus cliqué) ou qui porte une échéance proche. Jamais sans montant donné par Mohamed.

Formulaire « Booster la publication » : bouton Booster sur le post, ou `https://business.facebook.com/latest/boost_post_creation/?ad_account_id=286597627070455&{IDS}&target_id={id du post}`.

| Réglage | Par défaut | À mettre | Pourquoi |
|---|---|---|---|
| Objectif | Recevoir plus de messages | Encourager les visites en ligne | l'objectif messages exige WhatsApp Business et n'amène personne sur le site |
| Bouton | Envoyer un message WhatsApp | En savoir plus, avec l'adresse du post en `utm_medium=paid&utm_content=boost-{étiquette}` | séparer le payant de l'organique |
| Catégorie spéciale « emploi » | suggérée | laisser désactivée | ce n'est pas une offre d'emploi |
| Audience | Advantage+, Tunisie, 18 ans et plus | à tester : audience choisie, Tunisie, 28 à 55 ans, et un critère « parents » si le formulaire en propose un | viser les parents, pas tout le pays |
| Durée | en continu | « Choisir une date de fin » : jours × budget quotidien = total accordé | une pub en continu dépense sans limite |
| Budget quotidien | 1 $ minimum (compte tunisien en USD) | selon le montant accordé | |
| Placements | Advantage+, avec Audience Network et WhatsApp | à tester : Facebook et Instagram seulement | Audience Network gonfle les clics accidentels |

Les deux lignes « à tester » n'ont pas encore été essayées : regarde ce que le formulaire propose réellement et dis à Mohamed ce que tu as pu régler.

Paiement : le 29 nov. 2026, le compte n'avait aucun moyen de paiement. Tu t'arrêtes là : Mohamed ajoute sa carte lui-même (une carte tunisienne classique est souvent refusée, il faut en général une carte internationale). Avant « Programmer », rappelle l'objet, la durée et le total du récapitulatif, et attends son oui. Taxe ou frais qu'il n'a pas vus : arrêt.

Lecture du résultat : l'estimation de clics de Meta est optimiste, et le site n'a pas de pixel Meta. Juge sur les visites portant l'étiquette `boost-…` et sur les tests de niveau des mêmes jours (mode bilan de `na9ra-campagne`).

## 8. Fin

Suis le modèle de clôture de `na9ra-campagne`, section 10 : ce qui est programmé (date, heure, réseaux, étiquette), ce qui attend une validation ou un paiement, et une seule prochaine action.
