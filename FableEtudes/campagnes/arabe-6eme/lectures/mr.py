import subprocess,urllib.parse as u,re
from concurrent.futures import ThreadPoolExecutor as P
h=open('mr.html',encoding='utf8',errors='ignore').read()
L=sorted({u.unquote(x) for x in re.findall(r'(?:href|src)=["\']([^"\']+)["\']',h) if 'arabe' in x and '.pdf' in x})
def f(x):
    n=x.split('\\')[-1]; y=re.search(r'20\d\d',n)[0]
    k='mr-'+y+('' if n.startswith('عربية') else '-off' if 'الرسمي' in n else '-corr')+'.pdf'
    url='https://mourajaa.com/page/'+u.quote(x.replace('\\','/'),safe='/')
    r=subprocess.run(['curl','-sSL','-m','50','-w','%{http_code}','-o',k,url],capture_output=True).stdout.decode()
    if open(k,'rb').read(4)!=b'%PDF':
        url='https://mourajaa.com/page/'+u.quote(x,safe='/'); r=subprocess.run(['curl','-sSL','-m','50','-w','%{http_code}','-o',k,url],capture_output=True).stdout.decode()
    return k,r,url
with P(5) as p:
    for t in p.map(f,L): print(*t)
