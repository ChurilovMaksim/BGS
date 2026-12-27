if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from sympy import Matrix, eye, I, Rational as R, zeros, expand
from fractions import Fraction as F
from itertools import product
from random import Random
# 1094 exact bare Fourier coefficient with symbols in Laurent representation.
u,v=__import__('sympy').symbols('u v')
cos=lambda z:(z+1/z)/2
sin=lambda z:(z-1/z)/(2*I)
x=cos(u**7); b=(1+cos(u))*(R(1,10)+R(1,100)*sin(u)); a=(1-cos(u))/100
g=expand(x*(1-b)+b-R(1,10)+(1+x)*a*(-R(3,5)*cos(v)+R(4,5)*sin(v)))
coeff={}
for t in __import__('sympy').Add.make_args(g):
 powers=t.as_powers_dict(); k=int(powers.get(u,0)); l=int(powers.get(v,0))
 coeff[(k,l)]=coeff.get((k,l),0)+(t/u**k/v**l)
coeff={kl:expand(a) for kl,a in coeff.items() if a!=0}
tot=0; inter=[]
for (k,l),a in coeff.items():
 b=coeff.get((-3*k-2*l,-4*k-3*l),0)
 if b:inter.append((k,l));tot+=expand(a*b)
assert sorted(inter)==[(-1,1),(1,-1)]
assert expand(tot)==-R(7,2_000_000)
assert sum(expand(a*__import__('sympy').conjugate(a)) for a in coeff.values())==R(66033,160000)
print('1094 exact bare echo and c0',tot,R(66033,160000))
# 1092 derivative of equality at s=0 exact noncommuting controls.
A=Matrix([[0,1,2],[1,3,0],[2,0,-1]])
for M in [Matrix([[0,1,0],[0,0,1],[1,0,0]]),Matrix([[0,-1,0],[1,0,0],[0,0,1]])]:
 for Delta in [eye(3),A,Matrix.diag(1,2,3), M+M.T]:
  lhs=I*(A+Delta)*M*M + M*I*A*M - I*A*M*M - M*I*(A+Delta)*M
  rhs=I*(Delta-M*Delta*M.T)*M**2
  assert lhs==rhs
  for T in range(1,10):
   assert sum((M**j*I*Delta*M**(T-j) for j in range(T)),zeros(3))==I*sum((M**j*Delta*M**(-j) for j in range(T)),zeros(3))*M**T
print('1092 exact derivative products',8,72)
# 1089 determinant-preserving rounding algorithm on random finite grid roots, both preceding/following selections.
rng=Random(73)
nchecks=0
for N in [41**2,41**3]:
 T=5*N//41
 for L in [1,41] if N==41**2 else [1,41,41**2]:
  for _ in range(4):
   H=[rng.randrange(T) for j in range(N)]
   s=[h%L-L*rng.randrange(2) for h in H]
   s[0]+=(-sum(s))%L
   quot=sum(s)//L; mod=T//L
   add=(-quot+mod//2)%mod-mod//2
   for j in range(1,1+abs(add)):s[j]+=L*(1 if add>=0 else -1)
   assert sum(s)%T==0 and max(map(abs,s))<=2*L
   assert all((h-r)%L==0 for h,r in zip(H[1:],s[1:]))
   nchecks+=1
print('1089 exact grid determinant/confinement controls',nchecks)
# 1090 exact chord identity.
for c in [F(66033,160000),F(1,2)]:
 for k in [c/10,c/2,c]:
  a=-c+k
  for j in range(101):
   z=a+(c-a)*F(j,100)
   assert k*z+c*(c-k)-z*z==(c-z)*(z-a)>=0
print('1090 exact chord controls',606)
