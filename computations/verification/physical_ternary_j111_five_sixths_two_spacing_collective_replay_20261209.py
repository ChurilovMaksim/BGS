#!/usr/bin/env python3
"""Independent stdlib-only exact-arithmetic replay for N=3^111, tau=10^-80.

The finite echo, short-range factorial test, collective left packet and signed
window enclosure are different statements. No claim is made about the whole
window sign or the limiting pair law. Float displays are not proof predicates.

Literal labels follow computations/verification/replay_ternary_post_heisenberg_interval_20261202.py
(main 5d44a6b). Odd Weyl parity convention is immaterial to the numerical
class sums below, as is directly checked. The mask is rebuilt with rational
Taylor intervals and carry-free Kronecker squaring on a 24,000-cell mesh.
The blocks are the original finite-dimensional chronological majorant, not
a computation of eigenvalues. See the accompanying proof notes for analytic
inputs (native affine conic, balanced chronology, cohomological block gauge,
spectral snapping, and the variance/factorial identity).
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
def v3(k):
 c=0
 while k%3==0: k//=3;c+=1
 return c
def key(u):
 p,q=u; du=3**v3(__import__('math').gcd(p,q)); return du,(p*p+q*q)//(du*du)%3
R0={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
labels={}
for l in (-1,0,1):
 for k in range(-9,10):
  if l==0:
   real=2000*(abs(k)==7)+100*R0.get(k,0)-400*(k==0)
   imag=-5*(R0.get(k-1,0)-R0.get(k+1,0))
  else:
   real=-3*R0.get(k,0);imag=-4*l*R0.get(k,0)
  if real or imag: labels[k,l]=(F(real,4000),F(imag,4000))
assert sum(abs(a)+abs(b) for a,b in labels.values())==F(593,500)
# Orbit-length constants; each normalized class is a norm shell over the inert
# ring. Opposite points are separated by half the native period. For the
# centered sawtooth h on a cycle of even length m, its plus/minus pair with
# the half translate has squared norm m/12-1/(3m) and m/4, respectively.
# The separate real/imaginary triangle inequalities below yield a conservative
# upper on ||X||_HS^2/N. Primitive periods have length (4N/3)/d.
def check_primitive_classes():
 for A,B in ((1,-2),(-2,1)):
  for weyl_parity in (0,1):
   classes={};pairs={}
   for (k,l),(re,im) in labels.items():
    d=key((k,l))[0];tag=(d,(A*k*k+B*l*l)//(d*d))
    s=(-1)**((k*l)%2*weyl_parity)
    p=classes.setdefault(tag,[F(0)]*3)
    p[0]+=s*re;p[1]+=s*im;p[2]+=abs(re)+abs(im)
    if (k,l)>(0,0):
     b=pairs.setdefault(tag,[F(0)]*2);b[0]+=abs(re);b[1]+=abs(im)
   D=F(3,4)*sum(d*(p*p+q*q) for (d,g),(p,q,m) in classes.items())
   P=sum(d*m*m for (d,g),(p,q,m) in classes.items())
   X=F(4,3)*sum((p*p/12+q*q/4)/d for (d,g),(p,q) in pairs.items())
   assert D==F(1245189,2000000) and P==F(1669947,2000000)
   assert X==F(4947763,216000000)<F(39611,1728000)
 assert labels[(7,0)][0]==labels[(-7,0)][0]==F(45,100)
check_primitive_classes()
leaf=dict(key=key,v3=v3,labels=labels)

def build_return(leaf):
 from fractions import Fraction as F
 import math,functools
 q=leaf
 N=3**111;R=4*N//3;x=F(N,10**80)
 def hi(y):
  y=F(y);return F(math.isqrt(y.numerator*10**26//y.denominator)+1,10**13)
 arr=[];J=F(0)
 a=x*hi(R*(F(1669947,2000000)-2*F('.45')**2))
 # The integer square root is evaluated after absorbing R² into its radicand.
 d=x*hi(F(R*R,N)*F(1245189,2000000))
 from collections import defaultdict
 groups=defaultdict(F)
 for u,(au,bu) in q['labels'].items():
  for v,(av,bv) in q['labels'].items():
   du,zu=q['key'](u);dv,zv=q['key'](v)
   groups[du,dv,(zu-zv)%3==0]+=(abs(au)+abs(bu))*(abs(av)+abs(bv))*R*x*x
 for (du,dv,eps),cc in groups.items():
  D=min(du,dv);C=du*dv*(1+(111-q['v3'](du*dv))*eps)
  xi=2*D*(F(C,3)+3*eps+F(2*du*dv,R))
  arr.append((cc,5*D,2*D*C,F(2*du,3),xi))
  J+=cc*hi(2*D*(F(C,6)+F(3,4)*eps+F(du*dv,2*R)))
 def bc(s):return sum(cc*hi(v+w*s) for cc,v,w,_,_ in arr),sum(cc*hi(v+w*s) for cc,_,__,v,w in arr)
 def cos_lo(t):
  if t>3:return F(-1)
  return sum((-1)**k*t**(2*k)/math.factorial(2*k) for k in range(8))
 return locals()
ret=build_return(leaf)
def build_tree(ret):
 import math,functools
 from fractions import Fraction as F
 q=ret;N=q['N'];R=q['R'];a=q['a'];J=q['J'];d=q['d'];hi=q['hi'];bc0=q['bc'];cos_lo=q['cos_lo']
 @functools.lru_cache(None)
 def bc(n):return bc0(F(n,R))
 @functools.lru_cache(None)
 def loc(n):
  s=F(n,R);bb,_=bc(n);B=bb*s;A=a*hi(s)
  return A,B,F(2,3)*A*B+B*B/8
 @functools.lru_cache(None)
 def terr(n,dep):
  A,B,V=loc(n)
  if n<=1:return F(0)
  if dep==0:return 10*A*B+F(10,7)*B*B
  l=n//2;r=n-l;A1,B1,V1=loc(l);A2,B2,V2=loc(r)
  return terr(l,dep-1)+terr(r,dep-1)+V+V1+V2+(A1*B2+B1*A2)+B1*B2/2
 def cert(m,K,p,dep=12):
  n,r=divmod(m,K);s=F(n+1,R);bb,g=bc(n+1);t=F(m,R)
  lower=cos_lo(hi((1-p)**2*a*a*K*t+p*(2-p)*d*d*t*t)+bb*t/2+p*p*(J*t+g*hi(K*t))/2)
  err=(K-r)*terr(n,dep)+r*terr(n+1,dep)
  return lower-err,err
 return locals()
tree=build_tree(ret)
from fractions import Fraction as F
import functools,math
q=tree;R=q['R'];N=q['N'];a=q['a'];z=q['q'];hi=q['hi'];c=F('.0418');d=F('.290222');x=F(N,10**80)
assert x*x*F(39611,1728000)*N<c*c and z['d']<d
@functools.lru_cache(None)
def frozen(K,t,depth=10):
 n=(t*R/K).__ceil__();assert 2*n<R
 b,_=q['bc'](n);y=t*b/2;T=K*q['terr'](n,depth)
 Cg=min(K*c*c+2*c*d*t,c*d*t+c*a*hi(K*t))
 return 2*(T+Cg)+(d*t+y)**2
L=3**51;sig=F(L,R);b,_=q['bc'](L)
J=hi((a+hi(sig)*b/2)**2+20*a*b*hi(sig)+F(20,7)*b*b*sig)
flow=(a+J)*hi(F(L*(L+1),2*R))
gr=hi(1+F(3*L*L,N));bare=3*hi(F(L**3,N*N));fr=frozen(66,F(3,4))
agg=(gr*hi(fr)+flow+bare)**2
assert fr<F('.352095') and flow<F('.001824') and agg<F('.354316')
r=1-frozen(97,F(1))/2;p2=1-frozen(248,F(2))/2
assert r>F('.73546469') and p2>F('.23748449')
print('central, second central and aggregate:',float(r),float(p2),float(agg),flush=True)
P=10**22;pl=F(31415926535897932384626,P);ph=pl+F(1,P)
def atan_inv(q,n):
 a=sum((-1)**k*F(1,(2*k+1)*q**(2*k+1)) for k in range(n))
 b=a+(-1)**n*F(1,(2*n+1)*q**(2*n+1));return min(a,b),max(a,b)
l5,h5=atan_inv(5,25);l239,h239=atan_inv(239,8)
assert pl<16*l5-4*h239<16*h5-4*l239<ph
def cosbox(theta):
 theta=abs((theta+F(1,2))%1-F(1,2));a=2*theta*pl;b=2*theta*ph
 lo=sum((-1)**k*(a if k%2==0 else b)**(2*k)/math.factorial(2*k) for k in range(14))
 hi=sum((-1)**k*(b if k%2==0 else a)**(2*k)/math.factorial(2*k) for k in range(13))
 return lo,hi
def sincsmall(x):
 return 1-(ph*x)**2/6
half=[22,33,43,51,57,60,61,59,54,47,38,28,18,8,0,0,0,0,0,0,0,0,9,19,29,39,49,56,61,64]
w=half+half[::-1];n=len(w);dx=F(1,32);Q=dx*sum(v*v for v in w);p=F('.73546469');eps=F(1,8192);A=F(0)
assert n*dx+2*eps<F('1.876')
for ell,pt in [(1,p),(2,F('.23748449'))]:
 t=F(4*ell,3)
 cs=[cosbox(t*(F(i)-F(n-1,2))*dx) for i in range(n)]
 lo=sum(v*x[0] for v,x in zip(w,cs));cshi=sum(v*x[1] for v,x in zip(w,cs))
 ab=max(F(0),lo,-cshi)*dx*sincsmall(t*dx)*(1-2*(ph*t*eps)**2)
 assert ab>0 and pt>0
 A+=2*pt*pt*ab*ab
# reference covariance integral lower via exact polynomial degree 50 in cell separation
aut=[sum(w[i]*w[i+d] for i in range(n-d))*(1 if d==0 else 2) for d in range(n)]
I=F(0)
for k in range(26):
 e=2*k+2
 z=dx**e*sum(v*((l+1)**e+(l-1)**e-2*l**e) for l,v in enumerate(aut))/((e-1)*e)
 I+=2*(-1)**k*(2*(pl if k%2==0 else ph))**(2*k)*z/math.factorial(e)
assert (2*ph*n*dx)**2 < 53*54
gap=(A-Q+I)/Q
print('positive two-spacing gap',float(gap),'Q',float(Q),flush=True)
assert gap>F('.00155180')


print("gap full",format(float(gap),".13f"))

def build_mask():
 from fractions import Fraction as F
 import math
 L=24000;N=3**111;R=4*N//3;S=10**24;sqcount=8;two=2**sqcount
 def up(a,b):return (a+b-1)//b
 def bfun(k):
  if k==L:return 0,0
  a=L*L;b=L*L-k*k
  if a>=64*b:
   assert (F(5,2))**64>S
   return 0,1
  # ∑(-y)^j/j! j≤5 (lower) and j≤6 (upper) for positive y<1
  den=b*two;y=F(a,den)
  sm,term=F(1),F(1)
  for o in range(1,6):term*= -y/o;sm+=term
  t=sm-term*y/6
  lo=sm.numerator*S//sm.denominator;hi=up(t.numerator*S,t.denominator)
  assert 0<lo<=hi<=S
  for r in range(sqcount):
   lo=lo*lo//S;hi=up(hi*hi,S)
  return lo,hi
 bl,bh=map(list,zip(*(bfun(j) for j in range(L+1))))
 def conv(a):
  # pack integer coefficients little endian radix big enough to avoid carries at every coefficient
  sz=((len(a)*max(a)**2).bit_length()+7)//8
  assert len(a)*max(a)**2<1<<(8*sz)
  p=int.from_bytes(b''.join(v.to_bytes(sz,'little') for v in a),'little')
  out=(p*p).to_bytes((2*len(a)-1)*sz,'little')
  return [int.from_bytes(out[i:i+sz],'little') for i in range(0,len(out),sz)]
 v=conv([0]+bl[1:]);u=conv(bh[:-1]+[0])
 lo={i:(v[i+1] if i<2*L else 0)**2 for i in range(L,2*L+1)};hi={i:(u[i-1] if i<2*L else 0)**2 for i in range(L,2*L+1)}
 WL=F(sum(lo[i] for i in range(L+1,2*L+1)),L);WU=F(sum(hi[i] for i in range(L,2*L)),L)
 q=F('.73546469');left=7*L//6
 bghi=sum(hi[i] for i in range(left,2*L))*(F(1,L)+F(1,N))/WL
 z=q*q*lo[4*L//3]/WU-bghi
 print('24k mask',float(z),float(bghi),float(q*q*lo[4*L//3]/WU));assert z>F('.0000978')
 return locals()
mm=build_mask()
def build_snap(old):
 from fractions import Fraction as F
 import math,functools
 q=old;z=q['q']['q'];N=q['N'];R=q['R'];a=z['a'];d=z['d'];J=z['J'];r=q['r'];sqrt=z['hi']
 s=q['s'];sd=s['L'];H=F(3,4);W=s['WL'];Pi=F(355,113);pi=F(333,106)
 @functools.lru_cache(None)
 def bc(k):return z['bc'](F(k,10**6))
 def bcc(t):return bc(math.ceil(10**6*t))
 @functools.lru_cache(None)
 def E(t):
  opt=[F(4)]
  for K in (3,7,15,30,60,120):
   st=t/K+F(1,R);b,g=bcc(st)
   opt.append(((d+J/2+b/2)*t+g/2*sqrt(K*t))**2+20*a*b*t*sqrt(st)+F(20,7)*b*b*t*st)
  if t<F(1,2)-F(1,R):
   b,g=bcc(t)
   opt.append(((d+J/2+b/2)*t+g/2*sqrt(t))**2+20*a*b*t*sqrt(t)+F(20,7)*b*b*t*t)
  return min(opt)
 grid=sorted(set([F(i,1000) for i in range(1,1001)]+[F(i,10**k) for k in range(4,13) for i in range(1,10)]));bd=[E(t) for t in grid]
 assert all(x<=y for x,y in zip(bd,bd[1:]))
 mu=sum((1-lo)*(hi-lo+F(1,R))*vv for lo,hi,vv in zip([F(0)]+grid[:-1],grid,bd))/F('.59')
 def sm(t,h):
  bb,g=bcc(t);G=g/2;P=(d+J/2+bb/2)
  return H*(h*G*G+2*(2*G*P+20*a*bb)*sqrt(t)+(P*P+F(20,7)*bb*bb)*t)
 T=sm(F(50,R),F('4.5')); M=sm(grid[0],124)
 assert F(2718,1000)**123>R
 for l,h,vv in zip(grid,grid[1:],bd[1:]):M+=N*(1/(R*l-1)-1/(R*h))*vv
 L=((M+4*H*mu)/(2*pi*pi)+F('.49')*T/4)/F('.99')
 C=mu+4*L/H;D=2*(1-r)
 def full(lo,center,r=r,C=C,D=D):
  # Upper residual local shift expansion; e(center*eta) has modulus 1.
  cut=sd*lo;assert cut.denominator==1 and cut%5==0
  cut=int(cut);wm=s['hi'][cut]/W
  v=sqrt(F(4,3)*wm*(1+C));y=2*Pi*H/2
  coef=F(0)
  for n in range(1,13):
   ww=max(s['hi'][i]*max(abs(F(i,sd)-center),abs(F(i+5,sd)-center))**(2*n) for i in range(cut,2*sd,5))/W
   coef+=sqrt(ww)*y**(n-1)/math.factorial(n)
  dx=max(abs(lo-center),abs(2-center))
  assert y*dx<14
  coef+=sqrt(wm)*dx**13*y**12/math.factorial(13)/(1-y*dx/14)
  v+=sqrt(F(4,3))*2*Pi*H/4*sqrt(D+4*C)*coef
  w0=s['lo'][4*sd//3]/s['WU']
  bglo=sum(s['lo'][i+1] for i in range(cut,2*sd))*(F(1,sd)-F(1,N))/s['WU'];bghi=sum(s['hi'][i] for i in range(cut,2*sd))*(F(1,sd)+F(1,N))/W
  # If lo=1 the original strict endpoint N potentially removes one time. Independently W/N ≤1, ≥1-8/N.
  if lo==1:bghi=min(F(1),bghi);bglo=max(1-F(8,N),bglo-F(8,N))
  return w0*r*r-bghi,v*v-bglo
 print('mu,L,C,D',*[float(t) for t in (mu,L,C,D)],flush=True)
 for lo,center in [(F(4,3),F(11,8)),(F(13,10),F(27,20)),(F(1),F(17,16))]:
  a,b=full(lo,center)
  print('interval',str(lo),float(a),float(b),flush=True)
 aa,bb=full(F(13,10),F(27,20));assert aa>F('.00511365') and bb<F('2.985')
 aa,bb=full(F(4,3),F(11,8));assert aa>F('.02204748') and bb<F('1.925')
 return locals()
bk=build_snap({"q":tree,"R":R,"N":N,"r":tree["cert"](R,16,F(3,10),14)[0],"s":mm})
old=bk
@functools.lru_cache(None)
def supple(index):
 t=F(index,40)
 return min(frozen(K,t,6) for K in (4,8,16,24,40,66,97) if t/K+F(1,R)<F(1,2))
g=old['grid'];bd=[min(oe,supple((v*40).__ceil__())) for oe,v in zip(old['bd'],g)]
assert all(x<=y for x,y in zip(bd,bd[1:]))
mu=sum((1-lo)*(up-lo+F(1,R))*vv for lo,up,vv in zip([F(0)]+g[:-1],g,bd))/F('.59')
M=old['sm'](g[0],124)
for l,h,vv in zip(g,g[1:],bd[1:]):M+=N*(1/(R*l-1)-1/(R*h))*vv
Lg=((M+4*old['H']*mu)/(2*old['pi']**2)+F('.49')*old['T']/4)/F('.99')
Cg=mu+4*Lg/old['H'];Dg=2*(1-F('.73546469'))
assert mu<F('.121780') and Cg<F('.721854')
corrected=dict(r=F('.73546469'),C=Cg,D=Dg)
whole=old['full'](F(1),F(17,16),**corrected);right=old['full'](F(7,6),F(6,5),**corrected)
assert whole[0]>F('-.778333') and whole[1]<F('23.088')
assert right[0]>F('.0000978') and right[1]<F('6.499')
print('whole, right (5/6 time width):',tuple(map(float,whole)),tuple(map(float,right)),flush=True)
