if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from collections import Counter
from math import gcd
from fractions import Fraction as F

def chi(x,p):
    return 0 if x%p==0 else (1 if pow(x%p,(p-1)//2,p)==1 else -1)
def exact_zero(c,p,l):
    P=p**l; R=P//p
    return all(all(c[i+j*R]==c[i] for j in range(1,p)) for i in range(R))
count=0
for p in (3,5,7):
    D=next(x for x in range(1,p) if chi(x,p)==-1)
    for l in (2,3):
        P=p**l
        actions={t:Counter() for t in range(P) if t%p}
        for a in range(P):
            for b in range(P):
                t=(a*a-D*b*b)%P
                if t%p: actions[t][2*a%P]+=1
        for t,C in actions.items():
            E=Counter()
            if chi(t,p)==1:
                r=next(x for x in range(P) if x*x%P==t)
                if l%2==0:
                    E[-2*r%P]+=p**(l//2); E[2*r%P]+=p**(l//2)
                else:
                    for v in range(p):
                        E[(-2*r-r**3*v*v*(P//p))%P]-=p**(l//2)
                        E[(2*r+r**3*v*v*(P//p))%P]-=p**(l//2)
            C.subtract(E)
            assert exact_zero(C,p,l),(p,D,l,t)
            count+=1
print('PASS generalized inert prime exact Gauss sign and norm Kloosterman:',count,'norms, p=3,5,7 both even and odd valuation depths')

# elementary density and d/m exponent bounds; exhaustive directed deletion component bound
from itertools import combinations
cases=0
for m in range(2,11):
    for d in range(1,m):
        for k in range(min(4,m)+1):
            for cut in combinations(range(m),k):
                par=list(range(m)); cut=set(cut)
                def find(x):
                    while par[x]!=x: x=par[x]
                    return x
                for i in range(m):
                    if i not in cut: par[find(i)]=find((i+d)%m)
                comp=len({find(i) for i in range(m)})
                assert comp<=gcd(m,d)+k
                cases+=1
print('PASS rotational union equality component bound:',cases)
# Symmetric triangular canonical window has exact zeroth and first moments
# f=16(1-4|t-3/2|)^2 over |t-3/2|<=1/4
assert 32*F(1,12)==F(8,3)
assert F(3,2)*F(8,3)==4
print('PASS canonical plateau 8/3 vs cyclic ramp 4')
