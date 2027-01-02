import random,cmath,json
from fractions import Fraction as F

def require(c,m):
 if not c:raise RuntimeError(m)
r=random.Random(9217);nc=0
for _ in range(5000):
 m=r.randrange(1,15); fs=[r.random() for j in range(m)];zs=[.5*r.random()*cmath.exp(2j*3.141592653589793*r.random()) for j in range(m)]
 g=1+0j
 for f,z in zip(fs,zs):
  h=1-f+z*f;require(abs(1-h)<=3*(1-abs(h))+1e-14,'factor');g*=h
 require(abs(1-g)<=3*(1-abs(g))+1e-13,'telescoped sector');require(abs(1-g)**2<=9*(1-abs(g)**2)+1e-13,'loss');require(all(1-abs(g)**2+1e-13>=f/2 for f in fs),'one mark loss');nc+=1
# Exact rational Bernoulli polynomials: fewer than q possible non-exterior successes.
for _ in range(600):
 m=r.randrange(1,12);q=r.randrange(m+1); inside=set(r.sample(range(m),q));E=F(1,100000);p=[F(1)]
 for i in range(m):
  f=F(r.randrange(21),20) if i in inside else E*F(r.randrange(6),5); pp=[F(0)]*(len(p)+1)
  for j,v in enumerate(p):pp[j]+=(1-f)*v;pp[j+1]+=f*v
  p=pp
 require(sum(p)==1 and 1-sum(p[:q+1])<=m*E,'hard patch')
print(json.dumps({'sector_controls':nc,'exact_bernoulli_patch':600,'status':'PASS'},sort_keys=True))
