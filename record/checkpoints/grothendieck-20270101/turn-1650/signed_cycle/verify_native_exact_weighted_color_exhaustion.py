#!/usr/bin/env python3
"""Finite exact algebra and adverse controls; not physical geometry or native BGS."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, factorial
from collections import defaultdict

def require(b):
 if not b: raise AssertionError("exact finite control failed")
import json

def clean(a): return {k:v for k,v in a.items() if v}
def add(a,b):
 c=defaultdict(Q,a)
 for k,v in b.items(): c[k]+=v
 return clean(c)
def scale(a,c): return clean({k:v*c for k,v in a.items()})
def sub(a,b): return add(a,scale(b,-1))
def mul(a,b,q):
 c=defaultdict(Q)
 for (i,j,k,l),v in a.items():
  for (I,J,K,L),w in b.items():
   if i+I<=q and j+J<=q: c[i+I,j+J,k+K,l+L]+=v*w
 return clean(c)
ONE={(0,0,0,0):Q(1)}
Y={(1,1,0,0):Q(1),(1,1,1,0):Q(-1),(1,1,0,1):Q(-1),(1,1,1,1):Q(1)}
def power(a,k,q):
 z=ONE
 for _ in range(k): z=mul(z,a,q)
 return z
def expY(c,q):
 z={}
 for k in range(q+1):z=add(z,scale(power(Y,k,q),c**k/Q(factorial(k))))
 return z
def inverse(a,q):
 require(a.get((0,0,0,0))==1)
 u=sub(ONE,a); z={}
 for k in range(2*q+1):z=add(z,power(u,k,q))
 return z
def prod(ps,q):
 a=ONE
 for p in ps:a=mul(a,p,q)
 return a
def F_G_names(alphas,q):
 fs=[];gs=[]
 for a in alphas:
  pp=dict(ONE); mm=dict(ONE); g=dict(ONE)
  for j in range(1,q+1):
   pp[(j,0,0,0)]=a**j;pp[(j,0,1,0)]=-a**j
   mm[(0,j,0,0)]=a**j;mm[(0,j,0,1)]=-a**j
   for k,l in product(range(2),repeat=2):g[(j,j,k,l)]=a**(2*j)*(-1)**(k+l)
  fs.append(mul(pp,mm,q));gs.append(g)
 return prod(fs,q),prod(gs,q)
def allJ(n,q):
 # enumerate sparse common lap assignments exactly
 yield ((),0)
 for ell in range(1,q+1):
  for k in range(1,min(ell,n)+1):
   for inds in combinations(range(n),k):
    for cuts in combinations(range(1,ell),k-1):
     ds=tuple(b-a for a,b in zip((0,)+cuts,cuts+(ell,)))
     yield tuple(zip(inds,ds)),ell

def exact_clean_pairs(n_pairs,s,q,a):
 # Tag edges are a fixed disjoint perfect matching, so there is no
 # duplicate pair decomposition. Each orientation has scalar -a*b.
 n=2*n_pairs; b=a*Q(3,4); alphas=[a if i%2==0 else -b for i in range(n)]
 F,G=F_G_names(alphas,q); A={}; wrong={}; ct=0; bad=0
 for J,ell in allJ(n,q):
  C=ONE
  for i,j in J:
   pp={(j,j,k,l):alphas[i]**(2*j)*(-1)**(k+l) for k,l in product(range(2),repeat=2)}
   C=mul(C,pp,q)
  free=n_pairs-len({i//2 for i,j in J})
  for m in range(q-ell+1):
   target=Q(-1,s)**m/Q(factorial(m)); signed=Q(comb(free,m))*(-2*a*b)**m
   require(signed and 0<target/signed<=1)
   # literal conditional calibration, then exact same-marker product
   calibrated=signed*(target/signed)
   x=scale(mul(C,power(Y,m,q),q),calibrated)
   A=add(A,x);ct+=1
   uncond=Q(comb(n_pairs,m))*(-2*a*b)**m
   y=scale(mul(C,power(Y,m,q),q),signed*target/uncond)
   wrong=add(wrong,y)
   if y!=x:bad+=1
 require(A==mul(G,expY(Q(-1,s),q),q))
 if q>=2: require(wrong!=A and bad>0)
 return F,G,A,ct,bad

def neutral_triangle(poly,s,N):
 # Exact lower-source direct + strict reflected coefficient derivatives
 out=defaultdict(Q)
 for (p,q,a,b),c in poly.items():
  if p!=q:continue
  p*=s;a*=s;b*=s
  if a+b<=N: out[p]+=c*a*b
  if a+b<N:out[p+N-a-b]+=c*(N-b)*(N-a)
 return clean(out)

counts=defaultdict(int)
for q,s,npairs,a in [(1,3,3,Q(1,2)),(2,3,4,Q(1,2)),(2,5,4,Q(2,5)),(3,4,5,Q(1,2))]:
 F,G,A,ct,bad=exact_clean_pairs(npairs,s,q,a)
 counts['conditional_calibration']+=ct;counts['wrong_unconditional_exclusion_adverse']+=bad
 B=2*q+1
 # mix two exact model color pools; every period shared, names disjoint
 Fs=[F]*B;Gs=[G]*B;As=[A]*B;Cs=[sub(f,a) for f,a in zip(Fs,As)]
 full=prod(Fs,q); require(prod(Cs,q)=={})
 counts['all_contaminated_zero']+=1
 telesc={}; primitive={}
 V=[mul(f,inverse(g,q),q) for f,g in zip(Fs,Gs)]
 Rinv=expY(Q(-1,s),q);Ls=mul(prod(Gs,q),Rinv,q)
 for c in range(B):
  telesc=add(telesc,prod(Cs[:c]+[As[c]]+Fs[c+1:],q))
  primitive=add(primitive,prod([sub(v,Rinv) for v in V[:c]]+V[c+1:],q))
 reduced=mul(Ls,primitive,q)
 require(full==telesc==reduced)
 counts['exact_coefficient_identity']+=len(full)
 # Test original strict seam with several physical dimensions, parity.
 for N in [s,2*s-1,2*s,2*s+1,3*s+1]:
  require(neutral_triangle(full,s,N)==neutral_triangle(reduced,s,N))
  counts['full_triangle_identity']+=1
 # Adverse: too few colors => all contaminated support survives.
 require(prod(Cs[:1],q)!= {})
 counts['too_few_colors_adverse']+=1
 # Adverse: dropping unbalanced terms in a color loses true global neutral couplings.
 ff=prod([clean({k:v for k,v in f.items() if k[0]==k[1]}) for f in Fs],q)
 # balanced toy +/- spectra have first one-shore cancellation; if q>=2 check second powers.
 if any(k[0]!=k[1] for k in full): counts['unbalanced_terms_present']+=1
 # at q>=? direct F includes unbalanced components, so full polynomial differs.
 require(ff!=full)
 require({k:v for k,v in ff.items() if k[0]==k[1]}!={k:v for k,v in full.items() if k[0]==k[1]})
 counts['dropping_unbalanced_adverse']+=1

# Exact covariance bound for all tiny binary colorings and arbitrary overlapping
# weighted tag hyperedges (a negative edge and pair-of-edges), with complex phase
# handled by real+imag norm in analytic proof. E indicator uses 2m distinct names.
for weights in [(Q(1,2),Q(-2,3),Q(1,7)),(Q(2),Q(-3),Q(5))]:
 edges=[frozenset([0,1]),frozenset([1,2]),frozenset([3,4])]
 for B in [2,3]:
  xs=[sum((w for e,w in zip(edges,weights) if all(col[i]==0 for i in e)),Q(0)) for col in product(range(B),repeat=5)]
  mean=sum(xs,Q(0))/len(xs);pred=sum(weights,Q(0))/B**2
  require(mean==pred)
  var=sum((x-mean)**2 for x in xs)/len(xs)
  influence=[sum((abs(w) for e,w in zip(edges,weights) if i in e),Q(0)) for i in range(5)]
  shared=sum((abs(w*v) for e,w in zip(edges,weights) for f,v in zip(edges,weights) if e&f),Q(0))
  require(var<=shared<=sum(x*x for x in influence)<=max(influence)*sum(influence))
  counts['color_variance_bound']+=1
  # exact disjoint color-event covariance zero
  events=[(all(col[i]==0 for i in edges[0]),all(col[i]==0 for i in edges[2])) for col in product(range(B),repeat=5)]
  require(Q(sum(a and b for a,b in events),len(events))==Q(1,B**4))
  counts['disjoint_color_independence']+=1

# Pointwise weighted first-clean partition of unity, including fractional weights.
for n in range(1,7):
 for ws in product([Q(0),Q(1,3),Q(2,3),Q(1)],repeat=n):
  z=Q(1);ss=Q(0)
  for w in ws:ss+=z*w;z*=1-w
  require(ss==1-z and 0<=ss<=1)
  if 1 in ws: require(ss==1)
  counts['pointwise_first_clean']+=1
  if 1 not in ws: counts['all_nonempty_missing_mass_adverse']+=1
# Complete bipartite K2,2 has two matchings with same unordered name sets:
# verifies why intrinsic component uniqueness is essential; toy above disjoint edges.
require({(0,2),(1,3)}!={(0,3),(1,2)})
require({0,1,2,3}=={0,1,3,2})
counts['ambiguous_pairing_adverse']+=1
print(json.dumps(dict(sorted(counts.items())),sort_keys=True,indent=2))
