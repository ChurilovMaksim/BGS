from fractions import Fraction as Q
from math import isqrt
def need(x,tag):
    if not x: raise ArithmeticError(tag)
def up(x):
    x=Q(x); d=10**90
    return Q(isqrt(x.numerator*d*d//x.denominator)+1,d)
p=41; N=p**33; T=5*p**32; s=Q(N,10**80); k=13
a=Q(1151,1000); sig=Q(66037,160000); P=Q(154,1000); m4=383; m2=20
lower_pi=Q(314,100); upper_pi=Q(22,7)
rho4=Q(1289,5)*a**4*s**4*T*T
need(rho4<Q(1443,1000) and 265*rho4<m4 and m4<m2*m2,'all-rank fourth')
need(s*s*T*sig<P*P,'modal HS')
C=(k*(4+Q(8,3))*P*up(rho4)+5*k*k*rho4)/(2*lower_pi)**2
L=Q(5,2)*k*s*s*T
need(C<Q(3132,100) and L<Q(183515,100000),'static residual and signed coefficient')
def far(J):
    lead=k*s*s*T*(Q(26,10)*up(Q(1,J))+Q(16,10**6))
    a1=1060*18*k*T*a*s**3+10*k*P*m2/J+12*k*a*up(530)*up(6*sig)*(s*up(T))**3*up(Q(1,J))
    a2=k*(8*P*m2/J+Q(22*m4,J*J)+12*P*m2*122/T+Q(48*m4,T*J))
    a3=Q(2*k*k*m4,J)
    return lead,a1,a2,a3
need(up(530)<Q(2303,100),'ordinary pair nuclear/HS rank factor')
for J,cap in ((10**8,Q(11,1000)),(10**9,Q(3,1000)),(10**13,Q(41,10**6))):
    f=far(J);need(sum(f)<cap,'literal far')
    print(J,*map(float,f),float(sum(f)))
J=10**13
bridge=upper_pi*k*J*(J+1)*P/T
for R,cap in ((40000,Q(1,100)),(50000,Q(89,10000))):
    err=C/R+L*up(Q(1,R))+sum(far(J))+bridge
    need(err<cap,'combined full native two-level cutoff')
    print(R,float(err),float(C),float(L),float(bridge))

# Independent native coefficient, split alignment and kernel guards.
def rr(b):
    return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
rho=17
m=p
for _ in range(32):
    rho+=m*(((2-rho*rho)//m)*pow(2*rho,-1,p)%p);m*=p
lam=(3+2*rho)%N
need(rho*rho%N==2 and pow(lam,5,p)==1 and lam%p!=1 and pow(lam,5,p*p)!=1,'exact Cartan orders')
rail=[]
for l in (-1,0,1):
    for b in range(-9,10):
        if not l:
            c=2000*(abs(b)==7)+100*rr(b)-400*(b==0)
            d=5*(rr(b+1)-rr(b-1))
        else:
            c=-3*rr(b);d=-4*l*rr(b)
        if c or d:
            rail.append(((-l-rho*b)%N,((l-rho*b)*pow(-2*rho,-1,N))%N,c,d,l*l-2*b*b))
need(len(rail)==32 and all(u%p and v%p for u,v,_,_,_ in rail),'native rail units')
norms={z for _,_,_,_,z in rail}
need(len(norms)==len({z%p for z in norms}),'distinct native norms modulo p')
need(sum(up(c*c+d*d) for _,_,c,d,_ in rail)/4000<a,'native absolute sum')
need(Q(sum(c*c+d*d for _,_,c,d,_ in rail),4000**2)==Q(66033,160000),'native square norm')
inv_shifts=[]
for u,v,c,d,z in rail:
    for x,y,e,f,w in rail:
        if z%p!=w%p or not any((pow(lam,l,p)*u+x)%p==0 for l in range(5)):continue
        shifts=[i for i in (-1,0,1) if (pow(lam,i,N)*u+x)%N==0 and (pow(lam,-i,N)*v+y)%N==0]
        need(len(shifts)==1,'native exact inverse-centre matching')
        if shifts[0]:
            need(c*c+d*d==e*e+f*f==100,'small inverse offset coefficient')
            inv_shifts+=shifts
need(sorted(inv_shifts)==[-1,-1,1,1],'all four nonidentical inverse shifts')
from math import factorial
need(sum(Q(373,100)**i/factorial(i) for i in range(11))>41
     and sum(Q(164,100)**i/factorial(i) for i in range(7))>5
     and 32*Q(373,100)+Q(164,100)<122,'log T bound')
r2=4/lower_pi**2+Q(4*p,5)/lower_pi**2*sum(Q(1,1024)+Q(1,p**t) for t in range(1,17))
need(r2<Q(75,100)**2,'reciprocal regular kernel cap')
reg=4/(lower_pi**2)+Q(8*p,5)*sum((up(Q(1,1024)+Q(1,p**t))+122*up(Q(10**14,N)))**2/lower_pi**2 for t in range(1,17))
need(reg<1,'cotangent regular exact alias guard')
eps=(Q(2*10**13,6)+2*up(2*10**13))/T
need((8*(1+32*8))*(up(1/(2*lower_pi**2))+eps*up(10**13))**2<Q(103,10)**2,'reciprocal inverse kernel')
need(8*(1+32*8)/(2*lower_pi**2)<Q(103,10)**2 and Q(64,p-1)<Q(127,100)**2,'cotangent inverse kernel')
need((Q(75,100)*(a*a-sig)+Q(103,10)*sig)/2<Q(5,2),'reciprocal weighted cap')
need((a*a-sig+Q(103,10)*sig)/2<Q(26,10) and Q(127,100)/80000<Q(16,10**6),'cotangent weighted cap')
print('native 32 rails, exact inverse alias centers and both signed kernel guards passed')
