import json,numpy as np,math,cmath
rng=np.random.default_rng(20270102);err={'holomorphic_generator':0.,'resolvent_tail_identity':0.,'resolvent_tail_bound_violation':0.,'linear_tail_formula':0.,'quadratic_tail_bound_violation':0.};checks=0
for N in [3,5,9]:
 for _ in range(8):
  theta=rng.uniform(-np.pi,np.pi,N);U=np.diag(np.exp(1j*theta)); v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);P=np.outer(v,v.conj());B=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
  M=257; angles=(np.arange(M)+.5)*2*np.pi/M; weights=2*np.pi/M/(2*np.sin(angles/2)**2)
  for m in [1,2,4,6]:
   actual=sum(w*(np.trace(B@np.linalg.matrix_power((np.eye(N)+(np.exp(1j*a)-1)*P)@U,m))-np.trace(B@np.linalg.matrix_power(U,m))) for a,w in zip(angles,weights))
   expected=-2*np.pi*sum(np.trace(B@np.linalg.matrix_power(U,j)@P@np.linalg.matrix_power(U,m-j)) for j in range(m));err['holomorphic_generator']=max(err['holomorphic_generator'],abs(actual-expected));checks+=1
  X=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));C=X@X.conj().T;C/=np.trace(C).real
  t=.08; vals,vec=np.linalg.eigh(C);D=vec@np.diag(1-np.exp(-2*np.pi*t*vals))@vec.conj().T;A=(np.eye(N)-D)@U;r=.8
  for i in range(N):
   z=r*np.exp(-1j*theta[i]);RA=np.linalg.inv(np.eye(N)-z*A);h=2*RA[i,i]-1
   val=1-(1-r)/(1+r)*h.real;ref=2*r/(1+r)*(RA@D)[i,i].real
   err['resolvent_tail_identity']=max(err['resolvent_tail_identity'],abs(val-ref));bd=2*r/(1+r)*D[i,i].real/(1-r)*(1+np.linalg.norm(D,2)/(1-r));err['resolvent_tail_bound_violation']=max(err['resolvent_tail_bound_violation'],max(0.,-val,val-bd));checks+=2
for _ in range(200):
 Y=10**rng.uniform(-2,2);Z=rng.uniform(-50,50);H=Y+1j*Z;D=Y*(rng.normal()+1j*rng.normal())/4;A=10**rng.uniform(-1,2);B=10000+10*abs(H)
 # exact integral of symmetric finite tail from A to B via log differences.
 finite=2j*D*(cmath.log(B-1j*H)-cmath.log(B+1j*H)-cmath.log(A-1j*H)+cmath.log(A+1j*H))
 full=2j*D*(cmath.log(A+1j*H)-cmath.log(A-1j*H)); rem=2j*D*(cmath.log(B-1j*H)-cmath.log(B+1j*H))
 err['linear_tail_formula']=max(err['linear_tail_formula'],abs(finite-full-rem));checks+=1
 # exact positive Lorentzian integral on two tails.
 qfull=4*abs(D)**2*math.pi/Y; qinside=4*abs(D)**2/Y*(math.atan((A+Z)/Y)-math.atan((-A+Z)/Y));tail=qfull-qinside
 err['quadratic_tail_bound_violation']=max(err['quadratic_tail_bound_violation'],max(0.,tail-qfull));checks+=1
assert err['holomorphic_generator']<1e-8 and err['resolvent_tail_identity']<1e-12 and err['resolvent_tail_bound_violation']<1e-12 and err['linear_tail_formula']<1e-9 and err['quadratic_tail_bound_violation']<1e-12,err
print(json.dumps({'scope':'finite exact fixed-direction holomorphic cot Ward, nonnormal old-angle resolvent tail identity, symmetric field tail formulas','checks':checks,'max_errors':err},indent=2))
