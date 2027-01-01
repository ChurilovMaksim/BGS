#!/usr/bin/env python3
"""Finite controls for localized anti-root rounding and weighted four-phase/block algebra.
Not a proof of native pressure contraction or asymptotic Half.
"""
if not __debug__:
    raise SystemExit('fail closed: run without -O/-OO')
import math, json, cmath, random
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from pathlib import Path
R=random.Random(6982651)
S=((3,4),(2,3)); Si=((3,-4),(-2,3)); I=((1,0),(0,1))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powm(A,h):
    B=I
    while h:
        if h&1:B=mul(B,A)
        A=mul(A,A); h//=2
    return B
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
def inv(A):
    d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return ((F(A[1][1],d),F(-A[0][1],d)),(F(-A[1][0],d),F(A[0][0],d)))
def dist(x):return max(float(abs(a-round(a))) for a in x)
def modint(x):return all(a.denominator==1 for a in x)
def convergent(Q):
    # omega=1/sqrt(2)=[0;1,2,2,...]
    p0,p1,q0,q1=1,0,0,1
    p2,q2=1,1
    while q2<=Q:
        p0,p1=p1,p2;q0,q1=q1,q2
        p2,q2=2*p1+p0,2*q1+q0
    return p1,q1

def anti(h,d):
    P=powm(S,h)
    return mv(inv(tuple(tuple(P[i][j]+I[i][j] for j in range(2)) for i in range(2))),d)

def integer_approx(Q,x,stable):
    with localcontext() as C:
        C.prec=100; sq=D(2).sqrt(); omega=1/sq
        # P_s d first component = (d1-sqrt(2)*d2)/2; -P_u d =(-d1-sqrt(2)d2)/2
        target=2*x*omega
        ast=1 if stable else -1
        p,q=convergent(Q)
        # ast*j*omega-target approximately integer; stable d2=nearest, unstable use d2 also nearest.
        j=(ast*pow(p,-1,q)*int(round(q*target)))%q
        d2=int(round(ast*D(j)*omega-target))
        d=(j,d2)
        proj=(D(j)-sq*d2)/2 if stable else (-D(j)-sq*d2)/2
        return d,abs(proj-x)

geo=0; max_proj=0.; max_tail=0.
for h in (33,61,111,203):
  for Q in (100,10000,1000000,100000000):
    with localcontext() as C:
      C.prec=100; sq=D(2).sqrt(); lam=3+2*sq
      for _ in range(20):
        x=D(R.randrange(-1000000,1000001))/1000000
        for stable in (True,False):
          d,err=integer_approx(Q,x,stable)
          assert max(abs(a) for a in d)<=3*Q
          max_proj=max(max_proj,float(err*Q))
          assert err*Q<5
          y=anti(h,d); P=powm(S,h)
          assert modint(tuple(a+b for a,b in zip(mv(P,y),y)))
          for t in (0,1,2,3,7,h//2,-1,-3,-7,-h//2,h-1):
            v=mv(powm(S,t) if t>=0 else powm(Si,-t),y)
            n=min(t%h,(-t)%h)
            bd=min(1.,float(D(Q)/(lam**n)))
            ratio=dist(v)/bd
            max_tail=max(max_tail,ratio)
            assert ratio<10
            geo+=1

# Weighted four-phase inequality (5): adversarial log weight ratio and angles.
count4=0; min_slack=1.
for _ in range(10000):
    K=math.exp(R.uniform(0,20))
    # also nearly equal phases, nontrivial singular tiny variance.
    spread=10**R.uniform(-6,1)
    f=[cmath.exp(1j*spread*R.uniform(-1,1)) for i in range(4)]
    a=[math.exp(R.uniform(-math.log(K),math.log(K))) for i in range(4)]
    m=sum(a); z=sum(w*u for w,u in zip(a,f)); M=f[0]*f[3]*(f[1]*f[2]).conjugate()
    sl=1-abs(z)/m-abs(M-1)**2/(32*K*K); min_slack=min(min_slack,sl)
    assert sl>=-5e-16
    count4+=1

# Exact anti-root subgroup Haar identity, weighted local four-corner + product bounds
# on a finite cyclic commutative test with genuinely localized two disjoint factors.
# Group is Z/5 x Z/7 with nonuniform complex amplitude (not native).
labels=[(i,j) for i in range(5) for j in range(7)]
def av(xs):return sum(xs)/len(xs)
block=0; max_exact=0.
for _ in range(1000):
    b1=[cmath.exp(R.uniform(-1,1)+1j*R.uniform(-math.pi,math.pi)) for i in range(5)]
    b2=[cmath.exp(R.uniform(-1,1)+1j*R.uniform(-math.pi,math.pi)) for i in range(7)]
    B=lambda i,j:b1[i%5]*b2[j%7]
    # Uniform shifts in each factor preserve exact Haar. Local pair deficits multiply.
    whole=av([B(i,j) for i,j in labels]); mass=av([abs(B(i,j)) for i,j in labels])
    r1=abs(av(b1))/av([abs(z) for z in b1]); r2=abs(av(b2))/av([abs(z) for z in b2])
    e=abs(abs(whole)/mass-r1*r2); max_exact=max(max_exact,e); assert e<1e-14
    for i,j in labels:
        d=R.randrange(5);e2=R.randrange(7)
        er=abs(B(i+d,j+e2)-B(i+d,j)*B(i,j+e2)/B(i,j))/max(1,abs(B(i+d,j+e2)))
        max_exact=max(max_exact,er); assert er<1e-14
        block+=1
# Adverse: a rowwise pointwise small correlation does not bound sum over exponentially many rows.
n=100; rho=.01
# PSD Gram (1-rho)I+rho J has fixed tiny offdiag but constant-mode eigenvalue 1+(n-1)rho.
assert 1+(n-1)*rho>1.9
out={'geometry_controls':geo,'max_Q_projection_error':max_proj,'max_tail_ratio':max_tail,
     'weighted_fourphase_controls':count4,'min_fourphase_slack':min_slack,
     'localized_product_controls':block,'max_product_error':max_exact,
     'adverse_gram_constant_mode':1+(n-1)*rho,'scope':'finite algebra/geometry only; no native asymptotic or Half conclusion'}
print(json.dumps(out,sort_keys=True,indent=2))
