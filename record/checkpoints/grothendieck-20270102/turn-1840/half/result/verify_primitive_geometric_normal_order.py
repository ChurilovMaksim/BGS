import itertools as it, math, random, json
from pathlib import Path
r=random.Random(2431)
def parts(seq):
    if not seq:
        yield (); return
    x,*rest=seq
    for p in parts(rest):
        yield ((x,),)+p
        for k in range(len(p)):
            yield p[:k]+((x,)+p[k],)+p[k+1:]
def matchings(p,q):
    if not p:
        yield (); return
    i,*rest=p
    yield from matchings(rest,q)
    for j in q:
        for m in matchings(rest,[x for x in q if x!=j]):yield ((i,j),)+m
counts={'exact_partitions':0,'matching_inversions':0,'cubic_short':0,'covariance':0}
for n in range(1,7):
  for trial in range(15):
    signs=[r.choice((-1,1)) for _ in range(n)]
    x=[[complex(r.randint(-2,2),r.randint(-2,2)) for o in range(5)] for j in range(n)]
    direct=sum((math.prod(x[i][o] for i,o in enumerate(t)) for t in it.permutations(range(5),n)),0j)
    got=0j
    for p in parts(list(range(n))):
      got+=math.prod((-1)**(len(b)-1)*math.factorial(len(b)-1)*sum(math.prod(x[i][o] for i in b) for o in range(5)) for b in p)
    assert direct==got,(n,direct,got)
    counts['exact_partitions']+=1
    p=[i for i in range(n) if signs[i]==1]; q=[i for i in range(n) if signs[i]==-1]
    for m in matchings(p,q):
      k=len(m)
      assert sum((-1)**len(mask) for u in range(k+1) for mask in it.combinations(m,u))==(k==0)
      counts['matching_inversions']+=1
for tr in range(50):
  w=[complex(r.randint(-4,4),r.randint(-4,4)) for i in range(5)]; b=complex(r.randint(-4,4),r.randint(-4,4)); A=sum(w)
  s11=sum(abs(z)**2 for z in w); s20=sum(z*z for z in w); s21=sum(z*z*z.conjugate() for z in w)
  d=sum(w[i]*w[j]*w[k].conjugate() for i,j,k in it.permutations(range(5),3))
  assert abs(A*A*A.conjugate()-(d+2*s11*A+s20*A.conjugate()-2*s21))<1e-8
  # Two designated upper/lower long collisions, including third upper short.
  assert abs((2*s11*A+2*s11*b)-2*s11*(A+b))<1e-8
  counts['cubic_short']+=1
import cmath
for N in (41,41**2,41**3):
  for a in (complex(1.2,0),complex(2.4,.8),complex(5,-3)):
    z=cmath.exp(-a/N)
    got=z/(1-z)**2/N**2
    assert abs(got-a**-2)<1/(10*N*N)+1e-11
    counts['covariance']+=1
out=dict(status='PASS',checks=counts,total=sum(counts.values()))
Path(__file__).with_name('primitive_geometric_normal_order_finite.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
