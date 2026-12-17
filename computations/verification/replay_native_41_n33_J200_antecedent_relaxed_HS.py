from decimal import Decimal as D, getcontext
from math import factorial
getcontext().prec=60
p=41
N=p**33
T=5*p**32
s=D(N)/10**80
rank=265
rho=17
mod=p
for _ in range(32):
    rho+=mod*(((2-rho*rho)//mod)*pow(2*rho,-1,p)%p); mod*=p
lam=(3+2*rho)%N
def log_principal(x):
    delta=(x-1)%N
    power=1; total=0
    for j in range(1,33):
        power=power*delta%N
        total+=(-1)**(j+1)*power*pow(j,-1,N)
    return total%N
eta=log_principal(pow(lam,5,N))//p
ieta=pow(eta,-1,p**32)
roots={pow(lam,j,p):j for j in range(5)}
def lorb(x):
    j=roots[x%p]
    return (j+5*((log_principal(x*pow(pow(lam,j,N),-1,N)%N)//p)*ieta%(p**32)))%(5*p**31)
def rr(b): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
raw=[]
for l in (-1,0,1):
    for b in range(-9,10):
        if l==0:
            c=2000*(abs(b)==7)+100*rr(b)-400*(b==0)
            d=5*(rr(b+1)-rr(b-1))
        else:
            c=-3*rr(b); d=-4*l*rr(b)
        if c or d: raw.append(((-l-rho*b)%N,((l-rho*b)*pow(-2*rho%N,-1,N))%N,c,d))
if len(raw)!=32: raise ArithmeticError('raw count')


L=3_000_000
def floor_sum(n,m,a,b):
    ans=0
    while True:
        aa,a=divmod(a,m)
        bb,b=divmod(b,m)
        ans+=n*(n-1)//2*aa+n*bb
        z=a*n+b
        if z<m:return ans
        n,b=divmod(z,m)
        a,m=m,a
def numin(n,m,a,b,cap):
    if cap>=m:return n
    return n-(floor_sum(n,m,a,b+m-cap)-floor_sum(n,m,a,b))
iso=[]
for u,v,cr,ci in raw:
 for x,y,dr,di in raw:
  if any((u*pow(lam,k,N)+x)%N==0 and (v*pow(lam,-k,N)+y)%N==0 for k in (-1,0,1)): continue
  ratio=(x*v*pow(u*y,-1,N))%N
  if ratio%p not in roots: continue
  ell=lorb(ratio)*pow(2,-1,5*p**31)%(5*p**31)
  z=pow(lam,ell,N)
  g=z*u*pow(x,-1,N)%N
  if (g+1)%p==0: raise ArithmeticError('regular nonunit ratio')
  theta=g*pow(g+1,-1,N)%N
  rh=(eta*(u*y*z+x*v*pow(z,-1,N))*pow(2,-1,N))%N
  iso.append((ell,theta,rh,u,v,x,y,cr,ci,dr,di))

def check(ok,label):
 if not ok: raise ArithmeticError(label)

from fractions import Fraction as F
from math import isqrt
def up(x):
 x=F(x); y=10**45
 return F(isqrt(x.numerator*y*y//x.denominator)+1,y)
import sys
J=200;K=2000;M=5;pi=F(314,100)
check(J<K<=8000 and 2*K<p**3 and 2*(K+M)<p**17, 'alias ranges')
N=p**33; T=5*p**32; s=F(N,10**80); scale=s*s*T
Kmax=2**40
J0=2**80
check(Kmax+M<J0 and 2*Kmax<p**17,'high halo valid')
table={((u,v),(x,y)):(theta,rh) for ell,theta,rh,u,v,x,y,cr,ci,dr,di in iso}
check(len(iso)==316 and len(table)==316,'native tangent census')
const=[]
invs=[]
for u,v,cr,ci in raw:
 for x,y,dr,di in raw:
  amp=up((cr*cr+ci*ci)*(dr*dr+di*di))/(4000**2)
  if any((u*pow(lam,k,N)+x)%N==0 and (v*pow(lam,-k,N)+y)%N==0 for k in (-1,0,1)):
   invs.append(amp)
  else:
   const.append((amp,table.get(((u,v),(x,y)))))
check(len(invs)==36,'inverse full')
inva=sum(invs,F(0)); regs=sum((z[0] for z in const),F(0))
Hs=list(range(-K,-J))+list(range(J+1,K+1))
mass=(sum(F(1,j*j) for j in Hs)+F(2,K))/(2*pi)**2
def far(q,r):
 a=K+1+(r-K-1)%q;b=K+1+(-r-K-1)%q
 return F(1,a*a)+F(1,b*b)+F(1,q*a)+F(1,q*b)
def aliasnorm(q):
 z={}
 for j in Hs:
  rr=j%q;z[rr]=z.get(rr,F(0))+F(1,j)
 return sum(x*x for x in z.values())/(2*pi)**2
# Exact m_orbit=1 for every inverse nonzero output. Shift l_*=±1 allowance in norm:
# triangle after projection bounds tiny shift term by 4K/T before squaring.
iv0=4*(mass+8*(30*(up(mass)+F(4*Kmax,T))**2+sum((up(aliasnorm(q))+up(F(q,K*K))/(2*pi)+F(4*Kmax,T))**2 for q in [p,p*p])))
print('cutoff C_l etc')
caps=[]
for nu in range(M+1):
 ck=[h for h in Hs if abs(nu-h)<=J]
 m0=sum(F(1,h*h) for h in ck)/(2*pi)**2
 baseC=8*mass;baseL=8*m0
 totalC=inva*up(iv0 if nu==0 else 4*mass);totalL=inva*up(4*m0)
 hits=[0]*16
 for amp,tan in const:
  c0=baseC;cl=baseL
  if tan:
   th,rh=tan
   for k in range(1,17):
    q=p**k
    for sg in (1,-1):
     zz=(nu*th+sg*rh)%q
     lc=[h for h in range(-K+(zz+K)%q,K+1,q) if abs(h)>J]
     if lc:hits[k-1]+=len(lc)
     c0+=F(4*p,5)*(sum(F(1,h*h) for h in lc)+far(q,zz))/(2*pi)**2
     cl+=F(4*p,5)*sum(F(1,h*h) for h in lc if abs(nu-h)<=J)/(2*pi)**2
  totalC+=amp*up(c0);totalL+=amp*up(cl)
 cap=scale/2*(totalC+totalL);caps.append(cap)
 print(nu,'HSmode',float(cap),'C',float(scale*totalC/2),'Cl',float(scale*totalL/2),'hits by depth',hits)
total2=caps[0]**2+2*sum(z*z for z in caps[1:])
claimed={2000:F(8551,10**6),4000:F(882,10**5),6000:F(8856,10**6),8000:F(8891,10**6)}
check(total2<F(91,10000)**2,'relaxed strict normalized quadratic norm for k=1 two-gauge application')
print('HS cap',float(up(total2)),'second-order',float(F(169,2)*total2))
