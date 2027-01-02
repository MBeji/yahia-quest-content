"""Table de routage des sujets d'histoire-géographie 2020-2026 → HG-ROUTAGE.md. h1,h2,g1,g2 = sujets dans l'ordre imprimé de chaque partie."""
import collections,glob,os
R={'lettres':{'2020-principale':'05 14 41 26','2021-principale':'06 11 33 41','2021-controle':'07 05 23 36','2022-principale':'14 01 20 39','2022-controle':'08 13 36 24',
'2023-principale':'06 02 21 40','2023-controle':'07 03 23 30','2024-principale':'13 07 31 24','2024-controle':'15 09 21 26','2025-principale':'06 13 33 41','2025-controle':'09 07 33 24',
'2026-principale':'14 05 41 24','2026-controle':'09 06 32 20'},
'eco':{'2020-principale':'14 02 41 22','2021-principale':'14 01 32 20','2022-principale':'11 15 20 32','2022-controle':'07 09 37 41','2023-principale':'14 05 21 27','2023-controle':'06 01 23 26',
'2024-principale':'11 08 23 27','2024-controle':'16 09 27 39','2025-principale':'14 05 40 34','2025-controle':'09 06 32 21','2026-principale':'04 15 34 20','2026-controle':'07 11 39 24'}}
LOTS={'A':'01 02 03 04 05 09','B':'06 07 08','C':'11 13 14 15 16','D':'20 21 22 23 24','E':'26 27 30 31 39 40 41','F':'32 33 34 36 37'}
c=collections.defaultdict(list)
for s,d in R.items():
    for k,v in d.items():
        for p,ch in zip(('h1','h2','g1','g2'),v.split()): c[ch].append((k[:4],0 if 'prin' in k else 1,s,p,k))
o=['# Routage des sujets d\'histoire-géographie 2020-2026, Lettres et Économie-gestion (100 missions)','','`h1` = premier sujet imprimé de la partie histoire, `g2` = deuxième de la partie géographie. Numéros (`NN` = `displayOrder`) réservés à partir de 20 ; les sessions 2009-2019 prendront 05 à 19.','','| Lot | Chapitre | Missions |','| --- | --- | --- |']
for L,chs in LOTS.items():
    for ch in chs.split():
        n=os.path.basename(glob.glob(f'content/histoire-geo-bac/{ch}-*')[0]); ms=sorted(c.pop(ch))
        o.append(f'| {L} | `{n}` | '+' ; '.join(f'{s} {k} {p} → n° {20+i}' for i,(_,_,s,p,k) in enumerate(ms))+' |')
assert not c,c
open('FableEtudes/campagnes/bac-lettres-2020-2026/HG-ROUTAGE.md','w').write('\n'.join(o)+'\n')
