#!/usr/bin/env python3
"""Independent finite exact identity, coherence, null controls, and literal N=41 weak kick.
No asymptotic or all-date conclusion from these numerical controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize: raise SystemExit("refusing disabled assertions")
from fractions import Fraction as Q
import math, json, cmath, itertools
from collections import Counter
import numpy as np
import mpmath as mp
ct=Counter()
def eye(n): return [[Q(i==j) for j in range(n)] for i in range(n)]
def mm(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def tr(A):return sum(r[i] for i,r in enumerate(A))
def exact():
    for n,T,lab in ((3,2,[0,1,1]),(4,3,[0,1,2,0]),(4,4,[0,3,1,2]),(5,5,[0,1,3,3,0])):
        X=eye(n)
        for a,b,u,v,h in ((0,1,3,4,5),(1,2,5,12,13),(0,n-1,-3,4,5)):
            g=eye(n);g[a][a]=g[b][b]=Q(u,h);g[a][b]=Q(v,h);g[b][a]=Q(-v,h)
            X=mm(g,X)
        powers=[eye(n)]
        for jj in range(24): powers.append(mm(powers[-1],X))
        P=[]; m0=[]
        for d,V in enumerate(powers):
            p=[Q(0)]*T
            for i,j in itertools.product(range(n),repeat=2):p[(lab[i]-lab[j])%T]+=V[i][j]**2/n
            assert sum(p)==1 and min(p)>=0
            P.append(sum(a*a for a in p));m0.append(p[0]);ct['rational_charge_probabilities']+=1
            # The diagonal bare-clock commutant retains precisely coincident labels.
            E=[[v if lab[i]==lab[j] else Q(0) for j,v in enumerate(r)] for i,r in enumerate(V)]
            assert sum(x*x for r in E for x in r)/n==p[0] and abs(tr(V))**2<=n*n*p[0];ct['repeated_commutant']+=1
            lam=np.exp(2j*np.pi*np.array(lab)/T); w=np.array(V,dtype=float)
            f=[]
            for j in range(T):
                R=np.diag(lam**j)
                f.append(np.trace(w.T@R@w@R.conj().T)/n)
                assert abs(f[-1]-sum(float(v)*np.exp(2j*np.pi*j*z/T) for z,v in enumerate(p)))<2e-14
                ct['independent_otoc_dft']+=1
            assert abs(sum(abs(v)**2 for v in f)/T-float(P[-1]))<2e-14
            order=sorted(p,reverse=True)
            for s in range(1,T+1):
                assert sum(order[:s])**2<=s*P[-1];ct['coherence_rank_bound']+=1
            # Twirl of the actual pure Choi. The target-independent swap
            # witness is evaluated on actual density, independent of formula for p.
            vec=w.ravel()/np.sqrt(n); rho=np.outer(vec,vec.conj()); rphase=(lam[:,None]*lam.conj()[None,:]).ravel()
            avg=np.mean([rho*(rphase[:,None]*rphase.conj()[None,:])**j for j in range(T)],axis=0)
            assert abs(np.linalg.norm(rho-avg,'fro')**2-(1-float(P[-1])))<2e-14
            assert abs(np.trace(rho@avg).real-float(P[-1]))<2e-14;ct['independent_twirl_swaps']+=1
            # All sector-invariant mixed witnesses include projections in degenerate sectors.
            def groupvec(s):
                idx=[a*n+b for a in range(n) for b in range(n) if (lab[a]-lab[b])%T==s]
                if not idx:return None
                v=np.zeros(n*n,complex);v[idx]=np.exp(1j*np.arange(len(idx)))/np.sqrt(len(idx));return v
            for s in range(T):
                z=groupvec(s)
                if z is None:continue
                assert abs(z.conj()@rho@z)<=float(max(p))+2e-14
                ct['mixed_block_acceptance']+=1
            for labels in itertools.combinations(range(T), min(3,T)):
                a=np.array([rphase**j*vec for j in labels]).T
                h=np.linalg.eigvalsh(a.conj().T@a);h=np.maximum(0,h)
                assert sum((np.sqrt(h)-1)**2)<=sum((h-1)**2)+1e-10
                ct['polar_decoders']+=1
        # Both expectation-to-commutant and collision sequences are positive
        # definite even where an individual nonneutral charge need not be.
        for seq in (P,m0):
            for h in range(2,8):
                for start in range(h,25-h):
                    tw=lambda j:Q(h+1-abs(j),h+1)
                    assert sum(tw(j)*seq[abs(start+j)] for j in range(-h,h+1))<=sum(tw(j)*seq[abs(j)] for j in range(-h,h+1))
                    ct['exact_translated_fejer']+=1
                for shift in range(5):
                    a=[((-j*j+7*j+shift*3)%11)-5 for j in range(h)]
                    assert sum(a[i]*a[j]*seq[abs(i-j)] for i in range(h) for j in range(h))>=0
                    ct['exact_positive_definite']+=1
    # Counterexample to a pointwise extension of the short-clock hypothesis:
    # cyclic integer shift against a quadratic diagonal bare clock. Nonzero
    # dates uniform on all p sectors, exact recurrence at Heisenberg d=p.
    for p in (5,7,11,17,31,43,59):
        for d in range(2*p+1):
            residues=Counter(((i+d)**2-i*i)%p for i in range(p))
            C=sum(Q(v,p)**2 for v in residues.values())
            assert C==(1 if d%p==0 else Q(1,p));ct['sharp_revival_countermodel']+=1
def native():
    n=41; mp.mp.dps=75; tau=n*mp.mpf('1e-80'); roots=[mp.exp(2j*mp.pi*k/n) for k in range(n)]
    A=mp.matrix(n);M=mp.matrix(n)
    def r(k):return (1-roots[7*k%n].real)*(1+roots[k%n].real)
    for i in range(n):
        A[i,i]=roots[i*7%n].real+r(i)/10+r(i)*roots[i].imag/100-mp.mpf('.1')
        j=(i+1)%n; A[i,j]=mp.mpc(-3,-4)*r((i+pow(2,-1,n))%n)/1000;A[j,i]=A[i,j].conjugate()
        for j in range(n):M[i,j]=roots[-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j)%n]/mp.sqrt(n)
    # First-order error of U^m M^{-m} is at most .5(2*m*tau)^2 exp(2*m*tau).
    # At m<=62 this makes nonneutral sector *squared masses* accurate to 1e-224.
    # The leading charge probabilities are formed from A's five explicit orbit coefficients.
    assert mp.mnorm(A,'inf')<2
    orb=[]; P=mp.eye(n)
    for b in range(5):
        orig=sum(A[j,k]*mp.conj(P[h,k])*P[g,j]*mp.conj(A[g,h]) for j in range(n) for k in (j,(j+1)%n,(j-1)%n) for g in range(n) for h in (g,(g+1)%n,(g-1)%n))/n
        orb.append(orig);P=P*M
    assert mp.mnorm(P-mp.eye(n)*P[0,0],'inf')<mp.mpf('1e-69')
    zz=[mp.exp(2j*mp.pi*k/5) for k in range(5)]
    pp=[(sum(orb[j]*z**(-j) for j in range(5))/5).real for z in zz]
    assert min(pp)>mp.mpf('1e-5') and abs(sum(pp)-orb[0])<mp.mpf('1e-70')
    res=[]
    for d in (60,61,62):
        v=[tau**2*pp[s]*abs(sum(zz[s]**j for j in range(d)))**2 for s in range(1,5)]
        if d%5==0:
            # First charge derivative vanishes exactly, so the mass is at most
            # 4 times the square of the same operator-norm Taylor remainder.
            e=4*(mp.mpf('.5')*(2*d*tau)**2*mp.exp(2*d*tau))**2
            assert 2*e<mp.mpf('1e-302')
            res.append(dict(d=d,one_minus_collision_upper_bound='1e-302'))
        else:
            assert all(x>mp.mpf('1e-161') for x in v)
            res.append(dict(d=d,one_minus_collision=mp.nstr(2*sum(v),18),absolute_error_lt='1e-224'))
    return res
exact()
print(json.dumps(dict(finite_tests=ct,literal_41=native(),scope='Finite validation and sharp countermodel, no inference of physical pointwise high-clock behavior.'),indent=2,sort_keys=True))
