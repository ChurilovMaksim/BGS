#!/usr/bin/env python3
import json, random
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
rng=random.Random(81371); counts={}
def ck(k,b=True):
    if not b: raise AssertionError(k)
    counts[k]=counts.get(k,0)+1

def subs(xs):
    for mask in range(1<<len(xs)): yield [xs[i] for i in range(len(xs)) if mask>>i&1]
# Direct and marked-subset expansion of overlapping word interactions, mixed with pair goodness.
for k in range(2,6):
    edges=list(combinations(range(k),2)); supports=[tuple(J) for J in combinations(range(k),2)][:min(4,len(edges))] + [(0,), (k-1,)]
    for _ in range(7):
        eta=F(1,8); V=[]
        for S in supports: V.append({w:F(rng.randrange(-4,5),100) for w in product((0,1),repeat=len(S))})
        def v(i,W): return V[i][tuple(W[j] for j in supports[i])]
        def B(i,j,W): return eta*(W[i]==W[j])
        direct=F(0); expanded=F(0)
        for W in product((0,1),repeat=k):
            good=prod(1-B(i,j,W) for i,j in edges)
            direct+=good*prod(1+v(i,W) for i in range(len(V)))/2**k
            expanded+=good*sum(prod(v(i,W) for i in A) for A in subs(list(range(len(V)))))/2**k
            # No division through a possibly zero gate: additive factor expansion.
        ck('overlapping_hyperedge_exact',direct==expanded)
        # Conditional graph leaf cap in opposite directions and tree product.
        for T in ([(i,i+1) for i in range(k-1)],[(0,i) for i in range(1,k)]):
            for I in subs(list(range(len(V)))):
                val=sum(prod(B(i,j,W) for i,j in T)*prod(v(i,W) for i in I) for W in product((0,1),repeat=k))/2**k
                bound=eta**(k-1)*prod(max(abs(y) for y in V[i].values()) for i in I)
                ck('tree_and_overlapping_hyperedge_cap',abs(val)<=bound)
# Adjacent-strip conditional leaf bound: uniform finite stable chart.
for n in (3,5,7,9):
    for q in range(2,6):
        for gap in (0,1):
            # Path, star and cyclic extra-edge constraints; actual transition may overlap all vertices.
            for T in ([(i,i+1) for i in range(q-1)],[(0,i) for i in range(1,q)],[(i,(i+1)%q) for i in range(q)]):
                mass=F(sum(all(abs(s[i]-s[j])<=gap for i,j in T) for s in product(range(n),repeat=q)),n**q)
                cap=F(min(n,2*gap+1),n)**(q-1)
                ck('proper_stable_strip_tree_volume',mass<=cap)
                # Non-independent edge events on a cycle must not be assigned extra eta factors.
                if gap==0 and len(T)==q: ck('adverse_cycle_not_edge_independent',mass>F(1,n)**q)
# Direct finite signed stable-row integration with correlated local endpoint multiplier.
for q in range(2,6):
    n=3; U=list(product(range(n), repeat=q)); S=list(U)
    # Row value alternating sign; each stable row sum magnitude 1/3 at far edge, 1 at coincidence.
    def row(u,v,s): return F(1) if u==v or s==0 or s==1 else F(-1)
    def g(u,v): return abs(sum(row(u,v,s) for s in range(n))/n)
    D=3
    for M in (tuple(),(0,),tuple(range(q))[::2],tuple(range(q))):
        mult={z:F(rng.randrange(-5,6),5) for z in product(range(n),repeat=len(M))}
        norm=max(abs(x) for x in mult.values())
        val=F(0); env=F(0)
        for u in U:
            if max(u)-min(u)==0: continue # forced-edge support
            sval=F(0)
            for s in S: sval+=mult[tuple(s[i] for i in M)]*prod(row(u[i],u[(i+1)%q],s[i]) for i in range(q))
            val+=sval/n**q
            env+=prod(g(u[i],u[(i+1)%q]) for i in range(q))
        ck('signed_marked_row_factor_D',abs(val)<=norm*D**len(M)*env)
# Smooth-polynomial toy radial gate: exact nonnegative telescoping, all anchors in raw initial cluster.
def psi(u):
    if u<=1:return F(1)
    if u>=2:return F(0)
    x=u-1
    return 1-3*x*x+2*x*x*x
for q in range(2,9):
    for _ in range(15):
        U=[F(rng.randrange(1,30),200) for i in range(q-1)]
        total=F(0)
        for t in range(6):
            before=prod(psi(x) for x in U); after=prod(psi(5*x) for x in U)
            P=before-after
            ck('product_radial_pulse_nonnegative',0<=P<=1)
            if P: ck('product_radial_forced_support',max(U)<2 and max(U)>F(1,5))
            total+=P; U=[5*x for x in U]
        ck('product_radial_pulse_telescopes',total==1)
        # Additive localized product expansion with literal zero base gates.
        a=[F(rng.randrange(3),2) for i in range(q)]; b=[F(rng.randrange(-2,3),100) for i in range(q)]; a[0]=0
        expected=prod(x+y for x,y in zip(a,b)); actual=sum(prod(b[j] if j in J else a[j] for j in range(q)) for J in subs(list(range(q))))
        ck('zero_base_gate_additive_expansion',expected==actual)
print(json.dumps({'status':'PASS','counts':counts},sort_keys=True))
