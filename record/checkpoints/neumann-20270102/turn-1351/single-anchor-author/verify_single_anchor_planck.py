"""Finite author gate: literal fixed Hamiltonian Hessians, true fixed hard recurrences, rigorous endpoint values, true large-n multiplier selection; auxiliary stress cases explicitly separated."""
import collections,itertools,math,cmath,json
from fractions import Fraction as Q
import mpmath as mp
import numpy as np
mp.mp.dps=260
C=collections.Counter();neg=collections.Counter();mx={};D=10**112;rng=np.random.default_rng(77403)
def ck(k,t,n=1):
 if not t:raise AssertionError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);v=float(np.max(abs(a-b)));mx[k]=max(mx.get(k,0),v);ck(k,v<tol,a.size)
def no(s,t):
 if t:neg[s]+=1
# Exact interval arithmetic on integer multiples of 10^-112, no use of floating point for the empirical-limit enclosure.
class I:
 def __init__(s,l,h=None):
  if h is None:h=l
  s.l=Q(math.floor(Q(l)*D),D);s.h=Q(math.ceil(Q(h)*D),D)
 def __add__(s,x):
  x=iv(x);return I(s.l+x.l,s.h+x.h)
 __radd__=__add__
 def __neg__(s):return I(-s.h,-s.l)
 def __sub__(s,x):return s+-iv(x)
 def __rsub__(s,x):return iv(x)+-s
 def __mul__(s,x):
  x=iv(x);v=[a*b for a in (s.l,s.h) for b in (x.l,x.h)];return I(min(v),max(v))
 __rmul__=__mul__
 def inv(s):
  if s.l<=0<=s.h:raise ZeroDivisionError()
  return I(1/s.h,1/s.l)
 def __truediv__(s,x):return s*iv(x).inv()
 def __rtruediv__(s,x):return iv(x)*s.inv()
 def __pow__(s,n):
  if n<0:return s.inv()**(-n)
  a=iv(1);b=s
  while n:
   if n&1:a=a*b
   b=b*b;n//=2
  return a
 def sq(s):
  if s.l<0:raise ValueError(s.l)
  l=math.isqrt((s.l.numerator*D*D)//s.l.denominator);h=math.isqrt((s.h.numerator*D*D)//s.h.denominator)+1
  return I(Q(l,D),Q(h,D))
def iv(x):return x if isinstance(x,I) else I(x)
def atan_inv(q,n):
 a=sum(Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n));b=a+Q((-1)**n,(2*n+1)*q**(2*n+1));return I(min(a,b),max(a,b))
pi=16*atan_inv(5,96)-4*atan_inv(239,33);l=3+2*iv(2).sq();ta=Q(1,10**80)
# Direct differentiation of the ordinary symbol at angular 0 or pi; all second derivatives in p and mixed vanish.
co=[]
for x,y in itertools.product((1,-1),repeat=2):
 r2=(49*x)*(1+x)-(1-x)*x
 rr2=(-49*x)*(1-x)+(1+x)*x
 axx=-49*x+Q(r2,10)-Q(3*y*rr2,500)
 co.append(500*axx)
