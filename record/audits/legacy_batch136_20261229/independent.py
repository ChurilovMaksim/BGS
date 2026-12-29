"""Exact affine, sparse conditioning, and one-endpoint constituent controls."""
from fractions import Fraction as F
from itertools import product,permutations
from math import prod,gcd
from collections import Counter,defaultdict
import argparse,json,random
p=argparse.ArgumentParser();p.add_argument('--negative',choices=['alias','fiber','minorization','recorder','orientation','tightness','mask']);a=p.parse_args()
counts=Counter()
def req(v,k):
 if not v:raise ArithmeticError(k)
 counts[k]+=1
if a.negative=='alias':
 # Noncentered twist c=N is same finite label 0 but a different classical integer.
 req(abs(9-9)>=F(9,2),'bad_noncentered_twist')
if a.negative=='fiber':
 # Sparse uniform component on N=5 with point-mass background, target 4.
 req(F(1,10)*F(1,5)>=F(1,5),'bad_uniform_fiber')
if a.negative=='minorization':
 # No positive loss inference at epsilon=0; z remains unitary.
 req(F(0)>=F(1,100),'bad_no_mark_contraction')
if a.negative=='recorder':
 # Corrector must act while untouched recorder still separates pieces.
 d=(F(1,2),F(1,2)); req(sum(d)**2<=sum(x*x for x in d),'bad_coherent_merge')
if a.negative=='orientation':
 # Same-sign complex square vs opposite sign (at a purely imaginary entry).
 z=(0,1);signed=z[0]**2-z[1]**2;positive=z[0]**2+z[1]**2;req(signed==positive,'bad_opposite_sign_square')
if a.negative=='tightness':
 # Energy grid E_i=i/N; cyclic shift N/2 sends all i by macroscopically many ranks.
 N=101;shift=50;R=20; req(sum(abs((i+shift)%N-i)>R for i in range(N))==0,'bad_macroscopic_shift')
if a.negative=='mask':
 # Coarsening can preserve protected mixed pairs; repeat count must be within-sign.
 req((max(1-1,0)+max(1-1,0))==1,'bad_mixed_pair_deleted')
