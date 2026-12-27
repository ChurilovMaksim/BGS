"""Independent finite checks for TRACE146–150, not full analytic proofs."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial, comb, gcd
from collections import Counter, defaultdict
def parts(n):
 if n==0:yield ();return
 for p in parts(n-1):
  for i in range(len(p)):yield p[:i]+(p[i]+(n-1,),)+p[i+1:]
  yield p+((n-1,),)
def wseq(m):
 # derivative of exp(W)=A; A' = W' A
 a=[F(1,factorial(n)**2) for n in range(m+1)]
 w=[F(0)]
 for n in range(1,m+1):
  w.append(a[n]-sum(F(k,n)*w[k]*a[n-k] for k in range(1,n)))
 return [w[n]*factorial(n) for n in range(m+1)]
def weight(P,w):
 z=F(1)
 for B in P:z*=w[len(B)]
 return z
w=wseq(12)
assert w[1:4]==[1,F(-1,2),F(2,3)]
for m in range(3,301):
 d=lambda k:1+(k>=3)
 a=2*m*(m*(m-3)//2+max(0,m*(m-5)//2))-F(m*m,2)*sum(d(g)*d(m-g) for g in range(1,m))
 assert a==(-9 if m==3 else -24 if m==4 else -2*m*m)
# C_m via Bell recurrence, no all partitions enumeration.
B=[F(1)]
for m in range(1,13):B.append(sum(comb(m-1,k-1)*abs(w[k])*B[m-k] for k in range(1,m+1)))
Cs=[factorial(m)*B[m] for m in range(13)]
assert Cs[5]==3651 and Cs[6]==90921
print('C_m 5..12', [str(x) for x in Cs[5:]])
def diag(B,p):
 # diagonalize B/2 mod p by congruence, exact
 A=[[(x*pow(2,-1,p))%p for x in row] for row in B]
 det=1; r=0
 while A:
  n=len(A)
  i=next((i for i in range(n) if A[i][i]),None)
  if i is None:
   ij=next(((i,j) for i in range(n) for j in range(i+1,n) if A[i][j]),None)
   if ij is None:break
   i,j=ij
   for k in range(n):A[i][k]=(A[i][k]+A[j][k])%p
   for k in range(n):A[k][i]=(A[k][i]+A[k][j])%p
  assert A[i][i]
  idx=[k for k in range(n) if k!=i]; z=A[i][i]; iz=pow(z,-1,p)
  det=det*z%p; r+=1
  A=[[(A[k][l]-A[k][i]*A[i][l]*iz)%p for l in idx] for k in idx]
 return r,(1 if pow(det,(p-1)//2,p)==1 else -1)
def actionB(x,y,n):
 B=[[0]*n for _ in range(n)]
 for z,s in [(x,1),(y,-1)]:
  for i,j in zip(z,z[1:]+z[:1]):B[i][j]+=s; B[j][i]+=s
 return B
# Independent full p-dependent coefficient evaluation m=3..5 at prime >4^m; no source engine.
for m in [3,4,5]:
 data=[]
 for P in parts(m):
  n=len(P); x=[0]*m
  for i,block in enumerate(P):
   for j in block:x[j]=i
  for y in set(permutations(x)):
   # Replace S_m multiplicity by stabilizer weight.
   mult=1
   for block in P:mult*=factorial(len(block))
   data.append((n,weight(P,w)*mult,actionB(tuple(x),y,n)))
 for p in [1031,1033,1039,1049]:
  out=defaultdict(F)
  for n,wt,B0 in data:
   r,sgn=diag(B0,p);k=2*(m-n)+r
   # epsilon^r with epsilon=i at p=3 mod4; track imaginary class separately
   eps=(-1)**(r//2) if p%4==3 else 1
   out[k]+=wt*sgn*eps
  exp={0:2*m,2:{3:-9,4:-24,5:-50}[m],3:0}
  exp[4]={3:4,4:42,5:175+10*(1 if pow(5,(p-1)//2,p)==1 else -1)}[m]
  exp[5]=8 if m==4 and p%4==1 else 0
  exp[6]={3:0,4:-33,5:-400}[m]
  if p%4==3: assert all(out[k]==0 for k in range(1,2*m,2))
  for k,v in exp.items():
   if p%4==3 and k%2:continue
   assert out[k]==v,(m,p,k,out[k],v)
 print('exact coefficient replay',m,len(data))
# H, determinant, adjugate and g' from exact Gauss-Jordan; m1..9
def Hm(m):
 H=[[0]*m for _ in range(m)]
 for i in range(m):
  H[i][i]+=6;H[i][(i+1)%m]-=1;H[i][(i-1)%m]-=1
 return H
def invdet(A):
 n=len(A); B=[[F(v) for v in row]+[F(i==j) for j in range(n)] for i,row in enumerate(A)];d=F(1)
 for i in range(n):
  j=next(j for j in range(i,n) if B[j][i])
  if j!=i:B[i],B[j]=B[j],B[i];d=-d
  z=B[i][i];d*=z;B[i]=[v/z for v in B[i]]
  for j in range(n):
   if i!=j:
    z=B[j][i];B[j]=[a-z*b for a,b in zip(B[j],B[i])]
 return d,[r[n:] for r in B]
def quad(A,x,y):return sum(x[i]*A[i][j]*y[j] for i in range(len(x)) for j in range(len(y)))
gp=[];u0,u=2,6
for m in range(1,10):
 H=Hm(m);D,R=invdet(H)
 assert D==u-2;u0,u=u,6*u-u0
 X=[[int(D*v) for v in row] for row in R]
 assert all(F(X[i][j])==D*R[i][j] for i in range(m) for j in range(m))
 d=int(D); g=gcd(d,*[2*X[i][i] for i in range(m)],*[4*X[i][j] for i in range(m) for j in range(i+1,m)])
 if m>=3:gp.append(d//g)
 for N in [3,5,7,9,11,13,15,17,21,25,27]:
  if gcd(N,d)>1:continue
  Db=pow(d,-1,N); k=(-pow(8,-1,N))%N
  j=(d*Db-1)//N
  assert F(Db,N)==F(j,d)+F(1,N*d)
  assert j% d==(-pow(N,-1,d))%d
  for z in range(8):
   n=[(z*i+3)%N for i in range(m)];x=[(i*i+z)%N for i in range(m)]
   v=[4*Db*sum(X[i][j]*n[j] for j in range(m))%N for i in range(m)]
   a=k*quad(H,x,x)+sum(a*b for a,b in zip(n,x))
   y=[a-b for a,b in zip(x,v)]
   b=k*quad(H,y,y)+2*Db*quad(X,n,n)
   assert (a-b)%N==0
   if m==3 and z==0 and N==5:pass
assert gp==[14,48,82,280,478,1632,2786]
# Explicit sign-error regression N=5,m=3, n=e1,x=e1.
N=5;H=Hm(3);D,R=invdet(H);X=[[int(D*v) for v in row] for row in R]
n=x=[1,0,0];Db=pow(int(D),-1,N);k=(-pow(8,-1,N))%N
v=[4*Db*X[i][0]%N for i in range(3)]
a=k*quad(H,x,x)+1
good=k*quad(H,[a-b for a,b in zip(x,v)],[a-b for a,b in zip(x,v)])+2*Db*quad(X,n,n)
bad=k*quad(H,[a+b for a,b in zip(x,v)],[a+b for a,b in zip(x,v)])+2*Db*quad(X,n,n)
assert (a-good)%N==0 and (a-bad)%N!=0
print('periods',gp,'square-completion wrong-sign residual',(a-bad)%N)
# m=3 D3 support using H=7I−J, radical generated by (1,1,1) with Q=3/4.
# Thus sum xi=1/2 mod1. Independently compute exact S1 cyclotomic buckets.
from sympy import cyclotomic_poly, Symbol, Poly
u=Symbol('u');d=28
phi=Poly(cyclotomic_poly(d,u),u)
H=Hm(3);allfix=[];supp=[]
for a in product(range(d),repeat=3):
 if all(sum(H[i][j]*a[j] for j in range(3))%d==0 for i in range(3)):
  allfix.append(a)
  if sum(a)%d==d//2:supp.append(a)
assert len(allfix)==196 and len(supp)==49
buckets=defaultdict(set)
for a in supp:
 polynomial=Poly(sum(u**j for j in a),u)
 key=tuple(polynomial.rem(phi).all_coeffs())
 buckets[key].add(tuple(sorted(a)))
assert all(len(v)==1 for v in buckets.values())
b=F(sum(len(set(permutations(a))) for a in supp),49)
assert b==F(235,49)
print('m3 strong kick support exact, D_eff',len(supp),'Bsym',b)
