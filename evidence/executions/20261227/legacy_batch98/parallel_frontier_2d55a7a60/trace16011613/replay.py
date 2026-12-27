if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import sympy as sp
from math import comb
T=lambda k:(3*k[0]+2*k[1],4*k[0]+3*k[1])
Ti=lambda k:(3*k[0]-2*k[1],-4*k[0]+3*k[1])
det=lambda k,l:k[0]*l[1]-k[1]*l[0]
def tp(k,j):
    for i in range(abs(j)):k=(T if j>=0 else Ti)(k)
    return k
def near(x,n): return min(x%n,(-x)%n)
def green(k,a):
    x,y=k
    return abs(x)<=a and y*y<=2*(a-abs(x))**2
# 1601/2 exact cyclic counts, transport costs and window excess
checks=0
for n in range(3,13):
 for x,y,L in product(range(n),range(n),range(n+1)):
    X={(x-i)%n for i in range(L)}
    Y={(y-i)%n for i in range(L)}
    assert len(X^Y)<=2*min(near(x-y,n),L,n-L)
    checks+=1
 for X in [[0,0,n-1],list(range(n)),[0,2,n-1]]:
    X=sorted(X); q=len(X)
    for L in range(n+1):
     for r in range(1,q+1):
      C=sum(max(sum((a-s)%n<L for a in X)-r,0) for s in range(n))
      H=sum(max(L-(X[(j+r)%q]+n*((j+r)//q)-X[j]),0) for j in range(q))
      assert C==H
# 1603 finite no-return with exact irrational aperture comparison
G={k for k in product(range(-4,5),range(-6,7)) if green(k,4)}
J=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
paths=0;returned=0
for k in G:
 for jumps in product(J,repeat=4):
    p=k; bad=False
    for w in jumps:
      p=tuple(a+b for a,b in zip(T(p),w)); bad|=p not in G
    if p in G: assert not bad; returned+=1
    paths+=1
# 1604 explicit 41 detector and safe detours
n=41; W={tuple(x%n for x in tp(v,j)) for v in [(1,0),(-1,0),(0,1),(0,-1)] for j in range(-6,7)}
V=list(product(range(n),repeat=2)); V.remove((0,0))
for a in V:assert max(near(det(v,a),n) for v in W)>=4
bypass=0
for a in V:
 for v in W:
    b=tuple((x+y)%n for x,y in zip(a,v))
    if b==(0,0) or 80*near(det(v,a),n)>=n:continue
    assert any(all(40*near(det(w,t),n)>=n for t in [a,b,v]) for w in W)
    bypass+=1
# 1605 exact greedy digits
coins=[1,6,34]
while coins[-1]<100000:coins.append(6*coins[-1]-coins[-2])
digits=0
for x in range(10001):
    rem=x; acc=0
    for j in range(len(coins)-1,-1,-1):
      d,rem=divmod(rem,coins[j]);assert d<=5
      if j:assert tuple(a+b for a,b in zip(tp((1,0),j),tp((1,0),-j)))==(coins[j],0)
      acc+=d*coins[j]
    assert acc==x and rem==0;digits+=1
# 1606,1609 score support, isolated orbits, variance.
rs={0:4,1:2,7:-2,6:-1,8:-1}
r=lambda k:rs.get(abs(k),0)
g={}
for k in range(-9,10):
 for c in [-1,0,1]:
    h=(2000*(abs(k)==7)+100*r(k)-400*(k==0),5*(r(k+1)-r(k-1))) if c==0 else (-3*(-1)**(k%2)*r(k),-4*c*(-1)**(k%2)*r(k))
    if h!=(0,0):g[k,c]=h
assert len(g)==32
for w in g:assert g[-w[0],-w[1]]==(g[w][0],-g[w][1])
for w in [(1,0),(-1,0),(0,1),(0,-1)]:
    assert w in g
    assert all(tp(w,j) not in g for j in range(-20,21) if j)
    sign=lambda v: (v[0]>0) if 2*v[0]**2>v[1]**2 else (v[1]>0)
    assert all(v==w for v in g if (2*v[0]**2-v[1]**2)==(2*w[0]**2-w[1]**2) and sign(v)==sign(w))
total=sum(a*a+b*b for a,b in g.values()); assert total==6603300
lag=0; pairs=[]
for w,(a,b) in g.items():
    for j in range(1,12):
        v=tp(w,j)
        if v in g:
         c,d=g[v]; lag+=a*c+b*d;pairs.append((w,v,j))
assert lag==-56 and len(pairs)==2
assert F(total+2*lag,4000**2)==F(1650797,4000000)
# 1607 weak bond exact zero only, and dimension/radius guards 
for n in [41,41**2,41**3]:
 assert sum((7*k)%n==0 or 2*k==n for k in range(n))==1
for n in range(1,81):
 a=F(2048*41**n,10**80); l=a//120
 assert (63*l)**2*3<a*a if l else True
# 1608 light cone constants using loose rational pi,e bounds
assert 2*F(22,7)*22*16*F(6,5)*18*F(117,100)<200000
# 1609 exact clocks and conservative finite exponent guards
for n in range(1,48):
 N=41**n
 def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))%N for j in range(2)) for i in range(2))
 A=((3,2),(4,3)); B=((1,0),(0,1)); m=5*N//41
 while m:
    if m%2:B=mm(B,A)
    A=mm(A,A);m//=2
 assert B==((1,0),(0,1))
assert F(70*41**98,10**160)<F('.790526')
assert F(70*41**95,10**160)<F('.000011471')
# 1610 polynomial jet at N=41 via exact cyclotomic arithmetic
X=sp.symbols('X'); p=0
for (k,c),(a,b) in g.items():
 if k%2:
    p+=(-1)**((k*(c+1))%2)* (a+b*X**41)*X**((2*k*k-c*c+41*c*c)%164)
# products may have float (-1)**negative -> replace with integral coefficients
p=sp.Poly(p,X,domain=sp.ZZ)
rem=sp.rem(p,sp.Poly(sp.cyclotomic_poly(164,X),X));assert rem.as_expr()==24*X**56+24*X**42+3600*X**16-400*X**2,rem
assert sum(a for (k,c),(a,b) in g.items() if k%2 and c==0)==4000
assert sum(a for (k,c),(a,b) in g.items() if k%2 and c)==0
assert sum(b for (k,c),(a,b) in g.items() if k%2 and c)==0
from math import factorial
for b,cap in [(F('.790526'),F('.52')),(F('.000011471'),F('.99999'))]:
    t=4*F('.206350')*b
    lo=sum((-t)**j/F(factorial(j)) for j in range(12))
    assert lo>cap+F(1,10**12)
# literal neutral aperture
assert 2*(F(2048*41**47,10**80))**2<1
assert 2*(F(2048*41**48,10**80))**2>1
assert (1-F('2.34')*F(41**47,10**80))**2*64000000>62160000
# 1612 exact kernel depth algebra, endpoint margin conservative
eta=F(1,4); L=F(1,64); pi=F(22,7)
assert (2*L/eta)*(1+4*pi*pi*L*L/(eta*eta))<1
assert 2*pi*pi/eta<80
# 1613 modular no-jumps at N=41: every nonzero center leaves small cube
for a in V:
 k=a
 for j in range(8):
    if max(near(t,41) for t in k)>1:break
    k=tuple(x%41 for x in T(k))
 else:raise AssertionError(a)
print('PASS',checks,'cyclic transport guards',paths,'hard histories',returned,'returned',bypass,'safe detours',digits,'exact digit expansions; variance',F(total+2*lag,4000**2),'; cyclotomic jet exact; literal n47/48 and monitor guards')
