"""Exact rational and finite stress checks for reciprocal-Gamma rigidity.

The power-coordinate and truncation identities are tested exactly.
Gamma tail constants are checked over a wide finite logarithmic grid,
with finite inverse-Gamma samples only as adversarial stress tests.
No limiting assertion, reference GMC theorem or native BGS is proved
by numerical evidence.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from fractions import Fraction as F
    import math
    import random

    import numpy as np
    from scipy.special import gammainc, gammaln

    rng=random.Random(2070)
    exact=0
    branches=[0,0]
    for k in (2,3,4,5,8):
        # For a=1/k, choose q_i=r_i^k, sum r_i=1, t=h^(2k):
        # all fractional powers in the proof are rational by construction.
        for _ in range(500):
            n=rng.randrange(2,20)
            raw=[F(rng.randrange(1,100),rng.randrange(1,100)) for _ in range(n)]
            rs=[x/sum(raw) for x in raw]
            h=F(rng.randrange(1,100),100)
            t=h**(2*k)
            q=[r**k for r in rs]
            if max(rs)>=h:
                i=rs.index(max(rs))
                assert q[i]>=h**k and t/q[i]<=h**k
                branches[0]+=1
            else:
                assert all(qi<h**k for qi in q)
                for r in rs:
                    assert min(F(1),r/h**2)>=r/h
                assert sum(min(F(1),r/h**2) for r in rs)>=1/h
                branches[1]+=1
            # Construct positive normalized p then recover normalization:
            pq=sum(q)
            p=[qi/pq for qi in q]
            A=1/pq
            assert sum(p)==1 and [pi/A for pi in p]==q
            eta=max(p)
            assert sum(pi*pi for pi in p)<=eta
            E=[F(rng.randrange(1,50),rng.randrange(1,50)) for _ in range(n)]
            W=[qi/ei for qi,ei in zip(q,E)]
            M=max(W)
            Q=sum(W)
            L=Q+F(1,3)
            floor=M/2
            assert M/Q>=floor/L
            # Large-label support with small omitted mass: a finite exact
            # form of the pure atomicity budget, including varied thresholds.
            for s in sorted(W)[::max(1,n//4)]:
                small=sum(x for x in W if x<=s)
                support=[x for x in W if x>s]
                omitted=small/Q
                assert sum(support)/Q==1-omitted
                if omitted<=F(1,2):
                    assert sum(sorted(W,reverse=True)[:len(support)])/Q>=F(1,2)
            exact+=1
    assert all(v>100 for v in branches)

    # Check the analytic tail constants on finite logarithmic stress grids,
    # including values well outside the useful asymptotic range.
    tail_checks=0
    for a in (.05,.15,.5,.9,.99,1.,1.01,2.,4.,8.):
        logC=-math.log(a)-gammaln(a)
        c=math.exp(logC-1)
        C=max(1.,math.exp(logC))
        for u in np.logspace(-10,30,161):
            power=min(1.,u**(-a))
            F_a=gammainc(a,1/u)
            assert F_a+1e-300>=c*power*(1-1e-10)
            assert F_a<=C*power*(1+1e-10)+1e-300
            tail_checks+=1

    # Finite atom normalization stress for heavy tails, including a very
    # skewed array and small shape. Bounds (7) are deliberately loose.
    np_rng=np.random.default_rng(20261228)
    stress=[]
    for a in (.1,.5,.9):
        c=math.exp(-1-math.log(a)-gammaln(a))
        C=max(1.,math.exp(-math.log(a)-gammaln(a)))
        for n in (33,257,4097):
            for family in ('uniform','skew'):
                if family=='uniform':
                    p=np.full(n,1/n)
                else:
                    p=np.exp(-np.linspace(0,40,n));p/=p.sum()
                A=np.sum(p**a)**(1/a)
                q=p/A
                assert abs(float(np.sum(q**a))-1)<1e-12
                g=np_rng.gamma(a,1,size=(320,n))
                X=q[None,:]/g
                assert np.isfinite(X).all()
                Q=X.sum(axis=1)
                M=X.max(axis=1)
                W=X/Q[:,None]
                assert np.allclose(W.sum(axis=1),1)
                assert np.allclose(W.max(axis=1),M/Q)
                L=(16*C*(1+1/(1-a)))**(1/a)
                t=(c/8)**(2/a)
                event=(M>t)&(Q<=L)
                bound_hi=C*(1+1/(1-a))*L**(-a)
                bound_lo=max(1-gammainc(a,1/math.sqrt(t)),math.exp(-c*t**(-a/2)))
                assert np.all(W[event,:].max(axis=1)>=t/L)
                assert event.mean()>1-bound_hi-bound_lo-.12
                stress.append((a,n,family,round(float(event.mean()),4)))

    print("PASS exact reciprocal-Gamma power, variance, atom kernels:",exact,
          "branches",branches)
    print("PASS finite Gamma tail bound checks:",tail_checks)
    print("PASS finite heavy-tail stress:",stress)


if __name__ == "__main__":
    main()
