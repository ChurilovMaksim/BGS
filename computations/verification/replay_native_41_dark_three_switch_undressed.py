"""Numerically guarded geometric cancellation for the undressed three-switch n33 sector."""
from fractions import Fraction as F
from collections import Counter
from math import gcd
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from replay_native_41_dark_two_switch_leading import raw, coeff, q, G, root2
def ck(ans,label):
    if not ans:raise ArithmeticError(label)
p=q;n=33;N=p**n; T=5*p**(n-1); k=16; m=k*T;mu=k*p;s=F(N,10**80)
L=p**16
rho=root2(17)
lam=(3+2*rho)%(p*L)
z=pow(lam,5,p*L)
ck(z%p==1,'log branch')
c=(z-1)//p
eta=sum((-1)**(j+1)*pow(p,j-1,L)*pow(c,j,L)*pow(j,-1,L) for j in range(1,17))%L
uv=(-rho*pow(2,-1,L))%L
def norm(w): return w[0]*w[0]-2*w[1]*w[1]
def val(t):
    if t==0:raise ValueError
    e=0
    while t%p==0:t//=p;e+=1
    return e
stat=Counter();worst=L; degenerates=[]
for A in raw:
    for B in raw:
        for C in raw:
            a,b,c=map(norm,(A,B,C))
            D=(a+b-c)**2-4*a*b
            if D:
                stat[val(D)]+=1
            else:
                ck(A[0]==B[0]==C[0]==0,('nonvertical degenerate',A,B,C))
                b1,b2,b3=(w[1] for w in (A,B,C))
                if b1+b2+b3:continue
                step=abs(b3)//gcd(abs(b2),abs(b3))
                slope=(-b1*b2*step*uv*eta)%L
                dist=min(slope,L-slope)
                ck(dist>0,'nonzero geometric slope')
                worst=min(worst,dist)
                degenerates.append((b1,b2,b3))
amax=F(593,500); x=s*amax
simple=F(m,3)*x**3*2*p**(max(stat)//2)*mu**2
tangent=F(m,3)*x**3*19*p*mu**2*F(L,2*worst)
ck(worst*10000>L,('exact gap fraction',worst))
ck(simple+tangent<F(1,10**14),'small undressed coefficient')
print('literal n33,k16 raw ordered triples valuation counts:',dict(sorted(stat.items())))
print('compatible exact tangent triples',len(degenerates),'cycle phase slope min distance / p^16:',worst,'/',L)
print('absolute undressed 3-switch coefficient below 1e-14 (all dark cycles, bare dwell)')
from decimal import Decimal as DD, localcontext
with localcontext() as ctx:
    ctx.prec=10
    print('simple bound',DD(simple.numerator)/DD(simple.denominator),'tangent bound',DD(tangent.numerator)/DD(tangent.denominator))
