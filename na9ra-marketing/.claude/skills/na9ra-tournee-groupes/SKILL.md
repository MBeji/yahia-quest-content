---
name: na9ra-tournee-groupes
description: Tournée des groupes Facebook de parents pour Na9ra Nal3ab. Repère les demandes de cours, résumés ou exercices que la plateforme couvre et y répond au nom de la Page, avec explication et lien suivi. À utiliser pour toute tournée ou campagne de commentaires.
---

# Tournée des groupes de parents

Chaque soir, des parents et des élèves demandent des résumés, des exercices ou une explication dans les groupes Facebook tunisiens. Quand la plateforme a exactement ce qu'ils demandent, une réponse utile au nom de la Page vaut mieux que n'importe quelle publicité. Quand elle ne l'a pas, on se tait.

Les règles communes, les arguments et la carte de couverture sont dans le skill `na9ra-campagne` : charge-le d'abord s'il n'est pas déjà dans le contexte.

## 1. Préparer

- Charge les outils Chrome en un seul ToolSearch. Ouvre deux onglets à toi : un sur Facebook, un sur `https://www.na9ranal3ab.tn/programme` pour vérifier la couverture.
- Vérifie que tu agis en tant que Page : la zone de saisie dit « Commenter en tant que Na9ra Nal3ab ».

## 2. Où regarder

Adresse d'un groupe en tri chronologique : `https://www.facebook.com/groups/{id}/?sorting_setting=CHRONOLOGICAL`.

Tournée express : les huit groupes du tableau. Tournée complète : toute la liste, puis `https://www.facebook.com/groups/joins/` pour repérer les groupes qui ont accepté la Page depuis.

| Priorité | Groupe | id |
|---|---|---|
| 1 | السنة الخامسة إبتدائي تونس (le plus rentable) | 228461196618277 |
| 2 | السنة السابعة أساسي تونس | 628128706989023 |
| 3 | التاسعة أساسي 2026-2027 | tes3a |
| 4 | سنة سادسة 6 ، النموذجي | 1067592463972715 |
| 5 | السنة الخامسة ابتدائي (drapeaux) | 225384053329218 |
| 6 | 2ème sciences | 361835502275377 |
| 7 | 3eme science | 308411177069871 |
| 8 | قروبنا سابعة وثامنة وتاسعة (un refus le 29 nov. 2026 : une seule réponse, plutôt sans lien) | 3927245384214592 |

Autres groupes, commentaire possible ou non vérifié (le script le dit) :
- 9ème : 1837678256825475, 300199303877004, 9emeannedebasetunisie, 1796285071291384, 351459845316521, 1681645025694100, 1043027713010823, 324250719073682
- 7ème à 9ème : 1676195472471011
- 6ème : 3090048111307361, 384063069555951, 170999710933285, sedssa, 355290219742138, 985630299421043, 400537067635035, 487247489878560, 391673643815187, 450750914482601
- 5ème : 370960350653690, 180835386230117, 2059616994446961, 637582985817899, 4349427195282892
- Primaire : mawsouati, 354218547363604, 613397690194727, 328408486872215, 290959045822927, 1384564901859847
- Lycée : 346501560352001
- Parents : kolnatwensaa, 1271194476757959, 210983000213108

À laisser : 1442782080089430, 1864695153957822, 1553673525273632, 568195921328168 (la Page n'y a pas de zone de commentaire) ; 886029423589502 (contenu algérien) ; 574153435414665 (posts de l'admin seulement) ; 509182426318018 et 340708920317048 (hors sujet).

## 3. Lire un groupe

Ouvre le groupe, attends 5 secondes, puis lance ce script. Il renvoie les demandes récentes auxquelles la Page n'a pas encore répondu. Renvoie le résultat directement : Facebook efface le localStorage d'une page à l'autre.

