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


# All guards hereafter are integer/rational; Decimal above was not used in table arithmetic.
from fractions import Fraction as F
from math import isqrt, factorial
def req(b,ctx):
 if not b: raise ArithmeticError(ctx)
Qscale=10**45
def up(z):
 z=F(z)
 return F(isqrt(z.numerator*Qscale**2//z.denominator)+1,Qscale)
def atan_pair(q):
 a=sum((F((-1)**n,(2*n+1)*q**(2*n+1)) for n in range(25)),F(0))
 return a-F(1,51*q**51),a
al,au=atan_pair(5); bl,bu=atan_pair(239)
pi=F("3.141592653589793")
req(pi<16*al-4*bu and 16*au-4*bl<F("3.141592653589794"),"Machin")
s=F(N,10**80)
kappa=s*s*T; J=200
sig0=F(6603188,4000**2)
sigcap=F(66037,160000)
table={((u,v),(x,y)):(theta,rh) for ell,theta,rh,u,v,x,y,cr,ci,dr,di in iso}
req(len(iso)==len(table)==316,"tangent census")
raw_per_pair=[]
invs=[]
powers=[p**k for k in range(1,17)]
for u,v,cr,ci in raw:
 for x,y,dr,di in raw:
  amp=up((cr*cr+ci*ci)*(dr*dr+di*di))/(4000**2)
  inv=any((u*pow(lam,k,N)+x)%N==0 and (v*pow(lam,-k,N)+y)%N==0 for k in (-1,0,1))
  if inv:
   req(((u,v),(x,y)) not in table,"inverse separate")
   invs.append(amp)
  else:
   if ((u,v),(x,y)) in table:
    theta,rh=table[((u,v),(x,y))]
    t0=next(q for q,r,th,ux,uy,vx,vy,*tail in iso if (ux,uy,vx,vy)==(u,v,x,y))
    z=pow(lam,t0,N)
    req((u*y*z-x*v*pow(z,-1,N))%p**16==0,"tangent Hensel depth")
    req((theta*(u*z+x)-u*z)%p**16==0,"projection character slope")
    req((2*rh-eta*(u*y*z+x*v*pow(z,-1,N)))%p**16==0,"cocycle slope")
    raw_per_pair.append((amp,theta,rh))
   else:
    raw_per_pair.append((amp,None,None))
req(len(invs)==36 and len(raw_per_pair)==988,"raw mode classes")
inv_amp=sum(invs)
req(inv_amp < F("0.412731251"),"inverse amplitude")
gaps=list(range(-J,0))+list(range(1,J+1))
w={h:F(1)/(2*pi*h)**2 for h in gaps}

def mode(nu,typ):
 if typ=="d" and abs(nu)>J:return F(0)
 if typ=="o":
  allow={h for h in gaps if h!=nu and abs(nu-h)<=J}
 else:
  allow={nu}
 mass=sum((w[h] for h in allow),F(0))
 base=8*mass
 prim=F(0)
 clean_amp=F(0)
 for amp,th,rh in raw_per_pair:
  if th is None:
   clean_amp+=amp
   continue
  imm=F(0)
  for q in powers:
   for sgn in (1,-1):
    zz=(nu*th+sgn*rh)%q
    imm+=sum((w[h] for h in range(-J+(zz+J)%q,J+1,q) if h in allow),F(0))
  prim+=amp*up(base+F(4*p,5)*imm)
 prim+=clean_amp*up(base)
 inv_prim=inv_amp*up(4*mass)
 req(nu!=0 and nu<=2*J and nu<p*p,"inverse nonzero valuation")
 inv_div=F(0) if nu%p else inv_amp*up(F(4*p,5)*mass)
 return kappa*up((prim+inv_prim)**2+inv_div**2)

# Accepted independent exact primitive/divided inverse signed cap for zero:
born=F("0.081166")
o={0:2*born};d={0:F(0)};b={0:born}
for nu in range(1,2*J+1):
 o[nu]=mode(nu,'o');d[nu]=mode(nu,'d');b[nu]=o[nu]/2+d[nu]
norm=lambda g:up(g[0]**2+2*sum(v*v for n,v in g.items() if n))
O,Dc,B=map(norm,(o,d,b))
A2=kappa*sig0;A=up(A2)
K=up(kappa*sigcap*sum(w.values()))
R=K*(F(2,3)*O+Dc)
req(K<F(".044003") and O<F("1.194") and Dc<F(".056"),"commutator modal RMS")
# Independently bounded cyclic V0,B0 exact mixed cubic.
cub=F(1,10**21)
cov=[]
for u,v,cr,ci in raw:
 for x,y,dr,di in raw:
  for h in (-1,1):
   if u*pow(lam,h,N)%N==x and v*pow(lam,-h,N)%N==y:
    cov.append(cr*dr+ci*di)
req(cov==[-28]*4 and F(sum(cr*cr+ci*ci for u,v,cr,ci in raw)+sum(cov),4000**2)==sig0,"signed zero-mode covariance")
req(4*p*p*F("1.151")**3*s**3*T<cub,"primitive zero-mode mixed bound")
req(4*F("1.151")**3*s**3*T*sum(F(1,k) for k in range(1,201))/pi<cub,"cubic scale")
MV=3
hi=up(2*sum(v*v for n,v in b.items() if n>MV))
hiK=up(2*sum((v/(2*pi*n))**2 for n,v in b.items() if n>MV))
base=(A2+b[0]**2+2*sum(b[j]**2 for j in range(1,MV+1))+2*cub)/2
err=hiK*(2*up(A2+B*B+2*cub)+hi)
dmodel=base+err+R
req(dmodel<F(".0664"),"static gauge total")
# Every model is open, but average seam error charged below.
Vnorm=up(kappa*sigcap*(2*J+1))
cutVo=up(F(J,T))*Vnorm
cutK=up(F(J,T))*K
cutB=up(F(2*J,T))*B
av_seam=K*cutVo+Vnorm*cutK+2*A*cutK+cutB
req(av_seam<F("1.15e-25"),"cut budget")
# M5 long-halo physical correction, uniform Hspace HS at each seam.
epsilon=F(".0091")
physlin=F(".006804")
beta=F(".021381")
req(base<beta,"short spectral trace only loss")
req(K<F(".044002529") and O<F("1.192788") and Dc<F(".055872") and B<F(".616381"),"outward modal caps in proof")
req(R<F(".037449") and err<F(".007438"),"outward gauge costs in proof")
loss=1-(1-beta)*(1-epsilon**2/2)+epsilon*up(beta*(2-beta))+physlin+av_seam+err+R
req(loss<F(".0751"),"physical first rare normalized real deficit")
print("K C_o C_d B R3",*(float(x) for x in (K,O,Dc,B,R)))
print("base, second gauge, model, opening mean",*(float(x) for x in (base,err,dmodel,av_seam)))
print("physical strict loss",float(loss))
