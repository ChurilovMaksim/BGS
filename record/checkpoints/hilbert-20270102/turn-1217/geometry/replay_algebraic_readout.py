"""Exact simultaneous parity pooling over Q and finite prime-field models including complex Q(i) at a split prime."""
import itertools,random,math,json,collections
from fractions import Fraction as F
r=random.Random(921432);p=1009;ii=next(t for t in range(1,p) if t*t%p==p-1)
def inv(W):
 a,b=W[0];c,d=W[1];t=pow((a*d-b*c)%p,-1,p)
 return [[d*t%p,-b*t%p],[-c*t%p,a*t%p]]
def M(A,B):return [[sum(i*j for i,j in zip(u,v))%p for v in zip(*B)] for u in A]
cnt=collections.Counter()
for n in range(2,73):
 E=[[int(j%2==e) for e in [0,1]] for j in range(n)]
 for k in range(32):
  C=[[r.randrange(-31,32)+ii*r.randrange(-11,12) for _ in E] for _ in range(2)]
  W=M(C,E);det=(W[0][0]*W[1][1]-W[0][1]*W[1][0])%p
  if not det:continue
  Cn=M(inv(W),C);assert M(Cn,E)==[[1,0],[0,1]];cnt['exact_algebraic_complex_parity_row_normalizations']+=1
  Q=[[r.randrange(400,750) for _ in range(2)] for _ in range(2)]
  QW=M(Q,W)
  if (QW[0][0]*QW[1][1]-QW[0][1]*QW[1][0])%p:
   assert M(inv(QW),M(Q,C))==Cn;cnt['exact_basis_change_invariance']+=1
  if k%4==0:
   R=[[r.randrange(1,p)] for _ in range(2)];assert M(Cn,M(E,R))==R;cnt['true_common_parity_main_terms']+=1
# Genuinely signed high variation raw rows normalized by (possibly tiny) nonzero parity masses.
for n in (8,12,22,44,82):
 for slope in range(-10,11):
  ds=[[F(r.randint(-15,15),37) for i in range(n)] for _ in range(2)]
  for i,row in enumerate(ds):
   row[0]+=int(i==0)-sum(row[::2]);row[1]+=int(i==1)-sum(row[1::2])
   assert sum(row[::2])==int(i==0) and sum(row[1::2])==int(i==1)
  z=(F(slope,19),F(31-slope,17));err=[F(r.randrange(-9,10),10**7) for _ in range(n)]
  observed=[z[i%2]+err[i] for i in range(n)]
  for k,row in enumerate(ds):
   assert abs(sum(w*v for w,v in zip(row,observed))-z[k])<=sum(map(abs,row))*max(map(abs,err))
   cnt['strict_signed_rational_perturbation_estimates']+=1
# Deliberate total annihilator; exact leading observations can fail with both parity sums zero.
for n in range(6,63):
 w=[0]*n;w[0],w[2],w[3],w[5]=7,-7,11,-11;assert sum(w[::2])==sum(w[1::2])==0
 assert sum(x*(13 if i%2 else -3) for i,x in enumerate(w))==0
 cnt['vanishing_parity_totals_adverse']=cnt.get('vanishing_parity_totals_adverse',0)+1
print(json.dumps(dict(sorted(cnt.items())),indent=2))
