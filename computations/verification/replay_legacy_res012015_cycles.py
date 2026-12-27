if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from collections import defaultdict
from itertools import product
import sympy as sp

def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[1]*y[0]+x[0]*y[1])
def conj(x):return (x[0],-x[1])
def neg(x):return (-x[0],-x[1])
def dot(a,b):
    q=(0,0)
    for k,w in a.items():
        q=add(q,mul(conj(w),b.get(k,(0,0))))
    return q

def prime(p):return p>=2 and all(p%i for i in range(2,int(p**.5)+1))
def mat(t,p):
    return lambda x: ((t*x[0]-x[1])%p,x[0])
def labadd(a,b,p):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
def labneg(a,p):return (-a[0]%p,-a[1]%p)
def orbit(a,T):
    d=[a];v=T(a)
    while v!=a:d.append(v);v=T(v)
    return d

def seeds(x,y,p,c):
    w=mul(c,conj(c))
    d={}
    for j,k,sgn in [(x,y,-1),(labneg(x,p),labneg(y,p),-2),(x,labneg(y,p),1),(labneg(x,p),y,1)]:
        d[labadd(j,k,p)] = neg(mul(c,c)) if sgn==-1 else neg(mul(conj(c),conj(c))) if sgn==-2 else w
    assert len(d)==4
    return d

checks=0; cols=0; ranks=0
for p in range(3,24,2):
    if not prime(p): continue
    for t in range(p):
        if (t*t-4)%p==0:continue
        T=mat(t,p);v=(1,0);vs=orbit(v,T);K=len(vs);m=(K-1)//2
        if K<3:continue
        assert all((vs[r][1]%p)!=0 for r in range(1,m+1))
        for c in [(1,0),(0,1),(1,1),(2,1)]:
            B=[]
            for r in range(1,m+1):
                d=seeds(v,vs[r],p,c)
                for j in range(K):
                    B.append(d)
                    d={T(k):w for k,w in d.items()}
            if K%2 or abs(c[0])==abs(c[1]):
                g=4*(c[0]**2+c[1]**2)**2
                for i,x in enumerate(B):
                    for j in range(i+1): assert dot(x,B[j])==(g if i==j else 0,0)
            # Pure phases: exact count distinct seed-orbit profiles and rank via
            # sparse rows. Pure-real/imag coefficients are integral, no floats.
            if K%2==0 and not c[0]*c[1]:
                keys=sorted(set().union(*(b.keys() for b in B)))
                M=sp.MutableSparseMatrix(len(keys),len(B),{(i,j):b[k][0] for i,k in enumerate(keys) for j,b in enumerate(B) if k in b})
                # For pure imaginary c the entries are also real.
                assert M.rank()==K*(K-2)//8
                ranks+=1
            checks+=1;cols+=len(B)
print("cycle blocks",checks,"columns",cols,"exact even-axis rank checks",ranks)
