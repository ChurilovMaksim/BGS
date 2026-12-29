if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import json
from random import Random


def invseries(poly,deg):
    assert poly[0]==1
    out=[Q(1)]
    for k in range(1,deg+1):
        out.append(-sum(poly[i]*out[k-i] for i in range(1,min(k,len(poly)-1)+1)))
    return out


def main():
    rng=Random(910775);log=kernel=rep=coef=0
    for _ in range(4000):
        p=Q(rng.randrange(1,201),rng.randrange(1,40));n=p
        assert p+n==2*n;log+=1
        a=Q(rng.randrange(1,100),rng.randrange(1,40));t=Q(rng.randrange(0,100),rng.randrange(1,40))
        assert 4*a/(a*a+t)-4*a/(4*a*a+t)==12*a**3/((a*a+t)*(4*a*a+t))>0
        kernel+=1
        m=41**rng.randrange(1,6);k=41**rng.randrange(0,6);e=Q(rng.randrange(1,200),rng.randrange(1,40));en=e/(k*k)
        assert (m*k)**2*en==m*m*e;rep+=1
    for _ in range(240):
        m=rng.randrange(1,8);k=rng.randrange(1,8);d=14;r=Q(rng.randrange(1,7),7)
        q=[Q(1)]+[Q(rng.randrange(-3,4),rng.randrange(1,6)) for _ in range(m)];Qk=[Q(0)]*(m*k+1)
        for j,v in enumerate(q):Qk[k*j]=v
        a=invseries(q,d);A=invseries(Qk,d*k)
        for j in range(len(A)):
            assert A[j]==(a[j//k] if j%k==0 else 0);coef+=1
        assert sum(v*v*r**(2*j) for j,v in enumerate(A))==sum(v*v*(r**k)**(2*j) for j,v in enumerate(a))
    print(json.dumps({'zero_mean_log_part_identities':log,'positive_two_width_kernel_identities':kernel,'exact_prime_power_energy_scaling':rep,'replicated_inverse_series_cases':240,'replicated_coefficient_checks':coef,'scope':'Finite zero-mean and kernel algebra, motif composition and inverse Taylor coefficients; no analytic asymptotic, Herglotz estimate, Sine point-process law or native rate.'},sort_keys=True))

if __name__=='__main__':main()
