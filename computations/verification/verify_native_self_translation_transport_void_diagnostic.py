"""Finite exact circular transport/count identity and weak-periodicity controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import permutations
from collections import defaultdict
from random import Random
import json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linear_sum_assignment


def count_law(xs,s):
    n=len(xs);s=F(s)
    if s==0:return {0:F(1)}
    if s==n:return {n:F(1)}
    # Q_s(x) is the count of label-forward oriented length-s arcs at x.
    breaks=sorted({F(0),F(n),*xs,*[(x+s)%n for x in xs]})
    law=defaultdict(F)
    for a,b in zip(breaks,breaks[1:]):
        y=(a+b)/2
        q=sum(1 for x in xs if (y-x)%n<s)
        law[q]+=(b-a)/n
    assert sum(law.values())==1 and sum(q*w for q,w in law.items())==s
    return dict(law)


def l1_median(law):
    return min(sum(abs(q-k)*w for q,w in law.items()) for k in law)


def cyclicdist(a,b,n):
    d=abs(a-b)%n;return min(d,n-d)


def brute_cost(xs,s):
    n=len(xs);ys=[(x+s)%n for x in xs]
    C=[[cyclicdist(a,b,n) for b in ys] for a in xs]
    return min(sum(C[i][p[i]] for i in range(n))/n for p in permutations(range(n)))


def assignment_cost(xs,s):
    n=len(xs);x=np.array([float(i) for i in xs]);y=(x+float(s))%n
    delta=np.abs(x[:,None]-y[None,:]);C=np.minimum(delta,n-delta)
    i,j=linear_sum_assignment(C);return sum(C[i,j])/n


def finite_controls():
    rng=Random(20261229);count=0;void=0;frac=0;period=0;repeat=0
    for n in range(2,8):
        for _ in range(25):
            xs=sorted(F(rng.randrange(4*n),4) for i in range(n));repeat+=len(set(xs))<n
            for s in [F(0),F(1,2),F(1),F(3,4),F(2),F(n-1),F(n)]:
                law=count_law(xs,s);pred=l1_median(law);actual=brute_cost(xs,s)
                assert actual==pred
                assert pred>=min(s-s.__floor__(),s.__ceil__()-s)
                frac+=1;count+=1
                if s<=1:
                    assert actual==min(s,s-1+2*law.get(0,F(0)))
                    void+=1
                if s.denominator==1:
                    moment=sum(abs(q-s)*w for q,w in law.items())
                    assert pred<=moment<=2*pred;period+=1
    numeric=0;worst=0.
    for n in (11,19,31,61):
        for _ in range(20):
            xs=[F(rng.randrange(10*n),10) for i in range(n)]
            for s in (F(1),F(2),F(3),F(5,2),F(n,3)):
                law=count_law(xs,s);pred=l1_median(law);num=assignment_cost(xs,s);err=abs(float(pred)-num)
                assert err<1e-10;numeric+=1;worst=max(worst,err)
    return {'exact_circular_bijection_controls':count,'fractional_cost_lower_controls':frac,'void_formula_controls':void,'integer_concentration_controls':period,'repeated_label_configurations':repeat,'larger_Hungarian_controls':numeric,'max_assignment_error':worst}


def crystal_controls():
    vals=[]
    for a in (F(1,3),F(2,3),F(4,5),F(1)):
        for n in (21,41,81,161):
            l=(n-1)//2;h=F(n,l)
            xs=sorted([q*h+r for q in range(l) for r in (F(0),a)]+[a/2])
            law1=count_law(xs,1);law2=count_law(xs,2)
            t1=l1_median(law1);t2=l1_median(law2)
            assert abs(t1-(1-a))<=F(10,n)
            assert t2<=F(10,n)
            vals.append([str(a),n,str(t1),str(t2)])
    return {'odd_crystal_self_transport_controls':len(vals),'values':vals}


def main():
    result={'finite':finite_controls(),'crystal':crystal_controls(),'status':'PASS (finite controls only)'}
    data=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
if __name__=='__main__':main()
