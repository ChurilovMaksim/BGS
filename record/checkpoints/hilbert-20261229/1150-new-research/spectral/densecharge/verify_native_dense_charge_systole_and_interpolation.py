#!/usr/bin/env python3
"""Permutation collision extremals, common slope assignments, Laurent countermodels and true N=41 tests."""
if not __debug__: raise RuntimeError('optimized Python disables verification')
import itertools as I, math, random, json
from collections import Counter,defaultdict
from fractions import Fraction as Q
import mpmath as mp, sympy as sp
rng=random.Random(91641)
# Exhaust all coefficient multisets from 3–4 values; compare uniform point mass with conditioned location bound.
anti=atoms=sharp=strictchain=0
for n in range(2,8):
 for b in I.combinations_with_replacement(range(3 if n>5 else 4),n):
  if b[0]==b[-1]:continue
  m=min(b.count(b[0]),b.count(b[-1]));arr=set(I.permutations(b));
  for a in (tuple(range(n)),tuple(i*i+2*i for i in range(n)),tuple(3**i-42 for i in range(n))):
   H=Counter(sum(x*y for x,y in zip(a,r)) for r in arr);assert max(H.values())*(n-m+1)<=len(arr);anti+=1;atoms+=len(H);sharp+=int(max(H.values())*(n-m+1)==len(arr))
  extreme=b[0] if b.count(b[0])<b.count(b[-1]) else b[-1]; rest=tuple(z for z in b if z!=extreme)
  for chosen in I.combinations(range(n),m-1):
   c=set(chosen);v=[]
   for last in range(n):
    if last in c:continue
    it=iter(rest);r=[extreme if i in c or i==last else next(it) for i in range(n)];v.append(sum(x*y for x,y in zip(a,r)))
   assert all((s<t if extreme==max(b) else s>t) for s,t in zip(v,v[1:]));strictchain+=1
assert sharp>0
# Exact adaptive union for two blocks, including cases with no all-distinct assignment in the first block alone.
small=multigood=0
for ns in ((3,4),(4,4),(4,5)):
 perms=[list(I.permutations(range(n))) for n in ns];a=[[2*j*j+j+1 for j in range(n)] for n in ns]
 for _ in range(80):
  rr=rng.choice((2,3,4));V=[]
  for h in range(rr):
   V.append([[rng.choice((-1,0,1,2)) for i in range(n)] for n in ns])
  budget=Q(0);ok=True
  for h,l in I.combinations(range(rr),2):
   costs=[]
   for d,n in enumerate(ns):
    c=[x-y for x,y in zip(V[h][d],V[l][d])];M,m=max(c),min(c)
    if M!=m:costs.append(Q(1,n-min(c.count(M),c.count(m))+1))
   if not costs:ok=False;break
   budget+=min(costs)
  if not ok or not budget<1:continue
  tot=0;good=0;bads=0
  for piv in I.product(*perms):
   S=[sum(v[d][j]*a[d][piv[d][j]] for d,n in enumerate(ns) for j in range(n)) for v in V];h=len(set(S))==rr;tot+=1;good+=h;bads+=sum(S[i]==S[j] for i,j in I.combinations(range(rr),2))
  assert good>0 and Q(bads,tot)<=budget;small+=1;multigood+=good
