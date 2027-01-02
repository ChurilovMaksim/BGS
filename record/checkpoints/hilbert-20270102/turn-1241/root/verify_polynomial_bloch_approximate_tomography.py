"""Finite exact native clean flag, pre-alias sampler and signed Fourier tests."""
import json,sys,math,itertools
from collections import deque
import numpy as np
rng=np.random.default_rng(20270102);counts={};maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
L=np.array([[3,-4],[-2,3]],dtype=object)
Li=np.array([[3,4],[2,3]],dtype=object)
def power(m):
 a=np.eye(2,dtype=object); p=L if m>=0 else Li
 for _ in range(abs(m)):a=a@p
 return a
def center(v,D):return tuple((2*int(x)+D)%(2*D)//2-D//2 if D%2==0 else (int(x)+(D//2))%D-D//2 for x in v)
# General centered representative: 2k in [-D,D).
def cen(v,D): return np.array([int(x)%D-D if 2*(int(x)%D)>=D else int(x)%D for x in v],dtype=object)
def inside(v,D):return all(-D<=2*x<D for x in v)
def roots(m):
 B=power(m)-np.eye(2,dtype=object); D=abs(int(B[0,0]*B[1,1]-B[0,1]*B[1,0]))
 ad=np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]],dtype=object)
 gens=[tuple(int(z)%D for z in ad[:,i]) for i in [0,1]]
 G={(0,0)};q=deque(G)
 while q:
  v=q.popleft()
  for w in gens:
   u=tuple((a+b)%D for a,b in zip(v,w))
   if u not in G:G.add(u);q.append(u)
 check("actual_periodic_group_size",len(G)-D)
 return D,sorted(G)
for m in range(1,6):
 D,G=roots(m)
 for v in G:
  vv=cen(v,D)
  digits=[]
  for j in range(-1,m+1):
   w=cen(power(j)@vv,D);digits.append(inside(L@w,D))
  for ell in range(1,m+1):
   actual=all(digits[1:ell+1])
   endpoint=inside(power(ell)@vv,D)
   check("exact_clean_cylinder_endpoint",int(actual)-int(endpoint))
   flag=actual and not digits[0] and not digits[ell+1]
   rule=endpoint and not inside(Li@vv,D) and not inside(power(ell+1)@vv,D)
   check("exact_maximal_flag",int(flag)-int(rule))
# Dyadic proposal for centered cyclic distance.
def proposal(Q,shift=0):
 u=np.arange(Q);d=(u-shift)%Q;d=np.minimum(d,Q-d)
 shell=np.zeros(Q,dtype=int);nz=d>0;shell[nz]=1+np.floor(np.log2(d[nz])).astype(int)
 groups=np.unique(shell);p=np.empty(Q)
 for j in groups:p[shell==j]=1/(len(groups)*np.sum(shell==j))
 return p
for Q in [5,8,17,64,259,1024,5003]:
 for width in [1,Q//4,Q//2,Q-1]:
  I=np.zeros(Q);I[:width]=1
  c=np.fft.fft(I)/Q;p=proposal(Q)
  check("proposal_probability_normalization",p.sum()-1,1e-12)
  check("aux_interval_importance_bound",max(0,np.max(abs(c)/p)-4*(1+math.log2(Q))),1e-12)
  for alpha in [0,.5,Q/7,.99999,Q-.5]:
   w=np.exp(2j*np.pi*alpha*np.arange(Q)/Q)
   f=np.fft.fft(w)/Q; p=proposal(Q,int(round(alpha))%Q)
   check("off_grid_importance_bound",max(0,np.max(abs(f)/p)-4*(1+math.log2(Q))),1e-11)
# Complete tiny pre-alias row expansion, two centered ambient grid coordinates.
for D in [4,5,7,9]:
 k=cen(range(D),D).astype(float);X,Y=np.meshgrid(k,k,indexing='ij')
 for row in [(1,0),(2,-3),(-4,1)]:
  Q=4*D*(1+sum(abs(x) for x in row))+1
  I=np.array([(-D<=2*z<D) for z in cen(range(Q),Q)],float)
  c=np.fft.fft(I)/Q; out=np.zeros((D,D),complex)
  for t in range(Q):
   c1=np.fft.fft(np.exp(2j*np.pi*t*row[0]*k/Q))/D
   c2=np.fft.fft(np.exp(2j*np.pi*t*row[1]*k/Q))/D
   out+=c[t]*np.outer(c1,c2)
  reconstructed=np.fft.ifft2(out)*D**2
  truth=(-D<=2*(row[0]*X+row[1]*Y))&(2*(row[0]*X+row[1]*Y)<D)
  check("actual_pre_alias_exact_expansion",np.max(abs(reconstructed-truth)),1e-10)
# Primitive distinctness with actual L-orbits; disjoint on the true least-period subset.
for m in [2,3,4]:
 D,G=roots(m)
 def perm(v,j):return tuple(int(z)%D for z in power(j)@np.array(v,dtype=object))
 prim=[v for v in G if all(perm(v,j)!=v for j in range(1,m))]
 for x,y in itertools.product(prim[:min(60,len(prim))],repeat=2):
  hits=sum(perm(y,j)==x for j in range(m))
  if hits not in [0,1]:raise RuntimeError("primitive graph overlap")
  counts["true_primitive_graph_disjoint"]=counts.get("true_primitive_graph_disjoint",0)+1
# Exact finite signed Fourier identity with arbitrary beta and a genuine difference mask.
for D in [5,9,13,16]:
 for rep in range(12):
  beta=rng.normal(size=D)+1j*rng.normal(size=D)
  flag=(np.arange(D)<D//2).astype(float)
  H=flag[(np.arange(D)[:,None]-np.arange(D)[None,:])%D]
  actual=np.sum(beta[:,None]*beta[None,:].conj()*H)
  c=np.fft.fft(flag)/D;F=np.fft.ifft(beta)*D;est=np.sum(c*abs(F)**2)
  check("true_signed_fourier_pair_identity",actual-est,2e-10)
  p=proposal(D);j=rng.choice(D,size=12000,p=p);samples=c[j]/p[j]*abs(F[j])**2
  se=np.std(samples)/math.sqrt(len(samples))
  check("sampled_complex_pair_within_eight_SE",max(0,abs(np.mean(samples)-actual)-8*se),1e-8)
for J in range(1,10):
 for C in range(0,30):
  B=sum((-1)**(j+1)*math.comb(C,j) for j in range(1,J+1))
  if C<=J: check("exact_truncated_boolean_union",B-int(C>0))
  else:check("polynomial_supported_remainder",max(0,abs(B-int(C>0))-(C+1)**J))
if "--bad" in sys.argv:check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
