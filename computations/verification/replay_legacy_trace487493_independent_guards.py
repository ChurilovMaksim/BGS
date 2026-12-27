if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import itertools as it, random, math
from fractions import Fraction as F
import sympy as s
# independent exact action roots: do not call repository scripts
q,p=s.symbols('q p'); pi=s.pi
r=lambda z:(1-s.cos(14*pi*z))*(1+s.cos(2*pi*z))
a=s.cos(14*pi*q)+r(q)/10+r(q)*s.sin(2*pi*q)/100-s.Rational(1,10)+r(q+s.Rational(1,2))*(-3*s.cos(2*pi*p)+4*s.sin(2*pi*p))/500
L=s.Matrix([[3,-4],[-2,3]])
H=s.Matrix([[-s.Rational(3,2),s.Rational(1,2)],[s.Rational(1,2),-s.Rational(3,2)]])
vals=[]
for z in [(s.Rational(1,4),0),(s.Rational(1,4),s.Rational(1,2))]:
 y=L*s.Matrix(z); points=[z,tuple(y)]
 grad=[tuple(s.simplify(s.diff(a,w).subs(dict(zip((q,p),u)))/pi) for w in (q,p)) for u in points]
 G=s.Matrix([d-s.Rational(3,4)*e+grad[1-i][1]/4 for i,(d,e) in enumerate(grad)])
 jet=s.simplify(sum(e*(d-s.Rational(3,4)*e) for d,e in grad)-(G.T*H.inv()*G)[0]); vals.append(jet)
assert vals==[s.Rational(2404546,15625),s.Rational(2402626,15625)]
assert (vals[0]-vals[1])/8==s.Rational(48,3125)
print('second jets exact:', vals)
# exact arithmetic of mixed outgoing quadratic restriction; independently exhaustive pairs m<=5
rng=random.Random(491); count=0
for m in range(1,6):
 perms=list(it.permutations(range(m)))
 for plus in perms:
  for minus in perms:
   r=[i for i in range(m) if plus[i]==minus[i]]
   if not r:continue
   n=17;x=[rng.randrange(n) for _ in range(m)];y=[rng.randrange(n) for _ in range(m)]
   u=[rng.randrange(n) if i in r else 0 for i in range(m)]
   A=lambda P,z: sum(-6*z[i]**2+2*z[i]*z[P[i]] for i in range(m))
   shift=lambda z:[t+4*w for t,w in zip(z,u)]
   eta=lambda x,y,i: -6*(x[i]-y[i])+x[plus[i]]-y[minus[i]]+x[plus.index(i)]-y[minus.index(i)]
   assert ((A(plus,shift(x))-A(plus,x)-A(minus,shift(y))+A(minus,y))*pow(8,-1,n)-sum(u[i]*eta(x,y,i) for i in r))%n==0
   assert all((eta(shift(x),shift(y),i)-eta(x,y,i))%n==0 for i in r)
   count+=1
print('mixed exact force identities:',count)
# exact integer signature injectivity through 100 clocks, S^j recurrence
A,B=1,0; data=[]
for j in range(1,101):
 A,B=3*A+2*B,4*A+3*B
 data.append((F(A,B),F(1,B)))
signatures={(a+c,b+d) for i,(a,b) in enumerate(data) for c,d in data[i:]}
assert len(signatures)==5050
print('two-clock signatures exact:',len(signatures))
# fixed moment (several clock sets sharing orbit variables) exact polynomial integration
count=0
for weights in [(1,2,3),(2,3,5,7),(1,4,7,9,11)]:
 n=len(weights)
 P=sum(weights[i]**2 for i in range(n))
 v=0
 for ix in it.product(range(n),repeat=4):
   if sorted(ix[:2])==sorted(ix[2:]): v+=math.prod(weights[i] for i in ix)
 assert v==2*P**2-sum(w**4 for w in weights)
 count+=n**4
print('fourth moment exact tuples:',count)
