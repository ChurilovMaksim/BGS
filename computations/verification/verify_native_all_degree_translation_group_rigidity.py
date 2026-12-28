"""Finite arithmetic controls: literal anchors, noncollinear bracket route,
balanced equality partitions and finite prime-grid analogue. Not smooth-flow
closure or a proof of semiclassical limits. Pure Python; no external packages.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import permutations
from collections import Counter

def main():
    # Ordinary-half vertical mode is r(q+1/2), whose constant coefficient is r0.
    r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),6:F(-1,4),-6:F(-1,4),8:F(-1,4),-8:F(-1,4)}
    g10=(r[1]/10,-(r[0]-r.get(2,0))/200)
    g01=(F(-3,1000),F(-4,1000))
    assert g10==(F(1,20),F(-1,200))
    assert sum(t*t for t in g01)==F(1,200)**2
    assert all(sum(t*t for t in a)>=F(1,1000)**2 for a in [g10,g01])
    tau=F(1,10**80)
    assert 2*10**10*tau*tau<F(1,1000)*tau # ample even without 2pi
    print('literal two Fourier anchors and explicit error margin PASS')

    def det(a,b):return a[0]*b[1]-a[1]*b[0]
    def add(a,b):return (a[0]+b[0],a[1]+b[1])
    for R in [1,2,5,16,32]:
        S={(1,0),(-1,0),(0,1),(0,-1)}
        def bracket(a,b):
            assert a in S and b in S and det(a,b)!=0
            S.add(add(a,b))
        for signx in [-1,1]:
            for signy in [-1,1]:
                for i in range(R):bracket((i*signx,signy),(signx,0))
                for i in range(1,R+1):
                    for j in range(1,R):bracket((i*signx,j*signy),(0,signy))
                    bracket((i*signx,signy),(0,-signy))
                for j in range(1,R+1):bracket((signx,j*signy),(-signx,0))
        assert S=={(i,j) for i in range(-R,R+1) for j in range(-R,R+1) if i or j}
    print('all nonzero modes in 65x65 grid generated from exact two axes PASS')
    # Direct adverse control: along one axis the determinant is always zero.
    assert all(det((m,0),(n,0))==0 for m in range(-10,11) for n in range(-10,11))

    def parts(n):
        if n==0:
            yield ()
        else:
            for p in parts(n-1):
                yield p+((n-1,),)
                for j in range(len(p)):
                    yield p[:j]+(p[j]+(n-1,),)+p[j+1:]
    for k in range(1,6):
        counts=Counter()
        for pi in parts(2*k):
            net=[sum(1 if i<k else -1 for i in b) for b in pi]
            balanced=all(c==0 for c in net)
            if balanced:
                pairs=[]
                for b in pi:
                    pp=[i for i in b if i<k]; mm=[i for i in b if i>=k]
                    assert len(pp)==len(mm)
                    pairs.extend(zip(pp,mm))
                assert sorted(i for i,j in pairs)==list(range(k))
                assert sorted(j for i,j in pairs)==list(range(k,2*k))
            else:
                # On prime grid > largest nonzero block charge, varying that block
                # coordinate makes all 41 residues equally frequent.
                c=next(c for c in net if c)
                assert len({c*x%41 for x in range(41)})==41
            counts[balanced]+=1
        assert counts[True]>=1 and (k==1 or counts[False]>0)
        print(f'k={k}: balanced={counts[True]}, unbalanced={counts[False]}, bijection/mass controls PASS')
    # Counterexample to using the finite composite grid without checking units;
    # does not contradict continuous torus Haar invariance under multiplication.
    assert len({3*x%9 for x in range(9)})==3
    print('one-axis and finite-composite adversarial controls PASS')

if __name__ == "__main__":
    main()
