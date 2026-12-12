#!/usr/bin/env python3
"""Exact seed, path, residue tests plus clearly separated floating sine-weight guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools as it, math, json, random
from collections import Counter
def mv(T,v): return (T[0]*v[0]+T[1]*v[1],T[2]*v[0]+T[3]*v[1])
def d(v,w): return v[0]*w[1]-v[1]*w[0]
def q(T,v): return d(v,mv(T,v))
def add(v,n,N): return ((v[0]+n[0])%N,(v[1]+n[1])%N)
def center(j,N): return (j+(N//2))%N-N//2
def torus(T):
    a,b,c,e=T; return a*e-b*c
def gen():
    out={}; count=neg=qs=0; hist=Counter()
    for T in it.product(range(-14,15),repeat=4):
        if torus(T)!=1 or abs(T[0]+T[3])<=2: continue
        count+=1; neg+=T[0]+T[3]<0
        for n in ((0,1),(1,0),(-2,3),(3,5),(21,-4)):
            x=n; vq=q(T,n); assert vq
            for _ in range(10):
                assert q(T,x)==vq; assert x!=(-n[0],-n[1]); x=mv(T,x); qs+=1
        for k in (1,2,4,6,9):
            for p in range(1,1000):
                s=((1,0),(p,1),(p+k,1),(p+k+1,1))
                if len({q(T,n) for n in s})==4: break
            else: assert False
            hist[p]+=1
    return dict(entry_bound=14,all_SL2_hyperbolic=count,negative_trace=neg,integer_quadratic_orbit_checks=qs,basis_certificates=sum(hist.values()),smallest_witness_shear_histogram=dict(hist))
def route():
    rng=random.Random(274304521)
    rct=arcs=longrad=nears=wrapped=longedges=0; minratio=1.; routekind=Counter()
    Ns=(3,5,9,15,21,31,43,61,97,131,191,257)
    for N in Ns:
        Sine=[abs(math.sin(math.pi*j/N)) for j in range(N)]
        s=lambda j:Sine[j%N]
        H=lambda v:max(s(v[0]),s(v[1]))
        def root(v):
            out=[]; x,y=v
            if y==0: assert x!=0; out+=[(0,1)]; y=1
            X=center(1-x,N); out+=[(1 if X>=0 else -1,0)]*abs(X)
            Y=center(1-y,N); out+=[(0,1 if Y>=0 else -1)]*abs(Y)
            return out
        for k in (1,2,4,6,9):
            verts=list(it.product(range(N),repeat=2)) if N<=61 else [(rng.randrange(N),rng.randrange(N)) for _ in range(3900)]
            for v in verts:
                x,y=v; h=H(v)
                if h<4*math.pi/N: continue
                for target in ((1,0),(0,1)):
                    if target==(1,0):
                        if s(y)>=h/(4*(k+1)): path=[target]; kind='direct-h'
                        else: path=[(k+1,1),(-k,-1)]; kind='bent-h'
                    else:
                        if s(x)>=h/(4*(k+1)): path=[target]; kind='direct-v'
                        else:
                            j=max([k,k+1],key=lambda j:s(j*y-x)); path=[(j,1)]+[(-1,0)]*j; kind='bent-v'
                    rct+=1; routekind[kind]+=1
                    w=v
                    for n in path:
                        r=s(d(n,w))/h; arcs+=1; minratio=min(minratio,r)
                        assert r+1e-12>=1/(4*(k+1)),(N,k,v,n)
                        wrapped+=int(not 0<=w[0]+n[0]<N or not 0<=w[1]+n[1]<N)
                        w=add(w,n,N)
                    assert w==add(v,target,N)
            for _ in range(1900):
                v=(rng.randrange(N),rng.randrange(N))
                if rng.randrange(3)==0: n=(rng.randrange(-2,3),rng.randrange(-2,3))
                else: n=(rng.randrange(-27,28),rng.randrange(-27,28))
                target=add(v,n,N); L=1+abs(n[0])+abs(n[1])
                if d(n,v)%N==0: continue
                assert v!=(0,0) and target!=(0,0)
                if H(v)>=(6*math.pi)*L/N:
                    word=[((1 if n[0]>=0 else -1),0)]*abs(n[0])+[(0,(1 if n[1]>=0 else -1))]*abs(n[1])
                    w=v
                    for a in word:
                        assert H(w)+1e-12>=H(v)/2 and H(add(w,a,N))+1e-12>=H(v)/2
                        w=add(w,a,N)
                    assert w==target; longrad+=1
                else:
                    word=root(v)+[(-x,-y) for x,y in reversed(root(target))]
                    assert len(word)<=45*L
                    w=v
                    for a in word:
                        assert d(a,w)%N!=0
                        longedges+=1; w=add(w,a,N)
                    assert w==target; nears+=1
    return dict(odd_dimensions=Ns,all_routings=rct,all_weighted_arcs=arcs,path_cases=dict(routekind),crossed_modular_seams=wrapped,smallest_observed_sine_weight_ratio=minratio,long_step_outer_cases=longrad,long_step_inner_cases=nears,exact_positive_inner_route_edges=longedges)
def main():
    report={'integer_orbits':gen(),'routing':route(),'interpretation':'Exact integer orbit splitting and modular endpoint/nondegeneracy assertions, double precision for sine-weight controls; not an asymptotic proof.'}
    print(json.dumps(report,indent=2,sort_keys=True))
if __name__=='__main__':main()
