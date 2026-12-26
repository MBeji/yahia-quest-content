exec(open('rb.py').read().split("d=pymupdf.open")[0])
from collections import Counter
b=open('r207-0.txt','rb').read().split(b'\r')
print(Counter((l.split() or [b''])[-1][:12] for l in b[11500:]).most_common(30))
print([ (i,l) for i,l in enumerate(b) if i>11500 and l.split() and l.split()[-1] in(b'k',b'K',b'gs',b'cm',b'Do',b'rg',b'g',b'q',b'Q',b'n')][:60])
i0=next(i for i in range(9000,len(b)) if all(ok(l) for l in b[i:i+300])); print(i0,b[i0:i0+12])
d=pymupdf.open('/root/.cache/yqa-manuels/207422P00.pdf')
s=b'q\r0 0 0 1 k 0 0 0 1 K .3 w\r'+b'\r'.join(l for l in b[i0:] if l.strip() not in(b'W',b'W*') and ok(l))+b'\rQ'
d.update_stream(970,s); d[206].get_pixmap(dpi=110).save('t207.png')
a=open('c207-970.txt','rb').read().split(b'\r')[:-1]
s2=b'q\r'+b'\r'.join(l for l in a if ok(l))+b'\rn\rQ\r'+s
d.update_stream(970,s2); d[206].get_pixmap(dpi=230).save('t207hd.png')
from PIL import Image
im=Image.open('t207hd.png'); w,h=im.size
im.crop((int(w*.1),int(h*.07),int(w*.9),int(h*.47))).save('m1.png'); im.crop((int(w*.1),int(h*.38),int(w*.9),int(h*.76))).save('m2.png')
bt=[i for i,l in enumerate(b) if l==b'BT']; print(bt,b[bt[0]:bt[0]+14])
print([ (i,l) for i,l in enumerate(b) if b'Tj' in l or b'TJ' in l])
