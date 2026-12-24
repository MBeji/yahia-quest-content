import re,sys,subprocess,urllib.parse as u
from concurrent.futures import ThreadPoolExecutor as P
pat=sys.argv[1]
def f(x):
    x=u.quote(u.unquote(x),safe=":/?=&()'#+")
    r=subprocess.run(['curl','-sSL','-m','30','-w','\n@@%{http_code}',x],capture_output=True)
    h=r.stdout.decode('utf8','ignore'); c=h[-3:]
    L=sorted({u.unquote(u.urljoin(x,m)) for m in re.findall(r'(?:href|src|data-url)=["\']([^"\']+)["\']',h)})
    return u.unquote(x),c,[l for l in L if re.search(pat,l)]
with P(8) as p:
    for x,c,L in p.map(f,sys.argv[2:]):
        print('##',c,x); print('\n'.join(l[:230] for l in L[:45]))
