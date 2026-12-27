if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import combinations
from math import comb
# 1078 direct rational guards at the true finite sizes.
for n,r,E,B,FLO,TO in [(31,1,'12.02260','10.47888','.86768','.98868'),(32,1,'4.08528','3.20752','.70465','.83842'),(31,2,'5.49916','3.55143','.73635','.97402')]:
 N=41**n; T=5*N//41
 eps,L,b=(F(1,1600),F(3,100000)*249*F(5,41),F(3,100000)) if n==31 else (F(1,200),F('.122'),F('.1'))
 h=1-(88*eps)**2/2; J=1-L-r*(T+2*eps)/N
 d=(1+h)*J-1+F(r,N)
 w=F(35648,1681)
 assert w*d*d>F(E) and w*(d-F(r,20))**2>F(B)
 alpha=max(F(174,5)*eps,F(1,14)); beta=eps/3
 f0=(J-alpha*(1-F(r,N)))/(1-alpha)
 tooth=1-b-(alpha*(1-F(r,N))-(alpha-beta)*f0)/(F(T,N)*(8-r-2*r*eps/T))
 assert f0>F(FLO) and tooth>F(TO)
 assert F(T,N)/(F(314,100)**2*(1-9*eps))<F(1,60)
 if n==31:
  k=8-r
  multi=1-b-(alpha*(1-F(r,N))-(alpha-beta)*f0)/(F(T,N)*(8-r-(k-1)-2*r*eps/T))
  assert multi>F('.92099' if r==1 else '.84429')
 print('1078 finite',n,r,float(d),float(w*d*d),float(w*(d-F(r,20))**2),float(f0),float(tooth))
# 1081 exhaustive small Hamming masks, exact first/second factorial moments, orientation.
cnt=0
for m in range(4,15,2):
 for s in range(1,m):
  b=m-s
  counts=[]
  for S in combinations(range(m),s):
   mask=set(S); x=sum((i in mask)!=(i+1 in mask) for i in range(0,m,2))
   counts.append(x)
  EX=F(sum(counts),len(counts)); EX2=F(sum(x*(x-1) for x in counts),len(counts))
  p2=F(4*s*(s-1)*b*(b-1),m*(m-1)*(m-2)*(m-3))
  assert EX==F(s*b,m-1)
  assert EX2==m//2*(m//2-1)*p2
  cnt+=len(counts)
print('1081 exact Hamming masks',cnt)
# 1076 finite lower Fourier and lift margins, asymptotic K_r growth not numerical extrapolation.
assert 5**13*F(5,100000)>61035
assert (5**13*F(5,100000)-33600)/2>13000
# 1078 2x2 Frobenius nonsign exact at z±.9: det ratio via unitary diagonal.
def full(z): return 2*(1-z+z*z)/(1-z+z*z)**2
assert F(400,121)>full(F(9,10))
assert 1/(1+F(9,20))**2<full(F(-9,10))
print('1076 lower margins and 1078 nonsign rational control PASS')
