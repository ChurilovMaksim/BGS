"""Exact finite consistency checks; no physical asymptotic or Gibbs input is simulated."""
from itertools import product
from fractions import Fraction


def require(test, label):
    if not test:
        raise ValueError(label)


def plus(a,b): return (a[0]+b[0], a[1]+b[1])
def sub(a,b): return (a[0]-b[0], a[1]-b[1])
def prod_conj(a,b): return (a[0]*b[0]+a[1]*b[1],a[1]*b[0]-a[0]*b[1])
def sq(a): return a[0]*a[0]+a[1]*a[1]
def fwht(f):
    r=list(f)
    h=1
    while h<len(r):
        for i in range(0,len(r),2*h):
            for j in range(i,i+h):
                a,b=r[j],r[j+h]
                r[j],r[j+h]=plus(a,b),sub(a,b)
        h*=2
    return r

groups=labels=0
for m in range(2,9):
    D=1<<m
    step=lambda x: ((x<<1)&(D-1))|(x>>(m-1))
    orbit={}; length={}
    for x in range(D):
        O=[x]; y=step(x)
        while y!=x:
            O.append(y); y=step(y)
        orbit[x]=min(O); length[x]=len(O)
    for pin in range(1,4):
        b=[((pin*orbit[x]+2)%7-3,(pin+orbit[x]*orbit[x])%5-2) if length[x]==m else (0,0) for x in range(D)]
        A=[]; C=[]; P=[]
        for v in range(D):
            a,c,p=(0,0),0,(0,0)
            for x in range(D):
                y=x^v; t=prod_conj(b[y],b[x]); a=plus(a,t)
                if length[x]==m and orbit[x]==orbit[y]:
                    require(t[1]==0 and t[0]>=0,'same orbit has no complex phase')
                    c+=t[0]
                else:
                    p=plus(p,t)
            require(p==sub(a,(c,0)),'exact primitive distinct subtraction')
            A.append(a); C.append(c); P.append(p)
        H2=sum(map(sq,b)); FT=fwht(b); I=[sq(z) for z in FT]; H4=sum(i*i for i in I)
        require(fwht(A)==[(u,0) for u in I], 'correlation transform')
        require(D*sum(map(sq,A))==H4, 'fourth-moment Parseval')
        require(sum(I)==D*H2 and H4<=max(I)*D*H2, 'pointwise Fourier cap to square bound')
        require(sum(C)==m*H2 and max(C)<=H2 and sum(c*c for c in C)<=m*H2*H2, 'cyclic subtraction')
        groups+=1; labels+=D
print('PASS',groups,'finite complex orbit-invariant tables,',labels,'displacement tests')

# Shifted local mass is bounded by the matching zero-shift cell collision.
grids=translations=0
for D in (3,5,7,9):
    rng=range(D)
    for pin in range(1,8):
        p={(i,j):(i*i+j*pin+1)**2%29 for i,j in product(rng,repeat=2)}
        col=sum(x*x for x in p.values()); h1=sum(p.values())
        auto={(a,b):sum(x*p[(i+a)%D,(j+b)%D] for (i,j),x in p.items()) for a,b in product(rng,repeat=2)}
        require(max(auto.values())==col and sum(auto.values())==h1*h1,'grid shifted Cauchy')
        for a,b in product(rng,repeat=2):
            K=[(u,v) for u in (-1,0,1) for v in (-1,0,1) if u*u+v*v<=1]
            total=sum(auto[(a+u)%D,(b+v)%D] for u,v in K)
            require(total<=len(K)*col,'translated five-cell bound')
            translations+=1
        grids+=1
print('PASS',grids,'weighted grids,',translations,'translated collision bounds')

# Exactly solvable positive full-shift fixture for the pressure factor.
blocks=0
for m in range(3,10):
    for weights in ((1,2),(2,3),(3,4)):
        words=list(product(range(2),repeat=m))
        import math
        mass={w:math.prod(weights[j] for j in w) for w in words}
        total=sum(mass.values())
        for n in range(1,m//2+1):
            C={}
            for w,x in mass.items():
                key=w[:n]; C[key]=C.get(key,0)+x
            observed=Fraction(sum(c*c for c in C.values()),total*total)
            wanted=Fraction(sum(v*v for v in weights),sum(weights)**2)**n
            require(observed==wanted,'P(2g)-2P(g) fixture')
            blocks+=1
print('PASS',blocks,'two-replica block collision identities')
