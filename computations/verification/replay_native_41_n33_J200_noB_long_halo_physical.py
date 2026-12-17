from fractions import Fraction as F
from math import isqrt, factorial
def check(ok,label):
    if not ok: raise ArithmeticError(label)
def up(x):
    x=F(x)
    b=10**100
    return F(isqrt((x.numerator*b*b)//x.denominator)+1,b)
def ceil(x):
    x=F(x)
    return (x.numerator+x.denominator-1)//x.denominator
p=41
N=p**33
T=5*p**32
s=F(N,10**80)
L0=3*10**30
J0=2**80
sig=F(66037,160000)
a=F(1151,1000)
pi=F(314,100)
log2=F(694,1000)
check(sum(log2**j/factorial(j) for j in range(10))>2,'log2')
check(4*J0*J0<N and 2*J0<p**16,'alias-free inverse for nonzero mode')
check(4/pi**2+4*p/(5*pi**2)*(F(16,1024)+sum(F(1,p**h) for h in range(1,17)))<F(75,100)**2,
      'regular per-pair all modes')
check(8*(1+32*8*F(1000001,1000000))/(2*pi*pi)<F(103,10)**2,'inverse zero')
check(4*J0/T<F(1,10**26) and F(1,10**26)**2*2*F(22,7)**2*J0<F(1,10**24),'zero inverse alias error')
check(F(75,100)*(a*a-sig)+F(103,10)*sig<5,'zero profile')
check(F(75,100)*(a*a-sig)<F(69,100) and (2*sig/pi)**2<F(264,1000)**2,
      'nonzero profile')
check(F(69,100)+F(264,1000)*up(1+F(8,40))<F(98,100),'unweighted profile')
check(F(69,100)+F(264,1000)*up(1+F(8,40)+F(8*15,1024))<1,'weighted profile')
n0=(ceil(F(L0,J0))-1).bit_length()
M0=n0*log2/pi
check(M0*M0*p**16*J0<T and p**16*J0<25*T,'first prior stage applicable')
c0=ceil(2*a*a*up(2*(2+342*M0)))
flat=s*s*T*up(F(1,J0))*F(c0+23,2)
d=s*s*T*up(F(1,J0))*F(2*c0+23,3)
v=s*up(sig*T*(2*L0+1))
vl=s*up(sig*T*(2*J0+1))
k=s*up(sig*T/(2*J0))/pi
bv=s*up(sig*L0*(L0+1))
bk=s*up(sig*n0*log2/2)/pi
bz=flat*up((4*L0)*(2*L0)*(2*L0+1))/T
k2=flat*up(F(1,2*J0))/pi
base=F(870573,10**9)+14*(2*(k*bv+v*bk)+bz+k*d*up(4*L0+1)+k2*(2*vl+3*flat*up(4*L0+1)))
check(base<F(8706,10**7),'complete first stage')

prefix=[2**e for e in range(80,34,-5)]+[2**30,2**25,2**20]
def profile(M,b0,br,bi):
 return up(b0*b0+2*M*(br+bi*up(1+F(8,40)))**2)
def vheight(x):
 j=0
 while x>=p:x//=p;j+=1
 return j
def coeff(J):
 r=up(4/pi**2+4*p/(5*pi**2)*(F(16,J)+F(1,40)))
 return r*(a*a-sig)+F(103,10)*sig, r*(a*a-sig), F(264,1000)
def tail_k(J,br,bi):
 tt=sum(F(2,p**(2*h)*(2*(J//p**h)+1)) for h in range(1,33))
 # |nu|<=2L always val<=32; convex midpoint integral on each progression.
 return (br+bi*up(1+8*J*tt))*up(F(1,2*J))/pi
def stage(L,J,e,b0,br,bi):
 check(1<=J<L<=J0 and 4*L*L<N,'small J exact signed stage scope')
 n=(ceil(F(L,J))-1).bit_length()
 c0,cr,ci=coeff(J)
 alpha=s*s*T*up(F(1,J))
 v=s*up(sig*T*(2*L+1));vl=s*up(sig*T*(2*J+1));k=s*up(sig*T/(2*J))/pi
 bv=s*up(sig*L*(L+1));bk=s*up(sig*n*log2/2)/pi
 cap=max(c0,cr+ci*up(1+8*vheight(2*L)))
 bz=cap*alpha*up((4*L)*(2*L)*(2*L+1))/T
 bn=profile(L,b0+flat,br+flat,bi)
 q0,qr,qi=b0+alpha*c0,br+alpha*cr,bi+alpha*ci
 zn=profile(2*L,q0+flat,qr+flat,qi)
 nk=tail_k(J,qr+flat,qi)
 step=2*(k*bv+v*bk)+bz+k*alpha*profile(2*L,c0,cr,ci)+2*k*bn+nk*(2*vl+3*zn)
 return e+13*step,q0,qr,qi
def direct_state(steps):
 path=prefix+steps
 S=(base*F(13,14),F(0),F(0),F(0))
 for L,J in zip(path,path[1:]): S=stage(L,J,*S)
 return S,path
def pure_variant(J,e,state,path,M,K):
 _,b0,br,bi=state
 # First retain short output only, removing high outputs by exact energy gauge.
 v=s*up(sig*T*(2*J+1))
 bn=profile(J,b0+flat,br+flat,bi)
 nk=up(2*sum(((br+flat+bi*up(1+8*vheight(j))) / (2*pi*j))**2 for j in range(M+1,J+1)))
 high=13*nk*(2*v+3*bn)
 # Reconstruct later stages directly from the cap J0, discard flat first stage
 # and all split-cut defects restricted to the retained short output M.
 check(J+M<K<K+M<J0 and min(path[:-1])>J+M,'short correction halo and cut scope')
 c0,cr,ci=coeff(K)
 tail=13*s*s*T*up(F(1,K))*profile(M,c0,cr,ci)/2
 defect=13*s*s*T*sig*2*sum(j*j for j in range(1,M+1))/(2*pi)*sum(F(1,(h-M)**2) for h in path[1:-1])
 first=13*flat*up(2*M+1)
 return e+high+tail+defect+first,(high,tail,defect,first)
specs=[(200,[32768,2000,200],F(397,10000),M,2**40,F(2,10)) for M in range(1,13)]
for J,pth,lim,M,K,lim2 in specs:
 state,path=direct_state(pth)
 e=state[0]
 check(e<lim,('strict corrected trace',J,float(e)))
 hc,costs=pure_variant(J,e,state,path,M,K)
 check(hc<lim2,('strict short-and-clipped trace',J,float(hc)))
 if M==5:
  check(e<F('.039672') and hc<F('.088436') and hc/13<F('.006804'), 'first-period proof antecedent guards')
 print(J,'physical full corrected',float(e),'M,K,input+halo',M,K,K+M,'physical short and clipped',float(hc),'added',*(float(z) for z in costs))
