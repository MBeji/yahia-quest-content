import re,sys,subprocess,urllib.parse as u
def q(x): return u.quote(u.unquote(x),safe=":/?=&()'")
def get(x):
    return subprocess.run(['curl','-sSL','-m','30',q(x)],capture_output=True).stdout.decode('utf8','ignore')
def links(x):
    h=get(x); return sorted({u.unquote(u.urljoin('https://www.devoir.tn/',l)) for l in re.findall(r'href=["\']([^"\']+)["\']',h)})
if __name__=='__main__':
    for x in sys.argv[2:]:
        print('##',x)
        for l in links(x):
            if re.search(sys.argv[1],l): print(l)
