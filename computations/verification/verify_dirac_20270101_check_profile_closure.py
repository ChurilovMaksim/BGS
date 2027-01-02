"""Finite comparison-side tests; they never substitute another process for the physical map."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from pathlib import Path
import math
import hashlib

BASE=Path(__file__).resolve().parents[2]/"mathematics/fixed-map"
proofs={"profile_closure_quantized_ramp.md":"83918a4e3325219d88d5f91043194ab0d5cef491982bea921728a27304e8caf5",
        "fermi_exchange_rigidity.md":"ff26098b8f83fab4ae2b23f8ea0282fb9ffaa3e676c1f11ef92e41f65be25c77",
        "native_negative_association_contrast.md":"7f168c0afcde5e7247f6ccd396b073dc0bfce9e78b8d1da9ac8fe41af3714bd4"}
assert all(hashlib.sha256((BASE/f).read_bytes()).hexdigest()==sha for f,sha in proofs.items())

def sign(p):return (-1)**sum(p[j]<p[i] for i in range(len(p)) for j in range(i+1,len(p)))
def det(A):
    return sum(sign(q)*math.prod(A[i][j] for i,j in enumerate(q)) for q in permutations(range(len(A))))

def test_cycles():
    # c2=c0+2(c1-c0), so many cross-edge scalar-sum resonances; true vector currents matter.
    ds=(Q(1,5),Q(1,3),Q(1,4)); dust=1-sum(ds); carriers=(0,7,14)
    def K(z,i,j):
        return ds[z]/(1+(z+1)*(i-j)**2)
    counts=[0,0,0]
    for k in range(1,6):
        actual=Q(0);ind=Q(0)
        for q in permutations(range(k)):
            nonfixed=[i for i in range(k) if q[i]!=i]
            for lb in product(range(3),repeat=len(nonfixed)):
                L=dict(zip(nonfixed,lb));v=[0]*k
                for i,z in L.items():v[i]+=carriers[z];v[q[i]]-=carriers[z]
                assert sum(v)==0
                mono=all(L[i]==L[q[i]] for i in nonfixed)
                assert mono==(not any(v))
                counts[0]+=1
                if any(v):counts[1]+=1;continue
                actual+=sign(q)*math.prod(K(z,i,q[i]) for i,z in L.items())
        # independently assign source to each observation vertex. Poisson label 3 only has singles.
        mind={}
        for labels in product(range(4),repeat=k):
            val=dust**sum(z==3 for z in labels)
            for z in range(3):
                group=tuple(i for i in range(k) if labels[i]==z);key=z,group
                if key not in mind:mind[key]=det([[K(z,i,j) for j in group] for i in group])
                val*=mind[key]
            ind+=val
        assert actual==ind
        counts[2]+=1
    return counts

def test_bands():
    nr=0
    for bit in range(1,2**11):
        cells=[i for i in range(11) if (bit>>i)&1]
        runs=sum((i-1) not in cells for i in cells)
        assert len(cells)-len(set(cells)&{i+1 for i in cells})==runs
        # Fractional translation of a cell set: each cell intersects only its copy and next occupied cell.
        for delta in (Q(1,2),Q(1,7),Q(3,5)):
            cover=sum(1-delta+(delta if i+1 in cells else 0) for i in cells)
            assert (len(cells)-cover)/delta==runs
            nr+=1
    # Diffuse residual with large isolated Fourier frequencies has exact L²=2/d over [-1,1]
    # by Fourier orthogonality while its transform at 1 is exactly 1.
    for d in (3,17,41,97):
        S=[7*i for i in range(d)]
        assert 2*Q(sum(x==y for x in S for y in S),d*d)==Q(2,d)
        assert all(x%1==0 for x in S)
    # Shifted fuzzy symbol of mass 1 on [0,2] at height 1/2; S(0)=1/2 not zero.
    assert 1-2*Q(1,2)**2==Q(1,2)
    for p in (Q(1,9),Q(1,3),Q(2,3)):
        for t in (Q(1,10),Q(1,19)):
            mixed=(1-p)*t+p*(2*t)
            assert mixed/t==1+p
    return nr

def test_rearrange():
    # Nonnegative discrete autocorrelation of a symmetric quadratic tent; exact finite inequality.
    pulse={i:(5-abs(i))**2 for i in range(-4,5)}
    a=lambda h:sum(v*pulse.get(i+h,0) for i,v in pulse.items())
    cache={h:a(h) for h in range(17)}
    assert all(cache[i]>=cache[i+1] for i in range(16))
    nc=0
    for length in range(2,7):
        ref=sum(cache[j-i] for i in range(length) for j in range(i+1,length))
        for idx in combinations(range(12),length):
            obs=sum(cache[idx[j]-idx[i]] for i in range(length) for j in range(i+1,length))
            assert ref>=obs
            assert (ref==obs)==(idx[-1]-idx[0]==length-1)
            nc+=1
    return nc

def test_native():
    D=Q(41,5); A33=Q(24914,100000); A32=D/10000
    low=[]
    for a,A,m,target in ((8,A33,128,Q(18,1000)),(3,A33,200000,0),(1,A32,512,0)):
        R=Q(a,2);g=Q(a,4)-D*A/a
        excess=2*g**3/(3*D*R**2)-Q(1,m)
        assert excess>target and 0<g<D/2
        low.append(float(excess))
    # exponent-free conservative e^1.99>1/.137 by rational Taylor lower sum.
    t=Q(199,100)
    assert sum(t**k/math.factorial(k) for k in range(13))>Q(1000,137)
    native=1-Q(7,2)/D-Q(4,3)*(1-Q(96415,100000))
    assert native-Q(137,1000)>Q(388,1000)
    return low
print("proofs",proofs)
print("cycle assignments, resonant-scalar but nonzero-vector controls, exact partition equalities:",test_cycles())
print("one-sided slope rational controls:",test_bands())
print("rank-gap exchange/strict consecutive predecessor controls:",test_rearrange())
print("true finite-level NA expectation gaps vs unknown-mixture law lower bounds:",test_native())
print("PASS: classifier/finite comparators only; native C membership and R_* are open.")
