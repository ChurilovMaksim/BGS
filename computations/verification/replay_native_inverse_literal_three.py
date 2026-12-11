"""Exact rational fixed-point certificate for another literal N=3 unitary profile."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import isqrt, factorial
import json

class I:
 def __init__(self,a,b=None):self.a=Q(a);self.b=Q(a if b is None else b);assert self.a<=self.b
 def __neg__(s):return I(-s.b,-s.a)
 def __add__(s,t):
  t=iv(t);return I(s.a+t.a,s.b+t.b)
 __radd__=__add__
 def __sub__(s,t):return s+-iv(t)
 def __rsub__(s,t):return iv(t)+-s
 def __mul__(s,t):
  t=iv(t);l=[s.a*t.a,s.a*t.b,s.b*t.a,s.b*t.b];return I(min(l),max(l))
 __rmul__=__mul__
 def __truediv__(s,t):
  t=iv(t);assert not t.a<=0<=t.b;return s*I(1/t.b,1/t.a)
 def mid(s):return (s.a+s.b)/2
 def size(s):return max(abs(s.a),abs(s.b))
def iv(t):return t if isinstance(t,I) else I(t)
def c(a,b=0):return iv(a),iv(b)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def scale(a,f):return tuple(x*f for x in a)
def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sumc(a):
 s=c(0)
 for t in a:s=add(s,t)
 return s
def mul(A,B):return [[sumc(cmul(A[j][k],B[k][l]) for k in range(3)) for l in range(3)] for j in range(3)]
def shift(A,a):return [[add(A[j][k],c(-a if j==k else 0)) for k in range(3)] for j in range(3)]
def cis(x):
 x=iv(x);assert x.size()<Q(1,100)
 z=c(1);p=c(1)
 for k in range(1,24):
  p=scale(cmul(p,c(0,x)),Q(1,k));z=add(z,p)
 e=Q(1,10**70)
 return add(z,c(I(-e,e),I(-e,e)))
def norm_inf(B):return max(sum(iv(v).size() for v in x) for x in B)
def ffloat(q):return float(q)

q=10**100;root=isqrt(3*q*q);sqrt3=I(Q(root,q),Q(root+1,q))
inv3=I(1)/sqrt3
Z=[c(1),c(Q(-1,2),sqrt3/2),c(Q(-1,2),-sqrt3/2)]
M=[[scale(Z[(j*k)%3],inv3) for k in range(3)] for j in range(3)]
d=[I(Q(9,10)),Q(-21,40)+3*sqrt3/800,Q(-21,40)-3*sqrt3/800]
v=c(Q(-9,4000),Q(-12,4000));w=(v[0],-v[1])
A=[[c(d[0]),v,w],[w,c(d[1]),c(0)],[v,c(0),c(d[2])]]
side=Q(1,10**55)
centers=list(map(Q,[
 '-0.53150502153429413882396897923956630398047252915252705064192',
 '-0.518514715444486230551878868336944536289232279743731238860596',
 '0.900019736978780369375847847576510840269704808896258289502516']))
def detA(x):
 a,b,c0=[iv(x)-f for f in d]
 z=Q(9*9+12*12,4000**2)
 return a*b*c0-z*(b+c0)
roots=[]
for x in centers:
 a,b=x-side,x+side
 fa,fb=detA(a),detA(b)
 assert fa.a*fb.b<0 and (fa.a>0 and fb.b<0 or fa.b<0 and fb.a>0)
 roots.append(I(a,b))
assert all(x.b<y.a for x,y in zip(roots,roots[1:]))
B=[]
for j in range(3):
 others=[roots[k] for k in range(3) if k!=j]
 R=mul(mul(shift(A,others[0]),shift(A,others[1])),M)
 den=(roots[j]-others[0])*(roots[j]-others[1])
 B.append(tuple(x/den for x in sumc(R[k][k] for k in range(3))))
t=Q(3,10**80)
trace=-Q(3,20)
target=sumc(cmul(b,cis(t*a)) for a,b in zip(roots,B))
X=[Q('0.0009727255920574598389593549981695'),Q('-0.0009730104695411389795875357114743')]
theta=X+[t*trace-sum(X)]
test=[cmul(b,cis(w)) for b,w in zip(B,theta)]
F=add(sumc(test),neg(target))
W=[cmul(c(0,1),add(test[j],neg(test[2]))) for j in range(2)]
J=[[W[k][j] for k in range(2)] for j in range(2)]
D=[[Q(round(J[j][k].mid()*10**18),10**18) for k in range(2)] for j in range(2)]
det=D[0][0]*D[1][1]-D[1][0]*D[0][1]
K=[[D[1][1]/det,-D[0][1]/det],[-D[1][0]/det,D[0][0]/det]]
P=[[iv(int(j==k))-sum(K[j][i]*J[i][k] for i in range(2)) for k in range(2)] for j in range(2)]
rho=Q(1,10**8)
start=max(sum(K[j][i]*F[i] for i in range(2)).size() for j in range(2))
contract=norm_inf(P)+norm_inf(K)*6*rho
assert start<rho/2 and contract<Q(1,2)
assert X[0]-rho>Q(9,10000) and (t*roots[0]).size() < Q(1,10**78)
assert start< Q(1,10**28) and contract<Q(1,1000)
print(json.dumps(dict(dimension=3,original_tau='1e-80',profile_phase_center=[str(w) for w in X],radius=str(rho),certified_initial_Newton_displacement_bound='1e-28',certified_contraction_bound='1e-3',certified_alternate_first_phase_radians_lower_bound='0.0009',characteristic_equality='unitary 3x3 with equal determinant and complex trace'),indent=2))
