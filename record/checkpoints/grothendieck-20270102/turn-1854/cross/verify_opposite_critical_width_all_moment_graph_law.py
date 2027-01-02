import numpy as np,json
from math import pi,sqrt,prod
from itertools import product
from fractions import Fraction
rng=np.random.default_rng(20270102+1849)
counts={'partition_graph_positive':0,'exact_low_moment_formula':0,'fourth_crossing':0,'endpoint_oscillation':0,'distinct_lattice_graph':0,'palm_poisson_illustration':0,'tree_bound':0}
err={'low_moment':0.,'crossing':0.,'lattice_max_relative':0.,'endpoint_cancel':0.,'palm_max_relative':0.}
def req(c,s):
 if not c:raise RuntimeError(s)
def parts(n):
 if n==0:yield ()
 else:
  for p in parts(n-1):
   yield p+((n-1,),)
   for i in range(len(p)):
    yield p[:i]+(p[i]+(n-1,),)+p[i+1:]
def paths(p):
 d={j:i for i,b in enumerate(p) for j in b}
 return [d[j] for j in range(len(d))]
def exactdet(A):
 n=len(A)
 if not n:return 1
 a=[[Fraction(int(x)) for x in row] for row in A]
 z=Fraction(1)
 for i in range(n):
  piv=next(k for k in range(i,n) if a[k][i])
  if piv!=i:a[piv],a[i]=a[i],a[piv];z=-z
  p=a[i][i];z*=p
  for k in range(i+1,n):
   q=a[k][i]/p
   for l in range(i,n):a[k][l]-=q*a[i][l]
 return int(z)
def graph(p):
 t=paths(p);r=len(p);k=len(t)-1
 L=np.zeros((r,r),dtype=int)
 for u,v in zip(t[:-1],t[1:]):
  if u!=v:
   L[u,u]+=1;L[v,v]+=1;L[u,v]-=1;L[v,u]-=1
 keep=[j for j in range(r) if j!=t[0]]
 det=exactdet(L[np.ix_(keep,keep)])
 req(det>0,('connected graph',p,det))
 # g(x)=exp(-x^2/2): hat sqrt(2pi)*exp(-xi^2/2).
 I=(2*pi)**((r-1-k)/2)/sqrt(det)
 counts['partition_graph_positive']+=1
 return I,t,r
for k in range(1,7):
 for p in parts(k+1):
  if not any(0 in b and k in b for b in p):continue
  I,t,r=graph(p)
  # Tree bound (integral of |hat g|=2pi, sup=sqrt(2pi)).
  b=(2*pi)**(-k)*(2*pi)**(r-1)*(sqrt(2*pi))**(k-r+1)
  req(I<=b+1e-14,('tree bound',p,I,b));counts['tree_bound']+=1
def moment(k,lam):
 if k==0:return 1.
 return sum(lam**(k-len(p)+1)*graph(p)[0] for p in parts(k+1) if any(0 in b and k in b for b in p))
for lam in (.4,1.,2.,3.):
 K={j:lam/sqrt(2*pi*j) for j in range(1,5)}
 targ=[1.,K[1],K[2]+K[1]**2,K[3]+3*K[2]*K[1]+K[1]**3]
 for k in range(1,4):
  ee=abs(moment(k,lam)-targ[k]);req(ee<2e-13,('low moment',k,lam,ee))
  err['low_moment']=max(err['low_moment'],ee);counts['exact_low_moment_formula']+=1
 base=K[4]+4*K[1]*K[3]+2*K[2]**2+6*K[1]**2*K[2]+K[1]**4
 cross=lam**3/(2*pi)**2*sqrt(pi/2)
 ee=abs(moment(4,lam)-base-cross);req(ee<3e-13,('fourth',lam,ee))
 err['crossing']=max(err['crossing'],ee);counts['fourth_crossing']+=1
# Exact representative lattice finite sums with and without endpoint phase. Synthetic Gaussian graphs only.
for p in (((0,2),(1,)),((0,3),(1,),(2,)),((0,2,4),(1,3)),((0,),(1,),(2,)),((0,2),(1,3))):
 I,t,r=graph(p);k=len(t)-1;anchor=t[0];other=[j for j in range(r) if j!=anchor]
 for s in (.18,.12,.08):
  grid=np.arange(-int(np.ceil(12/s)),int(np.ceil(12/s))+1)
  arr=np.zeros((len(grid)**len(other),r))
  if other:arr[:,other]=np.stack(np.meshgrid(*([grid]*len(other)),indexing='ij'),axis=-1).reshape(-1,len(other))
  dx=np.diff(arr[:,t],axis=1)*s;val=(2*pi)**(-k/2)*np.exp(-.5*np.sum(dx*dx,axis=1))*s**(r-1)
  whole=val.sum()
  req(abs(whole-I)<1e-9,('lattice full',p,s,whole,I))
  mask=np.ones(len(arr),dtype=bool)
  for u in range(r):
   for v in range(u):mask&=arr[:,u]!=arr[:,v]
  distinct=val[mask].sum()
  er=abs(distinct-I)/I
  req(er<.7,('distinct lattice',p,s,er));err['lattice_max_relative']=max(err['lattice_max_relative'],float(er));counts['distinct_lattice_graph']+=1
  if t[-1]!=anchor:
   cancel=abs(np.dot(val,np.exp(-1j*np.pi*arr[:,t[-1]])))
   req(cancel<1e-8,('oscillatory lattice',p,s,cancel));err['endpoint_cancel']=max(err['endpoint_cancel'],float(cancel));counts['endpoint_oscillation']+=1
# Independent illustrative Palm Poisson Gram Monte Carlo with smooth Gaussian spectral profile.
for lam in (.7,1.3):
 ns=6000;avg=np.zeros(4)
 for _ in range(ns):
  p=np.r_[0.,rng.uniform(-12,12,size=rng.poisson(24))]
  K=lam/sqrt(2*pi)*np.exp(-.5*lam**2*(p[:,None]-p[None,:])**2)
  v=np.zeros(len(p));v[0]=1
  for j in range(4):v=K@v;avg[j]+=v[0]
 avg/=ns
 expected=np.array([moment(k,lam) for k in range(1,5)])
 er=np.max(abs(avg-expected)/expected)
 req(er<.12,('Palm illustration',lam,avg.tolist(),expected.tolist(),er))
 err['palm_max_relative']=max(err['palm_max_relative'],float(er));counts['palm_poisson_illustration']+=4
print(json.dumps({'counts':counts,'max_error_or_relative':err},sort_keys=True))
