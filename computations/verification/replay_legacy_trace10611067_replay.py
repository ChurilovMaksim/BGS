if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd
# 1061 synchronized charge and distinct odd dilates (no phase approximation).
n=0
for j,l in product([i for i in range(-5,6) if i],repeat=2):
 for a,b,c,e in product(range(4),repeat=4):
  if a==b or b==c or c==e or e==a:continue
  v=[0]*4
  v[b]+=j;v[e]-=j;v[c]+=l;v[a]-=l
  assert (not any(v))==(a==c and b==e)
  n+=1
print("1061 centered synchronized charge cases",n)
n=0
for h in range(1,100,2):
 for k in range(h+2,100,2):
  assert not ({h,2*h}&{k,2*k})
  n+=1
print("1061 odd-ray separation",n)
# 1062 Laurent division at nonpole rational points
n=0
for l in range(-9,10):
 for a,b in product([F(1,2),F(2,3),F(3,4),F(5,4)],repeat=2):
  if a*b==1:continue
  if l>0: RHS=-sum(a**j*b**(j-l)for j in range(l))
  elif l<0:RHS=sum(a**(j+l)*b**j for j in range(-l))
  else:RHS=0
  assert (a**l-b**(-l))/(1-b*a)==RHS;n+=1
print("1062 exact Laurent quotients",n)
# 1063 holonomy under actual rotation finite transported grade identity
p=41;N=p**2;S=((3,4),(2,3))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j]for k in range(2))%N for j in range(2))for i in range(2))
def mv(M,x):return tuple(sum(a*b for a,b in zip(row,x))%N for row in M)
def add(x,y):return tuple((a+b)%N for a,b in zip(x,y))
def sub(x,y):return tuple((a-b)%N for a,b in zip(x,y))
I=((1,0),(0,1));P=[I]
for j in range(500):P.append(mm(P[-1],S))
def sumv(xs):
 out=(0,0)
 for x in xs:out=add(out,x)
 return out
n=0
for m in [5,10,20,40,80,120]:
 u=[(i*i%N,(i**3+1)%N)for i in range(m)]
 A=sumv(mv(P[j],x)for j,x in enumerate(u))
 for h in range(m):
  v=u[h:]+u[:h]
  D=sub(sumv(mv(P[j],x)for j,x in enumerate(v)),A)
  B=sumv(mv(P[j],u[j])for j in range(h))
  C=sub(A,B)
  # multiply equality by invertible S^h; avoids negative powers.
  assert mv(P[h],D)==add(sub(mv(P[m],B),mv(P[h],B)),sub(C,mv(P[h],C)))
  n+=1
print("1063 exact rotation holonomy",n)
# 1064 subgroup and character average finite combinatorics (independent gcd)
for n in range(2,9):
 N=p**n
 for j in range(1,n//2+1):
  d=p**j; D=N//d;m=N//d**2
  assert D*D%N==0 and d*m==D
print("1064 tower divisibility")
# 1066 independent primitive label, coefficient mass and 5 centered errors
def R(v):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(v),0)
C=[]
for l,b in product(range(-1,2),range(-9,10)):
 z=((-1)**b*(-3)*R(b),(-1)**b*(-4*l)*R(b)) if l else (2000*(abs(b)==7)+100*R(b)-400*(b==0),5*(R(b+1)-R(b-1)))
 if z!=(0,0):C.append(tuple(int(x)for x in z))
assert len(C)==32 and sum(a*a+b*b for a,b in C)==6603300 and sum(abs(a)+abs(b)for a,b in C)==4744
c0=F(66033,160000);L=F(1186,1000)
assert L*L-c0<1 and L*L*c0*(L*L-c0)<F(77,100)**2
n=0
for k,J in zip(range(31,36),[11000,3200,920,266,77]):
 N=p**k; root=10**6*J;length=root*root
 assert length<5*N//p and F(1,root)+F(77,200)*F(N,10**80)*length<F(2,10**8)
 n+=1
print("1066 centered finite mark caps",n)
# 1067 Boolean interval union exact grouped coefficient on small circles
n=0
for r in range(3,12):
 for L in range(1,r):
  masks=[sum(1<<((i+j)%r)for j in range(L))for i in range(r)]
  coeff={}
  for S0 in range(1,1<<r):
   C0=0
   for i in range(r):
    if S0>>i&1:C0|=masks[i]
   coeff[C0]=coeff.get(C0,0)+(-1)**(S0.bit_count()+1)
  assert sum(coeff.values())==1
  assert all(abs(a)<=1 for c,a in coeff.items() if c!=(1<<r)-1)
  n+=1
print("1067 circular Boolean coefficients",n)
