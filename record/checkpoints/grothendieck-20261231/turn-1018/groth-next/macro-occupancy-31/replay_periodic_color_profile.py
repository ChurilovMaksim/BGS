import numpy as np, itertools, math,json
from collections import defaultdict
rng=np.random.default_rng(20261231);checks=defaultdict(int);errs=defaultdict(float); deviations=[]
def chk(key,e,tol=3e-10):
 e=float(abs(e));checks[key]+=1;errs[key]=max(errs[key],e)
 if e>tol:raise AssertionError((key,e,tol))
def g0(N):
 j=np.arange(N);f=sum(np.exp(-np.pi*(j+ell*N)**2/N) for ell in range(-3,4));return f/np.linalg.norm(f)
def W(N,a,b):
 # ordinary shift/modulation convention; scalar midpoint phase irrelevant
 return np.exp(2j*np.pi*b*np.arange(N)/N)[:,None]*np.roll(np.eye(N),a,axis=0)
def groups(N,d):
 g=g0(N); q=d*d; B=[]
 for a0,b0 in itertools.product(range(d),repeat=2):
  xs=[]
  for a,b in itertools.product(range(a0,N,d),range(b0,N,d)):
   xs.append(np.exp(2j*np.pi*b*np.arange(N)/N)*np.roll(g,a))
  G=np.asarray(xs).T; B.append(G@G.conj().T/N)
 return B
for N,d in ((9,3),(15,3),(27,3),(45,3),(81,3),(75,5)):
 q=d*d;L=N/q; B=groups(N,d);g=g0(N)
 chk('complete_partition',np.linalg.norm(sum(B)-np.eye(N),2))
 # compare exact Weyl expansion from annihilator and shifted base ambiguity
 for i,(a0,b0) in enumerate(itertools.product(range(d),repeat=2)):
  expansion=np.zeros((N,N),complex)
  for a,b in itertools.product(range(0,N,N//d),repeat=2):
   w=W(N,a,b); coeff=np.vdot(g,w.conj().T@g)*np.exp(2j*np.pi*(b0*a-b*a0)/N)
   expansion+=coeff*w
  chk('Weyl_alias_exact',np.linalg.norm(expansion-q*B[i],2))
 dev=max(np.linalg.norm(q*b-np.eye(N),2) for b in B); deviations.append({'N':N,'d':d,'L':L,'relative_op_error':dev})
 for _ in range(10):
  a,b=rng.integers(0,N,size=2)
  if a%(N//d) or b%(N//d):
   w=W(N,a,b); chk('wrong_dual_mark_zero',np.trace(w.conj().T@(q*B[0]))/N)
  # arbitrary weights, including zero mean (two nonzero opposite weights)
  v=rng.uniform(0,1,q)*np.exp(2j*np.pi*rng.random(q));T=sum(v_i*b_i for v_i,b_i in zip(v,B));assert np.linalg.norm(T,2)<=1+1e-10;checks['complex_mask_contraction']+=1
  assert np.linalg.norm(T-v.mean()*np.eye(N),2)<=dev+1e-10;checks['scalar_comparison_bound']+=1
  v=np.zeros(q,complex);v[0]=1;v[1]=-1;T=B[0]-B[1];assert np.linalg.norm(T,2)<=2*dev/q+1e-10;checks['zero_mean_no_inverse']+=1
 # adverse: moving one actual label between groups breaks relative tightness in high L regime
 x=np.outer(g,g.conj())/N
 bad=max(np.linalg.norm(q*(B[0]-x)-np.eye(N),2),np.linalg.norm(q*(B[1]+x)-np.eye(N),2))
 if L>=5:assert bad>dev+1e-4;checks['wrong_residue_move_rejected']+=1
# Exact multinomial grouped coefficient extraction in a scalar (exact tight-subframe) model.
from fractions import Fraction as F
for q in range(2,7):
 for m in range(1,8):
  count=defaultdict(int)
  for seq in itertools.product(range(q),repeat=m):count[tuple(seq.count(c) for c in range(q))]+=1
  for n,c in count.items():
   assert c==math.factorial(m)//math.prod(math.factorial(k) for k in n);checks['multinomial_exact']+=1
  assert sum(F(c,q**m) for c in count.values())==1;checks['scalar_mass_exact']+=1
 # two conjugate/forward shores share same count or use separate arrays
 for m1,m2 in ((1,2),(2,2),(2,3)):
  pooled=defaultdict(int);separate=defaultdict(int)
  for a in itertools.product(range(q),repeat=m1):
   for b in itertools.product(range(q),repeat=m2):
    n1=tuple(a.count(c) for c in range(q));n2=tuple(b.count(c) for c in range(q));n=tuple(x+y for x,y in zip(n1,n2));pooled[n]+=1;separate[(n1,n2)]+=1
  for n,c in pooled.items():assert c==math.factorial(m1+m2)//math.prod(math.factorial(x) for x in n);checks['pooled_shore_multinomial_exact']+=1
  for (n1,n2),c in separate.items():assert c==math.factorial(m1)*math.factorial(m2)//math.prod(math.factorial(x) for x in n1+n2);checks['separate_shore_multinomial_exact']+=1
print(json.dumps({'checks':dict(checks),'maximum_error':dict(errs),'finite_relative_tightness':deviations,'scope':'finite odd divisor controls and exact multinomial counts; asymptotic tower proof analytic'},indent=2,sort_keys=True))
