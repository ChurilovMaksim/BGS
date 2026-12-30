"""Independent finite Clark recovery and equal-mass clock splittings; physical angles and uniform-offset hit sets."""
import numpy as np,json,math
from scipy.optimize import brentq
from collections import Counter
C=Counter();M={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def peak(k,v):M[k]=max(M.get(k,0.),float(v))
def circ(x):return np.angle(np.exp(1j*x))
def union(parts):
 S=[]
 for a,b in sorted(parts):
  if a>=b:continue
  if len(S) and a<=S[-1][1]:S[-1][1]=max(b,S[-1][1])
  else:S.append([a,b])
 return sum(b-a for a,b in S)
for k in (3,7,17,31):
 for g in (0.,.019*np.exp(.73j),.032j):
  zeros=[.964*np.exp(.3j),.79*np.exp(1.7j),.67*np.exp(-2.2j)]
  def h(z):
   v=np.ones_like(z,dtype=complex)
   for a in zeros:v*=((z-a)/(1-a.conjugate()*z))
   return v
  def dh(th):return sum((1-abs(a)**2)/abs(np.exp(1j*th)-a)**2 for a in zeros)
  def f(z):
   w=z**(k-1)*h(z);return z*(g+w)/(1+g.conjugate()*w)
  def df(th):
   z=np.exp(1j*th);w=z**(k-1)*h(z)
   return 1+(k-1+dh(th))*(1-abs(g)**2)/abs(1+g.conjugate()*w)**2
  ang=np.linspace(-.387,2*np.pi-.387,4001);raw=f(np.exp(1j*ang));ph=np.unwrap(np.angle(raw));jj=range(math.ceil(ph[0]/(2*np.pi)),math.ceil(ph[-1]/(2*np.pi)))
  al=[]
  for j in jj:
   y=2*np.pi*j;ix=np.searchsorted(ph,y)-1
   al.append(brentq(lambda th:np.angle(f(np.exp(1j*th))),ang[ix],ang[ix+1],xtol=5e-15))
  al=np.array(al);wt=1/df(al)
  ck('full-Clark-weights-total-one',abs(wt.sum()-1)<2e-13)
  for Y in (.003,.04,.16,.7,1.3):
   for t in (0.,.29,.87,1.8):
    z=np.exp(-Y/k+1j*t);w=z*np.exp(-1j*al);F=np.sum(wt*(1+w)/(1-w));err=abs((1+f(z))/(1-f(z))-F)
    peak('true-Clark-finite-recovery',err);ck('true-finite-radius-atomic-Herglotz',err<9e-10)
    for X in al[::3]:
     l=abs(h(z)-h(np.exp(1j*X)))**2*(1-abs(z)**2);r=dh(X)*abs(z-np.exp(1j*X))**2*(1-abs(h(z))**2)
     ck('boundary-Julia-in-correct-direction',l<=r+2e-12)
  for a,b in zip(al,np.r_[al[1:],al[0]+2*np.pi]):
   grid=np.linspace(a,b,500)
   hdelta=np.unwrap(np.angle(h(np.exp(1j*grid))))[-1]-np.unwrap(np.angle(h(np.exp(1j*grid))))[0]
   ck('positive-residual-whole-premapped-true-gap',hdelta>=-1e-12 and abs(k*(b-a)+hdelta-2*np.pi)<=4*np.arcsin(abs(g))+3e-13)
# Two nearby k-clocks with exact multiplicities: N individual labels. The fitted phase is strongly origin dependent.
t=np.arange(262144)*2*np.pi/262144+.000001
for k in (3,7,17):
 for split,den,num in ((.017,53,35),(.21,29,17),(.73,23,11),(0.,17,9)):
  for level in (.29,1.2,2.1):
   N=k*den;p=num/den;a=np.exp(-level)
   def Ft(w): return p*(1+w)/(1-w)+(1-p)*(1+w*np.exp(-1j*split))/(1-w*np.exp(-1j*split))
   F=Ft(a*np.exp(1j*t));fr=(F-1)/(F+1);h0=fr/(a*np.exp(1j*t));D=np.mean(np.minimum(F.real,1))-2/np.pi*np.arccos(a);m=1-2/np.pi*np.arccos(a)
   ck('single-clamp-explicit-mean-nonnegative',D>=-2e-10)
   ck('harmonic-clamp-controls-interior-Schur-loss',np.mean(1-abs(h0))<=2*D/m+5e-9)
   pole=(1+a*np.exp(1j*t))/(1-a*np.exp(1j*t))
   for power in (1.,2.,3.,5.):
    ck('true-subharmonic-dominance',np.mean(abs(F-1)**power)<=np.mean(abs(pole-1)**power)+1e-7)
   if split<.02:
    ph=t+np.angle(h0);z=np.exp(-.6+1j*(t+.14));pfit=(1+np.exp(-.6+1j*(ph+.14)))/(1-np.exp(-.6+1j*(ph+.14)))
    bad=(1+np.exp(-.6+.14j))/(1-np.exp(-.6+.14j))
    ck('random-fitted-phase-cannot-be-fixed',np.mean(abs(pfit-Ft(z)))<.02 and np.mean(abs(bad-Ft(z)))>1)
  # Actual anchored gap begins after the small positive split; exposed two strata have true individual multiplicities.
  al2=np.r_[np.repeat(0.,num),np.repeat(split,den-num)]-split
  for H in (.12,.63,1.12):
   w0=H*k/N;hit=union([(max(-1.,z-w0),min(1.,z+w0)) for z in al2])/2
   ck('exact-anchored-true-micro-hit-union-and-at-most-two-teeth',hit<=min(1.,2*w0)+1e-12)
   count=np.sum(abs(al2[:,None]-al2)<=w0)-den
   ck('actual-ordered-distinct-close-pair-labels',count>=num*(num-1)+(den-num)*(den-num-1))
   ck('false-include-self-fails',count < np.sum(abs(al2[:,None]-al2)<=w0))
print(json.dumps({'source':'02e07866a04828fede86d748903d5be9cfe1503fac0a6ad4efa936d03afbd623','controls':dict(C),'maxima':M,'scope':'independent weighted finite Clark and true equal-label splittings, not a demonstration of native gap saturation'},indent=2,sort_keys=True))
