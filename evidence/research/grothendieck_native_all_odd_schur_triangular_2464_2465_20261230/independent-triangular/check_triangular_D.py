import json
from random import Random
from fractions import Fraction
def response(N,p,r,s,m):
    total=0
    def add(clock,R,S,c):
        if R+S<=N and clock==m: return_val=c*R*S
        else: return_val=0
        if R+S<N and clock+N-R-S==m:
            return_val+=c*(N-S)*(N-R)
        return return_val
    total=add(p,r,s,1)
    for m0 in range(1,max(m-p+1,1)):
        for n in range(m0):
            for a,b in ((0,0),(1,0),(0,1),(1,1)):
                total+=add(p+m0,r+n+a,s+n+b,(-1)**(a+b))
    return total
def expected(N,p,r,s,m):
    D=N-r-s
    if D<0:return 0
    if D==0:return r*s*(m>=p)
    return r*s*(m==p)+min(max(m-p,0),D)
cases=0
for N in range(1,10):
    for p in range(N+3):
        for r in range(p+1):
            for s in range(p+1):
                for m in range(2*N+4):
                    if response(N,p,r,s,m)!=expected(N,p,r,s,m):
                        raise RuntimeError((N,p,r,s,m,response(N,p,r,s,m),expected(N,p,r,s,m)))
                    cases+=1
rng=Random(20261230)
for N in (11,13,15,21,25,27,33,35,41,49,81):
    for _ in range(100):
        p=rng.randrange(2*N);r=rng.randrange(p+1);s=rng.randrange(p+1);m=rng.randrange(3*N)
        if response(N,p,r,s,m)!=expected(N,p,r,s,m):
            raise RuntimeError((N,p,r,s,m))
        cases+=1
# Exact doubled half-tent calculus: integrate w over u in [-1,1],
# t=3/2+u/4, dt=du/4. Integral 8*int_0^1(1-u)^2=8/3.
W=8*(1-Fraction(2,2)+Fraction(1,3))
XW=Fraction(3,2)*W
if (W,XW,W-XW)!=(Fraction(8,3),Fraction(4),Fraction(-4,3)):
    raise RuntimeError((W,XW,W-XW))
print(json.dumps({"D_cases": cases,"ratios":[str(W),str(XW),str(W-XW)]},sort_keys=True))
