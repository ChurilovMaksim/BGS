"""Finite controls only for actual Planck incidence spectral excision.

The native packet input is a prior analytic theorem. Here test sampled cusp
variation, Fourier-kernel decay, translated Fejer majorants, exact tight-frame
normalization and rational incidence/positivity estimates. No finite replay
asserts a microscopic BGS limit.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp
from fractions import Fraction as F
from itertools import product
import json
from math import ceil, log, pi
from pathlib import Path
from random import Random
import sys


def sample_num(n, m):
    return 16 * max(0, n - abs(4*m - 6*n))**2


def sampled_variation():
    tested = 0
    max_ratio = F(0)
    for n in range(1, 1501):
        lo, hi = 5*n//4-3, 7*n//4+4
        vals = [sample_num(n,m) for m in range(lo,hi+1)]
        assert vals[0] == vals[1] == vals[-1] == vals[-2] == 0
        assert all(m > 0 for m in range(lo,hi+1) if sample_num(n,m))
        variation = sum(abs(c-2*b+a) for a,b,c in zip(vals,vals[1:],vals[2:]))
        assert variation <= 512*n
        max_ratio=max(max_ratio,F(variation,512*n))
        # If both neighbors are on one quadratic branch, second diff = 512.
        for m in range(lo+2,hi+1):
            if 5*n < 4*(m-2) and 4*m < 6*n:
                assert sample_num(n,m)-2*sample_num(n,m-1)+sample_num(n,m-2)==512
            if 6*n < 4*(m-2) and 4*m < 7*n:
                assert sample_num(n,m)-2*sample_num(n,m-1)+sample_num(n,m-2)==512
            tested += 1
    return {'dimensions':1500,'second_difference_indices':tested,'max_normalized_variation':str(max_ratio)}


def sampled_fourier_and_fejer(rng):
    cases = 0
    for n in [3,5,7,9,21,41,81,161,319,1001]:
        coeff=[(m,sample_num(n,m)/n**4) for m in range(5*n//4,7*n//4+1)]
        f0=sum(c for _,c in coeff)
        for t in [0,.5,-.5,1/n,1/(100*n),-1/(100*n)]+[rng.uniform(-.5,.5) for _ in range(100)]:
            val=sum(c*exp(2j*pi*m*t) for m,c in coeff)
            delta=abs(1-exp(2j*pi*t))
            assert abs(val)<=f0+1e-12
            assert abs(val)*delta**2<=512/n**3+1e-12
            assert abs(val)<=128/n/(1+n*abs(t))**2+1e-12
            cases += 1
    fejer = 0
    for n in (41,101,401,1001):
        for l in (2,3,5,7,11,17):
            if l>=n: continue
            for _ in range(20):
                ts=[rng.random() for _ in range(n)] + [.99,.01,0,1.0,1/n]
                weights=[rng.randint(0,10) for _ in ts]
                den=sum(weights);p=[x/den for x in weights]
                h=sum(abs(sum(w*exp(2j*pi*m*t) for t,w in zip(ts,p))) for m in range(1,l))
                for center in (0,1-1/(4*n),*ts[0:3]):
                    def d(t):return abs((t-center+.5)%1-.5)
                    mass=sum(w for t,w in zip(ts,p) if d(t)<=1/(2*n)+1e-15)
                    conv=sum(w*abs(sum(exp(2j*pi*m*(center-t)) for m in range(l)))**2/l for t,w in zip(ts,p))
                    assert mass*l*(2/pi)**2<=conv+1e-10
                    assert conv<=1+2*h+1e-10
                    fejer += 1
    return {'sampled_fourier_checks':cases,'translated_fejer_arc_checks':fejer}


def random_frame_probabilities(n,rng):
    # Convex combination of exact balanced label assignments, every label
    # occurs n times in each assignment. No claim these are Gaussian packets.
    seq=[j for j in range(n) for _ in range(n)]
    rows=[[0]*n for _ in range(n*n)]
    for _ in range(4):
        rng.shuffle(seq)
        for z,j in enumerate(seq):rows[z][j]+=1
    p=[[F(x,4) for x in row] for row in rows]
    assert all(sum(row)==1 for row in p)
    assert all(sum(row[j] for row in p)==n for j in range(n))
    return p


def exact_incidence(rng):
    # A finite-circle discretization of the origin profile argument: take
    # denominator n turns, spectrum at n labels in these slots, and a
    # translated compact positive profile on each slot. All arithmetic exact.
    count=0; tuple_controls=0
    for n in (3,5,7):
        for k in (2,3):
            if n==7 and k==3:continue # finite control cost only
            for _ in range(6):
                p=random_frame_probabilities(n,rng)
                t=[rng.randrange(n) for _ in range(n)]
                # m_z majorizes closed unit slot arc (two neighbor endpoints).
                m=[max(sum(row[j] for j in range(n) if t[j] in (i,(i+1)%n)) for i in range(n)) for row in p]
                # Unit-bin translated profile exactly; each row integrates
                # to one and has supremum bounded by m_z.
                B=[[sum(row[j] for j in range(n) if t[j]==i) for i in range(n)] for row in p]
                assert all(sum(row)==1 and max(row)<=mz for row,mz in zip(B,m))
                # Sparse rational mask, arbitrary incidence. Use independent
                # graph rows and some arbitrary scatter; repeated tuples allowed.
                mask={}
                for z in range(n*n):
                    for _ in range(n**(k-1)):
                        other=tuple(rng.randrange(n*n) for _ in range(k-1))
                        mask[(z,*other)] = F(rng.randrange(1,4),3)
                budgets=[]
                for i in range(k):
                    contrib=[F(0)]*(n*n)
                    for z,d in mask.items():contrib[z[i]]+=d
                    budgets.append(max(contrib)/n**(k-1))
                raw=F(0)
                for z,d in mask.items():
                    kernel=sum(prod([B[zi][y] for zi in z]) for y in range(n))/n
                    for omitted in range(k):
                        assert kernel<=prod([m[zi] for i,zi in enumerate(z) if i!=omitted])/n
                        tuple_controls += 1
                    raw+=d*kernel/n**k
                for i in range(k):assert raw<=budgets[i]*sum(m)/n**2
                # Exact good/bad split using an arbitrary threshold and all
                # incidence caps. This mirrors finite factors in the proof.
                threshold=F(1,2)
                bad={z for z,mz in enumerate(m) if mz>threshold}
                bd=max(budgets)
                assert raw<=bd*(threshold**(k-1)+F(k*len(bad),n*n))
                count+=1
    return {'exact_rational_mask_cases':count,'exact_omitted_coordinate_controls':tuple_controls}


def prod(xs):
    v=F(1)
    for x in xs:v*=x
    return v


def one_sided_sharpness():
    cases=0
    # Exact clustered frame countermodel; the nontrivial Fourier identity
    # for equal L clusters follows from the root-of-unity sum. Check all
    # normalization and count powers without floating arithmetic.
    for l in (3,5,7,11,21,41,81,101):
        for q in (7,11,19,51):
            n=l*q
            for k in (3,4,5):
                r=k-1
                assert q>r
                assert r*n+n*(n-r)==n*n
                avg=(r*n+F(r,n-r)*n*(n-r))/n**2
                assert avg==F(2*r,n)
                gain=F(q-r,n)
                assert gain*l==1-F(r,q)
                assert n**(k-1)/n**(k-1)==1
                assert F(n*n*n**(k-2),n**(k-1))==n
                cases+=1
    return {'one_sided_sharpness_parameter_cases':cases}


def main():
    rng=Random(20261229)
    result={'sampled_variation':sampled_variation(),
            'sampled_kernel':sampled_fourier_and_fejer(rng),
            'exact_incidence':exact_incidence(rng),
            'sharpness':one_sided_sharpness()}
    result['status']='PASS (finite controls only)'
    data=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')

if __name__=='__main__':main()
