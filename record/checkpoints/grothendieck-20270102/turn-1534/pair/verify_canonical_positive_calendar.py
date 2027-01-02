import json, random, math
from fractions import Fraction as F
rng=random.Random(3017)
checks=0
for n in range(1,18):
 for k in range(1,2*n+5):
  for tr in range(5):
   p=[complex(rng.randrange(-6,7),rng.randrange(-6,7)) for _ in range(n)]+[0j]
   dp=[p[t]-p[t+1] for t in range(n)]
   lhs=sum(max(r+s-k+1,0)*dp[r]*dp[s].conjugate() for r in range(n) for s in range(n))
   rhs=sum(p[r]*p[s].conjugate() for r in range(1,n) for s in range(1,n) if r+s==k)+2*(p[0].conjugate()*sum(p[k:])).real
   if lhs!=rhs: raise RuntimeError((n,k,lhs,rhs))
   checks+=1
# Exact infinite geometric-polynomial sum at x=1/2,1/3,1/5 etc.
support_checks=0
for x in [F(1,2),F(1,3),F(1,5),F(4,5)]:
 for k in range(1,30):
  for n in [k,k+1,k+7,k+45]:
   lhs=sum((q-k+1)*(q+1)*x**q for q in range(k,n+1))
   # sum over l=q-k: (l+1)(l+k+1) = l(l+1)+(k+1)(l+1)
   full=x**k*(2*x/(1-x)**3+F(k+1)/(1-x)**2)
   if not (0<lhs<full): raise RuntimeError('support-bound')
   support_checks+=1
H=math.log(3+2*math.sqrt(2)); eta=1e-5
rates={'support':-1+110*eta/H,'edge':-.98+110*eta/H,'null':-2.96+1.98*1.48*(1+eta/H)}
if not (rates['support']<-.99 and rates['edge']<-.97 and rates['null']<-.02): raise RuntimeError(rates)
print(json.dumps({'complex_integer_boundary_identities':checks,'exact_rational_hinge_envelope':support_checks,'exponent_margins':rates},sort_keys=True))
