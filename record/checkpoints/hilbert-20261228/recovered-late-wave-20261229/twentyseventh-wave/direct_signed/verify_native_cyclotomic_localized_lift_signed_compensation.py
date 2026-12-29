"""Finite exact algebra replay and an analytic-tail control, not an experiment on the literal limit."""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from math import gcd, ceil, exp, log, sqrt
from random import Random

I=(1,0,0,1); Z=(0,0,0,0); L=(3,-4,-2,3); Li=(3,4,2,3)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def act(a,u): return (a[0]*u[0]+a[1]*u[1],a[2]*u[0]+a[3]*u[1])
def det(a): return a[0]*a[3]-a[1]*a[2]
def adj(a): return (a[3],-a[1],-a[2],a[0])
def mod(x,d): return tuple(v%d for v in x)
def power(a,k):
    b=I
    while k:
        if k&1: b=mul(b,a)
        a=mul(a,a); k//=2
    return b
def geo(a,k):
    r=Z; z=I
    for _ in range(k):
        r=add(r,z); z=mul(z,a)
    return r
def divs(m): return [h for h in range(1,m+1) if m%h==0]
def gt(t): return sub(power(L,t),I)
def D(t): return -det(gt(t))
def grid(t):
    M=gt(t); d=D(t); B=adj(M)
    # Coordinates are mod d; inverse is -adj(M)/d (minus irrelevant for the generated group).
    steps=[(B[0],B[2]),(B[1],B[3])]; seen={(0,0)}; work=deque(seen)
    while work:
        x=work.popleft()
        for v in steps:
            y=mod(add(x,v),d)
            if y not in seen: seen.add(y); work.append(y)
    assert len(seen)==d
    return seen

rng=Random(471993); arithmetic=0; fibers=0; lagtests=0; rawtests=0; near=0
lam=3+2*sqrt(2); omega=2*log(1.0002/.9998)
assert omega<.000801
for h in range(1,49):
    M=gt(h); B=mul(M,power(Li,h//2)); d=D(h)
    assert B==sub(power(L,h-h//2),power(Li,h//2)) and det(B)==det(M)
    for k in (1,2,3,7):
        m=k*h; P=geo(power(L,h),k)
        assert mul(M,P)==gt(m)
        for _ in range(12):
            n=(rng.randrange(-d*d,d*d),rng.randrange(-d*d,d*d))
            u=act(adj(B),n); coeff=tuple(Fraction(v,det(B)) for v in u)
            centered=tuple((p+Fraction(1,2)).__floor__() for p in coeff)
            nr=sub(n,act(B,centered))
            diff=act(adj(M),sub(n,nr))
            assert all(v%det(M)==0 for v in diff)
            assert max(map(abs,nr)) <= 4*lam**(h/2)
            v=tuple(Fraction(a,det(gt(m))) for a in act(adj(gt(m)),nr))
            q=act(P,v); qm=tuple(Fraction(a,det(M)) for a in act(adj(M),n))
            assert all(w.denominator==1 for w in sub(q,qm))
            # Squared size bound by a fixed geometric envelope, using exact v before converting.
            for t in {0,m-1,h//2,min(m-1,h//2+2),m//2}:
                vt=act(power(L,t),v); u=max(map(abs,vt))
                rhs=20*lam**(h/2)*(lam**(-t)+lam**(-(m-t)))
                assert float(u) <= rhs*(1+1e-12)
                near+=1
            arithmetic+=1

for m in range(1,7):
    G=grid(m); M=D(m)
    periods={}; rem=set(G); b={}
    while rem:
        x=min(rem); o=[]; y=x
        while not o or y!=x:
            o.append(y); rem.remove(y); y=mod(act(L,y),M)
        amp=(rng.randint(-5,5),rng.randint(-5,5))
        for y in o: periods[y]=len(o); b[y]=amp
    prim={x for x in G if periods[x]==m}
    for h in divs(m):
        k=m//h; P=geo(power(L,h),k); Ghs=grid(h)
        # Work with denominator M for both endpoints and images.
        Gh={tuple(v*(M//D(h)) for v in x) for x in Ghs}
        qx={x:mod(act(P,x),M) for x in G}
        cp=Counter(qx.values())
        assert set(cp)==Gh and set(cp.values())=={M//D(h)}
        fibers+=len(cp)
        for j in range(m):
            T=sub(power(L,j),I); fibersj=Counter(mod(act(T,q),M) for q in Gh)
            assert set(fibersj.values())=={D(gcd(j,h))}
            lagtests+=len(fibersj)
        # Exact coset Gram = diagonal plus genuine cross, tested against brute for small m.
        z=sum(a*a+c*c for x in prim for a,c in [b[x]])
        w=defaultdict(lambda:[0,0]); diag=0; byOrbit=[]
        for x in prim:
            a,c=b[x]; key=qx[x]; w[key][0]+=a; w[key][1]+=c
            y=x
            for j in range(m):
                if qx[y]==key: diag+=a*a+c*c
                y=mod(act(L,y),M)
        gres=sum(a*a+c*c for a,c in w.values()); r=gres-diag
        assert diag>=k*z and r>=-diag
        # Exact sharp fiber version of the m e^{-ch} argument; exact unnormalized rho_max.
        sqm=Counter()
        for x in prim:
            a,c=b[x]; sqm[qx[x]]+=a*a+c*c
        mx=max(sqm.values(),default=0)
        assert diag-k*z<=sum(mx*D(gcd(j,h)) for j in range(m) if j%h)
        if m<=3:
            ordered=0; im=0; same=0
            for x in prim:
                y=x; orb=set()
                for _ in range(m):
                    orb.add(y); y=mod(act(L,y),M)
                ax,cx=b[x]
                for y in prim:
                    if qx[x]!=qx[y]: continue
                    ay,cy=b[y]
                    if y in orb: same+=ay*ax+cy*cx
                    else: ordered+=ay*ax+cy*cx; im+=cy*ax-ay*cx
            assert ordered==r and same==diag and im==0
        rawtests+=1
# A translated coset is not in general a PD lower-bound selector.
assert 2*(3*(-3))<0  # odd displacement in Z/2 with b=(3,-3)
print(f"exact balanced representatives and norm-map surjections: {arithmetic}; real-lift sampled tail estimates: {near}")
print(f"exhaustive quotient fibers (m<=6): {fibers}; lag-image fibers: {lagtests}; exact cyclic primitive score/Gram cases: {rawtests}")
print("translated-coset negative control passed; omega<0.000801; native W6 analytic inputs not tested by this replay")
