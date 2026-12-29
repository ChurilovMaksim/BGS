"""Independent exact audit of charge laws, chronological fold, and log-gap constituents."""
from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter
from math import comb
import argparse,json
p=argparse.ArgumentParser();p.add_argument('--negative',choices=['charge','chronology','run','shear','cutoff','rank','spectator']);a=p.parse_args()
counts=Counter()
def req(x,k):
 if not x:raise ArithmeticError(k)
 counts[k]+=1
def matchings(xs):
 if not xs:yield {};return
 i,*rest=xs
 for j in rest:
  for m in matchings([k for k in rest if k!=j]):yield {i:j,j:i,**m}
def cycles(m):
 n=len(m);q=n//2
 rep=lambda a:min(a,m[a])
 starts={('s',rep(i)) for i in range(n)};ends={('e',rep(i)) for i in range(n)}
 G={x:set() for x in starts|ends}
 for i in range(n):
  x=('e',rep(i));y=('s',rep((i+1)%n));G[x].add(y);G[y].add(x)
 unseen=set(G);c=0
 while unseen:
  seen=set();todo=[next(iter(unseen))]
  while todo:
   x=todo.pop()
   if x in seen:continue
   seen.add(x);todo.extend(G[x]-seen)
  unseen-=seen;c+=1
 return c
def countstart(bits,ell):
 h=len(bits); return sum((1-bits[(t-1)%h])*all(bits[(t+j)%h] for j in range(ell)) for t in range(h))
def circle_run(bits,ell):return any(all(bits[(t+j)%len(bits)]for j in range(ell))for t in range(len(bits)))
# Deliberately false variants of the exact hypotheses.
if a.negative=='charge':
 req(sum(n*n for n in (1,-1))==sum((1-1)**2 for _ in [0]),'bad_ignore_coincidence')
if a.negative=='chronology':
 m={0:1,1:0,2:3,3:2};req(cycles(m)==2,'bad_replica_match')
if a.negative=='run':
 bits=(1,1,1,1);req(countstart(bits,3)==1,'bad_all_ones_start')
if a.negative=='shear':
 a=F(1,2);req(2*a*(F(1,2)-(1-a))==F(1,2),'bad_orthogonal_pair_only')
if a.negative=='cutoff':
 # alpha<=1/2 never suppresses coherent uncertainty N/K²
 req(1-2*F(1,2)<0,'bad_coherent_scale')
if a.negative=='rank':
 req(5**4==5**3,'bad_full_rank_equal_congruence')
if a.negative=='spectator':
 # trace-space norm cannot be read from the original one-point gap alone:
 # invariant vector in the finite standard rep tensor its conjugate.
 sign=(1,-1);one=F(sum(sign),2);pair=F(sum(x*x for x in sign),2);req(pair<=abs(one),'bad_invariant_conjugate_pair')
# Pointwise charge-class variance identity; mixed invariant partition law model.
for ell in range(1,7):
 for labels in product(range(3),repeat=ell):
  for signs in ((1,)*ell,tuple((-1)**i for i in range(ell)),tuple(i-2 for i in range(ell))):
   cs=Counter()
   for i,l in enumerate(labels):cs[l]+=signs[i]
   v=sum(x*x for x in cs.values())
   req(v==sum(signs[i]*signs[j]*(labels[i]==labels[j])for i in range(ell)for j in range(ell)),'class_covariance')
   if sum(signs)==0 and any(cs.values()):req(v>=2,'zero_total_defect')
# Every exact matching boundary graph count, not replica multiplicity.
for q in range(1,6):
 n=2*q;winners=0
 for m in matchings(list(range(n))):
  c=cycles(m);anti=all(m[i]==(i+q)%n for i in range(n))
  req((c==q)==anti,'antipodal_unique');req(c<=q,'cycle_bound');winners+=anti
 req(winners==1,'one_antipodal')
