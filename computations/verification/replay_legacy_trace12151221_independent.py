if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from collections import Counter
from fractions import Fraction as Q
import sympy as S
from itertools import product
# Exact R monomial response via polynomial expansion; test all small p,r,s and clocks.
def ref(N,B):
    c=Counter()
    for i in range(B+1):
        for j in range(B+1-i):
            for a,b in product(range(2),repeat=2):
                if i+j+a+b<=B:c[i+j+a+b,j+a,j+b]+=(-1)**(a+b)
    return c
def project(N,p,r,s,m):
    if r+s>N:return 0
    return (r*s if m==p else 0)+((N-r)*(N-s) if r+s<N and m==p+N-r-s else 0)
count=0
for N in range(2,10):
    R=ref(N,2*N)
    for p in range(2*N+1):
        for r,s in product(range(min(p,N)+1),repeat=2):
            actual=Counter()
            for (i,j,k),v in R.items():
                if p+i>2*N:continue
                a,b=r+j,s+k
                if a+b>N:continue
                actual[p+i]+=v*a*b
                if a+b<N:actual[p+i+N-a-b]+=v*(N-a)*(N-b)
            for m in range(1,2*N+1):
                D=N-r-s
                expect=(r*s*(m==p)+min(max(m-p,0),D)) if D>0 else r*s*(m>=p) if D==0 else 0
                assert actual[m]==expect,(N,p,r,s,m,actual[m],expect)
                count+=1
print('PASS exact triangular reference shifted response:',count)
# raw M prefix mixed-difference and seam split at arbitrary w values, not just tent.
count=0
for N in range(3,15):
    for p in range(1,2*N):
        w=lambda j:Q((j*j+3*j+7)%17,11)
        def f(a,b):
            return (a*b*w(p) if a+b<=N else 0)+((N-a)*(N-b)*w(p+N-a-b) if a+b<N else 0)
        for r,s in product(range(p),repeat=2):
            H=sum((-1)**(a+b)*f(r+a,s+b) for a,b in product(range(2),repeat=2))
            L=r+s;q=p+N-L;a=N-r;b=N-s
            bulk=w(p)+a*b*(w(q)-2*w(q-1)+w(q-2))+(a+b)*(w(q-1)-w(q-2))+w(q-2)
            expected=bulk if L<=N-3 else bulk-(a-1)*(b-1)*w(p) if L==N-2 else (r*s+N)*(w(p+1)-w(p))+w(p) if L==N-1 else r*s*w(p) if L==N else 0
            assert H==expected,(N,p,r,s,H,expected)
            count+=1
print('PASS exact raw prefix weighted kernel all boundary cases:',count)
t,x=S.symbols('t x', positive=True)
assert S.simplify(S.integrate(256*x**2*(t-S.Rational(1,4)-x),(x,0,t-S.Rational(1,4)))-S.Rational(64,3)*(t-S.Rational(1,4))**4)==0
assert S.simplify(S.integrate(S.Rational(64,3)*(t-S.Rational(1,4))**4/t,(t,S.Rational(1,4),S.Rational(1,2)))-(S.log(2)/12-S.Rational(7,144)))==0
print('PASS exact early-clock feedback integral')
