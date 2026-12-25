#!/usr/bin/env python3
"""Assemble la fiche programme/bac-lettres/arabe.md depuis parts/ et chapitres.tsv. À lancer de la racine du dépôt."""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "../../../content/programmes-officiels/programme/bac-lettres/arabe.md")
rows = [l.rstrip("\n").split("\t") for l in open(D + "/chapitres.tsv", encoding="utf-8")]
tab = "\n".join(f"| {int(n)} | `{s}` | {t} | {tm} | {pg} |" for n, s, t, tm, pg in rows)
r7 = open(D + "/R7-BILAN.md", encoding="utf-8").read().strip() if os.path.exists(D + "/R7-BILAN.md") else "Relecture R-7 à faire."
statut = "validee-r7" if os.path.exists(D + "/R7-BILAN.md") else "complete"
tete = f"""# العربية / Arabe — 4ème année secondaire, section Lettres (شعبة الآداب) · programme officiel CNP

> **Sources** : manuel élève du CNP « كتاب النصوص لتلاميذ السنة الرابعة آداب », tome 1 « الأدب القديم »
> (`201421P00`, 376 p.) et tome 2 « الأدب الحديث » (`201422P00`, 351 p.). Page PDF = page imprimée.
> **Pas de guide de l'enseignant au corpus** : le programme est ici celui que le manuel met en œuvre.
> **Transcrit le** : 2026-12-25. **Statut** : `{statut}`, profondeur de génération.
> **Sujet** : `arabic-bac-lettres` ; `gradeSlug` : `bac-lettres` ; langue constatée : **arabe**.
> **Anciens examens** : 22 sessions, 2009-2019, transcrites dans `examens-nationaux/bac-lettres/arabe/` ;
> rattachement aux chapitres dans `FableEtudes/campagnes/arabe-bac-lettres/ROUTAGE-EXAMENS.md`.
> Le tronc commun des cinq autres sections (`201403`) est une autre fiche.

## 0. Méthode de lecture

- Lecture intégrale par la couche texte. Les polices AXt des deux tomes ne donnent rien aux outils ordinaires : un
  décodeur de glyphes a été écrit (`FableEtudes/campagnes/arabe-bac-lettres/decode.py`), puis contrôlé à l'image.
  Toutes les pages de vers cités, les tableaux, schémas et ورقات منهجيّة ont été regardés à l'image, plus au moins une
  page sur dix du reste.
- `[sic]` : faute du manuel, à ne pas reprendre ; `[?]` : lecture douteuse, à ne pas interroger ; `(déduit)` : élément
  de réponse que le texte lui-même établit.
- Auteurs anciens : vers entiers, prose essentielle verbatim. Auteurs modernes (المسعدي، محفوظ، الحكيم، ونّوس, critiques) :
  résumé et citations courtes. Tout ce qui est entre guillemets dans un cours vient d'ici, avec sa page.
- Un élève étudie **un** des deux romans et **une** des deux pièces (« أحد الأثرين ») ; الجاحظ et التوحيدي
  s'étudient « بالتداول » (§ 1.4). Tous les chapitres sont écrits ; l'élève suit ceux de sa classe.

"""
chap = f"""
## 2. Chapitrage

Vingt chapitres de contenu, un ou deux par auteur ou œuvre, dans l'ordre du manuel.

| N° | Slug | Titre | Tome | Pages |
|---|---|---|---|---|
{tab}

Hors chapitres : t1 p.1-2, 375-376 et t2 p.1-2, 345-351 (titre, crédits, فهارس) ; المقدّمة des deux tomes est au § 1.

"""
corps, cadre = [], ""
for n, s, *_ in rows:
    f = f"{D}/parts/C{n}.md"
    if not os.path.exists(f):
        sys.exit("manque " + f)
    t = open(f, encoding="utf-8").read().strip()
    i = re.search(rf"^## C0?{int(n)}\b.*", t, re.M)
    if not i:
        sys.exit("titre de chapitre introuvable : " + f)
    if t[: i.start()].strip():
        cadre += t[: i.start()].strip() + "\n"
    t = re.sub(r"^## C0?(\d+) \S+ 0?(\d+)", r"## C\1 Chapitre \2", t[i.start():], count=1)
    if s not in t.split("\n", 1)[0]:
        sys.exit("slug absent du titre : " + f)
    corps.append(t)
open(OUT, "w", encoding="utf-8").write(tete + cadre + chap + "\n\n".join(corps) + "\n\n## R-7 — relecture indépendante\n\n" + r7 + "\n")
print("fiche écrite :", os.path.getsize(OUT), "octets")
