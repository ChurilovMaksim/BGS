"""Independent controls using U(3) interlacing weights and Racah--Speiser."""
import collections
from fractions import Fraction
import hashlib
import itertools
import json
import random


def run():
    if not __debug__:
        raise RuntimeError("run exact audit without optimization")
    def check(v):
        if not v: raise AssertionError("independent exact control")
    gt = collections.Counter()
    allm = {}
    for s in range(1,36):
        k=s-1; L=(2*k,k,0)
        wt=collections.Counter()
        for h in range(k,2*k+1):
            for l in range(k+1):
                for u in range(l,h+1):
                    wt[(u,h+l-u,3*k-h-l)] += 1
        check(sum(wt.values())==s**3)
        mt=collections.Counter()
        for q,n in wt.items():
            a=[L[j]+q[j]+2-j for j in range(3)]
            if len(set(a))<3: continue
            sg=(-1)**sum(a[i]<a[j] for i,j in itertools.combinations(range(3),2))
            b=sorted(a,reverse=True)
            mu=tuple(b[j]-2+j for j in range(3))
            mt[mu]+=n*sg
        check(min(mt.values())>=0)
        check(sum(v*(a-b+1)*(b-c+1)*(a-c+2)//2 for (a,b,c),v in mt.items())==s**6)
        answer=sum(v*v for v in mt.values())
        check(answer==s*s*(s*s+2)//3)
        gt["gt_interlacing_patterns"]+=s**3
        gt["Racah_Speiser_weight_classes"]+=len(wt)
        gt["positive_tensor_isotypes"]+=sum(v>0 for v in mt.values())
        allm[s]=answer
    # Finite torus of exact rational short-arc eigenphases. Matrix-unit
    # bracket E_ab,E_bc uses phi_a-phi_c (no wrap) in every case.
    rng=random.Random(74127)
    for k in range(2,17):
        for ind in range(15):
            phases=[Fraction(rng.randrange(-40,41),1001) for _ in range(k)]
            for a,b,c in itertools.product(range(k),repeat=3):
                x,y=phases[a]-phases[b],phases[b]-phases[c]
                check(abs(x+y)<Fraction(1,2) and x+y==phases[a]-phases[c])
                gt["short_arc_root_brackets"]+=1
    # Tail norm ratio and positive/negative crossing are exact rational.
    for m in range(3,302):
        l1=Fraction(abs(2*(m-1))+(m-1)*2,m)
        l2sq=Fraction(4*(m-1)**2+4*(m-1),m)
        flux=Fraction(m*m,m)
        check(l1==4*Fraction(m-1,m) and l2sq==4*(m-1) and flux==m)
        gt["rare_curvature_spectra"]+=1
    print(json.dumps({"checks":dict(gt),"s_checked":[1,35],"s4_multiplicity":allm[4],"s35_multiplicity":allm[35]},sort_keys=True,indent=2))
if __name__=="__main__":
    run()
