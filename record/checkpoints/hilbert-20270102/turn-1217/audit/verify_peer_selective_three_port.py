"""Interlacing realizability and whole-window error on arbitrary damaged combs."""
from fractions import Fraction as F
from collections import Counter
import math,itertools,numpy as np,json
if not __debug__:raise RuntimeError('fail closed')
cnt=Counter()
def ck(k,t):
 if not t: raise ArithmeticError(k)
 cnt[k]+=1
rng=np.random.default_rng(31251414)
for length in range(1,17):
 for trial in range(12):
  th0=np.arange(length)*2*np.pi/length+rng.uniform(-.07,.07,length)/length
  gaps=np.r_[th0[1:],th0[0]+2*np.pi]-th0
  th1=th0+gaps*rng.uniform(.06,.94,length)
  a=np.exp(1j*th0);b=np.exp(1j*th1);u=np.exp(1j*(th1-th0).sum())
  ss=np.array([np.prod(a[j]-b)/((1-u)*a[j]*np.prod(a[j]-np.delete(a,j))) for j in range(length)])
  ck('true_strict_rank_one_weights',np.max(abs(ss.imag))<2e-10 and ss.real.min()>0 and abs(ss.sum()-1)<2e-10)
  r=np.sqrt(ss.real);W=np.eye(length)+(u-1)*np.outer(r,r)
  ck('actual_unitary_rank',np.linalg.norm(W.conj().T@W-np.eye(length))<1e-10 and np.linalg.matrix_rank(W-np.eye(length),tol=1e-10)==1)
  y=np.linalg.eigvals(W@np.diag(a))
  ck('complete_computed_eigenvalue_set',max(min(np.abs(z-y)) for z in b)<2e-10)
  # Reversal of one target deliberately violates selected cyclic order:
  # determinant phase alone does not ensure the required positive weights.
  if length>=2:
   tb=th1.copy();tb[0]=th0[0]-.05*min(gaps[0],gaps[-1]);bb=np.exp(1j*tb);u0=np.exp(1j*sum(tb-th0))
   rr=[(np.prod(a[j]-bb)/((1-u0)*a[j]*np.prod(a[j]-np.delete(a,j)))).real for j in range(length)]
   ck('false_noninterlacing_residue_adverse',min(rr)<0)
D=8.2;b=.05; h=3/D
for T in (5,10,20,35,60):
 N=round(D*T);m=np.arange(int(np.ceil(1.25*N)),int(np.floor(1.75*N))+1);A=np.maximum(0,4-16*abs(m/N-1.5))
 q=D*np.arange(T)
 for e in (1e-5,.007,.03):
  for badn in (0,1,3):
   d=rng.uniform(-e,e,(T,8));d[:badn,:6]+=rng.uniform(.15,.55,(badn,6))
   if badn: d[:badn,:]=d[:badn,rng.permutation(8)]
   sd=np.take_along_axis(d,np.argsort(abs(d),axis=1)[:,:3],axis=1)
   ok=np.max(abs(sd),axis=1)<=b;B=(~ok).sum();delta=abs(d).sum()/(N*D)
   ck('literal_sparsity_and_rms',B/T<=D*D*delta/(6*b)+1e-14 and (sd[ok,:]**2).sum()<=3/8*b*N*D*delta+1e-14)
   ideal=3*np.sum(np.exp(2j*np.pi*np.outer(q/N,m))*(np.exp(2j*np.pi*(D/25/N)*m)-1),axis=0)/N
   corr=np.sum(np.exp(2j*np.pi*np.outer(q[ok]+D/25,m)/N),axis=0)*3/N
   corr-=np.sum(np.exp(2j*np.pi*np.outer((q[ok,None]+sd[ok,:]).flatten(),m)/N),axis=0)/N
   ck('true_complete_fourier_vector_bound',np.linalg.norm(A*(corr-ideal))<144*math.sqrt(delta)+1e-14)
   for a in range(3):
    th=q[ok]+sd[ok,a]; bt=q[ok]+D/25
    ck('true_selected_cyclic_interlacing',np.all(th<bt) and np.all(bt<np.r_[th[1:],th[0]+N]))
R=1.681;delta=3.6e-7;S=35648/1681;e=2*(22/7)*14*delta
C=4*h*math.sqrt(D/2+2)
ck('budgets',21.741-S*(1-e)**2+(math.sqrt(R)+math.sqrt(S)*e)**2<1.49**2 and C*(math.exp(.55)-1)/b*math.sqrt(b*D**2/8)<35 and 2*C*D/math.sqrt(6*b)<109 and (1.49+145*math.sqrt(delta))**2<2.488)
print(json.dumps(dict(total=sum(cnt.values()),checks=dict(cnt)),indent=2,sort_keys=True))
