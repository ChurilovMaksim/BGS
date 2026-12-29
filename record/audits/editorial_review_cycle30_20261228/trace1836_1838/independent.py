#!/usr/bin/env python3
"""Independent exact controls for TRACE1836--1838.
No native-tower simulation. Every arithmetic test fails closed under -O.
All transcendental diagnostic enclosures use outward rational interval operations.
"""
from fractions import Fraction as F
from collections import Counter
from math import isqrt,ceil,gcd
from itertools import product
import json
C=Counter()
def req(ok,label):
    if not ok: raise ArithmeticError(label)
    C[label]+=1

# Rational interval endpoints on fixed grid, outward rounding after each operation.
Q=10**36
def down(x):return F((F(x)*Q).__floor__(),Q)
def up(x):return F((F(x)*Q).__ceil__(),Q)
class I:
    def __init__(self,a,b=None):self.a=down(a);self.b=up(a if b is None else b)
    def __add__(self,v):
        v=box(v);return I(self.a+v.a,self.b+v.b)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,v):return self+-box(v)
    def __rsub__(self,v):return box(v)+-self
    def __mul__(self,v):
        v=box(v);w=[a*b for a in (self.a,self.b) for b in (v.a,v.b)];return I(min(w),max(w))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=box(v)
        if v.a<=0<=v.b:raise ArithmeticError('interval zero divisor')
        return self*I(1/v.b,1/v.a)
    def __rtruediv__(self,v):return box(v)/self
    def __pow__(self,p):
        if p<0:return 1/(self**(-p))
        if p==0:return I(1)
        if p==1:return self
        h=self**(p//2)
        return h*h*(self if p%2 else 1)
    def sqrt(self):
        if self.a<0:raise ArithmeticError('negative sqrt interval')
        lo=F(isqrt((self.a.numerator*Q*Q)//self.a.denominator),Q)
        hi=F(isqrt((self.b.numerator*Q*Q)//self.b.denominator),Q)
        if hi*hi<self.b:hi+=F(1,Q)
        return I(lo,hi)
    def __repr__(self):return f'I({float(self.a):.14g},{float(self.b):.14g})'
def box(x):return x if isinstance(x,I) else I(x)
def absmax(x):return max(abs(x.a),abs(x.b))
def enclosing(a,b):return I(min(a.a,b.a),max(a.b,b.b))
def atan_small(x):
    # interval may be signed; bound remainder by absolute series tail.
    if absmax(x)>F(1,2):raise ArithmeticError('atan series domain')
    ss=I(0);term=x
    for j in range(66):
        ss=ss+term/(2*j+1);term=-term*x*x
    err=absmax(term)/133
    return ss+I(-err,err)
PI=16*atan_small(I(F(1,5)))-4*atan_small(I(F(1,239)))
def atan_point(q):
    if q<0:return -atan_point(-q)
    if q>1:return PI/2-atan_point(1/q)
    if q>F(1,2):return PI/4+atan_small(I((q-1)/(q+1)))
    return atan_small(I(q))
def atan(x):
    x=box(x);return I(atan_point(x.a).a,atan_point(x.b).b)
def atan2(y,x):
    if y.a<=0:raise ArithmeticError('atan2 y must be positive')
    if x.a>0:return atan(y/x)
    if x.b<0:return PI-atan(y/(-x))
    # crossing x=0: identity continuous on y>0.
    return PI/2-atan(x/y)
def atanh_small(q):
    if not 0<=q<=F(1,3):raise ArithmeticError('atanh series domain')
    x=I(q);ss=I(0);term=x
    for j in range(66):
        ss=ss+term/(2*j+1);term=term*x*x
    err=term.b/(133*(1-q*q))
    return ss+I(0,err)
LOG2=2*atanh_small(F(1,3))
def log_point(q):
    if q<=0:raise ArithmeticError('log domain')
    k=0
    while q<1:q*=2;k-=1
    while q>=2:q/=2;k+=1
    return k*LOG2+2*atanh_small((q-1)/(q+1))
def atanh_point(q):
    if not -1<q<1:raise ArithmeticError('atanh domain')
    return log_point((1+q)/(1-q))/2
def atanh(x):
    x=box(x);return I(atanh_point(x.a).a,atanh_point(x.b).b)
def exp_point(x):
    if x<0:return 1/exp_point(-x)
    if x>F(1,8):raise ArithmeticError('exp range')
    s=I(1);term=I(1)
    for k in range(1,41):
        term=term*x/k;s=s+term
    err=term.b*x/41/(1-x/42)
    return s+I(0,err)

# Independent exact finite inertia: rational congruence with an explicit
# 2x2 pivot when the scalar pivot is zero (rather than discarding sign zeros).
def jacobi_inertia(m,r,y):
    if m==0:return 0,0,0
    a=[1+r*r-y]*(m-1)+[r*r-y]
    p=n=z=0;j=0
    while j<m:
        v=a[j]
        if v>0:p+=1
        elif v<0:n+=1
        elif j==m-1:z+=1;j+=1;continue
        else:
            # block [[0,-r],[-r,a[j+1]]] det=-r^2<0;
            # inverse lower-right entry zero, so next Schur update is zero.
            p+=1;n+=1;j+=2;continue
        if j+1<m:a[j+1]-=r*r/v
        j+=1
    return p,n,z

def clock(r,x):
    r=box(r);x=box(x)
    dd=x*x-(1-r)*(1-r)
    c=(1+r*r-x*x)/(2*r)
    z=(1-r*r+x*x)/2
    if dd.a>0:
        t=2*atan(((1-c)/(1+c)).sqrt())
        y=r*((1-c)*(1+c)).sqrt()
        return atan2(y,z)/t,'oscillatory'
    if dd.b<0 and r.b<1:
        t=2*atanh(((c-1)/(c+1)).sqrt())
        y=r*((c-1)*(c+1)).sqrt()
        return atanh(y/z)/t,'evanescent'
    raise ArithmeticError('unresolved branch (exact critical treated separately)')

def critical_clock(r):return r/(1-r)
# Exact clock crossing, including rational critical equality. Proposed integer
# is interval-certified, then independently verified by the exact inertia.
for r in [F(1,5),F(1,3),F(4,5),F(19,20),F(99,100),F(1),F(101,100),F(6,5),F(3,2),F(2),F(4)]:
    xs=[F(1,11),F(1,19),F(1,43),F(1,127)] if r<=1 else [r-1+F(1,j) for j in (20,43,127,200)]
    if r<1:xs.append(1-r)
    for x in xs:
        if r<1 and x==1-r:
            t=critical_clock(r);n=ceil(t);branch='critical'
        else:
            t,branch=clock(r,x)
            req(ceil(t.a)==ceil(t.b),'directed clock integer resolved')
            n=ceil(t.a)
        p,neg,z=jacobi_inertia(n,r,x*x)
        req(neg+z>=1,'inclusive first-hit inertia '+branch)
        if n>1:req(jacobi_inertia(n-1,r,x*x)==(n-1,0,0),'last excluded inertia '+branch)
        if branch=='critical' and t.denominator==1:req((neg,z)==(0,1),'exact critical equality atom')
# Complete rational critical atoms including high lengths: independent explicit
# eigenvectors, direct energy calculation, and congruence inertia.
for m in range(1,65):
    r=F(m,m+1);s=F(1,m+1);u=[F(j+1,m) for j in range(m)]
    B=sum(v*v for v in u);E=sum((a-r*b)**2 for a,b in zip([F(0)]+u[:-1],u))
    req(E==s*s*B,'critical direct vector energy')
    req(jacobi_inertia(m,r,s*s)==(m-1,0,1),'critical exact weak atom')
    if m>1:req(jacobi_inertia(m-1,r,s*s)==(m-1,0,0),'critical previous block excluded')

# Rigorous finite double-scaling interval diagnostics for all four branches.
def limiting(a,b):
    if a==0:return PI/(2*b)
    if a==b:return I(1/a)
    if b>abs(a):
        y=I(b*b-a*a).sqrt();return atan2(y,I(a))/y
    if 0<b<a:
        y=I(a*a-b*b).sqrt();return atanh(y/a)/y
    raise ArithmeticError('no-clock floor')
mx=F(0)
for a,b in [(F(0),F(2)),(F(1),F(3)),(F(3),F(1)),(F(2),F(2)),(F(1,2),F(1,2)),(F(-1),F(2)),(F(-3),F(4))]:
    for L in (128,511,2049,8192):
        r=exp_point(-a/L);x=F(b,L)
        t,branch=clock(r,x);delta=t-L*limiting(a,b)
        req(absmax(delta)<8,'certified bounded Robin residual '+('exterior' if a<0 else branch))
        mx=max(mx,absmax(delta))
for r,b in [(F(6,5),F(2)),(F(3,2),F(4)),(F(2),F(1)),(F(4),F(2))]:
    for L in (128,511,2049,8192):
        x=r-1+b/L**2;t,branch=clock(r,x)
        delta=t-L*PI*(I(r/(2*(r-1)*b)).sqrt())
        req(absmax(delta)<9,'certified bounded fixed exterior residual')
        mx=max(mx,absmax(delta))
for a in (F(-1),F(-2),F(-4)):
    for L in (64,128,1000,8192):
        r=exp_point(-a/L);req(r.a-1>-a/L,'strict moving exterior floor')

# Finite weighted occupied-cell coloring with *multiple* grid starts per cell.
# Translation model checks combinatorial and exit-witness mechanism, not the
# native bound on physical near-periodic tuples.
def tor(x,n):return min(x%n,(-x)%n)
for n in (48,72,96):
  for w in (2,3,4):
    if n%w:continue
    for step in (3*w+1,4*w+1,5*w-1):
      if gcd(step,n)!=1:continue
      for T in (2,3,4):
        for M in (2,3):
          cells={i:[] for i in range(n//w)}
          inner=n//3;outer=inner+2*w
          starts={x:next((q for q in range(T+1,T+M+1) if tor(x+q*step,n)>=outer),None)
                  for x in range(n) if all(tor(x+j*step,n)<=inner for j in range(T+1))}
          starts={x:q for x,q in starts.items() if q is not None}
          if not starts:continue
          for x in starts:cells[x//w].append(x)
          occ=set(c for c,xs in cells.items() if xs)
          sites=lambda c:range(c*w,(c+1)*w)
          # Full-cell graph, not one occupied center per cube.
          adj=lambda a,b:any(tor(x+m*step-y,n)<=2*w for x in sites(a) for y in sites(b) for m in range(1,M))
          occ={a for a in occ if not adj(a,a)}
          if not occ:continue
          neigh={a:{b for b in occ if a!=b and (adj(a,b) or adj(b,a))} for a in occ}
          req(max(map(len,neigh.values()))<=2*(M-1)*8,'bounded full-cell undirected degree')
          assigned={}
          for a in sorted(occ):
            used={assigned[b] for b in neigh[a] if b in assigned}
            assigned[a]=next(j for j in range(1+max(map(len,neigh.values()))) if j not in used)
          mass={col:sum(len(cells[c]) for c in occ if assigned[c]==col) for col in set(assigned.values())}
          color=max(mass,key=mass.get);keep=[x for c in occ if assigned[c]==color for x in cells[c]]
          req(len(keep)*len(mass)>=sum(mass.values()),'weighted selected color mass')
          if any(len(cells[c])>1 for c in occ):req(True,'multiple starts in a cell')
          for x,y in product(keep,repeat=2):
            for m in range(1,T+2):
              if m>=M:req(0<=starts[x]-m<=T and tor(x+starts[x]*step,n)>=outer and tor(y+(starts[x]-m)*step,n)<=inner,'long lag actual exit witness')
              req(tor(x+m*step-y,n)>=w,'pairwise full-set separation')
# Counterexample to largest-number-of-cubes choice.
weights=[(1,1,1),(24,)]
req(len(weights[0])>len(weights[1]) and sum(weights[0])<sum(weights[1]),'unweighted color negative')

# Exact exterior floor identity for real/complex phase and nonnormal examples.
# Use rational complex represented as pair; evaluate norm/error exactly.
def ca(a,b):return a[0]+b[0],a[1]+b[1]
def cs(a,b):return a[0]-b[0],a[1]-b[1]
def cm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cv(r,a):return r*a[0],r*a[1]
def norm(v):return sum(a*a+b*b for a,b in v)
for z in [(F(1),F(0)),(F(-1),F(0)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]:
    for r in (F(101,100),F(4,3),F(3),F(9)):
      for mode in ('reducing','strict','nonnormal'):
        for seed in range(4):
          v=[(F(1+seed,7),F(2,7)),(F(0),F(0)) if mode=='reducing' else (F(2,3),F(seed,3))]
          if mode=='reducing':Dv=[cm(z,v[0]),cv(F(1,2),v[1])]
          elif mode=='strict':Dv=[cv(F(4,5),cm(z,v[0])),cv(F(2,3),v[1])]
          else:Dv=[(F(0),F(0)),cv(F(3,5),v[0])]
          a=norm([cs(x,cv(r,cm(z,y))) for x,y in zip(Dv,v)])-(r-1)**2*norm(v)
          gap=r*norm([cs(x,cm(z,y)) for x,y in zip(Dv,v)])+(r-1)*(norm(v)-norm(Dv))
          req(a==gap and a>=0,'exact exterior squared-floor identity')
          req((a==0)==(mode=='reducing'),'floor reducing-mode equality vs strict negative')

print(json.dumps({'arithmetic':'exact Fraction, integer congruence inertia and directed rational transcendental enclosures',
                  'counts':dict(C),'total':sum(C.values()),'max_enclosed_finite_clock_residual':str(float(mx)),
                  'native_tower_simulated':False},sort_keys=True))
