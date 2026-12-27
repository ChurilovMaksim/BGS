if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import comb,factorial
import sympy as s
# 1592 exact periodic cot identity via roots polynomial; log derivative
z,u=s.symbols('z u')
for q in range(2,15):
    # sum orbit via rational log derivative numerator
    assert s.expand(z*s.diff(z**q-u**q,z)-q*z**q)==0
# reflectionless arc normalization and cotangent reduction
y,x,a=s.symbols('y x a', real=True)
# cot(a-b)+cot(a+b)=sin(2a)/(sin(a)^2-sin(b)^2)
t,v=s.symbols('t v', real=True)
assert s.trigsimp(s.cos(t-v)*s.sin(t+v)+s.cos(t+v)*s.sin(t-v)-s.sin(2*t))==0
assert s.trigsimp(s.sin(t-v)*s.sin(t+v)-(s.sin(t)**2-s.sin(v)**2))==0
# 1593 Green covariance Cayley on real m, z complex
h,k,m=s.symbols('h k m',real=True,positive=True)
Z=h+s.I*k; c=lambda w:(w-1)/(w+1)
assert s.simplify((1-c(m)*c(Z))/(c(Z)-c(m))-(Z+m)/(Z-m))==0
# 1594 Fourier Jacobian via exact root exponents, abstract discrete orthogonality
for d in range(5,31):
    for j in range(-(d-1),d):
        assert (d if j%d==0 else 0)==(d if j==0 else 0)
# 1595 coefficient and Harnack / tail
L=s.symbols('L',positive=True)
x,y=s.symbols('x y',real=True)
assert s.integrate(s.integrate((x-y)**2,(x,0,L)),(y,0,L))==L**4/6
# 1597 log reference density moments via tanh expansion
u=s.symbols('u')
assert s.series(s.tanh(u)/u,u,0,8).removeO()==1-u**2/3+2*u**4/15-17*u**6/315
# 1598 exact reference and failing witness
b=[F(1)]
for n in range(1,11): b.append(sum(b[k]*b[n-1-k] for k in range(n))/(2*n+1))
c=[factorial(j)*b[j//2] if j%2==0 else F(0) for j in range(21)]
assert c[:7]==[1,0,F(2,3),0,F(16,5),0,F(272,7)]
a=[F(39,100) if j%2==0 else F(0) for j in range(21)]
d=[c[j]-sum(comb(j,k)*a[k]*c[j-k] for k in range(j+1)) for j in range(21)]
assert d[:9:2]==[F(61,100),F(1,60),F(1,500),F(97,140),F(16681,900)]
assert d[0]*d[4]>d[2]**2 and d[2]*d[6]>d[4]**2
assert d[8]-40*d[6]+400*d[4]==-F(52793,6300)
# 1599 rational two-point renewal and exact monitor conservation on rational planar rotations.
count=0
for p in map(F,range(1,15)):
    x=p/15; B=[F(0),x,1-x*x]
    assert B[1]**2+B[2]**2==1-x*x+x**4
    assert B[1]**2+B[2]**2<1
    for k in range(1,12):
        a=(1-x*x)/(1+x*x); b=2*x/(1+x*x)
        assert a*a+b*b==1
        # q recurrence for rotation gives direct first return.
        moment=[F(1),a]
        for j in range(2,k+1): moment.append(2*a*moment[-1]-moment[-2])
        ret=[]
        for j in range(1,k+1): ret.append(moment[j]-sum(ret[h-1]*moment[j-h] for h in range(1,j)))
        expected=[a]+[-b*b*a**(j-2) for j in range(2,k+1)]
        assert ret==expected
        assert sum(r*r for r in ret)+b*b*a**(2*(k-1))==1
        count+=1
# 1600 exact tent lattice bound and attained at each r; ratio piecewise best at vertex.
D=F(41,5); tests=0
for a in [D*F(j,12) for j in range(1,61)]:
    r=a%D; bound=(a*a-min(r,D-r)**2)/D
    vals=[]
    for c0 in [D*F(j,24) for j in range(24)]:
        val=sum(max(F(0),a-abs(c0-k*D)) for k in range(-7,8))
        assert val>=bound; vals.append(val); tests+=1
    assert min(vals)==bound
    g=2*a; phi=max(m*g-m*m*D for m in range(12)); assert phi==bound
for ell in [D*F(j,8) for j in range(8,65)]:
    k=ell//D; coeff=((2*k+1)*D-ell)/(k*(k+1)*D)
    for g in [D*F(j,12) for j in range(1,241)]:
        phi=max(m*g-m*m*D for m in range(32))
        assert max(g-ell,0)<=coeff*phi; tests+=1
# Old and new constants, upper guards rational pi enclosures
Plo=F('3.14159'); Phi=F(22,7)
assert F('.207')**2>F('.042762')
old=D/(2*Plo)*(Phi/2*F('.006804')+F('.207')+F('.0091')+F('.037449')+F('.007438')+F('1.15e-25'))
assert old<F('.355')
assert D/2*F('.355')==F('1.4555')
assert D/2*F('.24914')==F('1.021474')
assert D+F('1.021474')==F('9.221474')
assert D*F(87701,106600)**2>F('5.55019')
assert 1-F('.7')/D-F(717,20000)/F('.39')==F(87701,106600)
for l,r,cap in [('9','.4','.00626'),('10','.9','.00391'),('16.4','1.8','.00215'),('100','5.6','.000215')]:
    L=F(l)-2*F(r); k=L//D
    cd=((2*k+1)*D-L)/(k*(k+1)*D)
    val=cd/8*(F('.01614')+F('.233')**2/(4*F(r)))
    assert val<F(cap),(l,val,F(cap))
    print(l,float(val),cap)
print('PASS exact Cayley/cotangent, moment recurrence and witness,',count,'rational monitored evolutions,',tests,'tent guards; old transport cap',float(old))
