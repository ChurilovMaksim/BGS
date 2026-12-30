import cmath, math, random, json, numpy as np
from fractions import Fraction as Q
if not __debug__: raise RuntimeError('optimization disabled')
def require(c,msg):
 if not c: raise RuntimeError(msg)
R=random.Random(81337)
def coef(U,a,P):
 r=math.exp(-a/len(U));g=np.zeros(P+1,complex);g[0]=1
 for z in U:
  h=np.zeros(P+1,complex);h[0]=-r*z.conjugate()*g[0]
  for k in range(1,P+1):h[k]=r*z*h[k-1]+g[k-1]-r*z.conjugate()*g[k]
  g=h
 return g
def B_H(U,a,z):
 r=math.exp(-a/len(U)); B=np.ones_like(z,dtype=complex);H=np.zeros_like(z,dtype=complex)
 for u in U:
  den=1-r*u*z;B*= (z-r*u.conjugate())/den;H+=(1+r*u*z)/den/len(U)
 return B,H
cases=[]
for n in [1,3,7,17,31]:
 cases.extend([[1+0j]*n,[cmath.exp(2j*math.pi*j/n) for j in range(n)], [cmath.exp(2j*math.pi*R.random()) for _ in range(n)]])
z=np.exp(2j*np.pi*np.arange(32768)/32768); rmax=0.; derr=0.; pmax=0.; radial=0; chains=0
for U in cases:
 for a,b in [(0.15,0.151),(0.3,0.8),(1.0,2.0),(2.0,7.0),(0.5,0.50001)]:
  Ba,H=B_H(U,a,z);Bb,_=B_H(U,b,z)
  require(np.max(np.abs(np.abs(Ba)-1))<2e-10,'modulus')
  q=float(np.mean(abs(Ba-Bb)**2)/(b-a));rmax=max(q,rmax);require(q<=16+1e-8,'radial')
  eta=1e-6;Bp,_=B_H(U,a+eta,z);Bm,_=B_H(U,a-eta,z);der=(Bp-Bm)/(2*eta)
  err=float(np.max(abs(der+1j*H.imag*Ba))/(1+np.max(abs(H.imag))))
  derr=max(derr,err);require(err<2e-6,'derivative');radial+=1
 for r in [0.2,0.6,1.0,2.0,5.0]:
  n=len(U);ps=list(range(max(1,math.ceil(r*n)),math.floor(2*r*n)+1));
  if not ps:continue
  A=2*math.pi**2*0.17*r;B=2*A;J=math.ceil(math.log2(max(1,len(ps))));P=max(ps)
  target=np.array([coef(U,2*math.pi**2*0.17*p/n,P)[p] for p in ps]);prev=np.array([coef(U,A,P)[p] for p in ps]);bound=math.sqrt(2*A)
  for j in range(1,J+1):
   K=2**j;i=[min(K-1,max(0,int(((p/n-r)/r)*K))) for p in ps];cache={k:coef(U,A+(B-A)*k/K,P) for k in set(i)};cur=np.array([cache[k][p] for p,k in zip(ps,i)]); require(np.linalg.norm(cur-prev)**2<=16*(B-A)+1e-8,'depth increment');prev=cur;bound+=math.sqrt(16*(B-A))
  require(np.linalg.norm(target-prev)**2<=16*(B-A)+1e-8,'last increment');bound+=math.sqrt(16*(B-A));rr=np.linalg.norm(target)/bound;pmax=max(pmax,rr);require(rr<=1+1e-8,'chain');chains+=1
weak=0
for _ in range(6000):
 x=Q(R.randrange(0,200),R.randrange(1,31)); y=Q(R.randrange(-200,201),R.randrange(1,31));T=Q(R.randrange(1,150),R.randrange(1,31));m=x*x+y*y
 v=(m+T*x)/((x+T)**2+y*y);require(v>=0,'positive re');
 if m>=T*T:require(v>=Q(1,4),'weak tail');weak+=1
# Sine identity independent quadrature of survival on pieces.
xs,ws=np.polynomial.legendre.leggauss(40);smax=0.;sine=0
for a in [0.08,0.2,0.8,2.,5.,12.]:
 for u in [0.01,0.2,0.6,.99,1.,1.01,1.3,2.,6.]:
  f=a*(math.exp(-2*a*abs(u-1))-math.exp(-2*a*(u+1)))
  v=min(u,1); q=v/2*sum(w*(1-math.exp(-2*a)*math.cosh(2*a*v*(x+1)/2)) for x,w in zip(xs,ws))
  if u>1:q+=(u-1)/2*sum(w*(1-math.exp(-4*a))/2*math.exp(-2*a*(u-1)*(x+1)/2) for x,w in zip(xs,ws))
  err=abs(q+f/(4*a*a)-min(u,1));smax=max(smax,err);require(err<1e-12,'sine identity');sine+=1
# Independent quadrature in s and global height a with breakpoints.
U=cases[7];n=len(U);s0=.08;s1=.29;us=.4;ue=2.3;c=2*math.pi**2;ps=list(range(math.ceil(us*n),math.floor(ue*n)+1));
def phi(s,u):return ((s-s0)*(s1-s))*((u-us)*(ue-u)) if s0<=s<=s1 and us<=u<=ue else 0.
def score(p,a):
 u=p/n;b=coef(U,a,p);M=u-sum((u-k/n)*abs(b[k])**2 for k in range(p));return abs(b[p])**2/(4*n*n*math.sinh(a/n)**2)+M/n
orig=sum((s1-s0)/2*sum(w*phi((s0+s1)/2+(s1-s0)*x/2,p/n)*score(p,c*((s0+s1)/2+(s1-s0)*x/2)*p/n) for x,w in zip(xs,ws)) for p in ps)
bs=sorted(set([c*s*p/n for s in [s0,s1] for p in ps]));trans=0.
for l,h in zip(bs,bs[1:]):
 for x,w in zip(xs,ws):
  a=(l+h)/2+(h-l)*x/2; trans+=(h-l)/2*w*sum(phi(a/(c*p/n),p/n)*score(p,a)/(c*p/n) for p in ps if c*s0*p/n<=a<=c*s1*p/n)
terr=abs(orig-trans);require(terr<1e-12,'change variable')
print(json.dumps(dict(radial=radial,radial_max=rmax,derivative_error=derr,chaining=chains,chain_ratio_max=pmax,rational_positive_cases=6000,rational_tail_cases=weak,sine_cases=sine,sine_error=smax,transport_original=orig,transport_changed=trans,transport_error=terr),sort_keys=True))
