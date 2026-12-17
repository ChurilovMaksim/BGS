"""Exact rational enclosure for original intra-kick escape on five dark cycles."""
from fractions import Fraction as F
from collections import Counter
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from replay_native_41_dark_cycle_census import raw,cycle,P,root2

def ck(x):
    if not x: raise ArithmeticError('finite dark enclosure guard')

n=33; k=13; N=P**n; T=5*P**(n-1); m=k*T; R=P**22
eta=F(N,10**80)
L=3+2*root2(n)
ck(m%R==0 and R<=T)
ck(pow(L,T,N)==1 and pow(L,T//P,N)!=1 and pow(L,T//5,N)!=1)
def rr(b): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
def crci(l,b):
    if l==0:
        return (2000*(abs(b)==7)+100*rr(b)-400*(b==0),5*(rr(b+1)-rr(b-1)))
    return -3*rr(b),-4*l*rr(b)
c={ (l,b):crci(l,b) for l,b,_,_ in raw}
a=F(sum(abs(x)+abs(y) for x,y in c.values()),4000)
a2=F(sum(x*x+y*y for x,y in c.values()),4000**2)
ck(a==F(593,500) and a2==F(66033,160000))
ck(all(c[-l,-b]==(x,-y) for (l,b),(x,y) in c.items()))
labels=Counter((l+ll,b+bb) for l,b in c for ll,bb in c)
ck(labels.pop((0,0))==len(c))
for l,b in labels:
    ck(abs(l)<=2 and abs(b)<=18 and ((-l-17*b)%P!=0 or (l-17*b)%P!=0))
delta=eta*eta*a*a/2
x=eta*eta*a2/2; X=m*x
ck(0 < R*delta < F(1,2) and 0<X<F(1,2) and eta*a<1)
mass=F(sum(s for _,_,s in cycle),P**2)
ck(mass==F(21,1681))
# sqrt normalized dimensions add up to (1+4√5)/41<10/41.
ck(16*5<9*9)
error=F(10,P)*(m*eta*eta*a*a/(2*P**11)+2*m*R*delta*delta+m*eta**3*a**3/6)
# q^m to exp(-X) by |log(1−x)+x|≤x²/(1−x).
error+=mass*m*x*x/(1-x)
term=total=F(1)
for j in range(1,31):
    term=term*(-X)/j
    total+=term
tail=abs(term)*X/31
center=-F(1755967942662144258212,10**24)
radius=F(1,10**18)
ck(abs(mass*(total-1)-center)+mass*tail+error < radius)
print('dark cycle mass 21/1681; 32 native marks; noncentral A^2 label count',len(labels))
print('exact coefficient square mass 66033/160000; block length 41^22; literal N=41^33, m=13T')
print('signed phase-unwound normalized exit centered at -0.001755967942662144258212, complex radius <1e-18')

h=16
d=P**h
ck(d*d<=N and T%d==0)
unit=pow(L,T//d,N)
ck((unit-1)%(N//d)==0 and ((unit-1)//(N//d))%P)
ck(pow(L,5*P**(h-1),d)==1 and pow(L,5*P**(h-2),d)!=1)
sh=F(1+sum((P-1)*P**(h-2*j-1)//2 for j in range(1,(h-1)//2+1)),P**(h-1))
mh=(F(21)+40*(1-sh))/P**2
ck(mh==F(94120474207344984987591021,2614120267500775228203738281) and 25*mh<1)
center_h=-F(5060850918647585832625,10**24)
err_h=F(1,5)*(m*eta*eta*a*a/(2*P**11)+2*m*R*delta*delta+m*eta**3*a**3/6)+mh*m*x*x/(1-x)
ck(abs(mh*(total-1)-center_h)+mh*tail+err_h < F(1,10**18))
print('exact depth 16 mass:',str(mh))
print('depth-16 signed phase-unwound normalized exit centered at -0.005060850918647585832625, complex radius <1e-18')

internal=F(1431,1681)
center_i=-F(119656672664263258738176,10**24)
err_i=m*eta*eta*a*a/(2*P**11)+2*m*R*delta*delta+m*eta**3*a**3/6+internal*m*x*x/(1-x)
ck(abs(internal*(total-1)-center_i)+internal*tail+err_i < F(2,10**18))
print('internally dark cycles: signed deficit center -0.119656672664263258738176, complex radius <2e-18')
