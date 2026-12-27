if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
# 1033 exponent ledger using exponents in h,d,sigma_i.
# coefficients amplitude times sqrt labels and nuclear gain
def add(*vs):return tuple(map(sum,zip(*vs)))
A2=(3,-2,F(-1,2),F(-1,2),0)
sqrt_labels=(-1,F(3,2),F(3,2),0,0)
gain=(0,F(1,2),1,0,0)
assert add(A2,sqrt_labels,gain)==(2,0,2,F(-1,2),0)
A3=(3,-3,F(-1,2),F(-1,2),F(-1,2))
assert add(A3,sqrt_labels,gain)==(2,-1,2,F(-1,2),F(-1,2))
# coarse high radial moments and cusp loss
for r in [F(5,2),F(3),F(7,2),F(4),F(7)]:
 # h^(2r−2)rho^(5−2r)*(h/rho^4)^((2−r)/3)
 a=2*r-2+(2-r)/3
 b=5-2*r-4*(2-r)/3
 assert a==(5*r-4)/3 and b==(7-2*r)/3
 assert a+b/4==(6*r-3)/4
# 1035 strict analytical guards for cusp ratios, contraction, fourth
assert F(362)*F('.8')**3+F('1.2')*(F('.8')**2+F('.8'))<220
assert 220*F('1.3')**3-F('1.2')*(F('1.3')**2+F('1.3'))>362
assert 3*220*F('.8')**2-F('2.4')*F('1.3')-F('1.2')>400
assert (F('308.7')*F('.245')**2/2+F('42.4')+10+F('.4')+2*F('2.85'))/F('308.7')<F('.23')
assert 3*139**2/F('.125')>460000
assert 2600*(F('1.3')**4+1)+3*(4*F('1.3')**3+6*F('1.3')**2+4*F('1.3'))<11000
# 1037 fine-block fixed stack and rates
assert 3*10**5*F(1,10**80)*(49**39-1)/48<F('6.25e-11')
assert F(-1,2)*38-2==-21
assert max(c-21 for c in range(1,15))==-7
assert F('0.21')*4<1 and 5*(F('.21')-F('.001'))>1
# 1039 explicit reciprocal and log bounds in d<=.002
D=F('.002'); R=3/(1-D); delta=3*D+R*D**2
# q^{-1}=1+(dX-d²R)+(dX-d²R)^2/q.
assert R+(3+R*D)**2/(1-delta)<F('12.2')
# log weight |logw|/D; use total |sum logj + logq| <= sum of absolutes
C=(3/(1-D)+(3+R*D)/(1-delta))/2
# exp(z)−1 <= z/(1−z)
assert C/(1-C*D)<F('3.1')
assert 1/(1-C*D)<F('1.007')
assert F('12.2')*F('1.007')+4*F('3.1')<25
# 1039 rank conversion gives normalized trace exponent −31/12.
assert F(-2)+F(1,12)+F(1,3)-1==F(-31,12)
print('1033 mixed/vertical exponent ledger; 1035 cusp moments and strict guards; 1037 stack, determinant and cutoff; 1039 rational profile and rank bounds PASS')
