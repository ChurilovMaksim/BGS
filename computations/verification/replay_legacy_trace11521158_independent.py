if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
import math
count=0
for n in range(1,81):
    D=Q(2*n**3+n,3)
    for m in range(2*n+3):
        c=sum(max(0,n-abs(t))*max(0,n-abs(m-t)) for t in range(-n,n+1))
        expected=D-n*m*m+Q(m**3-m,2) if m<=n else Q((2*n-m)**3-(2*n-m),6) if m<=2*n else 0
        assert c==expected,(n,m,c,expected)
        if n>1:
            old=sum(max(0,n-1-abs(t))*max(0,n-1-abs(m-t)) for t in range(1-n,n))
            assert Q(c,D)>=Q(old,Q(2*(n-1)**3+n-1,3))
        count+=1
print('PASS exact discrete Jackson convolution and monotonicity:',count)
for p in (3,5,7,11):
    for ds in ((0,),(0,1),(0,1,2),(0,0,3),(0,2,2,3)):
        # inverse synthetic comb from largest valuation one can recover all Smith exponents
        alpha=[p**(-sum(max(0,k-d) for d in ds)) for k in range(10)]
        differences=[round(math.log(alpha[k-1]/alpha[k],p)) for k in range(1,10)]
        assert differences==[sum(d<k for d in ds) for k in range(1,10)]
print('PASS synthetic prime-power Smith recovery')