```js
const S = async () => {
  for (let w = 0; w < 10 && document.querySelectorAll('div[aria-posinset]').length < 3; w++) { window.scrollBy(0, 600); await new Promise(r => setTimeout(r, 1000)); }
  window.scrollTo(0, 0);
  const RX = /(نحب|شكون|اشكون|بالله|بربي|بربى|من فضل|عاون|يمد|عندو|عندكم|نلقى|نلقا|تلخيص|امتحان|إمتحان|فرض|svp|s'il|qui a|cherche|؟|\?)/i;
  const AGE = /il y a (\d+ (minutes?|heures?)|une? (minute|heure|jour))/;
  const out = new Map(); let zones = 0;
  for (let i = 0; i < 12; i++) {
    document.querySelectorAll('div[aria-posinset]').forEach(p => {
      if (p.querySelector('[contenteditable=true][role=textbox]')) zones++;
      // la 1re regex retire l'horodatage que Facebook écrit lettre par lettre
      const t = p.innerText.replace(/(?:^|\n)(?:.{1,2}\n){4,}/g, '\n').replace(/Facebook/g, '')
        .replace(/Commenter en tant que Na9ra Nal3ab|Répondre en tant que Na9ra Nal3ab|En voir plus/g, '').replace(/\s+/g, ' ').trim();
      const k = t.slice(0, 60);
      if (!out.has(k)) out.set(k, { t, deja: /na9ranal3ab/i.test(p.innerText) || !!p.querySelector('[role=article][aria-label*=Na9ra]') });
    });
    window.scrollBy(0, 900); await new Promise(r => setTimeout(r, 1000));
  }
  const hits = [...out.values()].filter(o => AGE.test(o.t) && RX.test(o.t.slice(0, 260)) && !o.deja);
  return location.pathname.split('/')[2] + ' posts=' + out.size + ' commentairePossible=' + (zones > 0) + '\n' +
    hits.map(o => (o.t.match(AGE) || [''])[0].replace('il y a ', '') + ' | ' + o.t.split(' il y a')[0].slice(-14) + ' | ' + o.t.replace(/^.*?\d{1,2}:\d{2} ·? ?/, '').slice(0, 80)).join('\n');
};
await S()
```

Enchaîne trois ou quatre groupes par appel groupé (navigation, attente, script). Si `posts=1`, la page n'avait pas fini de charger : relance.

## 4. Trier

Réponds si tout est vrai :
- la demande a moins de 24 heures, les plus récentes d'abord ;
- elle vient d'un parent ou d'un élève, pas d'un enseignant ou d'une page qui fait sa promotion ;
- la matière et le niveau sont couverts, et le chapitre existe (section 5) ;
- la Page n'a pas déjà répondu sous ce post ;
- ta réponse ajoute quelque chose à celles déjà données.

Sinon passe, et note la demande pour le radar (section 9). Cas fréquents à laisser : histoire-géographie, éducation civique, informatique, technologie, musique ; demande d'un sujet d'examen quand quelqu'un l'a déjà fourni ; question administrative ; enfant en détresse.

## 5. Vérifier que le chapitre existe

Dans l'onglet du site, cherche le mot-clé de la demande dans la page de la matière. Les slugs sont dans `na9ra-campagne`, section 5.

```js
const t = new DOMParser().parseFromString(
  await (await fetch('/matiere/education-islamique-5eme', { credentials: 'omit' })).text(), 'text/html'
).body.textContent;
'البروج=' + (t.split('البروج').length - 1) + ' الوالدين=' + (t.split('الوالدين').length - 1)
```

Zéro occurrence : ne promets pas ce chapitre. Renvoie alors vers la matière en général, ou passe.

## 6. Écrire la réponse

Écris dans la langue du demandeur : darija tunisienne en lettres arabes, ou français (lycée surtout). Deux lignes : l'explication, puis le lien seul. Varie les tournures d'un commentaire à l'autre : les copies identiques sont ce que Facebook filtre en premier.

**Demande de ressource** (résumé, exercices, « فرض ») :
> ما عندناش ورقة الفرض نفسها، أما للمراجعة: في رياضيات السنة الخامسة على Na9ra Nal3ab فما في كل درس ملخّص تنجم تطبعو وتمارين مصلّحة، مجانًا ودون حساب 👇

**Question précise** : réponds d'abord sur le fond en une ou deux phrases, puis signale le chapitre. Ne réponds sur le fond que si tu es sûr et que le cours de la plateforme dit la même chose : relis le texte du chapitre. Une réponse sur trois de ce type part sans lien : elle installe la Page comme quelqu'un qui aide, et Facebook ne la filtre pas.
> النار جسم مضيء لأنها تُنتج الضوء بنفسها، أمّا القمر فجسم منير يعكس ضوء الشمس. الدرس كامل «مصادر الضوء وسرّ الرؤية» موجود على Na9ra Nal3ab بملخّص وتمارين 👇

