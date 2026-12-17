"""Exact rational guard for full selected 3-switch sum and 4+ compensation."""
from fractions import Fraction as F
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from replay_native_41_dark_three_switch_undressed import p,k,m,mu,s,x,simple,tangent
    from replay_native_41_dark_two_switch_certified import exp_enclosure, bound, mass, a2
ck=lambda yes,label: None if yes else (_ for _ in ()).throw(ArithmeticError(label))
H0=m//mu
G=F(2*p**16,H0)+sum((F(2*p**((32+g)//2),H0*5*p**(g-1)) for g in range(1,32)),F(0))+F(1,H0)
b2=x*x/2; b=b2/(1-x); c=x**3/(6*(1-x))
K=50000
E=exp_enclosure(m*b)[1]
# At least two high-degree switches, one high switch, additional high dwell,
# or one distinguished quadratic noncentral dwell respectively.
err=E*(m*m*mu*(3*x*b*b+b**3) + m*m*mu*G*(3*x*x*b)
       + m**3*mu*G*x**3*c + m*m*mu**2*K*x**3*b2)
V=err+simple+tangent
ck(V<F(1,10**16),'full selected three-switch numerical majorant')
_,Hi2,_=bound(k)
y=m*s*s*a2/2; a0=s*s*a2/2
R=p**22
e0=m*x*x/(2*p**11)+2*m*R*b2**2+m*x**3/6+mass*m*a0*a0/(1-a0)
Hi0=mass*exp_enclosure(-y)[1]+e0
ck(-mass-Hi0-Hi2-V>F(2014,10000),'higher compensation')
from decimal import Decimal as DD, localcontext
with localcontext() as ctx:
    ctx.prec=15
    lower=-mass-Hi0-Hi2-V
    print('full selected 3-switch absolute bound',DD(V.numerator)/DD(V.denominator))
    print('literal n33,k16 4-or-more switch signed real lower >0.2014; exact guard centered above',DD(lower.numerator)/DD(lower.denominator))
