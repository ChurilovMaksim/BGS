import numpy as np, math, json, cmath
from pathlib import Path
r=np.random.default_rng(2438); L=np.array([[3.,-4.],[-2.,3.]]); J=np.array([[0.,1.],[-1.,0.]]); eps=1e-3
counts={'horizontal_mixed':0,'vertical_mixed':0,'rate_ribbon_mixed':0,'magnetic_interaction':0,'physical_cocycle':0}
def F(x):
 y=x@L.T; z=y.copy(); z[...,0]+=eps*np.sin(2*np.pi*y[...,1]);return z
def dg(x,w):return (F(x+w)-F(x))-w@L.T
def solve_w(X,G,cuts,vs):
 M=len(X); s=np.zeros((M,2))
 for c,v in zip(cuts,vs):s[(c-1)%M]-=v
 w=np.zeros_like(s)
 for _ in range(50):
  wn=(G@(dg(X,w)+s).ravel()).reshape(M,2)
  if np.max(abs(wn-w))<1e-14:return wn
  w=wn
 return w
# Toy contracting fibre and analytic scalar rate; not a numerical proof for the literal 31-coordinate graph.
def vert(X,w):
 u=np.zeros(len(X)); Z=X+w
 for _ in range(60):
  un=np.roll(.15*u+.02*np.sin(2*np.pi*Z[:,0])+ .001*u*u,1)
  if np.max(abs(un-u))<1e-14:return un
  u=un
 return u
def rate(X,w,u):return np.sum(.03*np.cos(2*np.pi*(X[:,0]+w[:,0]))+.1*u+.01*u*np.sin(2*np.pi*(X[:,1]+w[:,1])))
def ribbon(X,w):
 # Along t -> F(X+t*w)-F(X), exact derivative for the toy symplectic kick.
 t=np.linspace(0,1,65); b=F(X[None,:,:]+t[:,None,None]*w[None,:,:])-F(X)[None,:,:]; y=(X[None,:,:]+t[:,None,None]*w[None,:,:])@L.T; lw=w@L.T; bp=np.broadcast_to(lw,(len(t),len(X),2)).copy();bp[...,0]+=2*np.pi*eps*np.cos(2*np.pi*y[...,1])*lw[:,1][None,:]
 return .5*np.trapezoid(np.sum(np.einsum('tni,ij,tnj->tn',b,J,bp),axis=1),t)
for M in (12,20,32,48):
 A=np.zeros((2*M,2*M))
 for j in range(M):A[2*j:2*j+2,2*((j+1)%M):2*((j+1)%M)+2]+=np.eye(2);A[2*j:2*j+2,2*j:2*j+2]-=L
 Gi=np.linalg.inv(A)
 for D in (2,4,M//2):
  for tr in range(4):
   X=r.uniform(-.5,.5,(M,2));v1=r.normal(size=2)*.01;v2=r.normal(size=2)*.01;w0=np.zeros_like(X);w1=solve_w(X,Gi,[0],[v1]);w2=solve_w(X,Gi,[D],[v2]);w12=solve_w(X,Gi,[0,D],[v1,v2]);
   scale=np.linalg.norm(v1)*np.linalg.norm(v2)*np.exp(-.3*D)
   assert np.sum(np.linalg.norm(w12-w1-w2,axis=1))<10*scale+1e-12;counts['horizontal_mixed']+=1
   u0,u1,u2,u12=[vert(X,w) for w in (w0,w1,w2,w12)]
   assert np.sum(abs(u12-u1-u2+u0))<10*scale+1e-12;counts['vertical_mixed']+=1
   aa=[rate(X,w,u) for w,u in zip((w0,w1,w2,w12),(u0,u1,u2,u12))];rr=[ribbon(X,w) for w in (w0,w1,w2,w12)]
   assert abs(aa[3]-aa[2]-aa[1]+aa[0])+abs(rr[3]-rr[2]-rr[1]+rr[0])<10*scale+1e-12;counts['rate_ribbon_mixed']+=1
   N=41;k1=-N*J@v1;k2=-N*J@v2; ex=math.pi*(np.dot(k1,w12[0]-w1[0])+np.dot(k2,w12[D]-w2[D]))-2*math.pi*N*(rr[3]-rr[2]-rr[1])
   assert abs(ex)<50*N*scale+1e-9;counts['magnetic_interaction']+=1
for z in range(100):
 k,l=r.integers(-10,11,2),r.integers(-10,11,2); x=r.uniform(-.5,.5,2);N=41
 lhs=cmath.exp(1j*math.pi*(k@x+l@(x+J@k/N)));rhs=cmath.exp(1j*math.pi*(k+l)@x-1j*math.pi*(k@J@l)/N)
 assert abs(lhs-rhs)<1e-12;counts['physical_cocycle']+=1
out=dict(status='PASS',checks=counts,total=sum(counts.values()),scope='finite toy symplectic kick and contracting graph plus exact physical cocycle, analytic literal proof separate');Path(__file__).with_name('two_separated_terminal_phase_factorization_finite.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
