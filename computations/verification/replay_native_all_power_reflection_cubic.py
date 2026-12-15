"""Finite cyclotomic nonzero witnesses for centered cubic trace. Standard library."""
from fractions import Fraction as Q
from math import gcd,isqrt,lcm

def powers_exact(z,n,p):
 return pow(z,n,p)==1 and all(pow(z,k,p)!=1 for k in range(1,n))

def inv(a,p):return pow(a%p,-1,p)
def eval_terms(z,i,n,p):
 c=lambda k:(pow(z,k% n,p)+pow(z,(-k)%n,p))*inv(2,p)%p
 s=lambda k:(pow(z,k% n,p)-pow(z,(-k)%n,p))*inv(2*i,p)%p
 r=(1-c(7))*(1+c(1))%p
 v=(c(7)-inv(10,p)+r*(inv(10,p)+s(1)*inv(100,p)))%p
 return r,v

def cubic_mod(n,p,z,i):
 h=(n+1)//2
 r,v=zip(*(eval_terms(pow(z,j,p),i,n,p) for j in range(n)))
 mu=sum(v)*inv(n,p)%p
 vc=[(x-mu)%p for x in v]
 if n==3 and 0 not in r:raise RuntimeError('missing cut in the triangle')
 c=sum(vc[j]**3 + 3*inv(40000,p)*r[(j+h)%n]**2*(vc[j]+vc[(j+1)%n]) for j in range(n))
 return c*inv(n,p)%p

W=[]
for n in range(3,29,2):
 if n==7:continue
 base=lcm(n,4)
 for j in range(1,1000):
  p=base*j+1
  if p==5 or any(p%i==0 for i in range(2,isqrt(p)+1)):continue
  i=next((x for x in range(1,p) if x*x%p==p-1),None)
  z=next((x for x in range(2,p) if powers_exact(x,n,p)),None)
  if i is not None and z is not None:
   a=cubic_mod(n,p,z,i)
   if a:
    W.append((n,p,z,i,a));break
 else:raise RuntimeError(n)
if len(W)!=12:raise RuntimeError(W)
T=Q(3)*2*Q(11,10)*Q(1,50)**2
if not T < Q(273,20000):raise RuntimeError(T)
print('cubic finite witnesses',W)
print('cubic tail strictly negative: -273/20000 +',T)

def polyadd(*terms):
 d={}
 for f in terms:
  for k,x in f.items():d[k]=d.get(k,Q(0))+x
 return {k:x for k,x in d.items() if x}
def polyscale(f,z):return {k:x*z for k,x in f.items()}
def polymul(f,g):
 d={}
 for i,x in f.items():
  for j,y in g.items():d[i+j]=d.get(i+j,Q(0))+x*y
 return {k:x for k,x in d.items() if x}
def cos_poly(j):return {-j:Q(1,2),j:Q(1,2)}
one={0:Q(1)}
r=polymul(polyadd(one,polyscale(cos_poly(7),-1)),polyadd(one,cos_poly(1)))
ve=polyadd(cos_poly(7),{0:Q(-1,10)},polyscale(r,Q(1,10)))
se=polymul(r,{-1:Q(1,200),1:Q(-1,200)})
ve3=polymul(polymul(ve,ve),ve)
v3=polyadd(ve3,polyscale(polymul(polymul(ve,se),se),-3))
if ve3[0]!=Q(-27,2000) or v3[0]!=Q(-273,20000):raise RuntimeError('wrong Laurent coefficient')
pimax=Q(22,7)
if not (1-pimax**2/Q(2*7**2)+Q(1,10)-Q(11,50)*pimax**2/Q(2*49**2)>Q(94,100)):
 raise RuntimeError('false extreme separation')
if not Q(11,50)*pimax**2/Q(2*21**2)<Q(5,1000):raise RuntimeError('false center-site separation')
print('unaliased Laurent constant',v3[0])
