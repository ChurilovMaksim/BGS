"""Finite peer extension: Fejer pointwise caps and exact rotating-tooth/donor independence."""
from collections import Counter
import itertools,json, math
import numpy as np
from fractions import Fraction as F
C=Counter()
def ck(key,x):
    if not x: raise RuntimeError(key)
    C[key]+=1
tau=2*math.pi
rng=np.random.default_rng(13354700)
for q in range(2,20):
    for d in (q,q+1,2*q+1):
        for sh in (.189,.618,-1.7):
            x=sh+tau*np.arange(d)/d
            for b in (-6.14,0,.27,2.38,4.14):
                # Direct Fejer at grid, not a reconstruction from the coefficients.
                u=(x-b+math.pi)%tau-math.pi
                fk=abs(np.sinc(q*u/tau)/np.sinc(u/tau))**2*q
                ck('pointwise_convolution',abs(np.mean(fk)-1)<2e-12)
                near=abs(u)<=1/q
                ck('local_occupation_cap',np.count_nonzero(near)/d <= math.pi**2/(4*q))
                ck('fejer_explicit_lower',all(fk[near]>=4*q/math.pi**2))
# Exact finite angular arithmetic: unedited background arbitrary, removal chosen either dense or tooth concentrated.
for d in (3,5,7):
    N=71*d
    for A in (1,2,3):
        for L in (3,4,6):
            k=5*d*L
            for kind in range(3):
                if kind==0: old=np.arange(k)
                elif kind==1: old=rng.integers(0,N,k)
                else: old=(np.arange(k)%d)*(N//d)
                oldcnt=sum(np.roll(np.bincount(old,minlength=N),t) for t in range(A))
                ck('donor_mass_exact',sum(map(int,oldcnt))==k*A)
                bad=2*oldcnt>=L
                nbad=int(np.count_nonzero(bad))
                good_counts=[]; totalbad=0; base=np.zeros(N,dtype=bool)
                for j in range(d):
                    for x in range(A): base[(j*(N//d)+x)%N]=True
                for ang in range(N):
                    E=np.roll(base,ang)
                    bg=int(np.count_nonzero(E & bad))
                    totalbad+=bg
                    good_counts.append(d*A-bg)
                ck('exact_double_count_independence',totalbad==d*A*nbad)
                ck('exact_removed_count_markov',nbad*L<=2*k*A)
                M=max(good_counts)
                ck('choose_deterministic_good_lock',F(M,d*A)>=1-F(2*k*A,N*L) and M>0)
                for p in (1,1.5,2,3,7):
                    # On the chosen good set the difference is at least L/2, independent of undisturbed points.
                    ck('all_p_same_lock',M/N*(L/2)**p>=(d*A/N)*(1-2*k*A/(N*L))*(L/2)**p-1e-10)
            # Absolute donor-rank change bound for local counts on a flat-prefix cyclic comb.
            teeth=np.arange(d)*(N//d)
            oldc=np.zeros(N,dtype=int);newc=np.zeros(N,dtype=int)
            for x in teeth:
                for a in range(A):
                    oldc[(x+a)%N]+=L;newc[(x+a+17)%N]+=L
            for p in (1,1.5,2,5,8):
                lp=float(np.sum(np.abs(newc-oldc)**p)/N)
                ck('p_upper_and_lower_attained',abs(lp/(2*d*A/N*L**p)-1)<1e-12)
print(json.dumps({'controls':dict(sorted(C.items())),'total':sum(C.values()),'native_status':'finite synthetic tests; native pair law not asserted'},sort_keys=True))
