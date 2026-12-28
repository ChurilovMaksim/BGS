"""Exact integer/rational controls for the strengthened strip interpolation budget.
No floating roots, no native spectral computation, no asymptotic test."""
from fractions import Fraction
from random import Random
import json

def require(cond, message):
    if not cond:
        raise ValueError(message)

def support(q,j):
    k=q//2
    return k-j+1,k+j-1

def certify(q,j,budget):
    require(q>=16 and 0<j<q,'domain')
    l,u=support(q,j)
    require(q<=4*l<=4*u<=3*q,'middle half')
    require(Fraction(q,j)-1<=budget,'weight budget')
    # Exact orthogonality: with normalized triangular coefficients,
    # zero frequency carries 1/J, all others have |h|<q.
    require(0<=j-1<q,'non-alias')
    return l,u

def main():
    checked=aliases=coefficients=0
    worst=(Fraction(0),0)
    for q in range(16,2049):
        j=q//4
        l,u=certify(q,j,Fraction(15,4))
        v=Fraction(q,j)-1
        worst=max(worst,(v,q))
        checked+=1
        if q<=512:
            k=q//2
            weights=[(h,j-abs(h-k)) for h in range(l,u+1)]
            require(all(w>0 for h,w in weights),'positive weights')
            require(sum(w for h,w in weights)==j*j,'normalized triangular weights')
            coefficients+=len(weights)
            for n in range(-((q-1)//4),(q-1)//4+1):
                # Interval h+n lies in (0,q), equivalent to no residue zero.
                require(0<l+n<=u+n<q,'low Fourier alias')
                aliases+=1
    rng=Random(1829)
    for _ in range(512):
        q=rng.randrange(16,10**70)
        certify(q,q//4,Fraction(15,4))
        checked+=1
    reject=0
    for q,j,b in [(19,4,Fraction(7,2)),(60,20,Fraction(15,4)),(15,3,Fraction(15,4))]:
        try:
            certify(q,j,b)
        except ValueError:
            reject+=1
        else:
            raise RuntimeError('negative control incorrectly accepted')
    require(worst==(Fraction(15,4),19),'sharp finite worst case')
    print(json.dumps(dict(exact_q_cases=checked,exact_coefficient_checks=coefficients,exact_low_frequency_no_alias_checks=aliases,negative_controls_rejected=reject,largest_weight_norm=str(worst[0]),at_q=worst[1]),sort_keys=True))
if __name__=='__main__': main()
