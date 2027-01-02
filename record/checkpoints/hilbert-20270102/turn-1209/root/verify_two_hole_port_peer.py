"""Independent exact divided-difference/GT and actual companion quadrature review."""
import itertools, math,json
import numpy as np
from fractions import Fraction
from functools import lru_cache
rng=np.random.default_rng(20270102); counts={};maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
@lru_cache(None)
def dim(l):
 return math.prod(Fraction(l[i]-l[j]+j-i,j-i) for i in range(len(l)) for j in range(i+1,len(l)))
for n in range(2,25):
 H=n-1
 for m in [n, n+1, 3*n//2, 2*n, 4*n+3]:
  for a,b in itertools.permutations(range(n),2):
   knots=set(range(n))-{a,b}|{a+m,b-m}
   c=H-b
   q=(Fraction(H*m*m,2*m-H+a+c)+a*c)/((m+a)*(m+c))
   # Direct independent Laurent coefficient from all nonpositive knots.
   got=sum(Fraction((-1)**H*math.factorial(H)*math.comb(H-l-1,H-1),math.prod(l-u for u in knots if u!=l)) for l in knots if l<=0)
   check("exact_divided_difference",got-q)
   if q<=Fraction(H,2*(m+H)): raise RuntimeError("claimed strict edge bound failed")
   counts["strict_edge_bound"]=counts.get("strict_edge_bound",0)+1
   if n<=5:
    lam=tuple(x-(H-i) for i,x in enumerate(sorted(knots,reverse=True)))
    s=sum(dim(mu) for mu in itertools.product(*(range(lam[i+1],lam[i]+1) for i in range(n-1))) if sum(mu)==0)
    check("independent_GT_projection",s/dim(lam)-q)
def comp(P):
 n=len(P)-1;C=np.zeros((n,n),complex);C[1:,:-1]=np.eye(n-1);C[:,-1]=-P[:0:-1];return C
def qfun(n,m,a,b):
 H=n-1;c=H-b
 return (H*m*m/(2*m-H+a+c)+a*c)/((m+a)*(m+c))
def test_grid(Q,n,M,L):
 total=0j
 for j in range(L):
  phase=np.exp(2j*np.pi*j/L);P=np.r_[Q,0]+phase*np.r_[0,np.conj(Q[::-1])]
  C=comp(P);ci=np.linalg.inv(C);plus=np.eye(n,dtype=complex);minus=plus.copy()
  for m in range(1,M+1):
   plus=plus@C;minus=minus@ci
   if m<n:continue
   w=16*max(0,1-4*abs(m/n-1.5))**2
   for a,b in itertools.permutations(range(n),2):
    ma=plus[a,a]*minus[b,b]-plus[b,a]*minus[a,b]
    total+=w*ma/qfun(n,m,a,b)
 return total/(L*n*n)
for n in range(2,10):
 M=int(7*n/4)
 for rep in range(4):
  eig=np.exp(1j*rng.uniform(-np.pi,np.pi,n))
  if rep==0: eig[1]=eig[0]
  P=np.poly(eig);p=P[-1];w=rng.dirichlet(np.ones(n));Q=sum(w[j]*np.poly(np.delete(eig,j)) for j in range(n))
  C=comp(P)
  for m in [n,M]:
   X=np.linalg.matrix_power(C,m);Y=np.linalg.matrix_power(np.linalg.inv(C),m)
   v=sum(X[a,a]*Y[b,b]-X[b,a]*Y[a,b] for a,b in itertools.permutations(range(n),2))
   check("true_pair_trace_companion",v+n-abs(np.sum(eig**m))**2,4e-7)
  check("exact_minimal_phase_grid",test_grid(Q,n,M,M+1)-test_grid(Q,n,M,3*M+2),1e-6)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
