#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, isqrt, gcd

# TRACE389: exact finite Bessel alternating guard; parabola alpha=2.
s=sum((-1)**j*F(9,10)**(2*j)/factorial(j)/factorial(j+1) for j in range(4))
assert s>F(29,45)
# f=3/4*(1-x²), integral f=1, integral f'^2=3/2 => Q2*pi²=3/8.
assert F(3,4)*(2-F(2,3))==1 and F(9,4)*F(2,3)/4==F(3,8)
# TRACE390: exact geometric splitting total normalized squared mass.
geom_cases=0
for den in range(2,21):
  for num in range(1,den):
    r=F(num,den); assert r*r+(1-r*r)**2/(1-r*r)==1
    for n in range(3,20):
      # Exactly account for all folded coefficients; their sum equals multiplier at 1.
      a=[-r*int(j==1)+(1-r*r)*r**((-j)%n)/(1-r**n) for j in range(n)]
      assert sum(a)==1
      geom_cases+=1
# TRACE392: rearrangement on finite rational signed weights,
# repeated macro phases permitted. Exhaust all vectors of 4 integer densities in {0,1,2,3}.
rearrange_cases=0
for mass in product(range(4),repeat=4):
  for weights in [(1,0,-1,0),(1,1,-1,-1),(3,-2,1,-4)]:
    target=sum(a*b for a,b in zip(sorted(mass),sorted(weights)))
    assert target==max(sum(a*b for a,b in zip(p,weights)) for p in permutations(mass))
    rearrange_cases+=1
# TRACE393: exact finite tent norms and cyclic gradients up to N=10001.
frames=0
for n in range(3,10002,2):
  L=isqrt(n); a=[max(L-abs(j),0) for j in range(-(n//2),n//2+1)]
  assert 2*L<=n-1 and sum(t*t for t in a)*3==2*L**3+L
  assert sum((a[(j+1)%n]-a[j])**2 for j in range(n))==2*L
  frames+=1
# TRACE395: independent Gaussian rational Fourier assembly via product and shifts.
def mul(f,g):
  out={}
  for (k,l),(a,b) in f.items():
    for (k1,l1),(c,d) in g.items():
      key=(k+k1,l+l1); p,q=out.get(key,(0,0));out[key]=(p+a*c-b*d,q+a*d+b*c)
  return out
def plus(*ff):
  out={}
  for f in ff:
    for key,(a,b) in f.items():
      p,q=out.get(key,(0,0));out[key]=(p+a,q+b)
  return {k:z for k,z in out.items() if z!=(0,0)}
def scale(s,f):return {k:(s*a,s*b) for k,(a,b) in f.items()}
C=lambda m:{(m,0):(F(1,2),0),(-m,0):(F(1,2),0)}
one={(0,0):(1,0)}
R=mul(plus(one,scale(-1,C(7))),plus(one,C(1)))
# ensure no negative-power int→float via parity.
Rs={(k,l):((-1 if k%2 else 1)*a,(-1 if k%2 else 1)*b) for (k,l),(a,b) in R.items()}
G=plus(C(7),scale(F(1,10),R),scale(F(1,100),mul(R,{(1,0):(0,F(-1,2)),(-1,0):(0,F(1,2))})),scale(F(1,100),mul(Rs,{(0,1):(F(-3,10),F(-2,5)),(0,-1):(F(-3,10),F(2,5))})),scale(F(-1,10),one))
assert len(G)==32
T=lambda k,l:(3*k+2*l,4*k+3*l)
hits=[]
for k,l in G:
  q=(k,l)
  for j in range(1,18):
    q=T(*q)
    if q in G:hits.append(((k,l),q,j))
assert len(hits)==2 and all(j==1 and q[0]==q[1] for _,q,j in hits)
assert sum((k-l)**2*(a*a+b*b) for (k,l),(a,b) in G.items())==F(3196587,160000)
# TRACE394/395 rational strict determinant, tail and transfer constants.
pi0=F(333,106); sqrt2up=F(1414213563,10**9);tau=F(1,10**80)
assert pi0*(F(153,25)-F(7,250)*sqrt2up)>19
assert 100*18-(41**3*tau*tau/6)*(F(41**2,2))>1799
assert 106-F(361,2)+41**4*tau*tau/24<-74
R0=F(1,10**19);S0=F(1,10**14)
B=F(12,100)/S0**2
x=tau/R0
assert B*x/(1-x)<F(13,10**35) and 2*B*x*x/(1-x)<F(25,10**96)
# explicit norm bound from split at half matching length, plus finite initial cases;
# theta0 = lambda^-1/4 < .644, sqrt(.644)<.81.
theta0=F(644,1000); theta=F(81,100)
assert (3+2*F(1414213562,10**9))*theta0**4>1 and theta0<theta**2
assert 1+2/(1-theta0)+4/(theta0*(1-theta0))<100
assert 9*F(3,10000)/(1-F(3,10000))<F(1,80)
assert 20+8/(F(95,100)-theta)<80
print(dict(geometric_aliases=geom_cases,rearrangements=rearrange_cases,tent_norm_cases=frames,exact_fourier_modes=len(G),strict_cauchy_margins=True))
