exec(open('rb.py').read().split("d=pymupdf.open")[0])
for x,p,r in((687,159,[(1052,1420),(13371,13461)]),(710,162,[(16797,16946)])):
    d=pymupdf.open('/root/.cache/yqa-manuels/207422P00.pdf')
    b=open(f'r{p}-0.txt','rb').read().split(b'\r')
    s=b'\r'.join(b'q\r0 0 0 1 k\r'+b'\r'.join(b[u:v])+b'\rQ' for u,v in r)
    d.update_stream(x,s); pg=d[p-1]
    pg.get_pixmap(dpi=200).save(f'fix{p}T.png')
