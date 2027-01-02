import math,json,numpy as np
rng=np.random.default_rng(20270102)
c=0;worst=0.
def f(p):
 x,y=p
 return math.exp(-x*x-y*y)*math.sin(x+.3*y)+.27
def it(p,n):
 return p[0]*2.**n,p[1]*2.**(-n)
def U(x,y):
 return sum(f(it(y,n))-f(it(x,n)) for n in range(-65,0))
def S(x,y):
 return sum(f(it(y,n))-f(it(x,n)) for n in range(65))
X=(0.,0.)
def C(u,v):
 a=(u,0.);b=(0.,v);z=(u,v)
 return U(b,z)+S(a,z)-S(X,b)-U(X,a)
for d in range(1,8):
 r=2.**d
 for _ in range(100):
  u,v=rng.uniform(-1,1,2);z=(u,v);p=(u/r,v);q=(u,v/r)
  defect=U(p,z)+S(q,z)-sum(f(it(p,n)) for n in range(d))
  rhs=-d*f(X)+C(u,v)-C(u/r,v)
  err=abs(defect-rhs);worst=max(worst,err)
  if err>1e-12 or abs(C(u/r,v)-C(u,v/r))>1e-12:raise ValueError((d,u,v,err))
  if abs(C(u,0))>1e-12 or abs(C(0,v))>1e-12:raise ValueError('axes')
  c+=4
# finite exact analogue: orthogonal aperture projections and transported dilation shift
maxgram=0.
for n in [5,7,9]:
 for d in [1,2]:
  # n aperture pieces, 2-dimensional each; shift operator maps t+d to t
  D=np.zeros((2*n,2*n))
  for t in range(n-d):D[2*t:2*t+2,2*(t+d):2*(t+d)+2]=np.eye(2)
  K=rng.normal(size=(2*n,2*n))+1j*rng.normal(size=(2*n,2*n))
  J=rng.normal(size=(2*n,2*n))+1j*rng.normal(size=(2*n,2*n))
  B=K.conj().T@K; B2=J.conj().T@J
  P=[]
  for t in range(n):
   z=np.zeros((2*n,2*n));z[2*t:2*t+2,2*t:2*t+2]=np.eye(2);P.append(z)
  p=[np.trace(P[t+d]@B@P[t]@D@P[t+d]) for t in range(n-d)]
  q=[np.trace(P[t+d]@B2@P[t]@D@P[t+d]) for t in range(n-d)]
  T=np.kron(B,B2.conj());D12=np.kron(D,D.conj())
  for k in range(2*(n-d)-1):
   pairs=[(t,k-t) for t in range(n-d) if 0<=k-t<n-d]
   Q=sum(np.kron(P[t],P[s]) for t,s in pairs)
   Qp=sum(np.kron(P[t+d],P[s+d]) for t,s in pairs)
   got=np.trace(Qp@T@Q@D12@Qp);expected=sum(p[t]*q[s].conjugate() for t,s in pairs)
   err=abs(got-expected);maxgram=max(maxgram,err)
   if err>1e-10:raise ValueError('gram')
   if np.linalg.norm(Qp@Q)>1e-12 or np.linalg.norm(D12@Qp@D12.T-Q)>1e-12:raise ValueError('projection')
   c+=3
print(json.dumps(dict(checks=c,holonomy_max_error=worst,gram_max_error=maxgram),indent=2))
