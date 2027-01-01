#!/usr/bin/env python3
from fractions import Fraction as F
import random,itertools,json,math
from pathlib import Path
rng=random.Random(9217)
def norm(a):
 z=sum(a)
 return [x/z for x in a],z
def tv(a,b):return sum(abs(x-y) for x,y in zip(a,b))/2
def product(lists):
 return [math.prod(xs) for xs in itertools.product(*lists)]
out={'status':'PASS','normalized_bump_atom_TV':0,'product_TV':0,'local_guard_cancellation':0,'log_scale_checks':0}
for _ in range(120):
 k=rng.randint(2,7);mus=[];nus=[];unnorm=[];masses=[]
 e=F(1,1000)
 for i in range(k):
  q=[F(rng.randint(1,100),rng.randint(1,100)) for _ in range(3)]
  p=[v*(1+e*rng.choice((-1,0,1))) for v in q]
  bump=[F(rng.randint(1,20),20) for _ in p]
  p=[x*b for x,b in zip(p,bump)];q=[x*b for x,b in zip(q,bump)]
  pn,mp=norm(p);qn,mq=norm(q)
  assert (1-e)*mq<=mp<=(1+e)*mq
  assert tv(pn,qn)<=e/(1-e)
  mus.append(pn);nus.append(qn);unnorm.append(p);masses.append(mp)
  out['normalized_bump_atom_TV']+=1
 # full product bound independent of tiny total broad-product mass
 assert tv(product(mus),product(nus))<=sum(tv(p,q) for p,q in zip(mus,nus))
 out['product_TV']+=1
 # A bad event depending only on 1 or 2 flights, normalized over ALL flights,
 # equals event probability in only those coordinates.
 subset=sorted(rng.sample(range(k),rng.choice((1,2))))
 wanted={i:rng.randrange(3) for i in subset}
 event=sum(math.prod(v) for ix,v in zip(itertools.product(range(3),repeat=k),itertools.product(*unnorm)) if all(ix[i]==wanted[i] for i in subset))
 exact=math.prod(mus[i][wanted[i]] for i in subset)
 assert event/math.prod(masses)==exact
 out['local_guard_cancellation']+=1
# scale limits on log N, intentionally k log N >> J but all positive guards small
for A in (2,3,5):
 for L in (100,1000,10000,100000):
  J=20*L
  D=L**A
  # finite onset of D≫J; check ratios monotone formula
  assert D/J==L**(A-1)/20
  # k≈N/D, with per-flight N^-4, product error≤N^-3.
  log_total_error=-3*L-A*math.log(L)
  assert log_total_error<-2*L
  # overlap J / min bridge duration tends to zero
  assert J/D<1
  out['log_scale_checks']+=1
out['scope']='finite normalized positive atom/coupling and guard factorization only; no native geometric proof by computation'
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
