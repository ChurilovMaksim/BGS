if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import Counter,defaultdict
from fractions import Fraction as F
import math,json
import numpy as np
import scipy.linalg as la


def channels():
 count=amb=multi=cmp=0;ph=(1,1j,-1,-1j)
 for n in range(1,7):
  groups=defaultdict(list);comp=defaultdict(list)
  for w in product(ph,repeat=n):
   t=sum(w);sig=(t,tuple(a*(1-a/b) for a in w for b in w));groups[sig].append(w);comp[(t,tuple(n*a-t.conjugate()*a*a for a in w))].append(w);count+=1
  for G in groups.values():
   if len(G)>1:
    assert len(G)==2 and n%2==0;u,v=G;freq=Counter(u);assert len(freq)==2 and set(freq.values())=={n//2};a,b=freq;assert a/b in (1j,-1j) and v==tuple(b if c==a else a for c in u);amb+=1
    for m in range(1,13):
     assert tuple((a/b)*(b**m-a**m) for a in u for b in u)==tuple((a/b)*(b**m-a**m) for a in v for b in v);multi+=1
  for G in comp.values():
   C=Counter(G[0]);assert all(Counter(v)==C for v in G);cmp+=len(G)
 return count,amb,multi,cmp

def odd_sharp():
 ntest=edge=0
 for n in (5,7,9,11,17,25,41,81,101,401):
  for u in range(51,100):
   r=F(u,100);c=1/(2*r);d=(n*r-1/r-1)/(n-3)
   if -1<d<1:
    assert -1<c<1 and 2*c*r==1 and 2*c+(n-3)*d+1==n*r;ntest+=1
 for t in (F(1,2**j)for j in range(1,18)):
  # rational parametrization theta -> 0; all five phases can have irrational sin(phi), exact cosine suffices.
  c=(1-t*t)/(1+t*t);d=F(3,4)-c;assert 2*c+1+2*d==F(5,2) and 0<1-c<=2*t*t;edge+=1
 return ntest,edge

def unitary(n,rng):
 h=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(h);return q@np.diag(np.sign(np.real(np.diag(r))))

def bare(n):
 x=np.arange(n);X,Y=np.meshgrid(x,x,indexing='ij');P=3*X*X-2*X*Y+3*Y*Y;return np.exp(2j*np.pi*(((-pow(8,-1,n)*P)%n)/n))/np.sqrt(n)

def matrices():
 rng=np.random.default_rng(99847);tw=wol=0;err=0.;puls=0.;mic=[]
 for n in (3,5,7,9,11,13,17,41):
  W=[];I=np.eye(n);x=np.arange(n);omega=np.exp(2j*np.pi/n)
  for a,b in product(range(n),repeat=2):W.append(omega**(a*x)[:,None]*np.roll(I,b,axis=0))
  W=np.array(W);U=bare(n);V=unitary(n,rng);t=np.trace(U)/n;v=np.trace(V)/n;assert abs(t)<.5
  K=lambda P,B:P@B-P@P@B@P.conj().T
  KU=K(U,W);KV=K(V,W);M=np.einsum('bij,bkj->ik',KU,W.conj())/n**2;MV=np.einsum('bij,bkj->ik',KV,W.conj())/n**2;Q=U-t.conjugate()*U@U;err=max(err,float(np.max(np.abs(M-Q))));assert np.allclose(M,Q,atol=2e-12);tw+=n*n
  Z=np.asarray(la.sqrtm(I-4*t.conjugate()*M),dtype=complex);recovered=2*M@np.linalg.inv(I+Z);assert np.linalg.norm(recovered-U)<2e-11
  norm=lambda X:np.linalg.norm(X)/np.sqrt(n)
  d=float(np.linalg.norm(KU-KV)/n**1.5);assert norm(M-MV)<=d+1e-12 and d<=4*norm(U-V)+1e-12 and norm(U-V)<=(norm(M-MV)+abs(t-v))/(1-2*abs(t))+1e-12
  if n<=17:
   data=W.conj().reshape(n*n,-1)@(KU-KV).reshape(n*n,-1).T;dcheck=np.linalg.norm(data)/n**2;assert abs(dcheck-d)<2e-12;wol+=n**4
  if n<=13:
   for _ in range(7):
    B=W[rng.integers(len(W))];A=W[rng.integers(len(W))];B=(B+B.conj().T)/2;A=(A-A.conj().T)/(2j);h=1e-3;L=la.expm(1j*h*A);T=U@la.expm(1j*h*B)@U.conj().T
    def value(X,Y):return np.trace(X@Y@X.conj().T@Y.conj().T@U)
    H=(value(L,T)-value(L.conj().T,T)-value(L,T.conj().T)+value(L.conj().T,T.conj().T))/(4*h*h);er=abs(H+np.trace(A@K(U,B)));puls=max(puls,float(er));assert er<8e-6
  if n in (5,11,17,41):
   l=(n-1)//2;H=n/l;a=.38;x=np.arange(l)*H;X=np.r_[x,x+1,.5];Y=np.r_[x,x+a,a/2];U1=np.exp(2j*np.pi*X/n);U2=np.exp(2j*np.pi*Y/n);Vd=lambda Z:sum(max(0,g-1)for g in np.diff(np.r_[np.sort(Z),np.sort(Z)[0]+n]))/n
   assert max(abs(U1.mean()),abs(U2.mean()))<1/n+1e-14 and norm(U1-U2)<4/n;mic.append([n,Vd(X),Vd(Y)])
 return dict(Weyl_actual_marked_channels=tw,full_scalar_Parseval_channels=wol,max_true_Weyl_compression_residual=err,max_four_physical_gate_derivative_residual=puls,odd_clock_vs_two_site_finite_void_controls=mic)

def run():
 a,b,c,d=channels();h,e=odd_sharp();return dict(signed_quarter_phase_arrays=a,exact_full_ambiguity_fibers=b,all_edge_higher_clock_checks=c,exact_compressed_spectrum_fiber_checks=d,exact_rational_supercritical_odd_collision_designs=h,exact_critical_nonLipschitz_controls=e,**matrices(),scope='Finite exact block, root and threshold tests; true odd bare Weyl compression, normalized metric and physical pulse finite differences. No numerical resolution of the tiny fixed kick and no sine-law claim.')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
