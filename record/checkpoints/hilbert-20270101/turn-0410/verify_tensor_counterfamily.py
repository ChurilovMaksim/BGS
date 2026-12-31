"""Finite exact cross-check: GL3 patterns and highest-weight inversion, not Weyl integration."""
if not __debug__:
    raise RuntimeError("Run without -O or -OO; exact checks must not be disabled.")
from collections import Counter
from itertools import permutations
from fractions import Fraction
import json

def patterns(s):
    k=s-1; w=Counter()
    for a in range(k,2*k+1):
        for b in range(k+1):
            for z in range(b,a+1):
                w[z,a+b-z,3*k-a-b]+=1
    assert sum(w.values())==s**3
    return w

def moment(s):
    c=Counter(); w=patterns(s)
    for (a,b,d),u in w.items():
        for (x,y,z),v in w.items():
            c[a+x,b+y,d+z]+=u*v
    num=Counter()
    for p in permutations((2,1,0)):
        e=sum(p[i]<p[j] for i in range(3) for j in range(i+1,3))
        for (x,y,z),v in c.items():
            a=x+p[0];b=y+p[1]; d=z+p[2]
            if a>b>d: num[a-2,b-1,d]+=(-1)**e*v
    assert min(num.values())>=0
    assert sum(v*((a-b+1)*(b-d+1)*(a-d+2)//2) for (a,b,d),v in num.items())==s**6
    return sum(v*v for v in num.values())
def ct(s):
    t=lambda h:max(s-abs(h),0)
    return sum((2*t(h)-t(h+s)-t(h-s))**3 for h in range(-2*s,2*s+1))
def gt_controls():
    out=[]
    for s in range(1,11):
        m=moment(s); c=ct(s)
        assert 6*m==c==2*s**2*(s**2+2)
        out.append([s,s**3,m])
    for s in range(1,501):
        assert ct(s)==2*s*s*(s*s+2)
    for m in range(2,250):
        high=2*(m-1); low=-2
        assert Fraction(high+(m-1)*low,m)==0
        assert Fraction(abs(high)+(m-1)*abs(low),m)==Fraction(4*(m-1),m)
        assert Fraction(high**2+(m-1)*low**2,m)==4*(m-1)
        assert Fraction((high-low)**2,4*m)==m
    return out
if __name__=="__main__":
    print(json.dumps({"Gelfand_Tsetlin_SU3_ord_dim_F2":gt_controls(),"constant_term_scales":500,"exact_rare_and_rotation_cases":248},indent=2))
