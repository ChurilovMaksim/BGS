if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite author checks, independent of the determinantal contour implementation."""
import argparse, cmath, json, math
from collections import Counter
import mpmath as mp
import numpy as np
from scipy.optimize import brentq
C=Counter(); M={}
def check(k, test):
    if not bool(test): raise ArithmeticError(k)
    C[k]+=1
def peak(k,x):
    M[k]=max(M.get(k,0.),float(x))
def source(s,y,q,shifts,weights):
    v=q*s-np.asarray(shifts); h=q*y; den=2*np.sinh(h/2)**2+2*np.sin(v/2)**2
    P=np.sinh(h)/den; J=np.sin(v)/den
    H=P+1j*J
    dH=1j*q*(H*H-1)/2
    return np.dot(weights,H),np.dot(weights,dH)
def graph(s,t,q,shifts,weights):
    b=brentq(lambda y:source(s,y,q,shifts,weights)[0].real-2*y/t,t*1e-8,3*t,xtol=2e-15)
    F,dF=source(s,b,q,shifts,weights); D=1+t*dF.imag/2; bp=t*dF.real/(2*D)
    return b,s+t*F.imag/2,D*(1+bp*bp),bp
def formal_inverse(p,n):
    f=np.zeros(n,dtype=complex); f[0]=1/p[0]
    for j in range(1,n): f[j]=-np.dot(p[1:j+1],f[j-1::-1])/p[0]
    return f
rng=np.random.default_rng(20261230)
for k in (3,7,13,22):
  for i in range(7):
    G=rng.uniform(-.13,.13,k)*np.exp(2j*np.pi*rng.random(k))/k
    G[0]=0
    f=np.zeros(k,dtype=complex);f[0]=np.exp(2j*np.pi*rng.random())
    for g in G[::-1]:
      zf=np.r_[0,f[:-1]]; den=np.conj(g)*zf;den[0]+=1
      nom=zf.copy(); nom[0]+=g
      f=np.convolve(nom,formal_inverse(den,k))[:k]
    for g in G:
      L=sum(abs(f)); a=abs(g);check('schur-coefficient-origin',abs(f[0]-g)<2e-15)
      den=-np.conj(g)*f;den[0]+=1
      ff=np.convolve(np.r_[0.,f[1:]],formal_inverse(den,len(f)))[1:len(f)]
      check('schur-peeling-budget',L-sum(abs(ff))+2e-15>=a*(1-L*L))
      f=ff
    for y in (1e-8,.0003,.017,.24,1.2):
     for phase in np.linspace(0,6.1,13):
      v=np.exp(1j*.31);z=np.exp(-y+1j*phase)
      for g in G[::-1]:v=(g+z*v)/(1+np.conj(g)*z*v)
      F=(1+v)/(1-v);slack=np.exp(2*np.sum(np.arctanh(abs(G))));lo=np.tanh(k*y/2)/slack
      check('schur-all-radius-multiplicative',lo*(1-2e-9)<=F.real<=1/lo*(1+2e-9))
for q in (3,7,11):
 for a in (4.12,5.5,9.,17.):
  t=a/q
  for sh,wt in [([.2],[1.]),([-.5,.2,1.1],[.14,.6,.26])]:
   sh=np.array(sh);wt=np.array(wt)
   ngrid=192
   grid=np.arange(ngrid)*2*np.pi/(q*ngrid)
   values=[graph(s,t,q,sh,wt) for s in grid]
   d=np.array([2*b/t for b,_,_,_ in values]);slope=np.array([p for _,_,p,_ in values])
   err=abs(np.mean(d*slope)-1);peak('density_mass_quadrature_error',err);check('probability-on-curved-graph',err<9e-4)
   low=brentq(lambda x:np.tanh(a*x/4)-x,1e-8,1.);hi=brentq(lambda x:1/np.tanh(a*x/4)-x,1.,3.)
   for ix in range(0,ngrid,8):
    s=grid[ix];b,th,p,bp=values[ix];de=.0000001/q
    gp=graph(s+de,t,q,sh,wt);gm=graph(s-de,t,q,sh,wt)
    check('Theta-positive-differentiated-map',p>0 and abs((gp[1]-gm[1])/(2*de)-p)<1e-6)
    check('bulk-envelope',low-2e-11<=2*b/t<=hi+2e-11)
    check('vertical-monotonicity',source(s,b*.99,q,sh,wt)[0].real/(.99*b)>2/t>source(s,b*1.01,q,sh,wt)[0].real/(1.01*b))
   if len(sh)==1:
    for s,target in [(sh[0]/q,hi),((sh[0]+np.pi)/q,low)]:
     check('exact-clock-both-profile-endpoints',abs(2*graph(s,t,q,sh,wt)[0]/t-target)<1e-11)
for q in (3,5,9,13):
 for a in (2.,3.9,4.0):
  for data in (.00005,.02,.1,.4):
   check('threshold-four-adversary',np.tanh(q*data/2)/data < 2/(a/q)+2e-10)
# Actual arbitrary-start DPP by direct biorthogonal linear interpolation, not a contour approximation.
# q rotated polygons with dogleg coordinate profiles; distinct 3-source rows.
mp.mp.dps=69
checked=[]
for q,n,a in [(3,3,4.5),(5,3,4.5),(7,3,5.),(9,3,5.),(11,3,5.),(13,3,4.6)]:
 N=q*n;L=N//2;t=mp.mpf(str(a))/q
 shifts=[mp.mpf(x) for x in ('-.16','.11','.27')]
 al=[(2*mp.pi*j+h)/q for j in range(q) for h in shifts]
 U=mp.matrix([[mp.exp(1j*l*alj) for alj in al] for l in range(-L,L+1)])**-1
 maxerr=0.
 for s in [0.,1.62/q,3.0/q]:
  b,theta,_,_=graph(s,float(t),q,np.array(shifts,dtype=float),np.ones(n)/n);rho=2*b/float(t)
  for x,xp in [(0,0),(.11,.33),(-.28,.17)]:
   th=mp.mpf(theta)+2*mp.pi*x/N; ph=mp.mpf(theta)+2*mp.pi*xp/N
   g=mp.matrix([mp.exp(t*l*l/(2*N)+1j*l*th) for l in range(-L,L+1)])
   coeff=U*g
   heat=[mp.sqrt(2*mp.pi*N/t)*sum(mp.exp(-N*(ph-alj+2*mp.pi*h)**2/(2*t)) for h in range(-5,6)) for alj in al]
   val=sum(R*Q for R,Q in zip(coeff,heat))/N
   val*=mp.exp(-N*(ph-th)*(s-theta)/t)
   ideal=rho*np.sinc(rho*(x-xp));err=float(abs(val-ideal));maxerr=max(maxerr,err)
   peak('kernel_scaled_finite',err*math.sqrt(N*float(t)))
   check('exact-true-finite-biorthogonal-kernel',err*math.sqrt(N*float(t))<2.8)
   if x==xp:check('strict-positive-native-heat-intensity',val.real>0 and abs(val.imag)<mp.mpf('1e-45'))
   if abs(ideal-np.sinc(x-xp))>.08:check('nonflat-ordinary-density-needed',abs(val-np.sinc(x-xp))>0.005)
 checked.append([N,q,a,maxerr])
print(json.dumps({'source_sha256':'20ea1617cf11ad09002fc0fb4101b272eaf61f417c809e7a6c68a1b62983062c','scope':'author finite identities and genuine-source small-matrix DPP controls; not a proof of native asymptotic or original BGS','controls':dict(C),'maxima':M,'kernel_cases':checked},sort_keys=True,indent=2))
