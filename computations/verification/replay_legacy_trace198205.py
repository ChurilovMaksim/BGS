if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd
from pathlib import Path
import json, random
import sympy as S
root=(Path(__file__).resolve().parents[2]/'computations/verification/lineF/logs')
# Use exact decimal conservative published spectral enclosures (not archived midpoint values).
# λ ∈[5.8284271247461900,5.8284271247461902], sqrtλ=1+sqrt2.
lo=F('5.8284271247461900'); hi=F('5.8284271247461902')
assert (lo-3)**2<8<(hi-3)**2
sqlo=F('2.4142135623730949');sqhi=F('2.4142135623730952')
assert (sqlo-1)**2<2<(sqhi-1)**2
grids=[
 ('1.25','1.708750','215.28','12.40','1',13,31),
 ('1.5','1.810900','324.85','15.24','1',13,19),
 ('1.75','1.880799','487.67','18.67','1',13,15),
 ('2','1.9154712','730.15','22.94','1',13,15),
 ('2.25','1.909830','1336.51','37.60','1.45',31,31),
 ('2.5','1.866601','1990.37','47.00','1.45',35,35)]
def hm(m):
 a,b=1,7
 for _ in range((m-3)//2):a,b=b,6*b-a
 return b
for eta,mu,TV,TE,r,m0,m1 in grids:
 d=json.loads((root/f'bounds_eta{eta}.json').read_text());mu,TV,TE,r=map(F,[mu,TV,TE,r])
 assert mu<=F(str(d['mu_lo']))*(1-F(1,2**48))
 assert TV>=F(str(d['T_V']))*(1+F(1,2**48)) and TE>=F(str(d['T_E']))*(1+F(1,2**48))
 T=4*(TV+TE)
 if eta=='2':
    assert 4*(F(str(d['T_V']))+F(str(d['T_E'])))*(1+F(1,2**48))<F('3012.30')
    T=F('3012.30')
 def z(m):return (1-lo**(-m))*(mu**m-T*r**(m-1))/2
 def ff(m):return z(m)**2/(2*m*(hm(m)-1))
 assert z(m0)>0 and z(m0-2)<0 and mu>r
 assert ff(m1)>F(5,2)
 # factorized closed-form lower bound, denominator 2(h−1)<sqrtλ^m.
 C=(1-lo**(-m1))**2*(1-T*r**(m1-1)/mu**m1)**2/4; g=mu*mu/sqhi
 assert g>1 and g*g*m1/(m1+2)>1
 assert all(ff(m+2)>ff(m) for m in range(m0,99,2))
 if eta=='2':assert ff(15)>F('6.03') and 2*ff(15)-4>F('8.06') and C>F('.169') and g>F('1.5197')
 if eta=='1.25':assert ff(31)>F('2.927')
 print('scalar grid',eta,'m0',m0,'m1',m1,'F/(2m)',float(ff(m1)),'C,g',float(C),float(g))
# G1/G1 prime automaton: compute exact P and phase, arbitrary b including negative.
rng=random.Random(203);checks=0;bad=0
for m in range(5,20,2):
 h=hm(m);y=int(S.integer_nthroot((h*h+1)//2,2)[0])
 ps=[y,3*y-2*h]
 for j in range(2,m):ps.append(6*ps[-1]-ps[-2])
 H=S.Matrix(m,m,lambda i,j:6*(i==j)-(j==(i+1)%m)-(j==(i-1)%m)).inv()
 for _ in range(100):
    n=[rng.randint(-5,5) for _ in range(m)]
    P=sum(ps[abs(i-j)]*n[i]*n[j] for i in range(m) for j in range(m))
    q=F(sum(H[i,j]*n[i]*n[j] for i in range(m) for j in range(m)))
    assert P==4*h*q
    b=rng.choice([2,4,8,16,17,49,-7,-16]);nu=rng.randrange(1,2*h)
    while gcd(nu,2*h)!=1:nu=rng.randrange(1,2*h)
    a=(b*nu)%(2*h);k=(b*nu-a)//(2*h)
    u=w=p=0
    for x in n:
        p=(p+ps[0]*x*x+2*x*u)%abs(b)
        u,w=(6*u-w+x*ps[1])%abs(b),(u+x*ps[0])%abs(b)
    assert (p-P)%b==0
    assert (-F(nu*P,2*h)-(-F(2*a,b)*q-F(k*p,b))).denominator==1
    checks+=1
print('G2 automaton exact word/phase cases',checks)
# G3 complete square and quadratic Gauss norms over odd prime/composite d via exact group ring
checks=0;nc=0
for d in [3,5,7,9,15,21,25,27,35,41,49,63,77,81,121,217,287]:
 for t in [t for t in range(1,min(d,8)) if gcd(t,d)==1]:
    ti=pow(t,-1,d)
    # one-dimensional quadratic Gauss sums norm group-ring independent of roots evaluation
    for coef in [t,-2*t]:
        a=Counter(coef*x*x%d for x in range(d)); z=Counter()
        for i,u in a.items():
            for j,v in a.items():z[(i-j)%d]+=u*v
        # change variables x−y,x+y -> sum e(coef u v); zero at u=0 else geometric sum.
        # group ring histogram equals d times delta0 plus uniform multiples per nonzero u.
        expected=Counter()
        for u in range(d):
            for v in range(d):expected[coef*u*v%d]+=1
        assert z==expected and sum(z.values())==d*d
        nc+=1
    for _ in range(100):
        x,y,b,c=[rng.randrange(d) for _ in range(4)]
        # βγ trace=2(bx+2cy), conjugate beta=(b,-c)
        lhs=t*(x*x-2*y*y)+2*(b*x+2*c*y)
        rhs=t*((x+ti*b)**2-2*(y-ti*c)**2)-ti*(b*b-2*c*c)
        assert (lhs-rhs)%d==0
        checks+=1
print('G3 exact group-ring Gauss controls',nc,'completed square cases',checks)
# Weighted trace counterexample: noncommuting mark sees Jordan polynomial.
mu=F(2);A=S.Matrix([[mu,0],[1,mu]]);u=S.Matrix([1,0]);v=S.Matrix([[1,1]])
for m in range(1,11):assert (v*A**m*u)[0]==mu**m+m*mu**(m-1)
print('Jordan partial-trace negative control verified')
