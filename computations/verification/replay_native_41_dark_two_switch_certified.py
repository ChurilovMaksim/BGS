"""Exact rational disk for full selected dark-cycle two-switch trace and multi-switch lower guard."""
from fractions import Fraction as F
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from replay_native_41_dark_two_switch_leading import analytic,q
def ck(ans,label):
    if not ans:raise ArithmeticError(label)
p=q;n=33;N=p**n; T=5*p**(n-1); J=T//p; s=F(N,10**80)
a=F(593,500);a2=F(66033,160000);mass=F(1431,1681)
x=s*a
delta=x*x/2; b=delta/(1-x); c=x**3/(6*(1-x))
G=F(2*p**16,J)+sum((F(2*p**((32+g)//2),J*5*p**(g-1)) for g in range(1,32)),F(0))+F(1,J)
ck(G<F(363,10**27),'gain')
def exp_enclosure(y):
    ck(abs(y)<F(3,4),'Taylor range')
    t=S=F(1)
    for j in range(1,31):
        t=t*y/j
        S+=t
    tail=abs(t*y)/31/(1-abs(y)/32)
    return (S-tail,S+tail)
def bound(k):
    m=k*T;mu=k*p
    const=analytic(k)
    ck(const[1]==0 and const[0]==8396088240*k-8130090600,'exact Gaussian coefficients')
    prefactor=-m*s*s*F(const[0],2*p*p*4000**2)
    a0=x*x*(a2/(2*a*a))
    E_upper=exp_enclosure(m*b)[1]
    error=E_upper*(m*mu*(2*x*b+b*b)+m*m*mu*x*x*(c+delta*G))
    # Replace f0^(m-2) by exp(-(m-2)a0); |f0-q0|≤x³/6 and q0 is a contraction.
    error+=abs(prefactor)*(m*x**3/6+m*a0*a0/(1-a0))
    u,v=exp_enclosure(-(m-2)*a0)
    return (prefactor*v-error,prefactor*u+error, error)
Lo,Hi,E=bound(13)
mid=-F(1184764307688974874727259,10**24)
ck(Lo>mid-F(2,10**22) and Hi<mid+F(2,10**22),'selected two-switch disk')
# The coefficient is complex; the stored analytic and error bounds control modulus
# once the real center and midpoint uncertainty are handled by triangle inequality.
Rho=F(2,10**22)
prefactor=-13*T*s*s*F(analytic(13)[0],2*p*p*4000**2)
pk=(13*T-2)*s*s*a2/2
u,v=exp_enclosure(-pk)
ck(max(abs(prefactor*u-mid),abs(prefactor*v-mid))+E<Rho,'complex disk')
Lo16,Hi16,E16=bound(16)
y=16*T*s*s*a2/2
q_bound=16*T*s*s*a*a/(2*p**11)+2*16*T*p**22*delta**2+16*T*x**3/6
d0=s*s*a2/2
c0hi=mass*exp_enclosure(-y)[1]+q_bound+mass*16*T*d0*d0/(1-d0)
ck(-mass-c0hi-Hi16>F(2014,10000),'higher-switch strictly positive')
print('k=13: exact full selected two-switch center -1.184764307688974874727259, complex disk radius <2e-22')
print('k=16: normalized Re of at-least-three inter-cycle-switch sum >0.2014 within the dark union')
print('the full map trace is not estimated; switches must stay within the 287 dark-cycle union')
