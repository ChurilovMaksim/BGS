"""Finite author gate: original parity/placements, exact complex Abel, actual four multipliers, full-hard aperture and independent physical support bounds. No direct long-orbit finite W6 magnitude is inferred."""
import math,cmath,json,itertools,collections,random
import numpy as np
from scipy.special import sici
from fractions import Fraction as Fr
import mpmath as mp
C=collections.Counter();neg=collections.Counter();mx={};R=random.Random(441079)
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);er=float(np.max(abs(a-b)));mx[k]=max(mx.get(k,0),er);ck(k,er<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
h=lambda z:max(0,z)
# Original count over positions, no algebraically supplied wedge as integrand.
for m in list(range(20,66))+[90,111,118,173,254,305,509,810,1173]:
 for j in range((m%2)-8,17,2):
  l=(m+j)//2
  for r in range(-4,10):
   for s in range(-4,10):
    if not (1<=l-r<=m and 0<=m+s-1-l<m):continue
    k0=l-r;k1=m+s-l-1
    npos=max(0,min(m-1,k1)-max(0,k0)+1)
    if r in [-4,0,9] and s in [-4,0,9]:ck('direct actual two flag placement positions',sum(1 for k in range(m) if k+r>=l and m-k+s-1>=l)==npos)
    ck('true slip-one original once-counted hinge',npos==h(r+s-j));no('omitting literal right shore minus one shifts threshold',npos!=h(r+s-j+1))
# Two finite differencings: arbitrary compact signed Gaussian integer arrays, do not assume rank-one positivity after reflection.
def dv(X,i):return X.get(i,0)-X.get(i+1,0)
for z in range(160):
 lo=R.randrange(-17,-2);hi=R.randrange(3,18);F={i:complex(R.randrange(-4,5),R.randrange(-4,5)) for i in range(lo,hi+1)};G={i:complex(R.randrange(-4,5),R.randrange(-4,5)) for i in range(lo,hi+1)}
 for D in (lo-2,lo,0,hi+1,R.randrange(2*lo-3,2*hi+4)):
  left=sum(h(r+s-D+1)*dv(F,r)*dv(G,s).conjugate() for r in range(lo-1,hi+1) for s in range(lo-1,hi+1));right=sum(z*G.get(D-r,0).conjugate() for r,z in F.items())
  ck('exact twice Abel on independent Gaussian integer calendars',left==right);no('wrong anti-diagonal center fails',left!=sum(v*G.get(D+1-r,0).conjugate() for r,v in F.items()))
  no('missing conjugation fails',left!=sum(v*G.get(D-r,0) for r,v in F.items()))
  selfref=sum(v*F.get(D-r,0).conjugate() for r,v in F.items());ck('reflection is real but not a positive norm',selfref.imag==0);no('negative reflected self-wave exists',selfref.real<0)
# Actual fixed-point branch derivative and two moving prescribed clock parities at extreme native tower levels.
mp.mp.dps=260;H0=mp.log(3+2*mp.sqrt(2));L0=mp.e**H0
def multiplier(x,y):
 hxx=-49*x+mp.mpf('.1')*((49*x)*(1+x)-(1-x)*x)-mp.mpf('.006')*y*((-49*x)*(1-x)+(1+x)*x)
 tt=6-2*mp.pi*mp.mpf('1e-80')*4*hxx
 return (tt+mp.sqrt(tt**2-4))/2
Ls=[multiplier(x,y) for x,y in itertools.product((1,-1),repeat=2)];hs=list(map(mp.log,Ls));lam=Ls[-1];H=hs[-1];ck('true smallest literal perturbed multiplier unique',all(x>y for x,y in zip(Ls,Ls[1:])) and lam<L0 and mp.mpf('5.82')<lam<mp.mpf('5.84'))
samples=[]
for n in list(range(1,370,7))+[10**p for p in range(65,102)]+[10**82+2347*i for i in range(15)]:
 logN=n*mp.log(41);w=[logN/u for u in hs];T=int(mp.ceil(w[-1]))+1;k=mp.exp(logN-T*H)
 ck('prescribed date on the true hard central interval',1/lam**2<=k<=1/lam and (T>logN/(2*H0) and T<2*logN/H0))
 for e in [0,1]:
  j=2*T+e-1;ck('actual half-threshold integral for its parity',(j+1-e)%2==0)
  for X,Y in itertools.product(range(4),repeat=2):
   sep=2*T+e-w[X]-w[Y]
   ck('positive finite reflected distance at actual multipliers',sep>0)
   if n>=10**82 and (X,Y)!=(3,3):ck('even the nearest competing pair leaves the full reflected envelope', (1+sep)*mp.exp(-H*sep)<mp.mpf('1e-400'))
   if X==Y==3:ck('true native winner frequency product',abs(mp.exp(logN*2-(2*T+e)*H)/k**2-lam**(-e))<mp.mpf('1e-110'))
 if n in [10**p for p in [75,78,79,80,81,82]]:samples.append([str(n),mp.nstr(k,10),mp.nstr(w[-1]-w[-2],12)])
lf=float(lam);cc=1-1/lf;a=math.sqrt(1.5)/2/(1-1/float(L0));b=1/math.sqrt(3)/(1-1/float(L0));f=2*math.pi*cc;A=4*a*b*(1-1/float(L0))
ck('original full-unstable hard-stable physical support with endpoint allowance',.73<a<.75 and .11<b/lf<b<.71 and 1.65<A<1.8)
# For bare endpoints, standing +/- 2e-61 from the true four stable and two unstable projected ends.
# For fixed c and arbitrary v the integral error <= area of symmetric difference, not a phase error multiplied by v.
def PV(v):
 v=np.asarray(v,dtype=float);rv=np.empty_like(v);low=v<2e-5;vv=v[low]
 rv[low]=A-4*f**2*vv**2*a**3*(b**3-(b/lf)**3)/18
 vv=v[~low];rv[~low]=4/(f*vv)*(sici(f*vv*a*b)[0]-sici(f*vv*a*b/lf)[0]);return rv
def quadP(v):
 g,w=np.polynomial.legendre.leggauss(40);y=(b+b/lf)/2+(b-b/lf)/2*g;ew=(b-b/lf)*w/2
 return 2*a*(np.sum(ew*np.sinc(f*v*a*y/np.pi))+np.sum(ew*np.sinc(-f*v*a*y/np.pi)))
for v in [0,1e-7,1e-4,.001,.1,.4,1,7,13,35]:eq('four-face full amplitude against independent quadrature',PV(v),quadP(v),3e-13)
vv=np.geomspace(.00001,1e4,3500);p=PV(vv)
ck('full integral oscillatory face bound not merely area',np.all(abs(p)<=np.minimum(A+1e-12,4/vv**2+1e-19)),len(p))
ck('global sinc and small-frequency constants verified on true support',np.all(p>=-A/4) and np.all(p[vv<=1]>0) and np.all(p[vv<=1/lf]>.96*A),len(p))
# NOTE: do not infer S sign from |P| positions; use all mirrored complex terms, and rigorous inverse-square tail for omitted q.
ks=np.geomspace(lf**-2,lf**-1,5001);stats=[]
for e in [0,1]:
 S=np.zeros_like(ks)
 for q in range(-14-e,15):S+=PV(ks*lf**q)*PV(ks*lf**(-e-q))
 tail=8*A*lf**(-26)/(1-lf**-2)
 small=-(25/16)*ks**2*S/lf**(1+e)
 ck('original reflected integral complete both parity responses',np.min(S)>[.26,1.18][e]*A**2+tail and np.max(small)<-.0001,len(ks))
 ck('omitted face tail error independent of long unknown phases',tail<3e-19)
 for k in ks[::170]:
  pseq={i:k*lf**(-i)*float(PV(k*lf**(-i))) for i in range(-13,15)}
  F={i:dv(pseq,i) for i in range(-14,15)}
  raw=sum(h(r+s-e+1)*x*y for r,x in F.items() for s,y in F.items())
  rhs=k**2/lf**e*float(np.sum([PV(k*lf**q)*PV(k*lf**(-e-q)) for q in range(-13,14)]));eq('actual finite signed wedge vs independently evaluated bilateral profile',raw,rhs,3e-14)
  no('single surviving coefficient is not the hinge',abs(raw-pseq[0]**2)>1e-3)
  no('positive Gram diagonal not the reflected coefficient',abs(raw-sum(x*x for x in pseq.values()))>1e-2)
 stats.append([e,np.min(S),np.max(S),np.min(small),np.max(small),tail])
# Directed endpoint asymmetry: compute complex face integral, independent 2D reference and negative stress in both temporal positions.
g,w=np.polynomial.legendre.leggauss(35)
def qas(v,aa,ab,bm,bb,im,ip):
 x=(ab-aa)/2+(aa+ab)*g/2;wu=(aa+ab)*w/2;out=0j
 for l,r in [(-bm,-im),(ip,bb)]:
  y=(l+r)/2+(r-l)*g/2;ws=(r-l)*w/2;out+=np.sum((wu[:,None]*ws[None,:])*np.exp(1j*f*v*x[:,None]*y[None,:]))
 return out
for z in range(90):
 aa=a+R.uniform(-.02,.02);ab=a+R.uniform(-.02,.02);bm=b+R.uniform(-.02,.02);bb=b+R.uniform(-.02,.02);im=bm/lf;ip=bb/lf;v=10**R.uniform(-2,1.25)
 full=qas(v,aa,ab,bm,bb,im,ip);alt=qas(v,ab,aa,bm,bb,im,ip)
 eq('changing unstable signs conjugates rather than preserves the complex Fourier face',full,alt.conjugate(),1e-14)
 ck('physical imaginary-part upper argument on asymmetric stress domain',abs(full.imag)<=abs(aa-ab)*(bb-ip+bm-im)+1e-15)
 no('asymmetric test wrongly declaring each Fourier amplitude real fails',abs(full.imag)>1e-4)
# rational sign margins for both parities, independent of empirical S minima
lb0=Fr(25,16)*Fr(26,100)*Fr(165,100)**2/Fr(584,100)**5
lb1=Fr(25,16)*Fr(118,100)*Fr(165,100)**2/Fr(584,100)**6
ck('entire physical clock band margin survives asymptotic error at either parity',min(lb0,lb1)>Fr(1,10000))
for z in ['omitting literal right shore minus one shifts threshold','wrong anti-diagonal center fails','missing conjugation fails','negative reflected self-wave exists','single surviving coefficient is not the hinge','positive Gram diagonal not the reflected coefficient','asymmetric test wrongly declaring each Fourier amplitude real fails']:ck('required adverse '+z,neg[z]>0)
print(json.dumps(dict(status='PASS',kernels=C,total=sum(C.values()),negative_controls=neg,max_errors=mx,finite_bilateral_response_ranges=stats,rigorous_pre_error_placement_lower=[str(lb0),str(lb1)],actual_n_residue_and_nearest_rival_calendar_gap=samples,scope='literal calendar geometry, actual perturbed fixed spectra, calibrated aperture and finite signed witnesses; not direct evaluation of the full two-shore union'),sort_keys=True,indent=2))
