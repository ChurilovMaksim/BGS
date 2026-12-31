"""Finite exact line/circle geometry and unrelated finite Shannon identity controls; not asymptotics."""
if not __debug__:
    raise RuntimeError("Run without -O or -OO; exact checks must not be disabled.")
from fractions import Fraction as F
import random,itertools,math,json
rng=random.Random(741871); enc=ident=0
for n in range(3,19):
 for m in range(2,min(n,7)+1):
  L=F(n,m)
  for rep in range(8):
   X=sorted(F(rng.randrange(5*n),5) for i in range(n)) if rep else [F(0)]*n
   C=[];cost=F(0);budget=F(0);area=F(0)
   for j in range(m):
    yy=[x-L*j for x in X if L*j<=x<L*(j+1)];t=len(yy);cand=[(F(h)+F(1,2))*L/t for h in range(t)]
    C.extend([q+L*j for q in cand]);cost+=sum(abs(a-b) for a,b in zip(yy,cand))
    cuts=sorted(set([F(0),L]+yy+cand))
    for a,b in zip(cuts,cuts[1:]):
     mid=(a+b)/2;v=sum(y<mid for y in yy);w=sum(y<mid for y in cand)
     assert abs(w-t*mid/L)<=1
     area+=(b-a)*abs(v-w)
     # integrate 1+|v-u|+(u/L)|t-L| on interval, splitting at the kink.
     ss=sorted(set([a,b]+([F(v)] if a<v<b else [])))
     for s,q in zip(ss,ss[1:]):
      u=(s+q)/2
      budget+=(q-s)*(1+abs(v-u)+u/L*abs(t-L))
   assert len(C)==n and area==cost<=budget
   enc+=1
for d in range(2,9):
 for rep in range(20):
  from math import log
  mat=[[rng.randrange(1,99) for _ in range(d)] for _ in range(d)]
  S=sum(map(sum,mat));p=[sum(row)/S for row in mat]; q=[sum(row[j] for row in mat)/S for j in range(d)]
  ref=[rng.randrange(1,103) for i in range(d)];sm=sum(ref);ref=[x/sm for x in ref]
  I=D=0;event=P=H=0
  for i,j in itertools.product(range(d),repeat=2):
   w=mat[i][j]/S;I+=w*log(w/(p[i]*q[j]));D+=w*log(w/(ref[i]*q[j]))
   if abs(i-j)<=d//3:P+=w;H+=ref[i]*q[j]
  assert abs(D-I-sum(x*log(x/y) for x,y in zip(p,ref)))<1e-12
  assert D>=P*log(1/H)-log(2)-1e-12
  ident+=1
print(json.dumps(dict(rational_piecewise_midpoint_encodings=enc,direct_finite_chain_rule_and_event_controls=ident),indent=2))
