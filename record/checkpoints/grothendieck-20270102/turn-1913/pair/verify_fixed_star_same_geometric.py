from fractions import Fraction as Q
import random,json,math,itertools
rng=random.Random(5994)
counts={'target_star_reroot':0,'cyclic_phase_telescope':0,'shift_cross_block':0,'last_leaf_derivative':0}
for k in range(2,7):
 for rep in range(50):
  m=[rng.randrange(4,8) for _ in range(k)]
  M=sum(m);ts=[sum(m[:i]) for i in range(k)];ell=2
  g=[Q(rng.randrange(5),4) for _ in range(M)];q=[1-x for x in g]
  B=lambda i:math.prod((q[(i+t)%M] for t in range(ell)),start=Q(1))
  h=lambda i,a:g[i%M]*math.prod((q[(i-t)%M] for t in range(1,a+1)),start=Q(1))
  direct=sum(math.prod((1-B(i+t) for t in ts),start=Q(1)) for i in range(M))
  reroot=sum(sum(math.prod((h(i+ts[j]+a[j]-a[0],a[j]) for j in range(k)),start=Q(1)) for a in itertools.product(range(ell),repeat=k)) for i in range(M))
  if direct!=reroot:raise ValueError('star reroot')
  counts['target_star_reroot']+=1
  u=[Q(rng.randrange(30),30) for _ in range(k)];s=[Q(rng.randrange(30),30) for _ in range(k)]
  H=lambda u,s:u*s*(1+(u+s)/2)
  phase=lambda U:sum(H(U[(i+1)%k],s[i])-H(U[i],s[i]) for i in range(k))
  star=sum(H(u[j],s[j-1])+H(u[0],s[j])-H(u[0],s[j-1])-H(u[j],s[j]) for j in range(1,k))
  if star!=phase(u):raise ValueError('cyclic phase')
  counts['cyclic_phase_telescope']+=1
  h0=Q(1,10000);U=u.copy();V=u.copy();U[-1]+=h0;V[-1]-=h0
  der=(phase(U)-phase(V))/(2*h0)
  expected=(s[-2]-s[-1])*(1+u[-1]+(s[-2]+s[-1])/2)
  if der!=expected or abs(der)<abs(s[-2]-s[-1]):raise ValueError('last leaf')
  counts['last_leaf_derivative']+=1
  for i,t0 in enumerate(ts):
   I=set(range(t0,t0+m[i]))
   for t in range((M+3)//4,M//2+1):
    shifted={(x+t)%M for x in I}
    if len(I-shifted)!=min(t,M-t,m[i],M-m[i]):raise ValueError('cross block')
    counts['shift_cross_block']+=1
print(json.dumps(counts,sort_keys=True))
