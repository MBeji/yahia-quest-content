import pymupdf,zlib,sys
d=pymupdf.open('/root/.cache/yqa-manuels/207422P00.pdf')
def go(x,start,tag):
    r=d.xref_stream_raw(x); n=len(r)
    big=int.from_bytes(r,'little')
    good=set(range(32,127))|{9,10,13}
    pos=start*8-2000; k=0
    shifts=[]
    for s in range(8):
        shifts.append((int.from_bytes(r,'little')>>s).to_bytes(n,'little'))
    dic=open(f'c{159 if x==687 else 162}-{x}.txt','rb').read()[-32768:]
    b=pos
    while b<n*8-200:
        buf=shifts[b%8]
        if (buf[b//8]>>1)&3!=2: b+=1; continue   # blocs dynamiques
        o=zlib.decompressobj(-15,zdict=dic)
        out=b''
        try:
            out=o.decompress(buf[b//8:b//8+3000],4000)
        except zlib.error: b+=1; continue
        if len(out)>1500 and sum(c in good for c in out)/len(out)>.97:
            # decode as far as possible
            o=zlib.decompressobj(-15,zdict=dic); out=b''; i=b//8
            err=None
            while i<n:
                try: out+=o.decompress(buf[i:i+64])
                except zlib.error as e: err=e;break
                i+=64
            print(tag,'sync bit',b,'byte',b//8,'->',i,'out',len(out),err,flush=True)
            open(f'r{tag}-{k}.txt','wb').write(out);k+=1
            if i>=n: break
            b=i*8-1000 if i*8-1000>b else b+1
        else: b+=1
go(687,92370,'159'); go(710,666715,'162')
