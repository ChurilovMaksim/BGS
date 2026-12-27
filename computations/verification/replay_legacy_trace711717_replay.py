if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
# 711 fixed smooth transfer: check exact weighted error algebra on rational toy.
count=0
for q,p,r in product(range(-5,6),repeat=3):
 assert (q+p)*(q+r)-q*q==q*(p+r)+p*r
 count+=1
print("711 mixed-band product expansion controls",count)
# 712 multiplicities and exact bare shell arithmetic.
for n in range(1,7):
 N=7**n;T=3*N//7
 m=[2*sum(j%7**d==0 for d in range(n))+(j==0) for j in range(T)]
 assert sum(m)==N
 assert F(sum(k**3 for k in m),N)==F(26,3)-F(30*n+23,3*N)
 assert F(sum(max(0,k-12) for k in m),N)<=F(1,7**6)
 assert max(m)==2*n+1
bare=(1-F(1,49))*(F(56,9)/(1-F(1,7))-F(32,7)/(1-F(1,343))+
                  (-440+F(280,7**4))/(441*(1-F(1,7**8))))
assert bare==F(187432,114095)
assert sum(map(F,["1.651",".051",".173",".121"]))==F(499,250)<2
# independent exact endpoint power comparisons eliminating square roots
N=7**61; n=61;t=F(1,10**80)
a2=F("1.71")**2*F(3,7)*t*t*N**3
z2=F("51.893")**2*F(24*(n+1),49)*t**4*N**6
assert a2<F(".002375")**2 and z2<F(".001287")**2
print("712 exact 6 tower multiplicity distributions, geometric limit, finite endpoint guards")
# 713/714 relocation carrier positivity and positive tensor decomposition.
count=0
for rho in [F(1,10),F(1,2),F(3,4)]:
 for gx,gy in product([F(i,10) for i in range(11)],repeat=2):
    fx=(1+rho)*gx-rho;fy=(1+rho)*gy-rho
    K=1-fx*fy
    rhs=(1+rho)*(gx*(1-gy)+(1-gx)*gy)+(1-rho*rho)*(1-gx)*(1-gy)
    assert K==rhs and 0<=K<=1+rho
    count+=1
for J in range(1,12):
 D=2*J
 for s in range(1,10):
  q=[a*(2*D+1) for a in range(s+1)]
  M=q[-1]+2*D
  for a in range(s+1):
   for b in range(a):
    for u,v in product(range(-D,D+1),repeat=2): assert 1<=q[a]-q[b]+u-v<=M
print("713/714 exact carrier and shift separation controls",count)
# 715 finite orbit marker tower model: cover and greedy construction.
for n in range(90,121):
 for K in (10,13,17):
  E=[]
  for i in range(n):
   if all(min((i-e)%n,(e-i)%n)>=K for e in E): E.append(i)
  gaps=[(E[(i+1)%len(E)]-E[i])%n for i in range(len(E))]
  assert min(gaps)>=K and max(gaps)<=2*K-1
  for t in (3,5,7):
   nret=sum(g//t*t for g in gaps)
   assert nret>=n-t*len(E) and len(E)*K<=n
print("715 exact cyclic marker and retained-level bounds")
# 716 exact scale exponent margins, 717 packet and graph normalization.
# Set L symbolic as logN: B<=L^1/8 and r=N^-1/4 L^-1/8.
assert 2*F(1,8)-F(1,2)==-F(1,4)
assert 2*F(1,8)-1+F(1,8)==-F(5,8)
assert 3*F(1,4)-1==-F(1,4)
assert F(24,32)+F(1,320)<1
for N in (101,1009,10007):
 for u,v in product(range(-2,3),repeat=2):
  # symmetric Weyl square phase exponents are opposites, before reduction.
  a=(u,v); b=(v,-u);sig=lambda x,y:x[0]*y[1]-x[1]*y[0]
  assert (sig(a,b)+sig(b,a))%(2*N)==0
print("716/717 exact scale and symmetrized Weyl guards")
