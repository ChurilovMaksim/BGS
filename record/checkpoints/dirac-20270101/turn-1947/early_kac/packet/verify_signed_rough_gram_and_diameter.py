"""Finite diagnostics: nonflat rough Gram, actual-shaped radial weight, exact diameter identities and masks.
These are not asymptotic FIO or physical transfer proofs."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import ceil,log,prod
import numpy as np
import json

def k0(x):
 return F(0) if x<=1 else F(1) if x>=2 else 6*(x-1)**5-15*(x-1)**4+10*(x-1)**3

def integrate_layer_exact(scale,R):
 # Integral of scaled pulse's second derivative times positive-part, computed in y=scale*t-1 on the active interval.
 # K0''(1+y)=120y^3-180y^2+60y, t-R=(y+1-scale*R)/scale;
 # dt=dy/scale, d²/dt²=scale².
 low=max(F(0),scale*R-1);q=1-scale*R
 if low>=1:return F(0)
 def ant(y):return 24*y**5+F(120*q-180,4)*y**4+F(60-180*q,3)*y**3+30*q*y**2
 return ant(F(1))-ant(low)
def pulse(r,l,b):return k0(l*r/b)-k0(r/b)
def k0vec(x):
 a=np.clip(x-1,0.,1.);return a**3*(10+a*(-15+6*a))
def rough_q_phi(U,S):
 qq=np.ones((len(U),len(S)));ph=np.outer(U,S);Xi=np.broadcast_to(U[:,None],qq.shape).copy()
 for j in range(1,9):
  f=2**j;c=.22/f; cs=np.cos(f*U); sn=np.sin(f*S)
  qq+=c*np.outer(cs,sn);ph+=c*np.outer(np.sin(f*U)/f,(1-np.cos(f*S))/f);Xi+=c*np.outer(np.sin(f*U)/f,sn)
 return qq,ph,Xi

def main():
 lay=jac=pat=sep=prodmask=clock=0
 # Independent exact scalar layer-cake with piecewise quintic pulse, multiple ratios and arbitrary radii.
 for l,b,R in product((F(5),F(11,2),F(6)),(F(4,5),F(1),F(6,5)),(F(i,40) for i in range(125))):
  assert integrate_layer_exact(l/b,R)-integrate_layer_exact(1/b,R)==pulse(R,l,b);lay+=1
 # Exact endpoint change and boundary-integral identity, with nonconstant positive q (affine in u with stable parameter).
 for s,l,b,us in product((F(-1,4),F(1,7),F(2,5)),(F(5),F(6)),(F(1),F(6,5)),((F(-2,3),F(1,3)),(F(0),F(1,7),F(2,7)),(F(-1,4),F(0),F(1,4),F(1,2)))):
  q=lambda u:1+s/7+u/11;xi=lambda u:(1+s/7)*u+u*u/22
  a,bnd=min(us),max(us);low,high=F(-4),F(4);assert q(low)>0 and q(high)>0
  R=xi(bnd)-xi(a)
  # For F= pulse, anti mixed derivative = q(a)q(b) F''(xi(b)-xi(a)). Exact integration across enclosing rectangle.
  integral=pulse(xi(bnd)-xi(a),l,b)-pulse(xi(high)-xi(a),l,b)-pulse(xi(bnd)-xi(low),l,b)+pulse(xi(high)-xi(low),l,b)
  assert integral==pulse(R,l,b);jac+=1
  # exact length in x and transformed physical endpoint width for each t
  for t in (F(1,9),F(1,3),F(1),F(2)):
   assert max(F(0), min(xi(u) for u in us)-max(xi(u)-t for u in us))==max(F(0),t-R);jac+=1
 # Exact occupied-bin first-index classification, product masks; exhaust all 4-bin words through six vertices.
 for q in range(2,7):
  words=list(product(range(4),repeat=q));patterns={}
  for w in words:
   S=tuple(sorted(set(w)));first=tuple(w.index(b) for b in S);key=(S,first);patterns.setdefault(key,[]).append(w)
   masks=[tuple(b for b,j in zip(S,first) if i>=j and (i not in first or j==i)) for i in range(q)]
   assert all(w[i] in masks[i] for i in range(q));pat+=1
   if max(S)-min(S)>=2:
    assert first[0]!=first[-1] and abs(w[first[0]]-w[first[-1]])>=2;sep+=1
  for (S,first),orig in patterns.items():
   masks=[tuple(b for b,j in zip(S,first) if i>=j and (i not in first or j==i)) for i in range(q)];assert set(product(*masks))==set(orig);prodmask+=1
 # Integer proxy of N,d,J exact transfer exponents: choose N=16^r t^8, log-proxy=t^8? Instead use sqrtN=B,t fourth root logN.
 # d=B*t^3, J=B*t^2, logN proxy=t^4, k <= eta B/t^3. Then k*L/J <= eta/t.
 for B,t,numerator in product((512,1024,32768,1048576),range(2,20),(1,3,7)):
  eta=F(numerator,20);N=B*B;d=B*t**3;J=B*t*t;L=t**4;horiz=int(eta*N);k=horiz//d
  assert F(k*L,J)<=eta/t and F(J,d)==F(1,t);clock+=1
 ntests=rank=weighted=chains=0;worst_op=worst_gram=worst_weighted=worst_loop=worst_ratio=0.;rng=np.random.default_rng(4115)
 for K in (8,16,32,64,96,128,192,256,384):
  n=max(216,int(1.7*K));u=np.linspace(-1,1,n,endpoint=False)+1/n;s=u.copy();h=2/n;q,ph,xi=rough_q_phi(u,s);assert min(q.ravel())>.5
  T=np.sqrt(K)*h*np.sqrt(q)*np.exp(1j*K*ph);op=np.linalg.norm(T,ord=2);assert op<6
  A=T@T.conj().T;comm=(u[:,None]-u[None,:])*A;cn=np.linalg.norm(comm,'fro');assert cn<20
  worst_op=max(worst_op,float(op));worst_gram=max(worst_gram,float(cn));ntests+=1
  # True-shaped q=2 radial P, smooth quintic pulse in normalized unstable displacement.
  AP=np.zeros_like(A)
  B=1+.09*u;du=u[:,None]-u[None,:];g=10.;mask_far=np.zeros_like(A.real,dtype=bool)
  for j,ss in enumerate(s):
   L=5.5+.25*np.sin(u+ss);xx=np.abs(xi[:,j,None]-xi[None,:,j])/B[None,:];P=k0vec(L[None,:]*xx)-k0vec(xx);P*=np.exp(-.4*u[None,:]**2-.3*ss**2)
   AP+=np.outer(T[:,j],T[:,j].conj())*P;nonzero=np.nonzero(P>1e-14);mask_far|=P>1e-14
   if len(nonzero[0]):g=min(g,float(np.min(abs(du[nonzero]))))
  assert g>0 and np.max(np.abs(AP[~mask_far]))<1e-12
  cwp=np.linalg.norm(du*AP,'fro');loop=abs(np.trace(AP@A));cap=np.linalg.norm(AP,'fro')*np.linalg.norm(A[mask_far]);assert loop<=cap+1e-9 and cwp<20
  worst_weighted=max(worst_weighted,float(cwp));worst_loop=max(worst_loop,float(loop));weighted+=1
  # Arbitrarily signed complex row perturbation with bounded HS, and variable fixed masks.
  R=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/(50*n);E=A+R;en=np.linalg.norm(E,ord=2);hc=np.linalg.norm(du*E,'fro');L=np.diag((u<-.4).astype(float));H=np.diag((u>.4).astype(float));g=.8
  for qlen in (2,3,4,5,7,9):
   r=qlen//2;F1=np.eye(n,dtype=complex);F2=F1.copy();full=[]
   for j in range(qlen):
    p=rng.choice([0.,.5,1.],size=n);a=E*p[None,:];full.append(a)
    if j<r:F1=F1@a
    else:F2=F2@a
   Z1=L@F1@H;Z2=H@F2@L;u1=np.linalg.norm(Z1,'fro');u2=np.linalg.norm(Z2,'fro');cb1=r*hc*en**(r-1)/g;cb2=(qlen-r)*hc*en**(qlen-r-1)/g
   assert u1<=cb1+1e-9 and u2<=cb2+1e-9 and abs(np.trace(Z1@Z2))<=u1*u2+1e-9;chains+=1;worst_ratio=max(worst_ratio,float(u1/cb1),float(u2/cb2))
 print(json.dumps(dict(exact_diameter_layercakes=lay,exact_endpoint_changes=jac,complete_small_bin_words=pat,forced_separated_patterns=sep,exact_mask_partitions=prodmask,exact_fraction_clock_scale_budgets=clock,nonflat_rough_gram_scales=ntests,weighted_q2_scales=weighted,separated_signed_chain_tests=chains,maximum_T_operator=worst_op,maximum_gram_coordinate_commutator=worst_gram,maximum_weighted_coordinate_commutator=worst_weighted,maximum_true_shaped_transposition_loop=worst_loop,maximum_separated_chain_bound_ratio=worst_ratio),sort_keys=True))
if __name__=='__main__':main()
