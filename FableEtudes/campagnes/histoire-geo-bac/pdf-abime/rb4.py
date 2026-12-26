exec(open('rb.py').read().split("d=pymupdf.open")[0])
b=open('r159-0.txt','rb').read().split(b'\r')
rows=[];f='F7'
for i in range(1052,1420):
    l=b[i]
    m=re.match(rb'/F(\d+)',l)
    if m: n=m.group(1); f='F'+(n.decode() if n in(b'4',b'7',b'8',b'9',b'10',b'11',b'13') else n.decode()[:2] if n[:2] in(b'10',b'11',b'13') else n.decode()[:1])
    m=re.match(rb'\[?(\(.*\)).*T[jJ]$',l,re.S)
    if m:
        s=m.group(1)
        rows.append((i,f,s,b[i-3:i]))
def esc(t): return t
half=(len(rows)+1)//2
for part in range(3):
    s=b'0 0 0 1 k 0 Tc 0 Tw\r'
    R=rows[part*36:(part+1)*36]
    for k,(i,ft,t,_) in enumerate(R):
        y=750-k*20
        s+=b'BT /F11 1 Tf 9 0 0 9 20 %d Tm (%d)Tj ET\r'%(y,i)
        s+=b'BT /%s 1 Tf 15 0 0 15 90 %d Tm %s Tj ET\r'%(ft.encode(),y,t)
    d=pymupdf.open('/root/.cache/yqa-manuels/207422P00.pdf')
    d.update_stream(687,s); d[158].get_pixmap(dpi=130).save(f'rows{part}.png')
for r in rows: print(r[0],r[1],r[3])
