#!/usr/bin/env python3
"""Independent exact modular inverses, log/coset tables and original four-variable count."""
import argparse,re
from collections import Counter
from itertools import product
from pathlib import Path
N=53
def req(ok,msg):
    if not ok:raise RuntimeError(msg)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('lean',type=Path);a=ap.parse_args();s=a.lean.read_text()
    H={pow(10,k,N) for k in range(13)}
    C=range(2,N);pairs=list(product(C,repeat=2));inv=[0]+[pow(x,-1,N) for x in range(1,N)]
    exp={pow(2,k,N):k for k in range(52)}
    req(len(exp)==52,'primitive')
    log=[53]+[exp[x] for x in range(1,N)]
    lm=re.search(r'private def logOf .*?\(\[([\d,]+)\]\s*:\s*List Nat\)',s)
    req(lm is not None and list(map(int,lm[1].split(',')))==log,'exact Lean exponent table')
    hm=re.search(r'private theorem H_exact : H = \[([\d,]+)\]',s)
    req(hm is not None and list(map(int,hm[1].split(',')))==[pow(10,k,N) for k in range(13)],'exact Lean H table')
    cls=lambda x:log[x]%4
    req(all((pow(2,e,N) in H)==(e%4==0) for e in range(104)),'104 exponent guards')
    req(all(((x*y)%N in H)==((cls(x)+cls(y))%4==0) for x in range(1,N) for y in range(1,N)),'multiplicative cosets')
    def key(x,y):return (x*inv[y]%N,(x-1)*inv[y-1]%N)
    def recover(u,v):
        y=(1-v)*inv[(u-v)%N]%N
        return (u*y%N,y)
    off=[p for p in pairs if p[0]!=p[1]]
    c=Counter(key(*p) for p in pairs)
    req(c[(1,1)]==51 and len(c)==2551 and set(c.values())=={1,51},'key multiplicities')
    req(all(recover(*key(*p))==p for p in off) and set(key(*p) for p in off)==set(off),'key inverse and image')
    class_count=Counter(cls(x) for x in C)
    req([class_count[i] for i in range(4)]==[12,13,13,13],'class counts')
    good=lambda x,y:(x*y)%N in H
    sets={x:{y for y in C if good(x,y)} for x in range(1,N)}
    size=lambda c:12 if c==0 else 13
    req(all(len(sets[x])==size(cls(x)) for x in sets),'s formula')
    req(all(len(sets[x]&sets[y])==(size(cls(x)) if cls(x)==cls(y) else 0)
            for x in sets for y in sets),'t formula')
    g=lambda i,j:(51 if i==j==0 else 0)+size(i)*size(j)-(size(i) if i==j else 0)
    G=sum(class_count[i]*class_count[j]*g(i,j) for i,j in product(range(4),repeat=2))
    D=sum(class_count[i]*g(i,i) for i in range(4))
    req(G==422826 and D==8280 and G-D==414546 and g(0,0)==183,'compressed 16 class arithmetic')
    compressed=G-D+51*g(0,0)
    distribution=sum(a*b for (u,v),a in c.items() for (w,z),b in c.items() if good(u,w) and good(v,z))
    direct=0
    for x,y in pairs:
        for a,b in pairs:
            t1=x*a*inv[y*b%N]%N
            if t1 in H and (x-1)*(a-1)*inv[(y-1)*(b-1)%N]%N in H:direct+=1
    req(direct==distribution==compressed==423879,'exact original count')
    print('PASS 52 positive logs, 104 exponent guards, 51 diagonal +2550 offdiag keys; class counts 12/13/13/13; grid 422826, diagonal 8280, offdiag 414546, diagonal-key cost 183; original 6765201 pair scan=distribution=16-class sum=423879')
if __name__=='__main__':main()
