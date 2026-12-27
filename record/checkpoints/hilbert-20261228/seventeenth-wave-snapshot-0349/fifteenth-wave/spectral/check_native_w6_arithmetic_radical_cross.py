if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from fractions import Fraction as F
from math import gcd,lcm
from itertools import product
from collections import Counter
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

L=((3,-4),(-2,3))
Id=((1,0),(0,1))
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mp(A,m):
    C=Id
    while m:
        if m&1:C=mm(C,A)
        A=mm(A,A);m//=2
    return C
def mv(A,x): return (A[0][0]*x[0]+A[0][1]*x[1],A[1][0]*x[0]+A[1][1]*x[1])
def sub(A,B): return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def det(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def tor(x): return tuple(y%1 for y in x)
def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def diff(x,y): return tuple(a-b for a,b in zip(x,y))
def sigma(x,y): return x[1]*y[0]-x[0]*y[1]
def zint(x): return all(F(t).denominator==1 for t in x)
def root_group(m):
    G=mp(L,m);D=sub(G,Id); d=det(D)
    H=hermite_normal_form(sp.Matrix(D));h0,h1=int(H[0,0]),int(H[1,1])
    assert h0*h1==abs(d)
    R=[]
    for i,j in product(range(h0),range(h1)):
        R.append(tor((F(D[1][1]*i-D[0][1]*j,d),F(-D[1][0]*i+D[0][0]*j,d))))
    assert len(set(R))==abs(d) and all(zint(mv(D,x)) for x in R)
    return G,D,R

def phase(N,G,n):
    # Direct independent bare translated metaplectic Fresnel formula (8.2)-(8.3),
    # including R_{-n} parity, modulo one; common Gaussian scalar suppressed.
    a,b=G[0];c,d=G[1];DD=a+d-2
    u,v=-n[0],-n[1]
    ell=F(u*(1-d),b)+v
    c0=F(d*u*u,2*b)-F(v*u,2)
    return (N*(c0-F(b,2*DD)*ell**2)+F(n[0]*n[1],2))%1

def period(L,x):
    y=tor(mv(L,x)); d=1
    while y!=x:y=tor(mv(L,y));d+=1
    return d

def cyclo_intensity(phases):
    q=lcm(*(x.denominator for x in phases))
    hist=Counter(int(p*q)%q for p in phases)
    z=sp.Symbol('z'); cyc=sp.Poly(sp.cyclotomic_poly(q,z),z,domain=sp.ZZ)
    A=sp.Poly.from_dict({(k,):c for k,c in hist.items()},z,domain=sp.ZZ).rem(cyc)
    B=sp.Poly.from_dict({((-k)%q,):c for k,c in hist.items()},z,domain=sp.ZZ).rem(cyc)
    C=(A*B).rem(cyc)
    assert C.degree()<=0
    return int(C.nth(0))

def radical_generators(K):
    todo=set(K); known={(F(0),F(0))}; gen=[]
    while known!=todo:
        v=next(iter(todo-known)); gen.append(v)
        ext=set(known); shift=v
        while shift not in known:
            ext.update(tor(plus(x,shift)) for x in known)
            shift=tor(plus(shift,v))
        known=ext
    assert len(gen)<=2 or len(K)<=16  # low-order samples may choose redundant order
    return gen

phase_checks=0; parity_checks=0; cyclic_checks=0; count_checks=0; exact_intensities=0; hist_checks=0
for m in range(1,6):
    G,D,roots=root_group(m); nmap={x:tuple(map(int,mv(D,x))) for x in roots}; d=len(roots)
    periods={x:period(L,x) for x in roots}
    assert all(m%j==0 for j in periods.values())
    for N in ((3,5,9,41) if m<5 else (41,)):
        K=[x for x in roots if zint(tuple(N*y for y in x))]
        # independent brute grid count, as N≤41 here
        brute=sum(all(t%N==0 for t in mv(D,(i,j))) for i,j in product(range(N),repeat=2))
        assert brute==len(K)
        phases={x:phase(N,G,nmap[x]) for x in roots}
        gens=K if len(K)<=16 else radical_generators(K)
        for x in roots:
            y=tor(mv(L,x)); assert phases[x]==phases[y]; cyclic_checks+=1
            n=nmap[x]
            for v in gens:
                w=mv(D,v); assert all(F(t).denominator==1 and int(t)%2==0 for t in w)
                w=tuple(map(int,w))
                parity=N*(2*sigma(v,n)+sigma(w,n)+sigma(v,w))
                assert parity.denominator==1 and int(parity)%2==0
                assert (n[0]*n[1]-(n[0]+w[0])*(n[1]+w[1]))%2==0
                assert phase(N,G,tuple(map(int,plus(n,w))))==phases[x]
                assert phases[tor(plus(x,v))]==phases[x]
                phase_checks+=1;parity_checks+=1
        # Independently recompute the full coherent bare squared sum in the
        # cyclotomic quotient; denominator D_m restored only at the end.
        assert cyclo_intensity(list(phases.values()))==d*len(K)
        exact_intensities+=1
        geo=sum(periods.values()); geok=0; distinct_same_rad=0
        Kset=set(K)
        for x in roots:
            y=x
            for j in range(periods[x]):
                v=tor(diff(y,x))
                if v in Kset:
                    geok+=1
                    if j:distinct_same_rad+=1
                y=tor(mv(L,y))
        assert geok==d+distinct_same_rad and geo>=geok
        # Independently count the fixed-group fibers for each lag and verify
        # the exact kernel and pair-count upper from the proof.
        for j in range(1,m):
            DJ=sub(mp(L,j),Id)
            counts=Counter(tor(mv(DJ,x)) for x in roots)
            dg=abs(det(sub(mp(L,gcd(j,m)),Id)))
            assert set(counts.values())=={dg}
            assert sum(counts[v] for v in Kset)<=len(K)*dg
            count_checks+=1
        # Reconstruct the direct retained signed sum by grouping ordered
        # same-orbit and radical masks; for small periods enumerate actual pairs.
        if d<=1152:
            dat=Counter()
            # Use explicit orbits, not just period count, for mask testing.
            orbit_rep={}
            for x in roots:
                if x in orbit_rep:continue
                y=x; orbit=[x]
                for _ in range(periods[x]-1): y=tor(mv(L,y));orbit.append(y)
                rep=min(orbit)
                for q in orbit:orbit_rep[q]=rep
            for x in roots:
                for y in roots:
                    if orbit_rep[x]!=orbit_rep[y] and tor(diff(y,x)) not in Kset:
                        dat[(phases[y]-phases[x])%1]+=1
            if dat:
                q=lcm(*(a.denominator for a in dat))
                z=sp.Symbol('z'); cyc=sp.Poly(sp.cyclotomic_poly(q,z),z,domain=sp.ZZ)
                P=sp.Poly.from_dict({(int(p*q),):c for p,c in dat.items()},z,domain=sp.ZZ).rem(cyc)
                assert P.degree()<=0 and int(P.nth(0))==-(geo-geok)
            else: assert geo==geok
            hist_checks+=1

# Separate integer Smith-invariant calculation across growing native tower
# and canonical clock representatives, no quadratic Weyl trace formula used.
tower_checks=0
for n in range(1,7):
    N=41**n; T=5*N//41
    for m in {1,2,5,10,T,2*T,12*T,13*T,5*N//4,7*N//4}:
        # only need matrix modulo N to determine Smith gcds of kernel size
        G=Id;A=L;h=m
        while h:
            if h&1:G=tuple(tuple(v%N for v in row) for row in mm(G,A))
            A=tuple(tuple(v%N for v in row) for row in mm(A,A));h//=2
        D=sub(G,Id)
        SN=smith_normal_form(sp.Matrix(D),domain=sp.ZZ)
        rad=gcd(N,abs(int(SN[0,0])))*gcd(N,abs(int(SN[1,1])))
        r=0
        if m%5==0:
            z=m//5;r=1
            while z%41==0:z//=41;r+=1
            r=min(r,n)
        assert rad==41**(2*r)
        tower_checks+=1
print('exact Gaussian action shift / Weyl parity / cyclic phase checks:',phase_checks,parity_checks,cyclic_checks)
print('exact cyclotomic full bare intensities / direct retained signed pair sums:',exact_intensities,hist_checks)
print('exact lag-fiber counts / modular Smith tower clocks:',count_checks,tower_checks)
print('PASS: finite bare sector algebra only; no numerical evaluation of fixed tau at Heisenberg scale.')
