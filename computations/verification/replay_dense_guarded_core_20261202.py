"""Finite integer and rational checks only; no quantum asymptotic inference."""
from fractions import Fraction as F
from itertools import product
from math import comb
from functools import reduce

def check(p,msg):
    if not p: raise ValueError(msg)
def pulse_words(m,s):
    def rec(j,ev):
        if j==m:
            if len(ev)>1 and ev[0][0]+m-ev[-1][0]<s:return
            yield tuple(ev);return
        yield from rec(j+1,ev)
        if not ev or j-ev[-1][0]>=s:
            for a in (-1,1):
                ev.append((j,a));yield from rec(j+1,ev);ev.pop()
    yield from rec(0,[])
def count(m,s,h):
    if h==0:return 1
    if h*s>m:return 0
    return (2**h)*m*comb(m-(s-1)*h,h)//(m-(s-1)*h)
check(sum(count(8,3,h) for h in range(9))==65,'count at (8,3)')
cases=0; punctured_cases=0; rolled=0
for m in range(6,23):
    q,p=0,1; arr=[]
    for j in range(m):
        arr.append((q,p)); q,p=3*q+4*p,2*q+3*p
    # S^m = [[p,q],[q/2,p]]
    den=abs((p-1)**2-q*(q//2)); check(den>0,'det')
    for s in range(3,min(7,m+1)):
        hist=[0]*(m+1); dmap={}
        for word in pulse_words(m,s):
            k0=sum(v*arr[j][0] for j,v in word); k1=sum(v*arr[j][1] for j,v in word)
            residue=(((p-1)*k0-q*k1)%den,(-(q//2)*k0+(p-1)*k1)%den)
            check(residue not in dmap,('collision',m,s));dmap[residue]=word
            hist[len(word)]+=1;cases+=1
        check(hist==[count(m,s,h) for h in range(m+1)],'cyclic histogram')
        for (u,v),word in dmap.items():
            rw=tuple(sorted((((j+1)%m,a) for j,a in word)))
            check(dmap[((3*u+4*v)%den,(2*u+3*v)%den)]==rw,'rotation');rolled+=1
            if len(word)>0 and (m%2==1):
                check((m*u%den,m*v%den)!=(0,0),'m-torsion in tested cases');punctured_cases+=1
print('PASS configurations',cases,'rotations',rolled,'odd finite torsion exclusions',punctured_cases)
# Endpoint sewing for normalized full shift two-symbol Markov potentials.
# e^{f(ax)}=P[a,x0] where P column stochastic. Actual periodic closing
# ratio P[last,first]/P[last,tail], independent of the interior.
P=[[F(2,3),F(1,5)],[F(1,3),F(4,5)]]
nsew=0
for m in range(2,14):
    for w in product(range(2),repeat=m):
        path=reduce(lambda a,j:a*P[w[j]][w[(j+1)%m]],range(m),F(1))
        for tail in range(2):
            line=reduce(lambda a,j:a*P[w[j]][w[j+1]],range(m-1),P[w[-1]][tail])
            check(line*P[w[-1]][w[0]]/P[w[-1]][tail]==path,'sewing')
            nsew+=1
print('PASS',nsew,'exact cyclic-to-line Markov weights')
ncore=0
for m in range(10,25):
    q,p=0,1; arr=[]
    for j in range(m):
        arr.append((q,p)); q,p=3*q+4*p,2*q+3*p
    den=abs((p-1)**2-q*(q//2))
    for L0 in range(1,min(7,m//3+1)):
        for s in (2,3):
            guards=list(range(L0+s-1,m-s+1,s))
            if not guards: continue
            fixedq=sum(arr[i][0] for i in guards);fixedp=sum(arr[i][1] for i in guards)
            marks=set();total=F(0);C=F(7,3)
            for w in product((0,-1,1),repeat=L0):
                k0=fixedq+sum(v*arr[j][0] for j,v in enumerate(w))
                k1=fixedp+sum(v*arr[j][1] for j,v in enumerate(w))
                res=(((p-1)*k0-q*k1)%den,(-(q//2)*k0+(p-1)*k1)%den)
                check(res not in marks and res!=(0,0),'dense free-core injectivity')
                marks.add(res); total+=C**sum(abs(v) for v in w); ncore+=1
            check(len(marks)==3**L0 and total==(1+2*C)**L0,'dense mass')
print('PASS',ncore,'dense free-core words, exact variable weights')
