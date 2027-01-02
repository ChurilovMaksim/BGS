import numpy as np
rng=np.random.default_rng(50194); checks=0
def check(ok):
 if not ok: raise AssertionError('explicit control')
for M in (10,30,80,200):
 for _ in range(50):
  n=max(2,M//2); d=rng.uniform(-np.pi,np.pi,n)
  # balanced exact shifts with all real parts negative
  z=np.array([-.8+.31j,-1.2-.11j]); w=np.array([-.9-.05j,-1.1+.25j])
  x=1/np.tan(d/2)/M
  raw=np.prod((1-np.exp(z[:,None]/M+1j*d[None,:]))/(1-np.exp(w[:,None]/M+1j*d[None,:])))
  pref=(np.prod(1+np.exp(z/M))/np.prod(1+np.exp(w/M)))**n
  exact=pref*np.prod((1-1j*M*np.tanh(z[:,None]/(2*M))*x[None,:])/(1-1j*M*np.tanh(w[:,None]/(2*M))*x[None,:]))
  check(abs(raw-exact)<2e-8*(1+abs(raw))); checks+=1
  # exact log derivative has balance at zero and bounded linear growth globally
  t=np.r_[rng.normal(size=20),10**rng.uniform(-5,5,20)]
  deriv=np.sum((-1j*z[:,None]/2)/(1-1j*z[:,None]*t/2)-(-1j*w[:,None]/2)/(1-1j*w[:,None]*t/2),axis=0)
  check(np.max(abs(deriv)/np.maximum(abs(t),1e-14))<10); checks+=1
  # Adversarial near pole and large cot controls for log sum comparison.
  a=np.r_[rng.normal(size=20),1e-9,1e2,-1e5]; b=a+rng.normal(scale=.001,size=a.size)
  fun=lambda v: np.sum(np.log(1-1j*z[:,None]*v/2)-np.log(1-1j*w[:,None]*v/2),axis=0)
  check(abs(np.sum(fun(a)-fun(b)))<=10*np.linalg.norm(a-b)*(np.linalg.norm(a)+np.linalg.norm(b)));checks+=1
  # Unbalanced shifts have nonzero linear derivative, the omitted far gauge.
  bad=w.copy();bad[0]-=.2
  check(abs(np.sum(-1j*(z-bad)/2))>.09);checks+=1
print('PASS',checks)
# Exact weighted cot Cauchy characteristic tested including repeated labels and uneven weights.
for _ in range(10):
 theta=rng.uniform(-np.pi,np.pi,5); theta[1]=theta[0]
 weights=rng.uniform(.001,.2,5); weights[2]=0
 origin=rng.uniform(-np.pi,np.pi,300000)
 H=np.sum(weights[:,None]/np.tan((theta[:,None]-origin[None,:])/2),axis=0)
 for p in (.2,1.3,-.6):
  check(abs(np.mean(np.exp(1j*p*H))-np.exp(-abs(p)*np.sum(weights)))<.009); checks+=1
# Hard induced/physical prefactors use dimension=scale, for unbalanced sums.
for N,r in ((2000,800),(10000,100),(50000,5000)):
 z=np.array([-.7+.3j,-1.2-.1j]);w=np.array([-1.1-.05j,-1.7+.25j])
 pref=lambda M: M*np.sum(np.log(1+np.exp(z/M))-np.log(1+np.exp(w/M)))
 check(abs(pref(N)-pref(r))<.02);checks+=1
print('PASS total',checks)
# Mixed inside/outside/real shifts, including zero, with exact finite coefficient.
for M in (10,50,100):
 for _ in range(20):
  n=M//2; d=rng.uniform(-np.pi,np.pi,n)
  z=np.array([.8+.31j,0,1.3j]); w=np.array([-.9-.05j,.5+.25j,-.7j])
  x=1/np.tan(d/2)/M
  raw=np.prod((1-np.exp(z[:,None]/M+1j*d[None,:]))/(1-np.exp(w[:,None]/M+1j*d[None,:])))
  pref=(np.prod(1+np.exp(z/M))/np.prod(1+np.exp(w/M)))**n
  exact=pref*np.prod((1-1j*M*np.tanh(z[:,None]/(2*M))*x[None,:])/(1-1j*M*np.tanh(w[:,None]/(2*M))*x[None,:]))
  check(abs(raw-exact)<2e-8*(1+abs(raw)));checks+=1
print('PASS total mixed',checks)