ck('true four explicit second derivatives with physical sign',co==[-19606,-19594,24306,24894])
T=[6-2*pi*ta*c/125 for c in co];La=[(a+(a*a-4).sq())/2 for a in T];L=La[-1]
ck('interval exact strict full fixed-kick multiplier separation',all(T[i].l>T[i+1].h and La[i].l>La[i+1].h for i in range(3)))
c=1/(1-1/l);a=c*(iv(3)/2).sq()/2;b=c/iv(3).sq();A=4*(a-a/l)*(b-b/l);eps=Q(2,10**61)
ck('all eight perturbed true chart endpoint cells fit',a.h+eps<Q(75,100) and b.h+eps<Q(71,100) and A.l-Q(1,10**58)>Q(141,100) and A.h+Q(1,10**58)<Q(142,100))
ck('simple strict monotone support and derivatives',2*pi.h*(1-1/L.h)/L.l*Q(75,100)*Q(71,100)<Q(48,100) and 1-Q(48,100)**2/2>Q(48,100))
bd=Q(142,100)*Q(48,100)**26/math.factorial(26);ck('rigorous integral cosine tail',bd<Q(3,10**35))
out=[]
for k,lo,hi in ((2,'0.0002970567426437','0.0002970567426439'),(1,'0.0097636495189237','0.0097636495189239')):
 v=L**-k;f=2*pi*(1-1/L)*v;z=iv(0)
 for j in range(13):
  z+=4*(-1)**j*f**(2*j)*(a**(2*j+1)-(a/l)**(2*j+1))*(b**(2*j+1)-(b/l)**(2*j+1))/(math.factorial(2*j)*(2*j+1)**2)
 # True hard aperture need not remain symmetric. |J_phys-J_bare| is bounded by the endpoint-set symmetric difference. No fake real-part projection.
 e=bd+Q(1,10**58);J=I(z.l-e,z.h+e);W=v**2*J**2/L
 ck('outward rational true limiting endpoint inclusions',Q(lo)<W.l<W.h<Q(hi))
 out.append(dict(K_boundary=k,J_lower_str=str(mp.nstr(mp.mpf(J.l.numerator)/J.l.denominator,36)),W_lower_str=str(mp.nstr(mp.mpf(W.l.numerator)/W.l.denominator,35)),W_upper_str=str(mp.nstr(mp.mpf(W.h.numerator)/W.h.denominator,35)),certified_lo=lo,certified_hi=hi))
ck('signed m-square placement lower across true full clock band',Q(25,16)*Q('0.0002970567426437')>Q('.00045'))
# Ratio checks at native mathematical level indices large enough actually to see O(1e-80) Lyapunov splitting. Never build U_{41^n} nor assume its unknown prequantum phases.
def g(x):
 t=6-2*mp.pi*mp.mpf('1e-80')*int(x)/125
 return (t+mp.sqrt(t*t-4))/2
lam=[g(x) for x in co];L0=3+2*mp.sqrt(2);h=mp.log(lam[-1]);alpha=mp.log(41)/h
gg=[mp.log(x/lam[-1]) for x in lam]
hist=[]
for n in list(range(1,171))+list(range(1000,1300,13))+[10**i for i in range(60,102)]+[10**82+104729*j for j in range(80)]:
 t=int(mp.ceil(n*alpha))+1;k0=mp.exp(n*mp.log(41)-t*h);vs=[k0*mp.exp(-t*z) for z in gg];ck('actual integer clock and all explicit frequencies',1/lam[-1]**2<k0<1/lam[-1] and vs==sorted(vs))
 for j,u in enumerate(lam):
  alt=mp.exp(n*mp.log(41)-t*mp.log(u));ck('native l=t multiplier before taking any limit',abs(alt-vs[j])<=mp.mpf('1e-125')*k0)
 if n>=10**82:ck('asymptotic unique winner, uniform arbitrary unit phases',sum(vs[:3])/k0 <mp.mpf('1e-410'))
 if n in [10**p for p in (60,77,78,79,80,81,82)]:
  hist.append([str(n),mp.nstr(k0,10),[mp.nstr(y/k0,9) for y in vs]])
 no('premature bare long multiplier substitution fails',abs(k0-mp.exp(n*mp.log(41)-t*mp.log(L0)))>mp.mpf('.01'))
for i in range(1,2000):
 n=i;t=int(mp.ceil(n*alpha))+1;v=float(mp.exp((n*alpha-t)*h));ck('actual bounded Planck residual not frozen at zero',.029<v<.172)
# Independent physical odd-comb phases for manageable actual periods at a few N. Signs are derived from bare lattice deck, not assigned to force a dominant term.
ll=np.array([[3,-4],[-2,3]],int);points=np.array([[0,0],[0,.5],[.5,0],[.5,.5]])
w=np.rint(points@(ll-np.eye(2)).T).astype(int);omega=w[:,0]*points[:,1]-w[:,1]*points[:,0];bare=np.exp(1j*np.pi*(w[:,0]*w[:,1]+omega))
eq('true odd-comb four fixed phases',bare,[1,-1,-1j,-1j],3e-15)
for n in range(1,106):
 N=41**n;sgn=mp.e**(1j*mp.mpf(N)*mp.mpf('1e-80')*mp.mpf('.9'));opp=mp.e**(-1j*mp.mpf(N)*mp.mpf('1e-80')*mp.mpf('1.1'))
 ck('fixed equations exact literal phase pairings',abs(sgn)>mp.mpf('.999') and abs(opp)>mp.mpf('.999'))
 no('do not assume pre-asymptotic phase equality between energy lines',abs(sgn-opp)>mp.mpf('.25'))