**Demande de recommandation** (« qui conseille une plateforme ? ») : présente-toi.
> عسلامة، نحن الفريق متاع Na9ra Nal3ab، منصّة تونسية مجانية على البرنامج الرسمي: دروس وملخّصات وتمارين مصلّحة، والولي ينجم يتابع خدمة ولدو بكود من غير ما يعمل حساب. جرّبوها وقولولنا رايكم 🙏

**En français** :
> Résumés « Polynômes » et « Translation » de 2ème sciences : sur Na9ra Nal3ab, chaque chapitre a un cours, un résumé imprimable et des exercices corrigés. Gratuit, sans inscription 👇

Lien : la page de la matière (`/matiere/{slug}`), ou celle du niveau (`/niveau/{niveau}`) quand la demande couvre plusieurs matières, suivie de `?utm_source=facebook&utm_medium=groupe&utm_campaign=commentaires&utm_content=c{AAMMJJ}-{NN}`.

## 7. Publier et vérifier

1. Retrouve le post et sa zone de saisie avec le script ci-dessous, en donnant un extrait exact du texte du post.
2. Clique sur la zone aux coordonnées renvoyées. Tape la ligne 1. `shift+Enter`. Tape le lien suivi d'une espace : elle déclenche l'aperçu.
3. Fais un zoom sur la zone pour relire : bon post, texte complet, lien entier.
4. `Return` pour publier. Attends 5 secondes.
5. Vérifie avec le second script. S'il ne voit rien, ouvre le post et regarde. Un libellé « Refusé » sous le commentaire, ou sa disparition, déclenche l'arrêt (section 8).
6. Laisse au moins une minute avant le suivant.

```js
const EXTRAIT = 'extrait exact du post';
let f = null; window.scrollTo(0, 0); await new Promise(r => setTimeout(r, 1200));
for (let i = 0; i < 20 && !f; i++) {
  f = [...document.querySelectorAll('div[aria-posinset]')].find(p => p.innerText.includes(EXTRAIT)) || null;
  if (!f) { window.scrollBy(0, 600); await new Promise(r => setTimeout(r, 1000)); }
}
if (!f) { 'introuvable' } else {
  const zones = [...f.querySelectorAll('[contenteditable=true][role=textbox]')];
  const z = zones[zones.length - 1];   // la zone du bas est celle du commentaire principal
  (z || f).scrollIntoView({ block: 'center' }); await new Promise(r => setTimeout(r, 900));
  const r = z ? z.getBoundingClientRect() : null;
  JSON.stringify({ x: r && Math.round(r.left + r.width / 2), y: r && Math.round(r.top + r.height / 2),
    deja: !!f.querySelector('[role=article][aria-label*=Na9ra]'),
    texte: f.innerText.replace(/Facebook/g, '').replace(/\s+/g, ' ').trim().slice(0, 300) })
}
```

```js
const p = [...document.querySelectorAll('div[aria-posinset]')].find(x => x.innerText.includes(EXTRAIT));
p ? [...p.querySelectorAll('div[role=article]')].map(a => a.getAttribute('aria-label') || '').filter(l => /Na9ra/.test(l)).join(' | ')
  : 'post sorti de la page : ouvre-le pour vérifier'
```

Résultat attendu : « Commentaire de Na9ra Nal3ab il y a quelques secondes ». Si `x` est vide, la Page ne peut pas commenter ici : passe, sans utiliser le profil personnel de Mohamed.

## 8. Plafonds et arrêt

- 6 commentaires avec lien par session, 10 par jour, 2 par groupe et par session.
- Les réponses sans lien ne comptent pas dans ces plafonds ; elles restent rares et vraiment utiles.
- Si Mohamed demande « le maximum » : fais la tournée complète de tous les groupes, garde les plafonds et dis pourquoi (un refus est arrivé au 16e commentaire de la soirée du 29 nov. 2026).
- Arrêt pour la journée : « Refusé », commentaire supprimé, message de restriction, vérification d'identité ou captcha. Signale-le à Mohamed avec le groupe et l'heure.

## 9. Rapport et radar

Suis le modèle de clôture de `na9ra-campagne`, section 10. Ajoute le radar : le nombre de demandes non couvertes par matière et par niveau, et la question la plus commentée de la soirée, candidate au « post du soir ».
