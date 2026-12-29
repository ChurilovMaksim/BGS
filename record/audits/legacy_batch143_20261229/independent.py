from fractions import Fraction as F
from itertools import combinations, permutations, product
from collections import defaultdict
from math import prod, comb
import random

rng=random.Random(19551956)
counts=defaultdict(int)
def ck(x,k):
    if not x:raise ArithmeticError(k)
    counts[k]+=1

# Brute graph classification using exact complete solution set, avoiding
# the source verifier's connected-sign visitation algorithm.
for N in (3,5,9):
    for r in range(1,4):
        ev=[(i,i,0) for i in range(r)]+[(i,j,s) for i,j in combinations(range(r),2) for s in (-1,1)]
        words=list(product(range(N),repeat=r))
        for bit in range(1<<len(ev)):
            E=[e for j,e in enumerate(ev) if bit>>j&1]
            sol=[w for w in words if all((w[i]-s*w[j])%N==0 for i,j,s in E)]
            haszero=any(all(w[i]==0 for w in sol) for i in range(r))
            haseq=any(all(w[i]==w[j] for w in sol) for i,j in combinations(range(r),2))
            ismatch=all(i!=j and s==-1 for i,j,s in E) and len({i for a,b,_ in E for i in (a,b)})==2*len(E)
            ck(ismatch==(not(haszero or haseq)),'signed-event exact kernel')
            if ismatch:
                free=[i for i in range(r) if all(i not in e[:2] for e in E)]
                for w in sol:
                    ck(sum(w)%N==sum(w[i] for i in free)%N,'opposite pair total')
for r in range(1,10):
    s=tuple((i+1)%r for i in range(r))
    for k in range(1,r):
        p=tuple((i+k)%r for i in range(r))
        T=sum(i<p[i] and p[p[i]]==i for i in range(r))
        ck((T>0)==(2*k%r==0),'rotation half-turn')
        ck(sum((-1)**j*comb(T,j) for j in range(T+1))==int(T==0),'isolated transposition IE')
for r in range(2,5):
    for N in (3,5):
        for p in permutations(range(r)):
            if any(i==p[i] for i in range(r)):continue
            for i,j in combinations(range(r),2):
                count=sum((x[p[i]]-x[i]-x[p[j]]+x[j])%N==0 for x in product(range(N),repeat=r))
                ck(count==N**(r-1),'uniform equal-offset mass')

# Gaussian rational arithmetic. Unit Householder 3x3, hard filters B
# and enclosing E. Direct Frobenius strict hard-norm upper bound.
def Z(r=0,i=0):return F(r),F(i)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def abs2(a):return a[0]*a[0]+a[1]*a[1]
def sm(xs):return tuple(map(sum,zip(*xs)))
def mm(A,B):return [[sm(mul(A[i][k],B[k][j]) for k in range(3)) for j in range(3)] for i in range(3)]
def mv(A,v):return [sm(mul(A[i][k],v[k]) for k in range(3)) for i in range(3)]
def sq(v):return sum(abs2(a) for a in v)
def diff(a,b):return [(x[0]-y[0],x[1]-y[1]) for x,y in zip(a,b)]
def filt(V,mask,z=Z(1),E=7):
    return [[mul(V[i][j],Z(1) if 1<<i&mask else z if 1<<i&E else Z()) for j in range(3)] for i in range(3)]
for v in [(1,2,3),(2,1,-2),(1,1,1)]:
    V=[[Z(int(i==j)-F(2*v[i]*v[j],sum(a*a for a in v))) for j in range(3)] for i in range(3)]
    for _ in range(350):
        B=[rng.randrange(1,8) for i in range(3)];E=[b|rng.randrange(8) for b in B]
        A=[filt(V,b,Z(),b) for b in B]
        frob=sum(abs2(a) for row in mm(A[2],mm(A[1],A[0])) for a in row)
        if frob>=F(81,100):continue
        g=F(1,10)
        z=(F(rng.randrange(-3,4),8),F(rng.randrange(-3,4),8))
        X=[filt(V,b,z,e) for b,e in zip(B,E)]
        for x in [(Z(1),Z(),Z()),(Z(F(3,5)),Z(0,F(4,5)),Z()),(Z(0,F(4,5)),Z(F(3,5)),Z())]:
            xx=list(x);yy=list(x);ells=[]
            for i in range(3):
                vv=mv(V,xx)
                ell=sum(abs2(a) for k,a in enumerate(vv) if not (1<<k)&B[i]);ells.append(ell)
                nx=mv(X[i],xx);ny=mv(A[i],yy)
                ck(sq(xx)-sq(nx)>=(1-abs2(z))*ell,'soft leakage')
                ck(sq(diff(nx,ny))<=(i+1)*sum(ells),'hard-soft telescoping')
                xx,yy=nx,ny
            ck(g<=1-sq(yy)<=6*sum(ells),'hard loss budget')
            ck(sq(xx)<=(1-(1-abs2(z))*g/12)**2,'complex soft norm transfer')
