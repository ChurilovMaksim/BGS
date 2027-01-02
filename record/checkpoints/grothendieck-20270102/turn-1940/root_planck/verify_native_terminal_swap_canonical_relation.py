import numpy as np,json
from scipy.optimize import root
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(20270102+1937)
counts={'ordinary_swap':0,'flat_phase':0,'stationary_signature':0,'nonlinear_base_swap':0,'nonlinear_area':0}
err={'ordinary_swap':0.,'flat_phase':0.,'base_swap':0.,'area':0.}
def sig(a,b):return a[0]*b[1]-a[1]*b[0]
for N in (9,15,21,41):
 j=np.arange(N)
 def W(k):
  a,b=k;M=np.zeros((N,N),complex);M[j,(j+b)%N]=np.exp(2j*np.pi*a*(j+b/2)/N);return M
 R=max(1,N//10)
 for _ in range(40):
  k,l,kp=(rng.integers(-R,R+1,size=2) for _ in range(3));lp=k+l-kp
  if max(abs(lp))>R:continue
  direct=np.trace(W(k).conj().T@W(kp)@W(l).conj().T@W(lp))/N**2
  pred=np.exp(1j*np.pi*(sig(k,kp)+sig(l,lp))/N)/N
  er=abs(direct-pred)
  if er>1e-12:raise RuntimeError(('ordinary J',N,er))
  counts['ordinary_swap']+=1;err['ordinary_swap']=max(err['ordinary_swap'],float(er))
def sflat(x,k):return float(x@k+k[0]*k[1]/2)
for _ in range(300):
 X,Y=rng.normal(size=(2,2)),rng.normal(size=(2,2));kap=rng.normal(size=2);a,b,c,d=rng.normal(size=4)
 u=np.array([a+c,b-d]);v=np.array([c,d]);xi=kap/2+u;eta=kap/2+v
 psi=sflat(X[0],xi)+sflat(X[1],kap-xi)-sflat(Y[0],eta)-sflat(Y[1],kap-eta)+sig(u,v)
 Xr=X[0]-X[1];Yr=Y[0]-Y[1];Xc=X.mean(0);Yc=Y.mean(0)
 reduced=(Xc-Yc)@kap+Xr[0]*a+Xr[1]*b+a*b+(Xr[0]-Yr[0])*c-(Xr[1]+Yr[1])*d
 er=abs(psi-reduced);err['flat_phase']=max(err['flat_phase'],float(er));counts['flat_phase']+=1
 if er>1e-12:raise RuntimeError('flat phase')
 aa=-Xr[1];bb=-Xr[0]
 if abs((Xr[0]+bb))+abs((Xr[1]+aa))>1e-12:raise RuntimeError('stationary')
 counts['stationary_signature']+=1
# Nonlinear area-preserving shear conjugacy toy; true curved leaves, not literal BGS.
J=np.array([[0.,1.],[-1.,0.]]);M=np.array([[3.,4.],[2.,3.]])
vals,vec=np.linalg.eig(M);eu=vec[:,np.argmax(vals)];es=vec[:,np.argmin(vals)]
E=np.column_stack([eu,es]);E[:,1]/=np.linalg.det(E);Ei=np.linalg.inv(E)
amp=.035
def H(x):return np.array([x[0]+amp*np.sin(2*np.pi*x[1]),x[1]])
def Hi(x):return np.array([x[0]-amp*np.sin(2*np.pi*x[1]),x[1]])
def coord(x):return Ei@H(x)
def chart(p):return Hi(E@p)
def bracket(y,z):return chart(np.array([coord(y)[0],coord(z)[1]]))
def Hv(x,v):
 w=H(x)
 sol=root(lambda ts:Hi(w+ts[1]*eu)-Hi(w+ts[0]*E[:,1])-v,[0.,0.],tol=1e-11)
 if np.linalg.norm(sol.fun)>1e-10:raise RuntimeError('bracket solver')
 return Hi(w+sol.x[0]*E[:,1])
nodes,weights=leggauss(40);nodes=(nodes+1)/2;weights=weights/2
def phase(x,xi):
 v=J@xi
 return sum(w*(Hv(x,t*v)@xi) for t,w in zip(nodes,weights))
for _ in range(80):
 x1=rng.uniform(-.3,.3,size=2);x2=x1+rng.uniform(-.08,.08,size=2)
 v1=rng.uniform(-.04,.04,size=2);v2=rng.uniform(-.04,.04,size=2)
 y1=Hv(x1,v1);z1=y1+v1;y2=Hv(x2,v2);z2=y2+v2
 r1=bracket(y1,z2);r2=bracket(y2,z1)
 t1=bracket(x1,x2);t2=bracket(x2,x1)
 er=max(np.linalg.norm(r1-t1),np.linalg.norm(r2-t2));err['base_swap']=max(err['base_swap'],float(er));counts['nonlinear_base_swap']+=1
 if er>1e-10:raise RuntimeError('base swap')
 v=x2-x1;xi=-J@v
 area=(coord(x2)[0]-coord(x1)[0])*(coord(x2)[1]-coord(x1)[1])
 pred=phase(t1,xi)+phase(t2,-xi)
 er=abs(pred-area);err['area']=max(err['area'],float(er));counts['nonlinear_area']+=1
 if er>2e-10:raise RuntimeError(('rectangle area',er,pred,area))
print(json.dumps({'counts':counts,'max_error':err},sort_keys=True))
