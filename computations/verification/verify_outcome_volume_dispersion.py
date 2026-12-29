"""Finite conditional tests, exact rational except for separately labeled complex POVM cases.
No finite sample implies the native winding 2->2 gap or spectral universality."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__:raise SystemExit('ERROR: optimization disables this verification')
import numpy as np
from fractions import Fraction as F
import random,itertools as it,math,json
rng=random.Random(631);nr=np.random.default_rng(20261230);counts={}
def add(k):counts[k]=counts.get(k,0)+1
def D(u,v):return 1-min(u,v)/max(u,v)
def redraw_test(u):
    # Enumerate binary Markov color assignments, not pair-factorized samples.
    n=len(u);w=[F(1,2),F(1,2)]
    for i in range(1,n):
        same=(1+u[i-1]/u[i])/2;w=[p*(same if (ix%2)==new else 1-same) for ix,p in enumerate(w) for new in [0,1]]
    assert sum(w)==1
    for i,j in it.product(range(n),repeat=2):
        hit=sum(p for k,p in enumerate(w) if ((k>>(n-i-1))^(k>>(n-j-1)))&1)
        assert hit==D(u[i],u[j])/2;add('exact_color_pairs')
for n in range(1,10):
    for _ in range(3):redraw_test(sorted(rng.sample([F(k,85) for k in range(1,80)],n)))
def stat(B):
    r=list(map(sum,B));s=list(map(sum,zip(*B)));N=sum(r);assert N==sum(s) and N>0
    p=[[b/N for b in row] for row in B];r=[v/N for v in r];s=[v/N for v in s]
    g=1-sum(b*b/(2*r[i])+b*b/(2*s[j]) for i,row in enumerate(p) for j,b in enumerate(row) if b)
    transport=sum(b*D(r[i],s[j]) for i,row in enumerate(p) for j,b in enumerate(row) if b)
    assert transport<=2*g
    mu={}
    for v in r+s:
        if v:mu[v]=mu.get(v,F(0))+v/2
    er={u:sum(vv*D(u,v) for v,vv in mu.items()) for u in mu};disp=sum(er[u]*v for u,v in mu.items());u=min(er,key=er.get)
    for t in (F(1,100),F(1,7),F(1,3),F(1),F(3)):
        tail=sum(x for v,x in mu.items() if v<u/(1+t) or v>u*(1+t));assert tail*t/(1+t)<=disp
    return g,transport,disp,1-max(r),1-max(s)
# Every nonnegative integer table realizable as overlap of two projective charts at one U.
for vals in it.product(range(4),repeat=6):
    if any(vals):stat([list(map(F,vals[:3])),list(map(F,vals[3:]))]);add('exact_tables')
def effects(n,m):
    E=[[F(0) for k in range(n)] for i in range(m)]
    for k in range(n):
        d=rng.randrange(1,9)
        for t in range(d):E[rng.randrange(m)][k]+=F(1,d)
    return E
def eval_diag(E,M,perm):
    return stat([[sum(e[k]*f[perm[k]] for k in range(len(perm))) for f in M] for e in E])
# r*one fixed unitary+(1-r)*all signed cyclic shifts. Full signed uniform phases wipe
# offdiagonals, shifts average diagonal to trace. On our diagonal POVMs signs do not
# enter outcomes, so they are exactly integrated. Physical normalized HS gap equals r.
for n in range(2,9):
    for m in range(2,6):
        E=effects(n,m);M=effects(n,max(2,m-1));x=list(range(n));rng.shuffle(x)
        g0,c0,disp,a,b=eval_diag(E,M,x)
        allv=[eval_diag(E,M,[(i+j)%n for i in range(n)]) for j in range(n)]
        for rho in [F(0),F(1,17),F(1,2),F(7,8)]:
            g=rho*g0+(1-rho)*sum(x[0] for x in allv)/n
            c=rho*c0+(1-rho)*sum(x[1] for x in allv)/n
            assert c>=(1-rho)*disp and 2*g>=c;add('exact_contracting_ensembles')
for n in [2,3,7,9]:
    for k in [3,7,69,2**30,10**70]:
        # Arbitrarily small *soft* tails, even far below 1/N.
        E=[[1-F((i+1),8*n*k) for i in range(n)],[F((i+1),8*n*k) for i in range(n)]]
        J=[[1-F(1,8*k) for i in range(n)],[F(1,16*k) for i in range(n)],[F(1,16*k) for i in range(n)]]
        v=[eval_diag(E,J,[(i+j)%n for i in range(n)]) for j in range(n)];_,_,disp,a,b=v[0]
        for rho in (F(0),F(1,2),F(9,10)):
            g=rho*v[0][0]+(1-rho)*sum(w[0] for w in v)/n
            assert min(1-a,1-b)>=F(7,8) and F(3,8)*(1-rho)*(a+b)<=g<=2*(a+b)
            assert all(w[0]<=2*(a+b) for w in v);add('rare_soft_tail_ensembles')
# Negative controls. Identity at unequal projective ranks has positive dispersion, zero
# collision loss; identical masses hide all volume information even for high-noise outputs.
g,c,disp,a,b=stat([[F(1),F(0)],[F(0),F(5)]]);assert g==0<disp;add('rho_one_negative')
g,c,disp,a,b=stat([[F(1),F(1)],[F(1),F(1)]]);assert disp==0<g;add('equal_volume_negative')
# Noncommuting factual checks, exact ensemble construction via signed shifts, floating PSD effects.
def pov(n,m):
    q=np.linalg.qr(nr.normal(size=(n*m,n))+1j*nr.normal(size=(n*m,n)))[0]
    return np.array([a.conj().T@a for a in np.array_split(q,m)])
for n in (2,3,4,5):
    for trial in range(4):
        E=pov(n,4);J=pov(n,3)
        r=np.trace(E,axis1=1,axis2=2).real/n;s=np.trace(J,axis1=1,axis2=2).real/n
        u=np.concatenate((r,s));d=1-np.minimum.outer(u,u)/np.maximum.outer(u,u);disp=u@d@u/4
        Dmat=1-np.minimum.outer(r,s)/np.maximum.outer(r,s)
        rho=.45;avg=np.zeros((4,3));gbar=0;m=2**n*n
        for ell in range(n):
            for signs in it.product((-1,1),repeat=n):
                W=np.roll(np.diag(signs),ell,axis=0);w=(1-rho)/m+rho*(ell==0 and all(z==1 for z in signs))
                p=np.einsum('iab,jba->ij',W@E@W.T.conj(),J).real/n
                assert np.max(abs(p.sum(axis=1)-r))<1e-12
                g=1-(np.sum(p*p/r[:,None])+np.sum(p*p/s[None,:]))/2
                assert 2*g>=np.sum(p*Dmat)-1e-12;avg+=w*p;gbar+=w*g
        assert np.min(np.linalg.eigvalsh(E))>-1e-11
        assert np.sum(avg*Dmat)>=(1-rho)*disp-1e-11 and 2*gbar>=np.sum(avg*Dmat)-1e-11
        add('complex_noncommuting_ensembles')
print(json.dumps({'status':'PASS','coverage':counts,'boundary':'exact/numerical finite checks, not native asymptotic gap or BGS'},sort_keys=True))
