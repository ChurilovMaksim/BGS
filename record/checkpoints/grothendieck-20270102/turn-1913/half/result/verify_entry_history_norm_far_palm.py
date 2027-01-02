import numpy as np, math, json
from pathlib import Path
r=np.random.default_rng(2437); counts={'positive_tail':0,'antisymmetric_palm':0,'odd_far_uniform':0,'far_BV_scale':0}
for n in (3,5,11,23):
 for z in range(10):
  theta=r.uniform(-math.pi,math.pi,n); U=np.diag(np.exp(1j*theta)); V,_=np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n))); Q=V@np.diag(r.uniform(0,1,n))@V.conj().T; D=Q@U; L=7; j0=3; I=np.eye(n)
  Ds=[np.linalg.matrix_power(D,a) for a in range(L+1)]; E=[np.linalg.matrix_power(U,a)@(Ds[a].conj().T@Ds[a]-Ds[a+1].conj().T@Ds[a+1])@np.linalg.matrix_power(U,-a) for a in range(L)]; T=sum(E[j0:]); tr=np.trace(T).real/n; assert np.linalg.norm(T,'fro')**2/n<=L*tr+1e-10;counts['positive_tail']+=1
  S=sum(np.linalg.matrix_power(U,a)@Ds[a].conj().T@Ds[a]@np.linalg.matrix_power(U,-a) for a in range(1,L)); C=S-U.conj().T@S@U; X=r.normal(size=n); R=(np.abs(C)**2).T@X
  q=np.exp(-2/n); t=theta[None,:]-theta[:,None]; h=q*np.sin(t)/(1-2*q*np.cos(t)+q*q); Y=h.sum(axis=1)/n
  assert abs(2*np.dot(R,Y)/n-np.sum((R[:,None]-R[None,:])*h)/n**2)<1e-10
  counts['antisymmetric_palm']+=1
for n in (101,401,1001):
 t=np.linspace(-math.pi,math.pi,n,endpoint=False)
 for b in (.05,.1,.2):
  for rr in (.9,.99,.9999):
   # odd cutoff, smooth enough for derivative bound tests
   x=np.clip((np.abs(t)-b*.5)/(b*.5),0,1); cut=x*x*(3-2*x); h=rr*np.sin(t)/(1-2*rr*np.cos(t)+rr*rr)*cut
   assert abs(h.mean())<1e-10;counts['odd_far_uniform']+=1
   var=np.sum(np.abs(np.diff(np.r_[h,h[0]])));assert var*b<30;counts['far_BV_scale']+=1
out=dict(status='PASS',checks=counts,total=sum(counts.values()));Path(__file__).with_name('entry_history_norm_far_palm_finite.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