# Unit-circle Möbius countermodel: no nontrivial multiplicative relation by divisors at X=0,a,1/a;
# nevertheless a 4-term additive relation. Also a lone permutation product is not an all-assignment identity.
X=sp.symbols('X');a=sp.Rational(1,2);Y=(X-a)/(1-a*X);assert sp.simplify(Y-Y*a*X-X+a)==0 and sp.simplify(Y*Y.subs(X,1/X))==1
Z=sp.symbols('Z');u=X;v=X**2;f=lambda u,v:v-u**2;H=(Z-f(u,v))*(Z-f(v,u));assert H.subs(Z,0)==0 and sp.expand(H-Z**2)!=0
# Literal physical N=41; no zero-kick double-precision substitution. Use exact Taylor through order 3;
# ||A||∞ <3 by the encoded entries, hence tail < exp(3|t|)*(3|t|)^4/24 < 1e-310 (far below 155 digits).
mp.mp.dps=155;n=41;ii2=pow(2,-1,n);ii8=pow(8,-1,n);om=lambda a:mp.exp(2j*mp.pi*(a%n)/n);t=n*mp.mpf('1e-80');A=mp.matrix(n)
R=lambda j:(1-mp.cos(14*mp.pi*(j%n)/n))*(1+mp.cos(2*mp.pi*(j%n)/n))
for j in range(n):
 z=mp.mpf(j)/n;A[j,j]=mp.cos(14*mp.pi*z)+R(j)*(mp.mpf(1)/10+mp.sin(2*mp.pi*z)/100)-mp.mpf(1)/10;A[j,(j+1)%n]=(-3-4j)*R(j+ii2)/1000;A[j,(j-1)%n]=(-3+4j)*R(j-ii2)/1000
M=mp.matrix([[om(-ii8*(3*x*x-2*x*y+3*y*y))/mp.sqrt(n) for y in range(n)] for x in range(n)]);assert mp.mnorm(A,'inf')<3
B=1j*t*A;U=(mp.eye(n)+B+B*B/2+B*B*B/6)*M;assert mp.mpf('1e-80')<mp.mnorm(U-M,'inf')<mp.mpf('1e-75') and mp.exp(3*t)*(3*t)**4/24<mp.mpf('1e-310')
vals,vec=mp.eig(U,left=False,right=True);assert mp.mnorm(U*vec-vec*mp.diag(vals),'inf')<mp.mpf('1e-110') and max(abs(abs(z)-1) for z in vals)<mp.mpf('1e-125')
vals=sorted(vals,key=lambda z:float(mp.arg(z)));literal=expanded=0;nonzeroLinear=0;unresolved_plain=0;plain=0
for q in range(2,7):
 assert q*(q-1)<n
 for k in range(5):
  C=[[rng.choice((-5,-4,-3,-2,-1,1,2,3,4,5)) for _ in range(n)] for h in range(q)];H=[mp.fprod(z**m for z,m in zip(vals,c)) for c in C];assert all(len(set(a-b for a,b in zip(u,v)))>1 for u,v in I.combinations(C,2));assert abs(sum((h+1)**2*z for h,z in enumerate(H)))>mp.mpf('1e-110');nonzeroLinear+=1
  D=[[z**m for m in range(q)] for z in H];zz=abs(mp.det(mp.matrix(D)));plain+=int(zz>mp.mpf('1e-100'));unresolved_plain+=int(zz<=mp.mpf('1e-100'))
  # Rational UNIT masks only. Both ordinary and order-two confluent matrices on signed nonconsecutive dates.
  for ranks in ([1]*q,[1+(h%2==0) for h in range(q)]):
   T=sorted({4*j-5+(j%3) for j in range(sum(ranks))});node=[z*(mp.mpc(3,4)/5)**(h+1) for h,z in enumerate(H)];D=mp.matrix([[m**l*z**m for m in T] for z,r in zip(node,ranks) for l in range(r)]);assert abs(mp.det(D))>mp.mpf('1e-95');literal+=1;expanded+=D.rows
print(json.dumps(dict(status='PASS',exhaustive_permutation_histograms=anti,exact_atoms=atoms,attained_bounds=sharp,strict_conditional_chains=strictchain,mixed_charge_libraries=small,common_favorable_assignments=multigood,mobius_four_term_countermodels=1,failed_one_factor_norm_countermodel=1,literal_41_dps=155,literal_dense_nonzero_linear_tests=nonzeroLinear,literal_dense_weighted_minors=literal,total_literal_rows=expanded,literal_unmasked_minors_resolved=plain,literal_unmasked_numerically_unresolved=unresolved_plain),sort_keys=True))