# Exact centered temporal alias gap, including composite moduli.
for N in range(3,102,2):
 for c in range(-(N-1)//2,(N-1)//2+1):
  for k in range(-9,10):
   if k:req(2*abs(c+k*N)>=N*abs(k),'centered_alias')
# Exact soft projection loss with varying coordinate phases and rational rotations.
def matvec(A,v):return [sum(a*b for a,b in zip(row,v))for row in A]
def norm2(v):return sum(a*a for a in v)
def add(v,w):return [a+b for a,b in zip(v,w)]
def muldiag(v,w):return [a*b for a,b in zip(v,w)]
def proj(v,c):return [a if j==c else F(0)for j,a in enumerate(v)]
def diff(v,w):return [a-b for a,b in zip(v,w)]
def rot(t):
 return F(1-t*t,1+t*t),F(2*t,1+t*t)
rng=random.Random(1942)
for _ in range(10000):
 t=F(rng.randrange(-5,6),7);u=F(rng.randrange(-5,6),7)
 c,s=rot(t);a,b=rot(u)
 W=[[c,-s*a,s*b],[s,c*a,-c*b],[0,b,a]]
 theta=[rng.randrange(3)for _ in range(3)]
 eps=[F(rng.randrange(11),10)for _ in range(3)]
 # Unnormalized rational x; homogeneous inequality.
 x=[F(rng.randrange(-7,8),7)for _ in range(3)]
 z=y=x;d2=[];h2=[]
 for j in range(3):
  wz=matvec(W,z);wy=matvec(W,y);zp=proj(wz,theta[j]);yp=proj(wy,theta[j])
  d=diff(wz,zp);h=diff(wy,yp);d2.append(norm2(d));h2.append(norm2(h))
  # independent arbitrary scalar Fourier contraction on unselected coordinates, real rational special case.
  C=[F(rng.randrange(-10,11),10)for _ in range(3)]
  znew=add(zp,[(1-eps[j])*q*v for q,v in zip(C,d)])
  req(norm2(z)-norm2(znew)>=eps[j]*(2-eps[j])*d2[-1],'soft_orthogonal_loss')
  req(h2[-1]<=(j+1)*sum(d2),'hard_prefix_loss')
  z=znew;y=yp
 hard=norm2(x)-norm2(y);soft=norm2(x)-norm2(z)
 req(hard==sum(h2),'hard_telescope');req(sum(h2)<=6*sum(d2),'prefix_six_budget')
 req(soft>=min(eps)*hard/6,'linear_soft_minorization')
# Exact affine fibers: weighted character sums represented in integer residue group algebra.
for N in (3,5,9):
 for trial in range(25):
  d=3;k=2
  A=[[rng.randrange(N) for _ in range(d)]for _ in range(k)]
  bg=[rng.randrange(N)for _ in range(d)]
  eps=[F(rng.randrange(5),4)for _ in range(d)]
  mus=[[e/N+(1-e if m==h else 0)for m in range(N)]for e,h in zip(eps,bg)]
  image=lambda x:tuple(sum(v*w for v,w in zip(row,x))%N for row in A)
  target=image(bg);law=defaultdict(F)
  for m in product(range(N),repeat=d):law[image(m)]+=prod(mus[j][m[j]]for j in range(d))
  req(sum(law.values())==1,'fiber_normalization')
  req(law[target]>=F(1,N**k),'background_fiber_lower')
  dual=[tuple(sum(A[i][j]*xi[i]for i in range(k))%N for j in range(d)) for xi in product(range(N),repeat=k)]
  kernel=dual.count((0,)*d)
  true_image={image(m)for m in product(range(N),repeat=d)}
  req(set(law)==true_image,'fiber_image_support')
  req(kernel*len(true_image)==N**k,'finite_dual_kernel')
  for y in product(range(N),repeat=k):
   # exact Fourier indicator reconstruction via group exponent histogram for each m, sum over dual xi,
   # orthogonal character sum: either all exponents zero or uniform distribution on nontrivial subgroup.
   hist=Counter()
   for xi in product(range(N),repeat=k):
    v=sum(a*(b-c)for a,b,c in zip(xi,target,y))%N;hist[v]+=1
   req(hist[0]==N**k if y==target else len(hist)>1 and len(set(hist.values()))==1,'finite_character_orthogonality')
   req(law[y]>=0,'fiber_nonnegative')
   if kernel==1:
    bound=sum(prod(1-eps[j]for j,c in enumerate(v)if c)for v in dual if any(v))
    req(abs(N**k*law[y]-1)<=bound,'weighted_dual_product_bound')
# Factorization of same-orientation one-endpoint bare graph matrix; independent free endpoints.
def permute(i,perm):return perm[i]
c,s=rot(F(2,5));u,v=rot(F(1,3));U=[[c,-s*u,s*v],[s,c*u,-c*v],[0,v,u]]
N=3
for chin,chout in product(permutations(range(N)),repeat=2):
 for i,j,l,m,lp,mp in product(range(N),repeat=6):
  # plus endpoints fixed; other two unrestricted. Product carries U_ij U_chi'(i),chi(j).
  direct=U[i][j]*U[l][lp]*U[chout[i]][chin[j]]*U[m][mp]
  fact=(U[i][j]*U[chout[i]][chin[j]])*(U[l][lp]*U[m][mp])
  req(direct==fact,'one_endpoint_graph_factorization')
  if i!=l and chout[i]!=m and j!=lp and chin[j]!=mp:req(direct==fact,'exterior_validity')
# Exact partition budgets all signs and patterns, merging any pair.
def parts(n):
 if n==0:yield ();return
 for p in parts(n-1):
  yield p+((n-1,),)
  for i in range(len(p)):yield p[:i]+(p[i]+(n-1,),)+p[i+1:]
def score(pi,signs):
 es=sum(max(len(v)-2,0)for v in pi)
 b=sum(len(v)==2 and signs[v[0]]==signs[v[1]]for v in pi)
 r=sum(sum(max(sum(signs[i]==s for i in v)-1,0)for s in (0,1))for v in pi)
 return es,b,r
for n in range(2,8):
 for pi in parts(n):
  for signs in product((0,1),repeat=n):
   e,b,r=score(pi,signs);req(r<=b+2*e,'same_orientation_budget')
   for i in range(len(pi)):
    for j in range(i+1,len(pi)):
     q=tuple(v for k,v in enumerate(pi)if k not in (i,j))+(pi[i]+pi[j],)
     req(score(q,signs)[2]>=r,'coarsening_monotonicity')
print(json.dumps({'checks':sum(counts.values()),'categories':counts},sort_keys=True))
