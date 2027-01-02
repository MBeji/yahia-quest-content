"""Table de routage des sujets d'histoire-géographie 2009-2019 → HG-ROUTAGE-2009-2019.md. h1,h2,g1,g2 = sujets dans l'ordre imprimé de chaque partie.
Numéros : 2015-2019 à partir de 12, 2009-2014 à partir de 05 (2020-2026 occupent 20 et plus)."""
import collections, glob, os
R = {'lettres': {
 '2009-principale': '02 07 33 21', '2010-principale': '09 07 30 41', '2011-principale': '01 08 20 32', '2011-controle': '06 05 31 19', '2012-principale': '11 07 33 39',
 '2012-controle': '07 13 27 20', '2013-principale': '05 15 24 35', '2013-controle': '01 14 26 21', '2014-principale': '12 04 37 23', '2014-controle': '10 07 27 19',
 '2015-principale': '06 03 24 43', '2015-controle': '09 14 40 26', '2016-principale': '02 14 39 27', '2016-controle': '15 09 28 20', '2017-principale': '07 03 21 32',
 '2017-controle': '06 04 34 43', '2018-principale': '08 01 39 19', '2018-controle': '07 13 23 33', '2019-principale': '06 09 20 42', '2019-controle': '14 05 26 40'},
'eco': {
 '2009-principale': '14 02 32 20', '2010-principale': '14 09 30 41', '2011-principale': '05 14 41 29', '2011-controle': '09 07 22 34', '2012-principale': '07 01 35 42',
 '2012-controle': '14 09 40 28', '2013-principale': '08 09 26 40', '2013-controle': '06 11 23 20', '2014-principale': '06 05 39 27', '2014-controle': '09 14 21 32',
 '2015-principale': '08 09 28 41', '2015-controle': '07 11 43 22', '2016-principale': '07 02 27 39', '2017-principale': '09 06 33 23', '2017-controle': '08 11 33 24',
 '2018-principale': '11 14 33 44', '2018-controle': '14 01 35 23', '2019-principale': '11 07 20 41', '2019-controle': '06 05 42 30'}}
LOTS = {'G': '01 02 03 04 05 09', 'H': '06 07 08', 'I': '10 11 12 13 14 15 16', 'J': '19 20 21 22 23 24', 'K': '26 27 28 29 30 31 32 33 34 35 36 37', 'L': '39 40 41 42 43 44'}
c = collections.defaultdict(list)
for s, d in R.items():
    for k, v in d.items():
        for p, ch in zip(('h1', 'h2', 'g1', 'g2'), v.split()): c[ch].append((k[:4], 0 if 'prin' in k else 1, s, p, k))
o = ["# Routage des sujets d'histoire-géographie 2009-2019, Lettres et Économie-gestion", '', 'Même lecture que `HG-ROUTAGE.md`. Numéros : 2015-2019 dès 12, 2009-2014 dès 05.', '', '| Lot | Chapitre | Missions |', '| --- | --- | --- |']
for L, chs in LOTS.items():
    for ch in chs.split():
        n = os.path.basename(glob.glob(f'content/histoire-geo-bac/{ch}-*')[0]); ms = sorted(c.pop(ch, [])); a = b = 0; t = []
        for (an, _, s, p, k) in ms:
            if an >= '2015': nn = 12 + a; a += 1
            else: nn = 5 + b; b += 1
            t.append(f'{s} {k} {p} → n° {nn:02d}')
        assert a <= 8 and b <= 7, (ch, a, b)
        if t: o.append(f'| {L} | `{n}` | ' + ' ; '.join(t) + ' |')
    o[-1] += ''
assert not c, c
open('FableEtudes/campagnes/bac-lettres-2020-2026/HG-ROUTAGE-2009-2019.md', 'w').write('\n'.join(o) + '\n')