# Exhaustive cyclic overlap union with all-ones exception.
for h in range(2,14):
 for bits in product((0,1),repeat=h):
  for ell in range(1,h+1):
   k=countstart(bits,ell);cap=h//(ell+1)
   req(k<=cap,'run_count_cap')
   expr=int(all(bits))+sum((-1)**(j+1)*comb(k,j) for j in range(1,cap+1))
   req(expr==int(circle_run(bits,ell)),'run_union_identity')
# Direct rational chronological static transpose trace: 4-state unitary reflection, paired seam powers.
I=[[F(i==j)for j in range(4)]for i in range(4)]
S=[[I[i][j]-F(1,2)for j in range(4)]for i in range(4)] # selfadjoint orthogonal
J=lambda i:i^2
def mm(A,B):return [[sum(A[i][k]*B[k][j]for k in range(len(A)))for j in range(len(A))]for i in range(len(A))]
def powm(A,k):
 M=I
 for _ in range(k):M=mm(M,A)
 return M
for h in range(1,5):
 for bits in product((0,1),repeat=h):
  B=[i for i in range(h)if bits[i]]
  if not B:continue
  gaps=[(B[(i+1)%len(B)]-B[i])%h or h for i in range(len(B))]
  P=I
  for g in gaps:
   M=powm(S,g); P=mm([[x*x for x in row] for row in M],P)
  folded=sum(P[J(i)][i]for i in range(4))
  # Evaluate full constrained sum via free labels directly for h<=3; h=4 uses coherent seam matrix identity.
  if h<=3:
   direct=F(0)
   for word in product(range(4),repeat=2*h):
    if any(word[t+h]!=J(word[t])for t in B):continue
    amp=F(1)
    for j in range(2*h):amp*=S[word[(j+1)%(2*h)]][word[j]]
    direct+=amp
   req(direct==folded,'chronological_full_fold')
  req(folded>=0,'fold_nonnegative')
# Shear identity and exact lower Taylor bound; rational unit tangent.
s0=F(1,1000)
for t in range(-100,101):
 x=F(1-t*t,1+t*t);y=F(2*t,1+t*t)
 A=[x*x,y*y,(x+y)**2/2,(x-y)**2/2]
 coeff=sum(a*(F(1,2)-(1-a)) for a in A)
 req(coeff==F(1,2),'four_normal_coefficient')
 for a in A:
  for c in (F(0),F(1,3),F(4,5),F(1)):
   s2=s0*s0*c
   u=2*s2*a*(1-2*(1-a))+s2*s2*a*a
   req(abs(u)<=3*s2,'shear_log_argument')
   req((u-u*u)/4>=s2*a*(F(1,2)-(1-a))-3*s2*s2,'shear_log_taylor')
 req(s0*s0/16-3*s0**4>s0*s0/32,'strict_shear_margin')
# HS spectral absolute inequality with rational overlap matrices derived from orthogonal rotation.
for t in range(-15,16):
 x=F(1-t*t,1+t*t);y=F(2*t,1+t*t)
 W=((x*x,y*y),(y*y,x*x))
 for v in product(range(-3,4),repeat=4):
  b=v[:2];c=v[2:]
  left=sum((abs(b[i])-abs(c[j]))**2*W[i][j]for i in range(2)for j in range(2))
  right=sum((b[i]-c[j])**2*W[i][j]for i in range(2)for j in range(2))
  req(left<=right,'spectral_abs_lipschitz')
# Critical cutoff exponents, all positive margin.
for alpha in [F(3,5),F(11,20),F(5,8),F(13,20)]:
 delta=alpha-1
 req(-2-3*delta<0 and -1-delta<0 and -F(1,2)-delta<0,'all_scaled_errors')
 req(1-2*alpha<0,'coherent_tail')
# Exact rank of congruence, including composite odd N.
for N in (3,5,7,9):
 for r in (1,2,3):
  cnt=sum(sum(x[:r])%N==sum(x[r:])%N for x in product(range(N),repeat=2*r))
  req(cnt==N**(2*r-1),'monitor_rank')
print(json.dumps({'checks':sum(counts.values()),'categories':counts},sort_keys=True))
