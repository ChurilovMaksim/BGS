"""Finite controls for positive tilt, Fourier Abel, and two adverse arrays; no weak-limit claims tested."""
import json, math, sys
import numpy as np
if not __debug__: raise RuntimeError("Run without -O/-OO")
rng=np.random.default_rng(20270101)
c=(1-math.exp(-2))/(1+2*math.pi)**2
nK=nT=nA=nF=0
min_margin=float('inf');max_abel=0.;max_fejer=0.
def kernel(x,N,R):
    r=np.exp(-R/N); d=(x+N/2)%N-N/2
    return -np.expm1(-2*R/N)/(N*((1-r)**2+4*r*np.sin(np.pi*d/N)**2))
for N in (17,51,101,501,3001):
  for R in (.2,1.,2.,min(10,N)):
    if R>N/2: continue
    a=kernel(np.linspace(-R,R,801),N,R)
    assert a.min()>=(c/R)*(1-2e-10);nK+=len(a)
for N in (1001,3001,7001):
 for R in (1.,2.,4.):
  a=.5;M=int(R/a);K=math.ceil(2*R/c)
  if K+10>N: continue
  for mult in (K+1,min(N-1,2*K),N-1):
   spec=np.r_[np.zeros(mult), np.linspace(0,N,N-mult,endpoint=False)]
   for x in np.r_[np.linspace(-R,R,49), rng.uniform(0,N,25)]:
    dx=(spec-x+N/2)%N-N/2
    C=np.array([np.sum((dx>=-R/2+j*a)&(dx<-R/2+(j+1)*a)) for j in range(M)])
    X=kernel(dx,N,R).sum()
    rhs=c*c/(4*R*R)*np.sum((C.astype(float)**2)*(C>K))
    margin=(X-1)**2-rhs
    assert margin>=-1e-10
    min_margin=min(min_margin,margin)
    if rhs>0: nT+=1
# Exact Fourier sums on small finite arrays with independent spectral origins, but same physical labels.
for N in (9,17,31,51):
 for rep in range(10):
  x=np.sort(rng.uniform(0,N,N)); Q=N//3
  m=np.arange(-4*N,4*N+1)
  A=np.abs(np.exp(2j*np.pi*m[:,None]*x[None,:]/N).mean(1))**2
  AA={int(k):v for k,v in zip(m,A)}
  for off in (-3*N,-2*N,-N,0,N,2*N,3*N):
   lhs=sum((1-abs(j)/Q)*AA[off+j] for j in range(-Q+1,Q))
   rhs=sum((1-abs(j)/Q)*AA[j] for j in range(-Q+1,Q))
   assert lhs<=rhs+1e-10
   max_fejer=max(max_fejer,lhs-rhs);nF+=1
  for R in (.2,1.,5.,20.):
   eta=.11
   M=int(eta*N)
   if not M: continue
   a=np.array([AA[j] for j in range(1,M+1)])
   low=np.sum(np.exp(-2*R*np.arange(1,M+1)/N)*a)
   S=np.cumsum(a)
   cuts=np.r_[np.arange(1,M+1)/N,eta]
   integr=np.sum(S*(np.exp(-2*R*cuts[:-1])-np.exp(-2*R*cuts[1:])))
   other=np.exp(-2*R*eta)*S[-1]+integr
   max_abel=max(max_abel,abs(low-other));assert abs(low-other)<1e-11;nA+=1
cases=[]
for N in (1001,4099,16001,65537):
 k=int(math.sqrt(N));eta=.05;M=int(eta*N);m=np.arange(1,M+1,dtype=float)
 old=np.sin(np.pi*k*m/N)/np.sin(np.pi*m/N)
 mass=np.sum((k-old)**2)/N**2
 # old Dirichlet phases aligned to collapsed barycenter
 delta=N**(-.25);u=np.arange(N)/N;y=u.copy()
 for _ in range(8):
    y-=(y+delta*np.sin(2*np.pi*y)/(2*np.pi)-u)/(1+delta*np.cos(2*np.pi*y))
 q1=abs(np.mean(np.exp(2j*np.pi*y)));gaps=N*np.diff(np.r_[y,1.])
 assert np.max(abs(gaps-1))<=delta/(1-delta)+1e-8
 assert abs(q1-delta/2)<3/N
 cases.append(dict(N=N,collapsed_S_over_eta=float(mass/eta),sqrt_cluster_tail=float(k*k/N),soft_energy_lower=float(N*np.exp(-2/N)*q1*q1),gap_error=float(np.max(abs(gaps-1)))))
print(json.dumps(dict(kernel_controls=nK,positive_tile_cases=nT,tile_min_margin=min_margin,shifted_fejer_cases=nF,shifted_max_excess=max_fejer,abel_cases=nA,abel_max_error=max_abel,adverse_arrays=cases,scope="finite positive kernel inequalities, shifted Fejer, Stieltjes Abel and explicit comparators"),sort_keys=True))
