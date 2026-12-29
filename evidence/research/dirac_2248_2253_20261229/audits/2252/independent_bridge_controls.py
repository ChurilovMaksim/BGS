"""Finite models supporting a proof audit; their Markov chains are not the native orbit law."""
if not __debug__:
 raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools, json, math
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(9218447)
def proj(A):
 x,V=np.linalg.eig(A);idx=np.argmax(np.abs(x)); a=x[idx];b=x[1-idx];return a,(A-b*np.eye(2))/(a-b)
marks=[];nonunit=0
for H in range(18):
 A=rng.uniform(.25,1.3,size=(2,2));A/=max(np.linalg.eigvals(A).real)
 g=rng.normal(size=(2,2));s=.015;v=np.array([.22,-.48,.63])
 er=[]
 for m in (120,480,1920,7680):
  L=(m//4,m//4,m//2);M=np.eye(2,dtype=complex);P=M.copy();lams=1
  for l,w in zip(L,v):
   T=A*np.exp(1j*(s+w/math.sqrt(m))*g); lam,pr=proj(T)
   M=np.linalg.matrix_power(T/lam,l)@M
   P=pr@P; lams*=lam**l
  assert abs(np.trace(M)-np.trace(P))<2e-8
  if abs(np.trace(P)-1)>1e-8:nonunit+=1
  er.append(abs(np.trace(P)-1))
 assert er[-1]<=er[0]/5+2e-10
 marks+=er
hyper=fourth=orth=0
for m in (14,20,36,64,100,150):
 for n in {m//7,m//3,3*m//4}:
  k=m-n
  for l in range(1,1+m//2):
   xs=range(max(0,l-k),min(l,n)+1)
   den=math.comb(m,l)
   ar=[(j,Q(math.comb(n,j)*math.comb(k,l-j),den)) for j in xs]
   u=Q(n*l,m)
   assert sum(p*(j-u)**4 for j,p in ar)<=3*l**2
   fourth+=1
   for s in (-.6,-.16,.16,.6):
    val=sum(float(p)*math.exp(s*float(j-u)) for j,p in ar)
    assert val<=math.exp(l*s*s/8)+2e-12
    hyper+=1
# Exact third-order cut-change distortion: rotation of a nonzero-endpoint polygon must add the terminal on wrap.
for m in range(3,10):
 for inc in itertools.product((-2,3),repeat=m):
  path=[0]
  for a in inc:path.append(path[-1]+a)
  for start in range(m):
   ref=0
   for j in range(1,m+1):
    ref+=inc[(start+j-1)%m]
    assert ref==path[(start+j)%m]+((start+j)//m)*path[-1]-path[start]
    orth+=1
print(json.dumps(dict(status='PASS',mixed_rank_one_trace_tests=len(marks),nonunit_interface_at_finite_m=nonunit,
  exponentially_rare_hypergeometric_subblock_mgf=hyper,exact_conditional_fourth_moments=fourth,
  exact_rerooted_nontied_prelimit_prefixes=orth),sort_keys=True))
