"""Finite exact localization/mixing controls, and a numerical ordinary-Weyl alias check only."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp
from fractions import Fraction as Q
from itertools import product
from math import pi


def partition_tests():
    matched=tests=0
    for d,cell in ((12,3),(18,3),(24,4),(30,5)):
        # Eight independently translated circular partitions, amplitudes 1/2.
        # Cubes sum to one pointwise, while squares sum to two, at every point.
        supports=[]
        for shift in range(8):
            for i in range(d//cell):
                supports.append({(shift+cell*i+j)%d for j in range(cell)})
        assert all(sum(x in C for C in supports)*Q(1,8)==1 for x in range(d))
        sum_hs=sum(Q(len(C),4*d) for C in supports)
        assert sum_hs==2
        constant=sum(Q(len(C),4*d)**2 for C in supports)
        full=sum(Q(len(C),16*d) for C in supports)
        assert constant == Q(cell,2*d) and full==Q(1,2)
        overlaps=[]
        for s in range(d):
            ov=sum(Q(sum(((x+s)%d in C) for x in C),16*d) for C in supports)
            overlaps.append(ov)
            for phase in (lambda j: 1, lambda j: (-1)**j, lambda j: (-1)**(j//3)):
                # C_s e_j = phase(j) e_(j+s). Exact normalized trace and HS overlap.
                tau=Q(sum(phase(j) for j in range(d) if (j+s)%d==j),d)
                assert tau**2 <= sum_hs*ov
                for degree in (2,3,7,103):
                    assert abs(tau)**degree <= tau**2
                tests+=1
        # The random word adds shift s distributed according to (delta0+uniform)/2.
        # Direct word convolution and separate constant/centered formula must agree.
        law=[Q(int(s==0)) for s in range(d)]
        increment=[Q(1,2*d)+(Q(1,2) if s==0 else 0) for s in range(d)]
        for t in range(7):
            mean=sum(p*x for p,x in zip(law,overlaps))
            assert mean == constant+(full-constant)*Q(1,2)**t
            assert law[0] <= sum_hs*mean
            # A true identity word survives; the centered estimate is for the mean.
            assert overlaps[0]==full and law[0]>0
            law=[sum(law[(s-m)%d]*increment[m] for m in range(d)) for s in range(d)]
            matched+=1
    return tests,matched


def weyl_product_tests():
    seen=0
    for N in (3,5,9,13):
        labs=((0,1),(1,0),(1,1),(N+1,-2),(-2*N,3+N))
        def Weyl(k,j):
            a,b=k
            return ((j+a)%N,exp(1j*pi*(2*b*j+a*b)/N))
        for k,l in product(labs,repeat=2):
            a,b=k;c,d=l
            ph=exp(1j*pi*(b*c-a*d)/N)
            assert abs(ph-1)<=pi*abs(b*c-a*d)/N+3e-13
            for j in range(N):
                s,u=Weyl(l,j); ss,v=Weyl(k,s)
                zz,w=Weyl((a+c,b+d),j)
                assert ss==zz and abs(u*v-ph*w)<3e-12
                seen+=1
    return seen


def outlier_not_gap():
    # A model with positive but polynomially vanishing rank of unit outliers.
    # This defeats any deduction of a full norm gap from a power count alone.
    for n in range(4,17):
        dim=4**n
        exceptional=2**n
        assert Q(exceptional,dim)==Q(1,2**n) and exceptional>0
        assert Q((dim-exceptional),dim)<1
    return 13


if __name__=="__main__":
    tests,laws=partition_tests()
    print(f"PASS cubic HS localization and growing-degree certificate: {tests} signed finite shifts, eight overlapping partitions")
    print(f"PASS averaged return decomposition: {laws} exact rational convolution laws; identity-word counterexample to a wordwise bound")
    print(f"PASS ordinary lifted Weyl product with aliases: {weyl_product_tests()} numerical basis comparisons")
    print(f"PASS polynomial-rank without norm-gap negative controls: {outlier_not_gap()} dimensions")
    print("SCOPE: no computed native gap, no universal numeric exponent, no exclusion of individual exceptional states.")