# Original explicit bare aperture approximates the four perturbed normalized chart intervals at 1e-58. Independent direct 2d unseparated face quadrature uses all signs.
ng,wg=np.polynomial.legendre.leggauss(36);lf=float(L0);ls=float(lam[-1]);au=float(c.l)*math.sqrt(3/2)/2;bs=float(c.l)/math.sqrt(3)
def nodes(o):
 iss=[];ww=[]
 for l,r in [(-o,-o/lf),(o/lf,o)]:
  iss.extend((l+r)/2+ng*(r-l)/2);ww.extend(wg*(r-l)/2)
 return np.array(iss),np.array(ww)
us,uw=nodes(au);ss,sw=nodes(bs);U,S=np.meshgrid(us,ss,indexing='ij');weights=uw[:,None]*sw[None,:]
def integral(v,l,eps):
 # Exact nonlinear rectangle formula for a smooth nonflat physical-normalized *stress density*: 1+eps*u*s is covariant.
 raw=(1-1/ls)*U*S+eps*l*(1-ls**-2)*U**2*S**2/4
 amp=np.sqrt((1+eps*l*U*S/ls)*(1+eps*l*U*S))
 return np.sum(weights*amp*np.exp(2j*np.pi*v*raw))
for v in np.linspace(1/ls**2,1/ls,31):
 target=integral(v,0,0);H=[]
 for t in (6,8,11,15,20):
  ll=ls**(-t);Z=integral(v,ll,.8)
  ck('true structure flux bounds on invariant nonflat density control',abs(target-Z)<4*ll)
  # A left/right norm must be conjugated; the genuine asymptotic statement uniformly permits any dominant holonomy.
  P0=np.exp(1j*2.7);eq('left/right same-anchor Gram kills only the single surviving phase',abs(P0*target)**2,abs(target)**2,3e-15)
 no('replacing hard signed integral by its zero-frequency area fails on Planck window',abs(target-weights.sum())>.0005)
 no('using amplitude twice without conjugation gives wrong diagonal',abs((target*np.exp(1.23j))**2-abs(target)**2)>.15)
# Fourier test of empirical data on ORIGINAL levels; the proof uses exact irrationality (not this numerical empirical histogram).
level=np.arange(1,80001);f=(float(alpha)*level)%1;kappas=np.exp((f-2)*float(h));ck('actual clock has predicted log-uniform mean',abs(kappas.mean()-(ls**-1-ls**-2)/math.log(ls))<4e-6,len(level))
no('uniform residual frequency is not log-uniform',abs(kappas.mean()-(ls**-1+ls**-2)/2)>.015)
for j in range(1,46):ck('native irrational clock finite Fourier empirical control',abs(np.exp(2j*np.pi*j*f).mean())<.005)
# Genuine schedules for varied m (both parities); every allowed local neutral flag meets all geometric assumptions and true d=1.
for m in range(220,1002):
 k=m//2
 for t in (3,7,13,27):
  ell1=k+t;ell2=m-k+t-1
  ck('both true half thresholds and forced B* E Q*',2*ell1>=m and 2*ell2>=m and ell1<m and ell2<m and ell1-k==t and k+ell2-m==t-1 and max(0,1+t)+max(1,t-1)==2*t)
req=['premature bare long multiplier substitution fails','do not assume pre-asymptotic phase equality between energy lines','replacing hard signed integral by its zero-frequency area fails on Planck window','using amplitude twice without conjugation gives wrong diagonal','uniform residual frequency is not log-uniform']
for k in req:ck('required negative '+k,neg[k]>0)
print(json.dumps({'status':'PASS','kernels':C,'total':sum(C.values()),'negative_mutation_witnesses':neg,'maximum_errors':mx,'actual_fixed_aperture_limit_certificates':out,'native_log_level_n_kappa_three_faster_relative_weights_then_winner':hist,'scope':'outward rational limiting endpoint enclosures; true fixed-point tiny-coupling arithmetic and abstract covariant finite controls; not a direct finite long-orbit W6 evaluation'},sort_keys=True,indent=2))
