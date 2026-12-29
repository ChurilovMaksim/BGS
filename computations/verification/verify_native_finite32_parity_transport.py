if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import json
from random import Random


def count(points,x,N):
    n=x//N;y=x-n*N
    return n*len(points)+sum(t<=y for t in points)


def parity(points,x,N):
    return (-1)**int(count(points,x,N)%2)


def transport_proof_measure(source,target,N):
    # target lifts are selected along the shortest arc, may have crossed seam.
    a=[x%N for x in source];b=[x%N for x in target]
    cuts=sorted({Q(0),N,*a,*b});err=Q(0)
    # Lift changes require a single constant sign: count signed rebasing of target roots.
    global_sign=(-1)**int(sum(x//N for x in target)%2)
    for x,y in zip(cuts,cuts[1:]):
        u=(x+y)/2
        if parity(a,u,N)!=global_sign*parity(b,u,N):err+=y-x
    return err/N


def corr(points,L,N):
    points=[x%N for x in points];cuts=sorted({Q(0),N,*points,*((x-L)%N for x in points)});s=Q(0)
    for a,b in zip(cuts,cuts[1:]):
        x=(a+b)/2;s+=(b-a)*parity(points,x,N)*parity(points,x+L,N)
    return s/N


def main():
    rng=Random(41321);cases=0;bare=0
    for n in range(1,20,2):
        N=Q(n)
        for _ in range(180):
            a=[Q(rng.randrange(0,200),200)*N for _ in range(n)]
            d=[Q(rng.randrange(-100,101),200)*N for _ in range(n)];b=[x+y for x,y in zip(a,d)]
            W=sum(abs(x) for x in d)/N
            err=transport_proof_measure(a,b,N);assert err<=W
            L=Q(rng.randrange(0,200),200)*N
            assert abs(corr(a,L,N)-corr(b,L,N))<=4*W
            cases+=1
    for n in range(1,4):
        N=41**n;T=5*N//41
        # Compress even teeth: only the odd center changes parity.
        prof=[8*sum(k%41**j==0 for j in range(n))+(k==0) for k in range(T)]
        assert sum(prof)==N and sum(d%2 for d in prof)==1 and prof[0]%2==1
        for k in range(101):
            L=Q(k*N,100);assert corr([Q(0)],L,Q(N))==1-2*L/N
            bare+=1
    assert Q(7,11)-2*Q(39,10**6)>Q(6362,10**4)
    assert Q(7,11)-2*Q(43,1000)>Q(55,100)
    assert 1-Q(1,41)-4*Q(39,10**6)>Q(975,1000)
    assert 1-Q(1,41)-4*Q(43,1000)>Q(803,1000)
    assert Q(22,7)**2/144<Q(69,1000)
    print(json.dumps({'exact_random_circular_transport_cases':cases,'exact_single_odd_tooth_correlations':bare,'literal_endpoint_rational_budgets':5,'scope':'Finite parity section, all-label transport and arithmetic budgets; the native W1 bound is the maintained analytic input; no asymptotic exclusion.'},sort_keys=True))

if __name__=='__main__':main()
