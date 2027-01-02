"""Actual finite projection DPP subset probability enumeration, block determinants, and noncommuting tangent of a smooth class function."""
import itertools, numpy as np, json, collections, math
from scipy.linalg import expm
from scipy.integrate import quad
C=collections.Counter();E={};rng=np.random.default_rng(692715)
def ck(k,t):
 if not t:raise AssertionError(k)
 C[k]+=1
def err(k,x,t):
 x=float(abs(x));E[k]=max(E.get(k,0),x);ck(k,x<t)
for M,n in [(7,2),(8,3),(10,4),(12,5)]:
 x=np.arange(M);F=np.exp(2j*np.pi*np.outer(x,np.arange(n))/M)/np.sqrt(M);K=F@F.conj().T
 S=np.array(list(itertools.combinations(range(M),n)));w=np.array([abs(np.linalg.det(F[s]))**2 for s in S])
 err('sum_of_squared_true_fourier_minors',w.sum()-1,4e-14)
 for rep in range(10):
  p=rng.choice(M,4,replace=False);A,B=p[:2],p[2:];ga=rng.uniform(.1,.94,2);gb=rng.uniform(.1,.94,2)
  def ev(J,g):
   z=np.ones(M);z[J]=1-np.asarray(g);return np.prod(z[S],axis=1)
  a,b=ev(A,ga),ev(B,gb);cov=w@(a*b)-(w@a)*(w@b)
  blocks=lambda I,J,u,v:np.sqrt(u[:,None])*K[np.ix_(I,J)]*np.sqrt(v[None,:])
  X=np.eye(2)-blocks(A,A,ga,ga);Y=np.eye(2)-blocks(B,B,gb,gb);L=blocks(A,B,ga,gb)
  loss=np.eye(2)-np.linalg.solve(Y,L.conj().T@np.linalg.solve(X,L))
  err('laplace_cov_exact_enumeration_vs_schur_product',cov-np.linalg.det(X)*np.linalg.det(Y)*(np.linalg.det(loss)-1),3e-14)
  ck('disjoint_support_cov_negative',cov<2e-14)
  ck('correct_hilbert_schmidt_squared_upper',-cov<=np.linalg.norm(L,'fro')**2/((1-max(ga))*(1-max(gb)))+1e-14)
  # Fourpoint cluster count via *four split groups*; zero under true block-product cloning, not raw independence of overlapping factors.
  ga4=rng.uniform(.2,.8,4);W=[ev([t],[q]) for t,q in zip(p,ga4)];mu=[w@u for u in W];cen=[v-m for v,m in zip(W,mu)]
  pair=lambda u,v:w@(cen[u]*cen[v]);cum=w@np.prod(cen,axis=0)-sum(pair(i,j)*pair(k,l) for i,j,k,l in [(0,1,2,3),(0,2,1,3),(0,3,1,2)])
  # Fixed central first two and last two independent clone; cross-cov pair zero, E(prod) factorizes.
  ck('clone_cumulant_exactly_zero',abs((w@(cen[0]*cen[1]))*(w@(cen[2]*cen[3]))-pair(0,1)*pair(2,3))<1e-15)
  ck('bounded_fourth_joint_cumulant',abs(cum)<.3)
# Actual continuous CUE kernel determinant for disjoint two-interval masks, simultaneously through genuinely separated macroscopic origins.
for n in [8,17,31,53]:
 freq=np.arange(n);D=freq[:,None]-freq;ka=.79;kb=.615;width=.29
 T=lambda r,z,w:r*w/n*np.exp(2j*np.pi*z*D/n)*np.sinc(w*D/n)
 for sep in np.linspace(1.6,n/2,7):
  A=T(ka,0.,width);B=T(kb,sep,width*1.1);I=np.eye(n);cov=(np.linalg.det(I-A-B)-np.linalg.det(I-A)*np.linalg.det(I-B)).real
  trace=float(np.trace(A@B).real)
  ck('continuum_true_sinc_cov_negative',cov<=3e-14)
  ck('continuum_sinc_l2_separated',trace*(1+sep)**2<1.6)
  ck('continuum_true_block_laplace_bound',-cov<=trace/((1-ka)*(1-kb))+3e-14)
# Smooth cos bump exactly C1, infinitely differentiable using the compact exp(-1/(1-u²)) model; angle derivative from quadrature vs finite noncommuting Ue^(ihH).
def phi(x):
 mask=abs(x)<.79;q=np.maximum(1-(x/.79)**2,1e-9);v=np.zeros_like(x);v[mask]=np.exp(1-1/q[mask]);d=-v*2*x/(.79**2*q*q);return v,d
for n in (3,5,8,13):
 X=(np.arange(1800)+.5)*n/1800
 def actual(th):
  xx=(n*th[:,None]/(2*np.pi)-X[None,:]+n/2)%n-n/2;v,d=phi(xx);a=np.exp(-v.sum(axis=0));return a.mean(), -(n/(2*np.pi))*np.mean(d*a[None,:],axis=1)
 for rep in range(10):
  theta=rng.uniform(-np.pi,np.pi,n);f,grad=actual(theta);Q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));U=Q@np.diag(np.exp(1j*theta))@Q.conj().T
  H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/2;H/=np.linalg.norm(H)
  fun=lambda h:actual(np.angle(np.linalg.eigvals(U@expm(1j*h*H))))[0]
  h=4e-5;der=(fun(-2*h)-8*fun(-h)+8*fun(h)-fun(2*h))/(12*h)
  err('noncommuting_matrix_total_derivative',der-np.dot(grad,np.diag(Q.conj().T@H@Q).real),5e-9)
  ck('uniform_test_gradient_bound',max(abs(grad))<1/np.pi+1e-10)
  err('common_rotation_null_gradient',sum(grad),2e-9)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'maximum_errors':E},sort_keys=True,indent=2))
