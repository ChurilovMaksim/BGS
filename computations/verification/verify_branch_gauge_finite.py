#!/usr/bin/env python3
"""Finite constituent checks only; exact phase and oscillatory limit proof separate."""
import sympy as s
from itertools import product
from fractions import Fraction as F


def require(c, label):
    if not c:raise RuntimeError(label)


def add(*ps):
    out={}
    for p in ps:
        for k,v in p.items():out[k]=out.get(k,0)+v
    return {k:s.expand(v) for k,v in out.items() if s.expand(v)!=0}

def mul(p,q):
    out={}
    for (n,b),v in p.items():
        for (m,c),w in q.items():out[(n+m,b+c)]=out.get((n+m,b+c),0)+v*w
    return add(out)

def scale(p,a):return {k:a*v for k,v in p.items()}
one={(0,0):s.Integer(1)}
def cos(n):return {(n,0):s.Rational(1,2),(-n,0):s.Rational(1,2)}
def sin(n):return {(n,0):-s.I/2,(-n,0):s.I/2}
r=mul(add(one,scale(cos(7),-1)),add(one,cos(1)))
A=add(cos(7),scale(r,s.Rational(1,10)),scale(mul(r,sin(1)),s.Rational(1,100)),scale(one,-s.Rational(1,10)))
B=scale({(n,b):(-1 if n%2 else 1)*v for (n,b),v in r.items()},s.Rational(1,100))
alpha=s.Rational(-3,5)+s.I*s.Rational(4,5)
g=add(A,mul(B,{(0,1):s.conjugate(alpha)/2,(0,-1):alpha/2}))
require(g[(8,1)]==-s.conjugate(alpha)/800,'extreme p-mode')
require(g[(9,0)]!=0 and (9,1) not in g and (9,-1) not in g,'loop first witnesses')
require(max(abs(n)+abs(b) for n,b in g)<=10,'support derivative bounds')
# Taylor recursion G_t=g(X,theta+G_X)/(2pi), degree 2.
G1=scale(g,1/(2*s.pi))
g_p={k:2*s.pi*s.I*k[1]*v for k,v in g.items()}
D_G1={k:2*s.pi*s.I*(s.Rational(k[0])-s.Rational(3,4)*k[1])*v for k,v in G1.items()}
G2=scale(mul(g_p,D_G1),1/(4*s.pi))
require(s.simplify(G2[(16,2)]-(-29*s.pi**2)*(g[(8,1)]/(2*s.pi))**2/2)==0,'positive extreme d2')
require(s.simplify(G2[(16,-2)]-(35*s.pi**2)*(g[(8,-1)]/(2*s.pi))**2/2)==0,'negative extreme loop d2')
require(all(n<=16 for (n,b) in G2 if b==0),'loop even offdiag order2 absent')
# Extreme support for d=1..4 by Minkowski convolution.
S={(0,0)}
for d in range(1,5):
    S={(u+n,v+b) for u,v in S for n,b in g}
    require(max(n for n,b in S if b==d)==8*d,'unique extreme frequency')
    require(not any(b==29*d for n,b in S),'swapped frequency absent')
# Check the one-monomial HJ/Lambert coefficients through order four.
u, aa, KK=s.symbols("u aa KK")
HH=sum((-d)**(d-1)*KK**(d-1)*aa**d*u**d/(d*s.factorial(d)) for d in range(1,5))
require(s.series(s.diff(HH,u)-aa*s.exp(-KK*u*s.diff(HH,u)),u,0,4).removeO().expand()==0,"Lambert HJ order four")
# Uniform Cauchy remainder elementary positive inequalities.
for d in [1,2,4]:
    a=F(1,6400); K=F(261)
    lower=F(d**(d-1),d*__import__('math').factorial(d))*K**(d-1)*a**d
    remainder=F(100)*F(1,10**12)*F(1,10**80)*F(10**12)**(d+1)/ (1-F(1,10**68))
    require(lower>F(1,10**10) and remainder<F(1,10**29),'literal margin')
# exact binary partition disjoint indicator, small labels.
ct=0
for x,y in product([(0,1),(0,2),(1,3)],repeat=2):
    v=F(sum(all(c[i]==1 for i in x) and all(c[j]==0 for j in y) for c in product([0,1],repeat=4)),16)*16
    require(v==int(set(x).isdisjoint(y)),'color identity');ct+=1
print(f'PASS exact symbol/Fourier, d2 HJ and loop residues, extremal support d=1..4, Lambert HJ through order four, literal Cauchy margins d=1,2,4, {ct} binary disjointness cases. Finite algebra only.')