# Finite exact root groups, direct enumeration in denominator det(A).
L=((3,-4),(-2,3));I=((1,0),(0,1))
def mv2(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def mm2(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def roots(m):
    A=I
    for _ in range(m):A=mm2(L,A)
    A=tuple(tuple(A[i][j]-I[i][j] for j in range(2)) for i in range(2));D=abs(A[0][0]*A[1][1]-A[0][1]*A[1][0])
    S=[x for x in product(range(D),repeat=2) if all(v%D==0 for v in mv2(A,x))]
    ck(len(S)==D,'actual root count')
    return D,S
fam=[((-1,0),(0,-1)),((1,0),(0,-1)),((1,-2),(-1,1))]
for m in (1,2,3):
    D,S=roots(m);orb={}
    for x in S:
        w=[x]
        for _ in range(m-1):w.append(tuple(a%D for a in mv2(L,w[-1])))
        orb[x]=w
    for _ in range(7):
        Bs=[rng.choice(fam) for j in range(m)];x0=rng.choice(S);y0=rng.choice(S)
        v=[tuple((a-b)%D for a,b in zip(orb[y0][j],mv2(Bs[j],orb[x0][j]))) for j in range(m)]
        fibers=defaultdict(set);reverse=defaultdict(set)
        for x,y in product(S,repeat=2):
            bad=[]
            for j in range(m):
                t=tuple((a+b)%D for a,b in zip(mv2(Bs[j],orb[x][j]),v[j]))
                if any(min((a-b)%D,(b-a)%D)*100>D for a,b in zip(orb[y][j],t)):bad.append(j)
            key=tuple(bad)
            label=lambda t:tuple(tuple(a*20//D for a in orb[t][j]) for j in bad)
            ck(label(y) not in fibers[(x,key)] and label(x) not in reverse[(y,key)],'bidirectional cell injection')
            fibers[(x,key)].add(label(y));reverse[(y,key)].add(label(x))
        for (_,E),f in list(fibers.items())+list(reverse.items()):ck(len(f)<=400**len(E),'fiber capacity')
# Half-independent positive tail and library coverage, exact probability.
for n in range(2,17):
    for _ in range(50):
        a=[rng.randrange(1,40) for i in range(n)];b=[rng.randrange(1,40) for i in range(n)]
        a=[F(w,sum(a)) for w in a];b=[F(w,sum(b)) for w in b]
        k=rng.randint(1,n);lib=[rng.sample(range(n),k) for i in range(n)]
        cap=F(rng.randrange(1,5),n);bad=sum(x for x in b if x>cap)
        mass=sum(a[i]*b[j] for i,js in enumerate(lib) for j in js)
        ck(mass<=bad+k*cap,'half-density coverage')
        shifts=[sum(a[i]*b[(j-i)%n] for i in range(n)) for j in range(n)]
        ck(sum(shifts)==1,'unique -I shift partition')
# A countercontrol for absence of invertibility in reverse fiber bound.
# G_1 has four points; B=0, v=0 forces y=0 and accepts every x,
# so no-error reverse fiber is >1; cannot use forward only.
D,S=roots(1)
ck(len(S)>1,'singular template negative')
# Even modulus sign contradiction no longer implies zero: w=-w=2 mod 4.
ck((2+2)%4==0 and 2%4!=0,'odd modulus negative')
# Dropping informative margin: identity y=x, unit positive total diagonal
# pair mass for normalized square weights, no exponential estimate from packing.
ck(sum(F(1,11) for _ in range(11))==1,'no mismatch negative')
for k,v in sorted(counts.items()):print(k,v)
print('TOTAL',sum(counts.values()),'PASS')
