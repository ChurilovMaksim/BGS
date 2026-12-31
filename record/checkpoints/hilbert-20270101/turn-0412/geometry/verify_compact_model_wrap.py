"""Finite exact kernel and adverse controls, never a proof of native convergence."""
import collections
import itertools
import json
import math
import random
from fractions import Fraction


def main():
    if not __debug__:
        raise RuntimeError("run finite verification without -O")
    rng = random.Random(20270101)
    def chk(cond, name):
        if not cond:
            raise AssertionError(name)
    def princ(turn):
        return turn - math.ceil(turn - Fraction(1,2))
    def part(n, top=None):
        if n == 0:
            yield ()
        else:
            for x in range(min(n, n if top is None else top),0,-1):
                for tail in part(n-x,x):
                    yield (x,) + tail
    checks = collections.Counter()
    # Correlated, possibly non-i.i.d. balanced law; rational version directly
    # in turns abs(E θ) <= k E θ². Includes repeated eigenvalues/cut atoms.
    min_slack = None
    for k in range(2,31):
        for trial in range(45):
            q=2*rng.randint(1,40)
            xs = [Fraction(rng.randrange(q),q) for _ in range(k-1)]
            xs += [-sum(xs)]
            xs = [princ(x) for x in xs]
            mean=sum(xs)/k
            slack=sum(x*x for x in xs)-abs(mean)
            chk(sum(xs).denominator==1 and slack>=0,"wrap")
            checks["balanced_phase_couplings"]+=1
            min_slack = slack if min_slack is None else min(min_slack,slack)
    tight=[]
    for k in range(2,101):
        theta=Fraction(1,k)
        chk(k*theta*theta==theta,"optimal k coefficient, angle units")
        tight.append(k)
    # Dropping balance is false already for all entries equal to a tiny turn.
    chk(Fraction(1,100)>2*Fraction(1,100)**2,"no-balance adverse")
    # Weighted indexed commutator [shift, diagonal], rank-edit cut crossings.
    varied=0
    for n in (5,7,9,13,17,25,41,49,81):
        for m in range(1,(n+1)//2):
            for _ in range(8):
                phases=[Fraction(m*j,n) for j in range(n)]
                idx=lambda p: sum(princ(p[(j-1)%n]-p[j]) for j in range(n))
                base=idx(phases)
                chk(base==-m,"clock commutator native-bare homotopy anchor")
                ids=rng.sample(range(n),rng.randint(1,min(8,n)))
                for j in ids:
                    phases[j]+=Fraction(rng.randint(-8,8),16)
                val=idx(phases)
                chk(abs(val-base)<=2*len(ids),"rank-edit wrap")
                varied += val!=base
                checks["edited_clock_marks"]+=1
    chk(varied>10,"adverse branch variation")
    # With a permutation power chosen after the winding mark, every admissible
    # M,L still has close-to-zero winding strictly below half the coarse lattice.
    for p in (3,5,7,41):
        for a,b in itertools.product(range(1,7),repeat=2):
            a,b=sorted((a,b))
            lo,hi=p**a,p**b
            for K in range(1,8):
                if lo<16*K*K:
                    continue
                m=lo//(8*K*K)
                for M,L in itertools.product(range(1,K+1),repeat=2):
                    power=M*L
                    value=Fraction(m*power,lo*hi)
                    chk(Fraction(1,16*K*K*hi)<=value<=Fraction(1,8*hi),"permuted split")
                    chk(princ(value*hi)==value*hi,"lattice nearest zero")
                    checks["all_adaptive_power_marks"]+=1
    # Full Weyl dimension from the r-list vs the independent stable mixed
    # rational formula (7). Its omitted constant is fixed by the first r only.
    def weyl_dim(r,lam,mu):
        a=lam+(0,)*(r-len(lam)-len(mu))+tuple(-x for x in reversed(mu))
        prod=Fraction(1)
        for i,j in itertools.combinations(range(r),2):
            prod *= Fraction(j-i+a[i]-a[j],j-i)
        chk(prod.denominator==1,"integer Weyl dimension")
        return prod.numerator
    def shape(count):
        return [v for n in range(count+1) for v in part(n)]
    def mixed_shifts(lam,mu):
        l,h=len(lam),len(mu); e=collections.Counter()
        for i,u in enumerate(lam,1):
            for a in range(1,u+1): e[-h-i+a]+=1
        for j,v in enumerate(mu,1):
            for b in range(1,v+1): e[-l-j+b]+=1
        for i,u in enumerate(lam,1):
            for j,v in enumerate(mu,1):
                e[1-i-j+u+v]+=1
                e[1-i-j]-=1
        return {s:a for s,a in e.items() if a}
    partitions=shape(6)
    for lam,mu in itertools.product(partitions, repeat=2):
        if not (lam or mu): continue
        shifts=mixed_shifts(lam,mu)
        if sum(lam)+sum(mu)>=2:
            chk(len([s for s,j in shifts.items() if j>0])>=2,"two distinct uncanceled shifts")
        if lam and mu:
            chk(shifts[1-len(lam)-len(mu)]>0 and shifts[lam[0]+mu[0]-1]>0,"opposite extreme shifts")
        constants=[]
        for r in (len(lam)+len(mu)+1,len(lam)+len(mu)+2, max(13,len(lam)+len(mu)+7)):
            z=Fraction(1)
            for s,e in shifts.items(): z*=Fraction(r+s)**e
            constants.append(Fraction(weyl_dim(r,lam,mu),1)/z)
            checks["exact_mixed_Weyl_dimensions"]+=1
        chk(min(constants)==max(constants),"Weyl shapes agree")
    report={"scope":"finite kernels, not native group extraction or actual frame potential",
      "checks":dict(checks),"changed_Bott_indices":varied,"balanced_angle_sharp_examples":len(tight),"minimum_angle_slack":str(min_slack)}
    print(json.dumps(report,indent=2,sort_keys=True))
if __name__=="__main__":
    main()
