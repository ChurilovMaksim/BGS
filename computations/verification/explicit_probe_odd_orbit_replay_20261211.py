#!/usr/bin/env python3
"""Cyclic winding, primitive powers, native odd sign and independent-phase moments.
All orbit/deck/moment computations are exact; a separately labeled finite dense
bare metaplectic matrix/periodic-orbit comparison is evaluated at 60 digits.
It does not numerically measure the exceptional set or the sequential CLT.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import deque, Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
import mpmath as mp
mp.mp.dps=60

def L(x,y): return 3*x-4*y,-2*x+3*y
def B(x,y): return -3*x*x+8*x*y-6*y*y
def mod1(q): return q-q.numerator//q.denominator
def roots(m):
    a,b,c,d=1,0,0,1
    for j in range(m): a,b,c,d=3*a-4*c,3*b-4*d,-2*a+3*c,-2*b+3*d
    a-=1;d-=1; det=a*d-b*c; D=abs(det)
    basis=((d,-c),(-b,a))
    queue=deque([(0,0)]); seen={(0,0)}
    while queue:
        x,y=queue.popleft()
        for u,v in basis:
            p=((u+x)%D,(v+y)%D)
            if p not in seen: queue.append(p);seen.add(p)
    assert len(seen)==D
    for x,y in seen: assert (a*x+b*y)%D==(c*x+d*y)%D==0
    return D,[(Q(x,D),Q(y,D)) for x,y in seen]

def loop(z,m):
    x,y=z; val=0
    for _ in range(m):
        val+=B(x,y)
        x,y=L(x,y)
    assert (x-z[0]).denominator==(y-z[1]).denominator==1
    return mod1(val-(y-z[1])*z[0])
def orbit(z):
    x,y=z; cyc=[]
    while (x,y) not in cyc:
        cyc.append((x,y));u,v=L(x,y); x,y=mod1(u),mod1(v)
    assert (x,y)==z
    return cyc

def mpQ(q): return mp.mpf(q.numerator)/q.denominator
def e(q): return mp.expj(2*mp.pi*mpQ(mod1(q)))

# Bundle compatibility on nonintegral points for every small integer deck.
for q,p in product([Q(-2,7),Q(1,3),Q(5,9)],repeat=2):
    Qout,_=L(q,p)
    for a,c in product(range(-4,5),repeat=2):
        assert B(q+a,p+c)-B(q,p)==L(a,c)[1]*Qout-c*q+B(a,c)
print("prequantum L/deck identity: 729 exact instances")

counts={}; clocks={}
for m in range(1,6):
    D,Z=roots(m); rem=set(Z); cs=Counter(); ns=Counter()
    while rem:
        z=min(rem); o=orbit(z); d=len(o); assert m%d==0
        primitive=loop(z,d)
        for v in o:
            assert loop(v,d)==primitive and loop(v,m)==mod1(m//d*primitive)
        cs[mod1(m//d*primitive)]+=d
        ns[d]+=1
        rem.difference_update(o)
    variance=Q(sum(n*d*d for d,n in ns.items()),D)
    quartic=2*variance**2-Q(sum(n*d**4 for d,n in ns.items()),D**2)
    assert sum(cs.values())==D and quartic<2*variance**2
    counts[m]=(D,ns,variance,quartic);clocks[m]=cs
assert counts[1][2:]==(Q(1),Q(7,4))
assert counts[2][2]==Q(15,8)
print("exact cyclic powers for all fixed points 1..5:",[counts[m][0] for m in counts])
print("bare weights with Haar orbit phases (not bare trace law), m=1:",counts[1][2:])

worst=mp.mpf(0); cases=0
for N in (3,5,7,9,11,15,21):
    inv8=pow(8,-1,N)
    M=mp.matrix([[e(Q(-inv8*(3*x*x-2*x*y+3*y*y),N))/mp.sqrt(N)
                  for y in range(N)] for x in range(N)])
    A=mp.eye(N)
    for m in range(1,6):
        A=A*M
        actual=sum(A[x,x] for x in range(N))
        D=counts[m][0]
        model=e(Q((3*N-1)*m,8))*sum(n*e(N*i) for i,n in clocks[m].items())/mp.sqrt(D)
        err=abs(actual-model); worst=max(worst,err)
        assert err<mp.mpf("1e-55"),(N,m,actual,model)
        cases+=1
print("native odd bare dense trace vs orbit signs/multiplicities:",cases,"cases, max error",mp.nstr(worst,6))

# Independent combinatorial fourth and mixed second moments. Use exact
# coefficient extraction on unit-torus phases; numerical independence is not assumed.
def lawweights(m, periods):
    return [(i,m//d,d) for i,d in enumerate(periods) if m%d==0]
periods=[1,1,1,1,2,2,3,3,5]
for m in range(1,13):
    weights=lawweights(m,periods); moments=0
    for i,r,a in weights:
        for j,s,b in weights:
            for k,t,c in weights:
                for l,u,d in weights:
                    exponent=Counter()
                    for v,p in ((i,r),(j,s),(k,-t),(l,-u)): exponent[v]+=p
                    if not any(exponent.values()): moments+=a*b*c*d
    assert moments==2*sum(w*w for _,_,w in weights)**2-sum(w**4 for _,_,w in weights)
    for n in range(1,13):
        if n!=m:
            assert all(i!=j or r!=s for i,r,a in weights for j,s,b in lawweights(n,periods))
print("exact fourth moments and cross-clock covariance through clock 12 passed")

# Finite NONZERO probe control. The ordinary Weyl midpoint fold is exact:
# for v=y-x, only l=v (mod N) can occur, and l=v+N changes q by 1/2.
# Fourier sums in the two residue classes modulo 2N are exact inverse DFTs.
# Compare the finite formula at 145 digits with a Bessel/ordinary-Weyl expansion.
mp.mp.dps=145
theta=mp.root(2,5); Rq=mp.sqrt(1+theta**2); Rp=theta**2*Rq
phase=(1-1j*theta)/Rq
def f(u): return mp.exp(mp.cos(2*mp.pi*u)+theta*mp.sin(2*mp.pi*u))
def g(u): return mp.exp(theta**2*mp.cos(2*mp.pi*u)+theta**3*mp.sin(2*mp.pi*u))
t=mp.mpf("1e-101"); maxdelta=mp.mpf(0); minresponse=mp.inf
for N in (3,5,7):
    G=[sum(g(mp.mpf(j)/(2*N))*mp.expj(-mp.pi*j*r/N) for j in range(2*N))/(2*N)
       for r in range(2*N)]
    F=mp.matrix(N);Fb=mp.matrix(N)
    K=118
    I={l:mp.besseli(abs(l),Rp)*phase**l for l in range(-K,K+1)}
    for x,y in product(range(N),repeat=2):
        v=y-x; mid=mp.mpf(x+y)/(2*N)
        F[x,y]=f(mid)*G[v%(2*N)]+f(mid+mp.mpf(1)/2)*G[(v+N)%(2*N)]
        Fb[x,y]=sum( I[l]*f(mp.mpf(2*x+l)/(2*N)) for l in I if (l-v)%N==0 )
    assert mp.norm(F-Fb)<mp.mpf("1e-137") and mp.norm(F-F.H)<mp.mpf("1e-137")
    # rigorous analytic upper bound on the omitted infinite Bessel tail
    # via I_k(x) <= (x/2)^k exp(x^2/4)/k!, two signs, geometric ratio.
    tail_bound=2*mp.exp(Rq+Rp**2/4)*(Rp/2)**(K+1)/mp.factorial(K+1)/(1-Rp/(2*(K+2)))
    assert tail_bound<mp.mpf("1e-170")
    inv8=pow(8,-1,N)
    M=mp.matrix([[e(Q(-inv8*(3*x*x-2*x*y+3*y*y),N))/mp.sqrt(N)
                  for y in range(N)] for x in range(N)])
    V=mp.expm(1j*N*t*F)*M
    lin=1j*N*sum((F*M)[x,x] for x in range(N))
    diff=sum(V[x,x]-M[x,x] for x in range(N))/t
    assert abs(diff-lin)<mp.mpf("1e-37")
    maxdelta=max(maxdelta,abs(diff-lin));minresponse=min(minresponse,abs(lin))
assert minresponse>1
print("nonzero analytic probe t=1e-101: N=3,5,7 exact midpoint-fold vs Bessel numerics and linear trace, max scaled error",mp.nstr(maxdelta,5))

# Relative interpolation: protect the literal native rational family
# {0,1/2} x (1/8)Z/Z, not all period-two points of the native map.
S={(x,y) for x in (0,4) for y in range(8)}
rest=S.copy(); orbitcounts=Counter()
while rest:
    v=min(rest);orb=[]
    while v not in orb:
        orb.append(v);u,w=L(*v);v=(u%8,w%8)
    assert v==orb[0] and set(orb)<=S
    orbitcounts[len(orb)]+=1;rest.difference_update(orb)
assert orbitcounts=={1:4,2:6}
# Arithmetic in Q[sqrt(2)] to check all factors on the 8x8 grid.
cos8=[(Q(1),Q(0)),(Q(0),Q(1,2)),(Q(0),Q(0)),(Q(0),Q(-1,2)),
      (Q(-1),Q(0)),(Q(0),Q(-1,2)),(Q(0),Q(0)),(Q(0),Q(1,2))]
for x,y in product(range(8),repeat=2):
    vanish=[]
    for a,b in S:
        A,B=cos8[(x-a)%8],cos8[(y-b)%8]
        if (2-A[0]-B[0],-A[1]-B[1])==(0,0): vanish.append((a,b))
    assert vanish==([(x,y)] if (x,y) in S else [])
from math import factorial
# sixth-order homogeneous leading polynomial of (2-cos x-cos y)^3,
# certifying that derivatives up to degree five vanish at each marked atom.
series={(0,0):Q(0)}
for t in range(1,4):
    v=Q((-1)**(t+1),factorial(2*t))
    series[2*t,0]=v; series[0,2*t]=v
def truncmul(a,b):
    c=Counter()
    for (i,j),v in a.items():
        for (u,w),z in b.items():
            if i+j+u+w<=6: c[i+u,j+w]+=v*z
    return {k:v for k,v in c.items() if v}
third=truncmul(truncmul(series,series),series)
assert third=={(6,0):Q(1,8),(4,2):Q(3,8),(2,4):Q(3,8),(0,6):Q(1,8)}
print("relative native interpolation: four fixed + six two-cycles, exact zero set on 8x8, and order-six Taylor jet passed")
