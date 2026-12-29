"""Finite exact arithmetic behind the literal first-28-level unmarked revival bound."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools
import json
import math


def run():
    tau=Q(1,10**80); eps=Q(1,8000); gamma=Q(9,10); a=2
    eta=Q(22,7); exponent_lower=sum(Q(110**k,math.factorial(k)) for k in range(250))
    used=groups=intervals=diagonal=0
    for n in range(1,29):
        N=41**n; T=5*N//41; s=N*tau
        assert T<exponent_lower and N**3*tau**2<Q(3,10**25)
        assert s*a/2<Q(1,4) and (a*s)**3*T/(3*eps)<1-gamma
        harmonic=(1/eps+2*(1+110)/(1-eps))/3
        assert harmonic<2750
        bad=s*s*a*a*N/(4*gamma*gamma)*harmonic**2
        assert bad<Q(3,10**18) and 2*(8*n+1)*Q(5,41)<55
        maxR=Q(N*N,3)*tau
        K=2*maxR+8*n+11
        assert 1+2*maxR<N and K<15*10**9
        count=64*Q(5,41)*sum(Q(2*j+1,41**j) for j in range(n))+Q(16*n+1,N)
        assert count<9 and Q(41,5)*(1-2*eps)>8
        good_mass=9*(Q(1,4)+Q(4,256))
        assert good_mass<Q(12,5)
        bound=Q(12,5)*(4*eta*41*eps)**2+32*K*(2*bad*(8*n+1)*Q(5,41))
        assert bound<Q(11,1000)
        # Exact rational upper witnesses for the two square roots.
        if n>1:
            assert Q(105,1000)**2>Q(11,1000)
            assert Q(173,1000)**2>Q(50,N)
            assert Q(278,1000)**2<Q(2,25)
        else:
            assert 200%T==0 and (400*s*a*(N//2))**2/N<Q(2,25)
        assert 10*(N//2)==5*N-5
        used+=1
    for n in range(1,5):
        N=41**n;T=5*N//41
        ds=[8*sum(j%41**a0==0 for a0 in range(n))+(j==0) for j in range(T)]
        assert sum(ds)==N
        assert Q(sum(d*d for d in ds),N)==64*Q(5,41)*sum(Q(2*j+1,41**j) for j in range(n))+Q(16*n+1,N)
        for k in range(min(T,32)):
            assert sum(ds[j]*ds[(j+k)%T] for j in range(T))<=sum(d*d for d in ds)
            diagonal+=1
        for start,L in itertools.product(range(min(T,41)),range(1,min(T,24)+1)):
            assert sum(ds[(start+j)%T] for j in range(L))<=Q(41,5)*L+8*n+1
            intervals+=1
        groups+=T
    # Short-output countercontrol: a small number of unbounded cells can destroy a normalized squared moment.
    for q in range(2,66):
        N=q*q
        assert Q(q,N)==Q(1,q) and Q(q*q,N)==1
    return dict(status="PASS",literal_native_dimensions=used,explicit_bare_teeth=groups,
                direct_cyclic_interval_checks=intervals,direct_cyclic_pair_correlations=diagonal,
                rare_cluster_failure_controls=64,scope="finite guards and split arithmetic, no infinite fixed-coupling conclusion")


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
