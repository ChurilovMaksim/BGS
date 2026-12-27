if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
import sympy as s
from itertools import product
from math import comb
c,t,x=s.symbols('c t x'); n=0
def ck(b):
 global n
 assert b
 n+=1
T=s.chebyshevt(7,c); r=(1-T)*(1+c); a=(1+T)*(1-c)/100
f=T+r/10-F(1,10)
D=lambda f:(1-c*c)*s.diff(f,c,2)-c*s.diff(f,c)
A=s.expand(100*D(f)); B=s.expand((1-c*c)*s.diff(r,c,2)-3*c*s.diff(r,c)-r)
P=s.expand(100*s.diff(a,c))
ck(P==-512*c**7+448*c**6+672*c**5-560*c**4-224*c**3+168*c**2+14*c-8)
ck(A==40960*c**8-282240*c**7-76160*c**6+493920*c**5+42560*c**4-246960*c**3-7000*c**2+30860*c+140)
ck(B==5184*c**8+4096*c**7-9072*c**6-6720*c**5+4760*c**4+3136*c**3-735*c**2-368*c+13)
ck(s.expand(P+2*(8*c**3-4*c**2-4*c+1)*(32*c**4-12*c**3-32*c**2+9*c+4))==0)
ck(s.expand(a-(1-c*c)*(8*c**3-4*c**2-4*c+1)**2/100)==0)
centers=list(map(F,['-.90488726','-.62348980','-.25300731','.22252093','.56284416','.90096887','.97005041']))
for z,lb in zip(centers,[4843,4712,4422,4232,3563,3848,444]):
 ck(P.subs(c,z-F(1,10**8))*P.subs(c,z+F(1,10**8))<0)
 ck(abs(A.subs(c,z))-abs(B.subs(c,z))>lb)
for z in [-1,1]:ck(abs(A.subs(c,z))-abs(B.subs(c,z))>=3626)
ck(sum(abs(v) for v in s.Poly(s.diff(A,c),c).all_coeffs())+sum(abs(v) for v in s.Poly(s.diff(B,c),c).all_coeffs())==6374362)
ck(444-F(2,10**6)*6374362>430)
ck((A.subs(c,0)+B.subs(c,0))/100==F(153,100))
ck(D(a).subs(c,0)==F(14,100))
ck((-a*(D(f)+B/100+D(a))).subs(c,0)==-F(167,10000))
# Exact circle Fejer decomposition coefficients.
for L in range(1,26):
 for m in range(-L,L+1):
  # K_L = (2 sum j F_j + L F_L)/L²
  val=(2*sum(max(0,j-abs(m)) for j in range(1,L))+max(0,L-abs(m)))/F(L*L)
  ck(val==(1-F(abs(m),L))**2)
# Binary cyclic word identity by independently counting distinguished marked rotations.
for m in range(1,10):
 for k in range(1,m+1):
  ck(k*comb(m,k)==m*comb(m-1,k-1))
# P_φφ identity.
u,v,w=s.symbols('u v w'); P0=u+v*c+w*c*c
ck(s.expand(D(P0)-(u-P0+w*(2-3*c*c)))==0)
# Canonical rounding clock weights and integral
vals=[16*(1-4*abs(F(5*j,41)-F(3,2)))**2 for j in range(11,15)]
ck(vals==[F(3600,1681),F(19600,1681),F(11664,1681),F(784,1681)])
ck(sum(vals)==F(35648,1681)>F(212,10))
ck(2*s.integrate(16*(1-4*x)**2,(x,0,F(1,4)))==F(8,3))
# Finite exact characteristic covariance and gauge algebra in cyclotomic ring mod q.
for m,n0 in product(range(1,7),repeat=2):
 for i,j,k,l in product(range(4),repeat=4):
  if i==j or k==l:continue
  vec=[m*(int(a==i)-int(a==j))-n0*(int(a==k)-int(a==l)) for a in range(4)]
  E=sum(v*v for v in vec)
  if len({i,j,k,l})==4: ck(E==2*(m*m+n0*n0))
  elif len({i,j,k,l})==3:ck(E>=m*m+n0*n0)
  elif i==k: ck(E==2*(m-n0)**2)
  else:ck(E==2*(m+n0)**2)
print('exact guards:',n)
Acat=s.Matrix([[3,-2],[-4,3]])
for j in range(1,25):
 M=Acat**j; a,b=-M[1,0],M[1,1]
 if j>=2:ck(b>=17 and a-b>=7)
 # exact possible integer solution for each vertical index; no cutoff on horizontal
 for l in [-1,0,1]:
  q,r=divmod(int(b*l-1),int(a))
  ck((r==0)==(j==1 and l==-1 and q==-1))
  if r==0:ck(M*s.Matrix([q,l])==s.Matrix([-1,1]))
print('including exact transformed harmonic lattice guards:',n)
