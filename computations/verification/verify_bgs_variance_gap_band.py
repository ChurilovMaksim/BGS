"""Exact finite window-count identities and floating canonical-band checks."""
import cmath
import math
from fractions import Fraction as F

checks=[0,0]
def ck(value, label, typ=0):
    if not value:
        raise ArithmeticError(label)
    checks[typ]+=1

def w(t):
    return 16*max(0, 1-4*abs(t-F(3,2)))**2

def offsets(X):
    n=len(X); xx=X+tuple(x+n for x in X)
    return [xx[j+l]-X[j] for j in range(n) for l in range(1,n)]

def varpair(n, Dx, s):
    return s-s*s+sum((max(0,s-d)+max(0,s-n+d) for d in Dx), F(0))/n

def varorigin(n, X, s):
    if not 0<s<n:
        return F(0)
    edges=sorted({F(0), F(n), *X, *((x-s)%n for x in X)})
    total=F(0); mean=F(0)
    for a,b in zip(edges,edges[1:]):
        t=(a+b)/2
        c=sum((x-t)%n < s for x in X)
        mean += (b-a)*c/n
        total += (b-a)*c*c/n
    ck(mean==s,"exact origin mean")
    return total-s*s

def varclock(s):
    a=s%1
    return a*(1-a)

for n in range(2,33):
    mns=[(m,w(F(m,n))) for m in range(n,2*n) if w(F(m,n))>0]
    ck(sum(W for _,W in mns)/n <= F(8,3)+F(16,n),"unimodal sample upper")
    sets=[
        tuple(F(j)+ F((j*j+3*j)%7,13) for j in range(n)),
        tuple(F(2*(j//2)) for j in range(n)),
        tuple(F(0) for _ in range(n)),
        tuple(F(j) for j in range(n))]
    for X in sets:
        D=offsets(X)
        xs=X+tuple(x+n for x in X)
        for l in range(1,n):
            ck(sum(xs[j+l]-X[j] for j in range(n))==n*l,"ordered gap mean")
        for f in (F(0),F(1,7),F(1),F(3,2),F(n,2),F(n)-F(1,7),F(n)):
            ck(varpair(n,D,f)==varorigin(n,X,f),"half-open window with ties")
            ck(varpair(n,D,f)>=varclock(f),"minimum integer variance")
        edges=sorted({F(l) for l in range(n+1)} | set(D) | {n-u for u in D})
        vf=[varpair(n,D,s)-varclock(s) for s in edges]
        pI=sum((b-a)*(p+q)/2 for (a,p),(b,q) in zip(zip(edges,vf),zip(edges[1:],vf[1:])))
        ck(pI==sum((d-l)**2 for l in range(1,n)
                   for d in (xs[j+l]-X[j] for j in range(n)))/n,
           "rational integrated count variance")
        def G(t, derivative=False):
            tf=float(t)
            if derivative:
                return sum(-float(W)*(2*math.pi*m/n)*math.sin(2*math.pi*m*tf/n)
                           for m,W in mns)/n
            return sum(float(W)*math.cos(2*math.pi*m*tf/n) for m,W in mns)/n
        si=0.
        for (a,p),(b,q) in zip(zip(edges,vf),zip(edges[1:],vf[1:])):
            u=float((q-p)/(b-a))
            si+=float(q)*G(b,True)-float(p)*G(a,True)-u*(G(b)-G(a))
        V=sum(float(W)*abs(sum(cmath.exp(2j*math.pi*m*float(y)/n) for y in X))**2/n**2
              for m,W in mns)
        ck(abs(V-si/2)<1e-9,"signed angular variance Poisson",1)
        gapA=sum(sum(((xs[j+l]-X[j]-l)/l)**2 for j in range(n))/n
                 for l in range(1,n//2+1))
        ar=[float(y-j) for j,y in enumerate(X)]
        ka=lambda r: sum((2-2*math.cos(2*math.pi*r*l/n))/l**2
                         for l in range(1,n//2+1))
        da=lambda r: abs(sum(y*cmath.exp(-2j*math.pi*r*j/n)
                             for j,y in enumerate(ar)))**2/n**2
        ck(abs(float(gapA)-sum(ka(r)*da(r) for r in range(1,n)))<1e-9,
           "index quantile norm",1)
        for r in range(1,n):
            t=min(r,n-r)/n
            ck(4*t<=ka(r)+1e-12 and ka(r)<=(4*math.pi**2+8)*t,
               "index quantile norm comparisons",1)
        ck(V<=576*math.pi**2*float(gapA)+1e-9,"anchored variance upper comparison",1)
        ck(V<=18*math.pi**2*float(varpair(n,D,F(1)))+1e-9,
           "single-window upper comparison",1)

for j in range(201):
    t=F(5,4)+F(j,400)
    tf=float(t)
    ck(float(w(t)*t*t)/math.sin(math.pi*tf)**2<=36+1e-12,
       "window multiplier maximum",1)

print(f"{checks[0]} exact rational checks; {checks[1]} floating checks")
