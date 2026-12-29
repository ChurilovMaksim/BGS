if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import random,json
rng=random.Random(202612292)
moments=curvature=tail=defect=coeff=0
for N in range(3,25):
 for trial in range(20):
  xs=sorted(F(j,8) for j in rng.sample(range(8*N),N))
  lift=xs+[x+N for x in xs]
  arcs=[(lift[i+h]-lift[i],h) for i in range(N) for h in range(1,N)]
  def counts(L):
   breaks=sorted({F(0),F(N)}|set(xs)|{(x-L)%N for x in xs})
   out={}
   for lo,hi in zip(breaks,breaks[1:]):
    mid=(lo+hi)/2
    q=sum(mid<x<=mid+L for x in lift)
    out[q]=out.get(q,F(0))+(hi-lo)/N
   assert sum(out.values())==1
   assert sum(q*w for q,w in out.items())==L
   return out
  for R in [F(1,2),F(1),F(3,2),F(2)]:
   if 2*R>=N:continue
   Q=counts(R);Q2=counts(2*R)
   pair=sum(max(F(0),R-d) for d,h in arcs)/N
   assert pair==sum(w*q*(q-1)/2 for q,w in Q.items())
   moments+=1
   for z in [F(-1),F(0),F(1,2),F(4,5)]:
    B=sum((z**(h-1))*max(F(0),R-d) for d,h in arcs)/N
    f=sum(w*z**q for q,w in Q.items())
    assert f-1+(1-z)*R==(1-z)**2*B;curvature+=1
    if 0<=z<1:
     for H in range(2,min(N,7)):
      M=sum(d<=R for d,h in arcs)/F(N)
      Mt=sum((d<=R and h>=H) for d,h in arcs)/F(N)
      Mz=sum(z**(h-1) for d,h in arcs if d<=R)/N
      assert (1-z**(H-1))*Mt<=M-Mz<=(H-1)*(1-z**(H-2))+Mt
      assert R*Mt<=sum(w*q*q/2 for q,w in Q2.items() if q>=H+1)
      assert sum(w*q*q for q,w in Q.items() if q>=2*H)<=8*R*Mt
      assert (1-z**(H-1))*sum(w*q*q for q,w in Q.items() if q>=2*H)<=8*(pair-B)
      tail+=1;defect+=1
for N in range(1,501):
 assert sum(n*n*(1+n) for n in range(N+1))<=2*N**4
 coeff+=1
print(json.dumps(dict(status='PASS finite exact rational controls',second_factorial_overlap=moments,count_character_curvature=curvature,rank_tail_comparisons=tail,abel_scalar_defect=defect,euler_weight_budget=coeff),indent=2))
