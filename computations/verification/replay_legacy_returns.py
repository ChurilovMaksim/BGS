"""Independent exact arithmetic audit, not analytic limit or Lean proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from itertools import product, combinations
from math import gcd, comb
from collections import Counter
from fractions import Fraction

def pell(k):
    a,b=1,0
    for _ in range(k): a,b=a+2*b,a+b
    return a,b

def sigpell(d):
    return (1 if d>=0 else -1)*pell(2*abs(d))[1]

def comp(x,y,N):
    a,b,p=x;c,d,r=y
    return ( (a+c)%N,(b+d)%N,(p+r+(a*d-b*c)*pow(2,-1,N))%N)

def direct_phase(word,N):
    # Evaluate genuine modular-centered operator product at basis x=0,
    # scanning right-to-left. Each Weyl operator sends e_x to e_(x+b).
    x=p=0
    for a,b in reversed(word):
        p=(p+a*(x+b*pow(2,-1,N)))%N
        x=(x+b)%N
    return x,p

phase_tests=0
for K in (3,5,7,11,13,17,19,23,31,61,127,257):
    N,F=pell(K); h=(3+2*pow(F,-1,N))%N
    assert N*N-2*F*F==-1 and pow(h,K,N)==1
    for d in range(-(K//2),K//2+1):
        assert (-F*(pow(h,d,N)-pow(h,-d,N))+2*sigpell(d))%N==0
        if d: assert gcd(pow(h,d,N)-1,N)==1
    for a in (1,2,3,7):
        if gcd(a,N)>1: continue
        q=-F*a*a
        # Three chord shapes: crossing, nested, disjoint; both orbit directions.
        for e,f,sign1,sign2,direction in product(range(min(K,7)),range(min(K,7)),(-1,1),(-1,1),(-1,1)):
            v=(sign1*q*pow(h,-direction*e,N),sign1*pow(h,direction*e,N))
            w=(sign2*q*pow(h,-direction*f,N),sign2*pow(h,direction*f,N))
            vn=tuple(-x for x in v); wn=tuple(-x for x in w)
            d=(f-e+K//2)%K-K//2
            for word,pred in (([v,w,vn,wn],-2*direction*a*a*sign1*sign2*sigpell(d)),([v,w,wn,vn],0),([v,vn,w,wn],0)):
                assert direct_phase(word,N)==(0,pred%N)
                phase_tests+=1
print('exact Weyl basis-action phase tests',phase_tests)
# Odd parity trace evaluated by solving fixed points over composite modulus.
trace_tests=0
for K in (3,5,7):
    N,F=pell(K); h=(3+2*pow(F,-1,N))%N
    for a,b,g in product(range(min(N,11)),range(min(N,11)),[pow(h,j,N) for j in range(K)]):
        for parity in (1,-1):
            gp=parity*g%N
            residues=[a*(x-b*pow(2,-1,N))%N for x in range(N) if x==(gp*x+b)%N]
            # Trace of W(a,b) S_(parity*g); for nontrivial dilation fixed point unique.
            if gp!=1:
                assert len(residues)==1 and residues[0]==a*b*(1+gp)*pow(2*(1-gp),-1,N)%N
            elif b: assert residues==[]
            elif a: assert len(residues)==N and len(set(residues))>1
            else: assert residues==[0]*N
            trace_tests+=1
print('exact fixed-point trace tests',trace_tests)
# Count noncrossing types by stack closing, independent of crossing edges.
def noncross(types):
    stack=[]
    for r in range(max((s for _,s in types),default=-1)+1):
        for i,(u,v) in enumerate(types):
            if r==u: stack.append(i)
            if r==v:
                if not stack or stack.pop()!=i: return False
    return not stack
nt=0
for m in range(1,6):
    C=list(combinations(range(m),2))
    for ell in range(6):
        got=sum(noncross(t) for t in product(C,repeat=ell))
        exp=1 if ell==0 else m**(ell-1)*comb(m,ell+1) if ell<m else 0
        assert got==exp,(m,ell,got,exp)
        nt+=len(C)**ell
print('exact endpoint type lists',nt)
# Grid formulas for integral geometry, strict continuum boundaries irrelevant.
triangle=clique=0
for n in range(3,25):
    for d in range((n-1)//2+1):
        dist=lambda x,y:min((x-y)%n,(y-x)%n)
        got=sum(dist(x,y)<=d for x,y in product(range(-d,d+1),repeat=2))
        s=max(0,3*d-n+1)
        assert got==3*d*d+3*d+1+s*(s+1)
        triangle+=1
        if 3*d<n and n<=13:
            for ell in range(1,5):
                got=sum(all(dist(x,y)<=d for x,y in combinations(t,2)) for t in product(range(n),repeat=ell))
                assert got==n*((d+1)**ell-d**ell)
                clique+=1
print('exact triangle grid cases',triangle,'clique grid cases',clique)
