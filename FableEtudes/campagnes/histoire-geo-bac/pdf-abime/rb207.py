exec(open('rb.py').read().split("d=pymupdf.open")[0])
x,p=970,207
d=pymupdf.open('/root/.cache/yqa-manuels/207422P00.pdf')
a=open('c207-970.txt','rb').read().split(b'\r')[:-1]; b=open('r207-0.txt','rb').read().split(b'\r')
fl=[ok(l) for l in b]
print(len(a),len(b),fl.count(False),[500-sum(fl[i:i+500]) for i in range(0,len(b),500)])
print([ (i,l) for i,l in enumerate(b) if not fl[i]][:15])
print(sum(l.strip()==b'q' for l in b),sum(l.strip()==b'Q' for l in b), sum(l.strip() in(b'W',b'W*') for l in b), len([1 for l in b if l==b'BT']))
a=[l for l in a if ok(l)]
q=[l for l in b if ok(l) and l.strip() not in(b'q',b'Q',b'W',b'W*')]
s=b'q\r'+b'\r'.join(a)+b'\rn\rQ\rq\r'+b'\r'.join(q)+b'\rQ'
d.update_stream(x,s); pg=d[206]
pg.get_pixmap(dpi=110).save('fix207.png'); pg.get_pixmap(dpi=260).save('fix207-hd.png'); print(pg.get_text()[:3000])
