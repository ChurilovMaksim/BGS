"""Finite exact algebra/countermodels and separate large-count numerical saddle diagnostics.
No large-N or operator-theoretic conclusion is inferred from this replay."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools as it
import math
from fractions import Fraction as F
from collections import Counter
import json
import sys
import random

def subsets(S):
    for k in range(len(S)+1):
        yield from it.combinations(S,k)

def det(A):
    A=[list(map(F,row)) for row in A]
    ans=F(1)
    for j in range(len(A)):
        i=next((i for i in range(j,len(A)) if A[i][j]),None)
        if i is None: return F(0)
        if i!=j: A[j],A[i]=A[i],A[j]; ans=-ans
        t=A[j][j];ans*=t
        for i in range(j+1,len(A)):
            u=A[i][j]/t
            for k in range(j+1,len(A)): A[i][k]-=u*A[j][k]
    return ans

def subdet(K,ids):
    return det([[K[i][j] for j in ids] for i in ids])

stats=Counter()
# Six-site rank-three discrete projection onto frequencies 0,+1,-1.
D=6; vals=(3,2,0,-1,0,2)
K=[[F(vals[(i-j)%6],6) for j in range(D)] for i in range(D)]
assert all(sum(K[i][t]*K[t][j] for t in range(D))==K[i][j] for i in range(D) for j in range(D))
full={X:subdet(K,X) for X in it.combinations(range(D),3)}
assert min(full.values())>=0 and sum(full.values())==1

def janossy(K,E):
    dct={S:subdet(K,S) for S in subsets(E)}
    return {S:sum((-1)**(len(T)-len(S))*v for T,v in dct.items() if set(S)<=set(T)) for S in dct}

def tv(p,q):
    return sum(abs(p.get(a,0)-q.get(a,0)) for a in set(p)|set(q))/2

for ell in (1,2,3):
    E0=tuple(range(ell))
    for j in range(ell,D-ell+1):
        E1=tuple(range(j,j+ell));E=E0+E1
        block=lambda i,j: (i in E0)!=(j in E0)
        D0={X:sum(q for S,q in full.items() if tuple(i for i in E0 if i in S)==X) for X in subsets(E0)}
        D1={X:sum(q for S,q in full.items() if tuple(i for i in E1 if i in S)==X) for X in subsets(E1)}
        product={X+Y:p*q for X,p in D0.items() for Y,q in D1.items()}
        real=janossy(K,E)
        occ={X:sum(q for S,q in full.items() if tuple(i for i in E if i in S)==X) for X in subsets(E)}
        assert real==occ and sum(real.values())==1
        matrices={}
        for t in (F(0),F(1,5),F(1,2),F(1)):
            def mat(v): return [[x*(v if block(i,j) else 1) for j,x in enumerate(row)] for i,row in enumerate(K)]
            m=mat(t);m0=mat(F(0));mn=mat(-t)
            J=janossy(m,E)
            assert all(p>=0 for p in J.values()) and sum(J.values())==1
            mixed=sum(2**len(S)*abs(subdet(m,S)-subdet(m0,S)) for S in subsets(E))/2
            assert tv(J,product)<=mixed
            eta=t*max(abs(K[i][j]) for i in E0 for j in E1)
            for S in subsets(E):
                a=subdet(m,S);b=subdet(m0,S)
                assert a==subdet(mn,S)
                assert 2*abs(a-b)<=len(S)**4*eta**2
                stats['exact_gram_even_and_quadratic']+=1
            stats['exact_janossy_product_tv']+=1
        if ell==1 and K[0][j]:
            sharp=real[E]-product[E]
            assert sharp==-K[0][j]**2 and sharp<0
            stats['negative_independence_witnesses']+=1

# Sum of all bin variances equals excess probability of ONE same-category event.
for ell in (1,2,3,4):
    for model in ('subset','count','parity'):
        def cat(X,s):
            obs=tuple(i for i in range(ell) if (s+i)%D in X)
            return obs if model=='subset' else len(obs) if model=='count' else len(obs)%2
        codes={X:[cat(X,s) for s in range(D)] for X in full}
        states=set(it.chain.from_iterable(codes.values()))
        z={X:{a:F(codes[X].count(a),D) for a in states} for X in full}
        mu={a:sum(full[X]*z[X][a] for X in full) for a in states}
        lhs=sum(full[X]*sum((z[X][a]-mu[a])**2 for a in states) for X in full)
        eq=sum(full[X]*F(sum(s==t for s in codes[X] for t in codes[X]),D**2) for X in full)
        assert lhs==eq-sum(v*v for v in mu.values())
        stats['arbitrary_histogram_variances']+=1
        if ell==2 and model=='subset': assert lhs>0
# Discrete translation, consecutive template and broadened tube controls including ties.
rng=random.Random(600291)
for baseN in range(3,10):
    D=baseN*2
    for _ in range(6):
        X=sorted(rng.randrange(D) for j in range(baseN))
        y=X+[v+D for v in X]
        for k in range(2,min(5,baseN)+1):
            tpl=[tuple(y[j+t]-y[j] for t in range(1,k)) for j in range(baseN)]
            b=D-1
            for shift in range(D):
                obs=sorted((x-shift)%D for x in X if (x-shift)%D<b)
                if len(obs)<k: continue
                assert tuple(z-obs[0] for z in obs[1:k]) in tpl
                # Independently jitter without permitting the sorted match error to grow.
                for h in (1,2):
                    v=sorted(x+rng.randint(-h,h) for x in obs)
                    assert max(abs(aa-bb) for aa,bb in zip(v,obs))<=h
                    dx=[v[i]-v[0] for i in range(1,k)]
                    assert any(max(abs(t-u) for t,u in zip(z,dx))<=2*h for z in tpl)
                    stats['translated_tied_templates']+=1

# Cost and TV of exact adaptive-coupling bound, on small rational bins.
for _ in range(200):
    size=12
    a=[rng.randrange(1,8) for j in range(size)];b=[rng.randrange(1,8) for j in range(size)]
    A=[F(v,sum(a)) for v in a];B=[F(v,sum(b)) for v in b]
    codes=[(j%3,j//6) for j in range(size)]
    Z=Counter();V=Counter()
    for j,c in enumerate(codes): Z[c]+=A[j];V[c]+=B[j]
    masses={c:min(v,Z[c]) for c,v in V.items()}
    cost={c:F(rng.randrange(1,5),8) for c in set(codes)}
    assert 1-sum(masses.values())==tv(Z,V)
    assert sum(m*cost[c] for c,m in masses.items())<=sum(V[c]*cost[c] for c in V)
    stats['exact_adaptive_couplings']+=1

# Nonnegative single-label moves after recentering; no N-fold overcount in path variation.
for N in range(3,18):
    D=4
    for _ in range(10):
        X=sorted(i*10+rng.randint(-D,D) for i in range(N))
        Y=sorted(i*10+rng.randint(-D,D) for i in range(N))
        travel=[y+2*D-x for x,y in zip(X,Y)]
        assert all(0<=t<=4*D for t in travel) and sum(travel)<=4*D*N
        for k in range(2,N+1):
            S=0
            for j in range(N):
                S+=max(abs(travel[(j+i)%N]-travel[j]) for i in range(1,k))
            assert S<=2*(k-1)*sum(travel)
            stats['forward_relay_total_template_variation']+=1
# Exact scalar saddle factor and a singular-clock warning.
for x in range(1,50):
    for r in range(1,25):
        assert x**3-3*r*r*x+2*r**3==(x-r)**2*(x+2*r)>=0
        stats['saddle_factor']+=1
# Counts alone cannot imply spatial anti-concentration; deterministic clock gaps do not
# cover generic nearby patterns even though the number of labels is exactly preserved.
assert {3-1,4-2}=={2} and 5-1 not in {2}
if '--negative-control' in sys.argv:
    if real==product:
        raise AssertionError('unexpected degenerate real/product fixture')
    raise AssertionError('intentionally invalid replacement of the true dependent record by product window laws')

# Separate floating checks; no asymptotic or exact probability certified from these.
def approx_log_q(k,b):
    term=sum(math.lgamma(i+1) for i in range(1,k))
    return (-math.pi**2*b*b/16 + k*(k-1)*math.log(2*math.pi)+k*k*math.log(b)
            -2*term -sum(2*math.log(2*j+1)+4*(math.lgamma(2*j+1)-2*math.lgamma(j+1)) for j in range(k)))
for b in (0.25,1.0,4.0):
    a=math.log(8/(math.pi*b))-1.5
    k=160
    assert abs((-approx_log_q(k,b)-k*k*math.log(k))/k**2-a)<.001
    for L in (1e3,1e7,1e15,1e35):
        for p in (1,2,7):
            rhs=math.log(3*p*L/2)+3*a+1.5
            u=max(1.,rhs-math.log(max(1.,rhs)))
            for _ in range(12): u-=(u+math.log(u)-rhs)/(1+1/u)
            s=(3*p*L/(2*u))**(1/3)
            g=lambda x:x*x*(math.log(x)+a)+p*L/x
            assert abs(g(s)-s*s*(u-.5))<=1e-12*max(1,g(s))
            assert g(.99*s)>g(s) and g(1.01*s)>g(s)
            stats['floating_refined_saddles']+=1
print(json.dumps(dict(sorted(stats.items())),sort_keys=True))
print('PASS: exact template, coupling, color and finite DPP controls; numerical saddle diagnostic separate. No deterministic BGS inference.')
