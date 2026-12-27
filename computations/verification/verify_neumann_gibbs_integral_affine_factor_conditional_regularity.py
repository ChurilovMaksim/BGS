#!/usr/bin/env python3
"""Finite exact Q(sqrt(2)) and cyclic-group checks; not a Gibbs proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import sys
from fractions import Fraction as F
from dataclasses import dataclass
from itertools import product

@dataclass(frozen=True)
class Q:
    a:F=F(0); b:F=F(0)
    def __post_init__(self):
        object.__setattr__(self,"a",F(self.a)); object.__setattr__(self,"b",F(self.b))
    def __add__(self,o):
        o=q(o); return Q(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return Q(-self.a,-self.b)
    def __sub__(self,o):return self+-q(o)
    def __rsub__(self,o):return q(o)+-self
    def __mul__(self,o):
        o=q(o);return Q(self.a*o.a+2*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def conj(self):return Q(self.a,-self.b)
    def sign(self):
        a,b=self.a,self.b
        if a>=0 and b>=0:return int(a>0 or b>0)
        if a<=0 and b<=0:return -int(a<0 or b<0)
        z=a*a-2*b*b if a>0 else 2*b*b-a*a
        return (z>0)-(z<0)
    def __lt__(self,o):return (self-q(o)).sign()<0
    def __le__(self,o):return (self-q(o)).sign()<=0
    def __abs__(self):return -self if self.sign()<0 else self

def q(x):return x if isinstance(x,Q) else Q(x)
def floorq(x):
    x=q(x)
    h=int(x.a+x.b*F(14142135623731,10**13)) # only initial guess
    while q(h)>x:h-=1
    while q(h+1)<=x:h+=1
    assert q(h)<=x<q(h+1)
    return h
def roundq(x):return floorq(q(x)+F(1,2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def mm(A,B):return tuple(mv(tuple(zip(*B)),row) for row in A)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def scale(t,x):return tuple(t*a for a in x)
def vnorm(x):return max(map(abs,x))
def powm(A,n):
    R=((1,0),(0,1))
    for _ in range(n):R=mm(R,A)
    return R
def powq(a,n):
    z=q(1)
    for _ in range(n):z=z*a
    return z
def rank(A):
    a=[list(map(F,row)) for row in A]
    if not a:return 0
    r=0
    for j in range(len(a[0])):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r]
        t=a[r][j];a[r]=[v/t for v in a[r]]
        for i in range(len(a)):
            if i!=r:
                t=a[i][j];a[i]=[x-t*y for x,y in zip(a[i],a[r])]
        r+=1
    return r
L=((3,-4),(-2,3)); Li=((3,4),(2,3))
Ps=((Q(F(1,2)),Q(0,F(1,2))),(Q(0,F(1,4)),Q(F(1,2))))
Pu=tuple(tuple(a.conj() for a in row) for row in Ps)
la=Q(3,2); lai=la.conj()
assert la*lai==q(1)
assert mm(L,Li)==((1,0),(0,1))
assert mm(Ps,Ps)==Ps and mm(Pu,Pu)==Pu
assert all(x==q(0) for row in mm(Ps,Pu) for x in row)
assert mm(L,Ps)==tuple(tuple(lai*x for x in row) for row in Ps)
assert mm(L,Pu)==tuple(tuple(la*x for x in row) for row in Pu)
n_norm=0
for m in product(range(-25,26),repeat=2):
    if m==(0,0):continue
    z=mv(Ps,m); a=sub(z,tuple(map(roundq,z)))
    assert any(v!=q(0) for v in a)
    for alpha in a:
        if alpha==q(0):continue
        aa=4*alpha
        assert aa.a.denominator==aa.b.denominator==1
        norm=aa*aa.conj()
        assert norm.b==0 and norm.a.denominator==1 and abs(norm.a)>=1
        n_norm+=1
n_net=0
for den in (3,5,7,9,13):
    grid=[F(i,den) for i in range(-(den//2),den//2+1)]
    for x in product(grid,repeat=2):
        sx=mv(Ps,x);ux=mv(Pu,x)
        for n in range(10):
            Ln,Lni=powm(L,n),powm(Li,n)
            sn=mv(Lni,sx);un=neg(mv(Ln,ux))
            a_s,a_u=tuple(map(roundq,sn)),tuple(map(roundq,un))
            e_s,e_u=sub(a_s,sn),sub(a_u,un)
            assert vnorm(e_s)<=F(1,2) and vnorm(e_u)<=F(1,2)
            ms,mu=mv(Ln,a_s),mv(Lni,a_u); m=add(ms,mu)
            assert mv(Ps,ms)==scale(powq(lai,n),mv(Ps,a_s))
            assert mv(Pu,mu)==scale(powq(lai,n),mv(Pu,a_u))
            err=sub(sub(mv(Ps,ms),mv(Pu,mu)),x)
            expected=scale(powq(lai,n),sub(mv(Ps,e_s),mv(Pu,e_u)))
            assert err==expected
            assert vnorm(err)<=F(5,4)*powq(lai,n)
            assert q(vnorm(m))<=4*powq(la,n)
            # actual z_m differs from represented stable/unstable sum by integer m_u.
            assert sub(mv(Ps,m),sub(mv(Ps,ms),mv(Pu,mu)))==tuple(map(q,mu))
            n_net+=1
# Exact integral A,V,B examples with active support, dependent factors,
# disconnected constraints and rank-d projected images.
cases=[
    (((2,2),),((1,),(-1,)),((1,0),(0,1)),2),
    (((1,1,1),(0,2,2)),((0,),(1,),(-1,)),((0,1,0),(1,0,0)),2),
    (((1,1,1,1),),((1,0),(-1,0),(0,1),(0,-1)),((1,0,1,0),(1,0,0,0)),4),
    (((1,1,0),(2,2,0)),((0,),(0,),(1,)),((0,0,1),),1),
]
n_rank=0
for A,V,B,active in cases:
    C=mm(B,V);d=len(V[0])
    assert rank(C)==d==rank(A+B)-rank(A)
    assert all(x==0 for row in mm(A,V) for x in row)
    assert sum(any(row) for row in V)==active
    for mt in product(tuple(product(range(-1,2),repeat=2)),repeat=d):
        n_tuple=tuple(tuple(sum(V[i][j]*mt[j][coord] for j in range(d)) for coord in range(2)) for i in range(len(V)))
        z=tuple(mv(Ps,m) for m in n_tuple)
        for row in A:
            assert all(sum(a*zz[coord] for a,zz in zip(row,z))==q(0) for coord in range(2))
        for rowC,rowB in zip(C,B):
            assert mv(Ps,tuple(sum(rowC[j]*mt[j][coord] for j in range(d)) for coord in range(2)))==tuple(sum(a*zz[coord] for a,zz in zip(rowB,z)) for coord in range(2))
        n_rank+=1
# On finite cyclic groups, nonprimitive A=(2,2) has two different fibre
# components. Vertical V=(1,-1) preserves both, B=I sees both but B=(1,0)
# sees only one image component. Artificial weights deliberately assign zero
# mass to one component, proving finite model must retain the mass factor.
n_mass=0
for mod in (4,6,8,10,12):
    pts=tuple((a,b) for a,b in product(range(mod),repeat=2) if 2*(a+b)%mod==0)
    D={(m,-m%mod) for m in range(mod)}
    D0={(a,b) for a,b in pts if (a+b)%mod==0}
    D1=set(pts)-D0
    assert D==D0 and len(D0)==len(D1)==mod
    assert {a for a,b in D0}=={a for a,b in D1}==set(range(mod))
    assert {(a+b)%mod for a,b in D0}=={0}
    assert {(a+b)%mod for a,b in D1}=={mod//2}
    weights={p:(1+p[0]%3 if p in D0 else 0) for p in pts}
    Z=sum(weights.values());mass={p:F(v,Z) for p,v in weights.items()}
    for p,m in product(pts,range(mod)):
        z=((p[0]+m)%mod,(p[1]-m)%mod)
        assert z in pts and (z in D0)==(p in D0)
        assert F(1,3)*mass[p]<=mass[z]<=3*mass[p]
        n_mass+=1
    # Cover each coset by singleton translates, exact lower mass budget;
    # all mod translates of a singleton are disjoint, exact upper budget.
    for p in pts:
        image={((p[0]+m)%mod,(p[1]-m)%mod) for m in range(mod)}
        csum=sum(mass[z] for z in image)
        assert csum==(1 if p in D0 else 0)
        assert csum<=3*mod*mass[p]
        assert mass[p]<=F(3,mod)
        n_mass+=1
print("PASS exact quadratic norms",n_norm,"net constructions",n_net,
      "projected-rank vertical tuples",n_rank,"finite component budget",n_mass)
