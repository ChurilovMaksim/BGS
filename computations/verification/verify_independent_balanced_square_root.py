#!/usr/bin/env python3
"""Independent rank-one nonnormal defect contractions with phased gap tests; no imported project code."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools,math,json
import numpy as np
from collections import Counter
from decimal import Decimal as D, localcontext

def succ(w):
    return tuple(w[(w.index(x)+1)%len(w)] for x in range(len(w)))
def cycles(p):
    t=set(range(len(p)));c=[]
    while t:
        x=min(t);u=[]
        while x in t:t.remove(x);u.append(x);x=p[x]
        c.append(u)
    return c
def exactscalar(n,k):
    return math.factorial(k-1)*(math.comb(n+k,k+1)-(math.comb(n,k+1) if n>=k+1 else 0))
def verify():
    counts=Counter(); null_nonzero=maxratio=0.
    for n,kmax in ((2,5),(3,4),(4,3)):
        for k in range(1,kmax+1):
            s=succ(tuple(range(k))); si=tuple(s.index(i) for i in range(k))
            raw=np.asarray(list(itertools.product(range(n),repeat=2*k)),dtype=np.int16)
            b,d=raw[:,:k],raw[:,k:]
            # Independent trace W* tensor computation: row/column index in doubled physical space.
            out=b*n+d
            for ord in itertools.permutations(range(1,k)):
                t=succ((0,)+ord);ti=tuple(t.index(i) for i in range(k))
                ls=cycles(tuple(si[t[i]] for i in range(k)))
                inp=b[:,si]*n+d[:,ti]
                cc=len(ls)
                pi=np.outer((np.arange(n*n)//n==np.arange(n*n)%n).astype(float),(np.arange(n*n)//n==np.arange(n*n)%n).astype(float))/n
                for a in range(3): # all nonnormal rank-one defects, with support on b!=d also
                    ids=np.arange(n*n)
                    u=(ids%3!=a).astype(complex)*(1j**((ids+2*a)%4))
                    v=(ids%3==a).astype(complex)*(1j**((3*ids+a)%4))
                    assert np.vdot(u,v)==0 and np.linalg.norm(u)*np.linalg.norm(v)>0
                    eta=1/(2**10);E=eta*np.outer(u,v.conj()); e=eta*np.linalg.norm(u)*np.linalg.norm(v)
                    assert np.max(np.abs(E@E))<1e-14 and np.linalg.norm(E@E.conj().T-E.conj().T@E)>0
                    V=np.stack([pi[out[:,j],inp[:,j]] for j in range(k)])
                    R=np.stack([E[out[:,j],inp[:,j]] for j in range(k)])
                    masks=np.array([[j for j in range(k) if mask>>j&1] for mask in range(1<<k)],dtype=object)
                    for z in range(3):
                        phasebase=np.arange(n)%4 if z<2 else np.arange(n)*2%4
                        g=(np.arange(k)**2+z+1)%5;h=g.copy() if z==0 else (3*np.arange(k)+1)%4 if z==1 else (g+1)%4
                        phases=1j**(np.sum(phasebase[b]*g-phasebase[d]*h,axis=1)%4)
                        C0=complex(math.prod(sum(1j**((int(i)*sum(g[j]-h[j] for j in l))%4) for i in phasebase) for l in ls))/n**k
                        assert abs(np.sum(phases*np.prod(V,axis=0))-C0)<1e-10
                        C=np.sum(phases*np.prod(V+R,axis=0)); error=abs(C-C0); bound=n**(cc-k)*math.expm1(k*math.log1p(n**3*e))
                        assert error<=bound+1e-12
                        maxratio=max(maxratio,error/bound)
                        if abs(C0)<1e-13 and error>1e-12:null_nonzero+=1
                        if z==0:assert abs(C0-n**(cc-k))<1e-12
                        sub=0j
                        for mask in range(1,1<<k):
                            q=mask.bit_count()
                            aterm=np.sum(phases*np.prod(np.stack([R[j] if mask>>j&1 else V[j] for j in range(k)]),axis=0))
                            assert abs(aterm)<=n**(cc-k)*(n**3*e)**q+1e-13
                            sub+=aterm;counts['exact_defect_subset_contractions']+=1
                        assert abs(sub+C0-C)<1e-10;counts['complete_nonnormal_calendar_tests']+=1
    assert null_nonzero>0
    for k in range(1,10):
        for n in (1,2,3,7,12):
            S=0;s=succ(tuple(range(k)));si=[s.index(i) for i in range(k)]
            for ord in itertools.permutations(range(1,k)):
                t=succ((0,)+ord);S+=n**len(cycles(tuple(si[x] for x in t)))
            assert S==exactscalar(n,k);counts['direct_unnormalized_class_sums']+=1
    with localcontext() as c:
        c.prec=45
        for n in (29,173,4027,16381):
            for k in (1,2,int(n**.25),int(n**.5),int(2*n**.5)):
                S=D(k*(k+1))/(2*n)
                pp=pm=D(1)
                for i in range(1,k+1):pp*=1+D(i)/n;pm*=1-D(i)/n
                f=(pp-pm)/(2*S); reference=D(exactscalar(n,k))/D(n)**k
                assert abs(f-reference)<D('1e-35')*max(D(1),abs(reference))
                assert f>=1-D('1e-36')
                if S<=1:
                    tail=(S.exp()-(1+S+S*S/2))/S
                    assert f-1<=tail+D('1e-35')
                counts['high_precision_transition_products']+=1
    return dict(result="PASS",**counts,zero_scalar_nonzero_calendar_examples=int(null_nonzero),max_observed_error_ratio=round(maxratio,12))
if __name__=="__main__":print(json.dumps(verify(),indent=2))
