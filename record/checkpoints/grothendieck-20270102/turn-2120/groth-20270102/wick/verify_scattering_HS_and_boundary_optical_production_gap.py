import numpy as np,json
rng=np.random.default_rng(20270102);cnt=0;worst=0.
def check(a,b,tol=3e-7):
 global cnt,worst
 e=float(np.max(np.abs(a-b)));cnt+=1;worst=max(worst,e)
 if e>tol:raise RuntimeError((a,b,e))
for N in (3,5,11,17):
 th=rng.uniform(-np.pi,np.pi,N);lam=np.exp(1j*th);I=np.eye(N)
 for d in (N,.37*N,1.3*N):
  t=1/(d*np.tan(th/2))
  for h,H in ((.3,.8),(.7,1.9),(1.2,2.4)):
   w=np.exp(-h/d);alpha=d*np.tanh(h/(2*d));beta=np.tanh(h/(2*d))/d
   check((1+w*lam)/(1-w*lam)/d,(t-1j*beta)/(alpha*t-1j))
   X=np.exp(-(H-h)/d)*abs(1-np.exp(-h/d)*lam)**2/abs(1-np.exp(-H/d)*lam)**2
   Y=(np.cosh(h/d)+1)/(np.cosh(H/d)+1)*(1+d*d*np.tanh(h/(2*d))**2*t*t)/(1+d*d*np.tanh(H/(2*d))**2*t*t)
   check(X,Y)
 # exact Haar marked conditional mean drift of scalar vs rank-one, random directions via deterministic finite isotropic basis
 r=.4*N; a=r/N; A=np.diag(lam);heights=[(.5,1.3),(.8,2.)]
 Bs=[(np.exp(-h/r)*lam/(1-np.exp(-h/r)*lam),np.exp(-H/r)*lam/(1-np.exp(-H/r)*lam)) for h,H in heights]
 scalar_der=sum(np.sum(bA-bC) for bC,bA in Bs);port_der=np.array([sum(bA[j]-bC[j] for bC,bA in Bs) for j in range(N)])
 check(port_der.mean()/a,scalar_der/r)
 F=np.prod([np.exp(-N*(H-h)/r)*np.prod(abs(1-np.exp(-h/r)*lam)**2/abs(1-np.exp(-H/r)*lam)**2) for h,H in heights]);
 if F>1+1e-10:raise RuntimeError('positive ratio bound')
 cnt+=1
 # verify radial drift normalization by finite difference
 def value(delta):return np.prod([np.exp(-N*(H-h)/r)*np.prod(abs(1-np.exp(-(h+delta)/r)*lam)**2/abs(1-np.exp(-(H+delta)/r)*lam)**2) for h,H in heights])
 check(2*np.pi*(value(1e-5)-value(-1e-5))/(2e-5),-4*np.pi*F*scalar_der.real/r)
 # Exact optical signed gap: numerical symmetric circular quadrature, no evaluation at zero
 phi=(np.arange(32768)+.5)*2*np.pi/32768;u=np.exp(1j*phi);weight=2*np.pi/len(phi)/(2*np.sin(phi/2)**2)
 Rs=np.ones(len(phi),complex)
 for h,H in heights:
  wc=np.exp(-h/r);wa=np.exp(-H/r);Rs*=np.prod((1-u[:,None]*wc*lam)/(1-u[:,None]*wa*lam),axis=1)/np.prod((1-wc*lam)/(1-wa*lam))
 j=0;Rp=np.ones(len(phi),complex)
 for bC,bA in Bs:Rp*=(1-(u-1)*bC[j])/(1-(u-1)*bA[j])
 check(np.sum(weight*(abs(Rs)**2-1)),np.sum(weight*abs(Rs-1)**2)-4*np.pi*scalar_der.real)
 check(np.sum(weight*(abs(Rp)**2-1)),np.sum(weight*abs(Rp-1)**2)-4*np.pi*port_der[j].real)
print(json.dumps({'checks':cnt,'result':'PASS','worst_absolute_error':worst},sort_keys=True))
