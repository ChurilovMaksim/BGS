#!/usr/bin/env python3
"""Finite chronological, geometry and Poisson-control replay; deliberately not an asymptotic proof."""
if not __debug__: raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
import math,json,numpy as np
from collections import Counter
from fractions import Fraction

def need(ok,why):
    if not ok: raise ValueError(why)
def go():
    con=Counter();dirs=[(1,0),(0,1),(1,1),(2,1),(-1,2),(4,3)];rng=np.random.default_rng(411)
    for N in [3,5,7,9,15,21,25,33,41]:
        x=np.array(list(product(range(N),repeat=2))); v=np.array(dirs);F=(v@x.T)%N
        for i,k in enumerate(dirs):
            c=np.bincount(F[i],minlength=N);need(np.all(c==N),'primitive line cardinality');con['full_modular_lines']+=N
            for j in range(i):
                d=abs(k[0]*dirs[j][1]-k[1]*dirs[j][0]);C=np.bincount(F[i]*N+F[j],minlength=N*N)
                need(max(C)<=d and set(C).issubset({0,math.gcd(N,d)}),'crossing Smith upper');con['true_intersections']+=N*N
        for u,w in product(range(-31,32),repeat=2):
            if u==w==0:continue
            # Compare squared modulus, no radians/rounding.
            q=u*u+w*w;need(sum(64*c*c>=q for c in [u,w,u-w])>=2,'two independent literal anchors');con['anchor_transversality']+=1
    for n in (3,5):
        for k in dirs:
            h1,h2=(1,0),(0,1)
            if k in ((1,0),(0,1)):h1,h2=(1,1),k
            # Distinct anchors force finite common annihilator, independent of moving line choice.
            L=list(product(range(n),repeat=2));Z=[p for p in L if not any((p[0]*h[0]+p[1]*h[1])%n for h in (h1,h2))]
            need(len(Z)==1,'native two-anchor annular saturation');con['finite_annihilators']+=1
    # Build true actual U3 at 120 digits in adjacent frozen verifier (literal) and a declared finite-strength stress fixture.
    from verify_native_closed_history_sparse_date import actual
    import mpmath as mp
    mp.mp.dps=120
    for tau in [mp.mpf('1e-80'),mp.mpf('.157')]:
        Q,_=actual(3,tau);T=abs(Q)**2;d=len(T);labs=np.array(list(product(range(3),repeat=2))[1:]);m=5;wgt=np.exp(-np.linspace(.1,1.3,m)); tilted=[]
        for j in range(m):
            A=(labs@dirs[j])%3==j%3;tilted.append(np.where(A,wgt[j],1.))
        Z=np.trace(np.linalg.matrix_power(T,m));ev=0.;red=np.zeros((d,d,d));
        for a,b,c,e,f in product(range(d),repeat=m):
            s=[a,b,c,e,f];p=math.prod(T[s[i],s[(i+1)%m]] for i in range(m));ev+=p*math.prod(tilted[i][s[i]] for i in range(m));red[a,b,c]+=p
        M=np.eye(d)
        for t in tilted:M=M@(t[:,None]*T)
        need(abs(np.trace(M)-ev)<1e-10,'native moving-line Laplace/Kraus cycle');con['native_laplace_arrays']+=1
        tail=np.linalg.matrix_power(T,3)
        for a,b,c in product(range(d),repeat=3):need(abs(red[a,b,c]-T[a,b]*T[b,c]*tail[c,a])<2e-13,'one-cut cyclic-to-open');con['native_closing_marginals']+=1
    # Exact independent complete-reset reference vs high local persistence counterexample;
    # equal one-date marginals and constant L2 gap alone do not prove *simple* Poisson.
    fixtures=[]
    for N in [9,31,101,503,2003]:
        p=Fraction(N-1,N*N-1);m=N;reset=(1-p)**m
        # Lazy chain T=a I+(1-a)J: started stationarily, open no-hit = (1-p)[1-(1-a)p]^(m-1).
        a=Fraction(1,2);lazy=(1-p)*(1-(1-a)*p)**(m-1)
        need(float(lazy)>float(reset),'cluster countermodel');fixtures.append((N,float(reset),float(lazy)))
    need(abs(fixtures[-1][1]-math.exp(-1))<.001 and abs(fixtures[-1][2]-math.exp(-.5))<.001,'Poisson & non-Poisson benchmarks');con['exact_reset_lazy_pairs']+=len(fixtures)
    for n in range(1,9):
        for z in product(range(3),repeat=n):
            x=[Fraction(t,2) for t in z];delta=sum(x)-(1-math.prod(1-a for a in x));b=sum(i!=0 for i in z)
            need(0<=delta<=b*(b-1)//2,'block no-multiple remainder');con['block_laplace_guards']+=1
    return {'status':'PASS','checks':dict(con),'reset_and_lazy_references':fixtures,'boundary':'True n=3 literal and declared strength stress check identities only. Reset and lazy chains are nonnative; test shows why temporal decorrelation cannot be omitted.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
