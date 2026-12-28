"""Exact rational replay of the finite rank-perturbation occupancy obstruction.
Uses (as mathematical input) the reviewed literal N=41^33 two-leg transport
bounds TRACE-1600 Eq. (5) and the standard HCIZ determinant identity.
No spectrum diagonalization, floating-point comparison or asymptotic inference.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import factorial, prod

D=Q(41,5); S=Q(233,1000); E=Q(807,50000)
# p perturbation rank, k challenged count, radius r, interval b,
# square-root bad-fraction upper cutoff x, conservative P lower and Q upper,
# desired TV gap, log_2 tilt, entropy lower per disjoint interval.
CASES=[
    (0,7,'.936','3.667','.3055','.1351','.00575','.1293',4,'.28'),
    (1,6,'.866','3.051','.3265','.0905','.00593','.0845',4,'.16'),
    (2,5,'.783','2.412','.3560','.0495','.00570','.0437',3,'.06'),
    (3,5,'.964','2.356','.2980','.01417','.00317','.0109',2,'.01'),
]

def det(a):
    rows=[list(r) for r in a];ans=Q(1)
    for i in range(len(rows)):
        pivot=rows[i][i];assert pivot;ans*=pivot
        for j in range(i+1,len(rows)):
            c=rows[j][i]/pivot
            for t in range(i,len(rows)): rows[j][t]-=c*rows[i][t]
    return ans

def sine_bound(k,b):
    # Andreief + HCIZ + exact monomial Gram = Hilbert determinant.
    H=det([[Q(1,i+j+1) for j in range(k)] for i in range(k)])
    H_ind=Q(prod((j-i)**2 for i in range(k) for j in range(i+1,k)),
            prod(i+j+1 for i in range(k) for j in range(k)))
    assert H==H_ind>0
    G=prod(factorial(i) for i in range(1,k))
    return Q(44,7)**(k*(k-1))*b**(k*k)*H**2/G**2

if __name__=="__main__":
    assert Q(2)*(Q(1,3)+Q(1,81))>Q('.69') # log 2 lower bound
    for p,k,rr,bb,xx,pp,qq,gg,l,ee in CASES:
        r,b,x,P,Qref,GAP,KL=map(Q,(rr,bb,xx,pp,qq,gg,ee))
        assert x>0 and r*x*x>S*x+E
        assert 0<2*r<b<D and 1<=k+p<=8
        numerator=9-k-p
        low=(b-2*r)*(1/D-x*x/numerator)
        up=sine_bound(k,b)
        assert low>P and up<Qref and P-Qref>GAP
        # product/entropy lower bound with fixed positive tilt t=l*log 2.
        assert P*l*Q('.69')-(2**l-1)*Qref>KL
        print(f"rank≤{p}, interval {bb}, count≥{k}: P>{pp}, Sine₂<{qq}, TV>{gg}, KL/m>{ee}")
