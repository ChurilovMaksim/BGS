#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Assertions required; -O and -OO are refused.')
import json,math
from itertools import product
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(41357019)
def Hbasis(n):
 basis=[]
 for a in range(n):
  E=np.zeros((n,n),complex);E[a,a]=1/np.sqrt(n);basis.append(E)
  for b in range(a+1,n):
   E=np.zeros((n,n),complex);E[a,b]=E[b,a]=1/np.sqrt(2*n);basis.append(E)
   E=np.zeros((n,n),complex);E[a,b]=1j/np.sqrt(2*n);E[b,a]=-1j/np.sqrt(2*n);basis.append(E)
 return np.array(basis)
gram=nonconj=match=weighted=0;worst=0
for N in [3,5,7,11,17]:
 basis=Hbasis(N);K=6
 for _ in range(9):
  G=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));q,r=np.linalg.qr(G);unit=q*np.diag(r)/abs(np.diag(r))
  if _%3==0:unit=np.eye(N)*np.exp(.743j)
  if _%3==1:unit=q@np.diag(np.exp(rng.uniform(-np.pi,np.pi,N)*1j))@q.conj().T
  mat=[np.eye(N)]
  for i in range(2*K):mat.append(mat[-1]@unit)
  p=np.array([np.trace(v) for v in mat])
  for t,v in [(1.3,0.),(1.3,.77),(1.3,1.3),(.22,.19)]:
   ds=t-v;Z=p*np.exp(-ds*np.arange(2*K+1)/2);j=np.arange(1,K+1)
   # Independent differential of the finite matrix trace, contracting a real ON normalized Hermitian basis.
   D=np.array([1j*k*np.exp(-k*ds/2)*np.einsum('iab,ba->i',basis,mat[k]) for k in j]);H=D@D.conj().T;P=D@D.T
   for a,b in product(j,repeat=2):
    if a==b:h=a*a*np.exp(-a*ds)
    elif a>b:h=a*b/N*np.exp(-b*ds)*Z[a-b]
    else:h=a*b/N*np.exp(-a*ds)*np.conj(Z[b-a])
    assert abs(H[a-1,b-1]-h)<1e-12;gram+=1
    assert abs(P[a-1,b-1]+a*b*Z[a+b]/N)<1e-12;nonconj+=1
   for _ in range(3):
    d=rng.normal(size=K)+1j*rng.normal(size=K);R=max(abs(Z[1:K+1]));sig=(abs(d)**2*(j**2*np.exp(-j*ds))).sum()
    est=abs(d@H@d.conj()-sig)
    bound=R/N*sum(abs(d[a-1]*d[b-1])*a*b*np.exp(-min(a,b)*ds) for a,b in product(j,repeat=2) if a!=b)
    assert est<bound+3e-12;match+=1
   for a,b in product(j,repeat=2):
    k=min(a,b);z=a*b*(-np.expm1(-k*t))/k;assert z<=max(a,b)+1e-15;weighted+=1
# Exact scalar damped ODE on positive trace-word partitions, including random finite N inputs that are not trace-bounded uniformly.
def parts(n,m=1):
 if n==0:yield ();return
 for a in range(m,n+1):
  for b in parts(n-a,a):yield (a,)+b
def heatmean(lam,k,t):
 N=len(lam);ks=list(parts(k));pos={v:i for i,v in enumerate(ks)};M=np.zeros((len(ks),len(ks)))
 for i,p in enumerate(ks):
  for j,a in enumerate(p):
   rr=list(p);rr.pop(j)
   for b in range(1,a):M[i,pos[tuple(sorted(rr+[b,a-b]))]]-=a/(2*N)
   for l in range(j+1,len(p)):
    r=list(p);c=r.pop(l);r.pop(j);M[i,pos[tuple(sorted(r+[a+c]))]]-=a*c/N
 sig=[0,*[np.exp(-t*j/2)*sum(lam**j) for j in range(1,k+1)]];x=np.array([math.prod(sig[j] for j in p) for p in ks]);return (expm(t*M)@x)[pos[(k,)]],sig
small=big=0;cases=[]
for N,k in [(401,3),(1009,4),(1601,5),(2101,7),(4003,8)]:
 for typ in range(5):
  lam=np.exp(2j*np.pi*np.arange(N)/N)
  if typ==0:lam[:N//6]=1
  if typ==1:lam=np.exp(2j*np.pi*(np.arange(N)%k)/k)
  if typ==2:lam=np.exp(1j*(2*np.pi*np.arange(N)/N+.02*np.sin(2*np.pi*k*np.arange(N)/N)))
  if typ==4:lam=np.exp(1j*(2*np.pi*np.arange(N)/N+1/N*np.sin(2*np.pi*k*np.arange(N)/N)))
  t=.57;h,s=heatmean(lam,k,t);B=max(abs(np.asarray(s[1:])));ratio=abs(h-s[k])/(1+abs(s[k]))
  # Independent all-partition bounded multiplication norm in a B-scaled basis.
  bound=B*np.expm1(t*k*k*max(1,B)/N)
  assert abs(h-s[k])<bound+1e-10
  if B>N**.25:big+=1
  else:small+=1
  cases.append({'N':N,'k':k,'type':typ,'damped_center':float('%.7g'%abs(s[k])),'relative_true_mean_error':float('%.7g'%ratio)})
# Energy at and across the width, independent direct finite sums with a saturated abstract envelope.
ther=0;mt=0;maxrat=0;slopes=[]
for a in [1.32,1.7,2.7]:
 for logN in [7,11,20,45,77,144]:
  N=np.exp(logN);J=logN/np.log(a);j=np.arange(1,int(5*J)+1);lm=np.minimum(logN,np.log(a)*j)
  for u in [0,.5*np.log(logN),np.log(logN),np.log(logN)+1]:
   t=2*np.log(a)-u/J
   def exp_therm(v):
    q=np.exp(-j*v);cap=np.exp(2*lm-j*v);H=sum(-np.log1p(-q)+cap/j-q);D=-sum(cap+j*q*q/(1-q));DD=sum(j*cap+j*j*q*q*(2-q)/(1-q)**2);return H,D,DD
   H,D,DD=exp_therm(t);dh=1e-6
   assert abs((exp_therm(t+dh)[0]-exp_therm(t-dh)[0])/(2*dh)-D)<2e-6*(1+abs(D))
   assert DD>0 and abs((exp_therm(t+dh)[1]-exp_therm(t-dh)[1])/(2*dh)-DD)<3e-6*(1+DD);ther+=1
   lq=-j*t+2*j/logN;cut=int(J);diag=sum(2*np.exp(2*lm+lq)/(j*(1+np.exp(lq))))
   v=u+2/np.log(a);bound=np.exp(v/2)*np.log(2*J)+np.exp(v)/(1+v)+np.exp(v)/J
   assert diag<60*bound;mt+=1;maxrat=max(maxrat,diag/bound)
print(json.dumps(dict(dampened_conjugate_bracket_real_lie_basis=gram,independent_nonconjugate_bracket_real_lie_basis=nonconj,
upper_stopped_matched_variance_quadratic_forms=match,integrated_frequency_cross_bounds=weighted,
finite_normalized_center_controls_small_B=small,finite_normalized_center_controls_large_B=big,true_heat_cases=cases,
finite_boundary_model_entropy_first_second_derivatives=ther,lower_boundary_diagonal_sum_controls=mt,
max_compared_diagonal_ratio=float('%.6g'%maxrat)),sort_keys=True,indent=2))
