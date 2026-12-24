import glob,os,subprocess
from concurrent.futures import ThreadPoolExecutor as P
os.chdir('/tmp/claude-0/s/307669777979/scratchpad/img')
J=[]
for c in('101612P00','101611P00','501604P00'):
    F=sorted(glob.glob(c+'-*.jpg'))
    for i in range(0,len(F),2):
        a=F[i][-7:-4]; b=F[min(i+1,len(F)-1)][-7:-4]
        J.append(['convert',*F[i:i+2][::-1],'+append','-quality','68',f'2up/{c}-{a}-{b}.jpg'])
with P(os.cpu_count()) as p: list(p.map(subprocess.run,J))
print(len(J))
