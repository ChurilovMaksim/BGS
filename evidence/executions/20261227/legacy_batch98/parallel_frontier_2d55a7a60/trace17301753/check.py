if not __debug__:
    raise RuntimeError('Verification requires assertions; run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import re
n=0
def ck(test):
    global n
    if not test: raise RuntimeError(f'check {n}')
    n+=1
p=41
# Exact native weighted differential coefficients and signed raw response carriers.
T=((3,2),(4,3))
def tv(v): return (3*v[0]+2*v[1],4*v[0]+3*v[1])
R={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
gv={}
for k,l in product(range(-9,10), range(-1,2)):
    t=R.get(k,0)
    a,b=(2000*(abs(k)==7)+100*t-400*(k==0),5*(R.get(k+1,0)-R.get(k-1,0))) if l==0 else (-3*((-1)**(k%2))*t,-4*l*((-1)**(k%2))*t)
    if a or b: gv[(k,l)]=(a,b)
ck(len(gv)==32)
h={v:a*a+b*b for v,(a,b) in gv.items()}
for u in gv:
    v=tv(u)
    if v in gv:
        h[v]+=2*sum(x*y for x,y in zip(gv[v],gv[u]))
ck(min(h.values())>0 and sum(h.values())==6603188)
ck(all((a+29*b)%41 and (a-29*b)%41 for a,b in h))
E=[1,2,71,72,97,98,127,128]
ck(len({s*j%41 for s in (-1,1) for j in E})==16)
pairs=[(j,k,j*k%41) for j,k in product(E,(31,13,28,10))]
for item in ((72,31,18),(98,31,4),(127,31,1),(97,31,14)):
    ck([x for x in pairs if x[2]==item[2]]==[item])
for lev in (1,2,3):
    N=p**lev
    for g in range(1,p):
        for eps,eta in product((-1,1), repeat=2):
            coeff=[6*(1-eps)*eta,100*eps,3*eta,-50,6*eps*eta,900*eps,3*eta,-50]
            arr={s*j*g%N:s*c for j,c in zip(E,coeff) if c for s in (-1,1)}
            ck(max(abs(v) for v in arr.values())==900 and len(arr)<=16)
# Direct finite source jet table, cross-multiplication not source replay copy.
src=Path('src/mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md').read_text()
piece=src.split('The packed vectors in branch order')[1].split('Test \\(A_i-A_j')[0]
rows=[tuple(map(int,s.split(','))) for s in re.findall(r'\(([0-9]+,[0-9]+,[0-9]+,[0-9]+,[0-9]+)\)',piece)]
unpack=[tuple(y for x in row for y in (x%p,x//p)) for row in rows]
W=tuple((a-b)%p for a,b in zip(unpack[16],unpack[22]))
for i,j in combinations(range(41),2):
    V=tuple((a-b)%p for a,b in zip(unpack[i],unpack[j]))
    parallel=any(V) and all((W[0]*b-V[0]*a)%p==0 for a,b in zip(W,V))
    ck(parallel==((i,j)==(16,22)))
for lev in range(2,40):
    e=40*p**(lev-1)
    for k,l in product(range(1,lev),repeat=2):
        a=p**k+10;b=p**l+11
        ck(0<a<e and 0<b<e and a!=b)
# Distinct edge difference is a root iff same positive or same negative endpoint.
for N in (4,5,6,7):
    edges=[(i,j) for i in range(N) for j in range(N) if i!=j]
    for (i,j),(k,l) in combinations(edges,2):
        v=[int(a==i)-int(a==j)-int(a==k)+int(a==l) for a in range(N)]
        root=sorted(v)==[-1]+[0]*(N-2)+[1]
        ck(root==(i==k or j==l))
# Casimir lower bound integer balanced highest weights.
for N in range(2,9):
    for v in product(range(-2,3),repeat=N):
        if v!=tuple(sorted(v,reverse=True)) or sum(v) or not any(v): continue
        c=sum(x*(x+N+1-2*i) for i,x in enumerate(v,1))
        ck(c>=2*N)
# First-upward factorization on small exact symmetric group paths.
def length(x):
    n0=len(x); seen=set(); C=0
    for i in range(n0):
        if i in seen:continue
        C+=1
        while i not in seen:
            seen.add(i);i=x[i]
    return n0-C
def solid(x):
    m=len(x)
    for j in range(m-1):
        yield tuple(m-1 if a==j else j if a==m-1 else a for a in x)
@lru_cache(None)
def counts(x,k):
    m=len(x)
    if k<0:return 0
    if not m:return int(k==0)
    ret=counts(x[:-1],k) if x[-1]==m-1 else 0
    if k:ret+=sum(counts(y,k-1) for y in solid(x))
    return ret
@lru_cache(None)
def prefix(x):
    if not x:return Counter()
    l=length(x); r=Counter()
    if x[-1]==len(x)-1:r.update(prefix(x[:-1]))
    for y in solid(x):
        if length(y)>l:r[y]+=1
        else:r.update(prefix(y))
    return r
for m in range(2,6):
    for x in permutations(range(m)):
        k=length(x); pg=[counts(x,k+2*g) for g in range(6)]
        for g in range(1,6):
            ck(pg[g]==sum(a*counts(y,length(y)+2*(g-1)) for y,a in prefix(x).items()))
            ck(pg[g]>=pg[0])
# Exact adaptive exponent inequalities in powers of N, log factors from strict gaps.
for gamma,u in product((F(i,200) for i in range(1,12)),(F(i,100) for i in range(1,50))):
    if u+8*gamma>=F(1,2):continue
    H=F(1,2)+4*gamma; U=1-u-4*gamma; L=(H+U)/2
    ck(H<L<U<1)
    ck(2*gamma-L/5<0 and 2*gamma+F(1,2)-L<0)
    ck(8*gamma+1-2*L<0 and 8*gamma-L<0)
    ck(u-1+4*gamma+L<0)
print(f'{n} independent exact guards passed')
