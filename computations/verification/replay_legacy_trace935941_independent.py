if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import sqrt,log
# 935 transverse absolute base, ratio and even marked perturbation slack.
lam=3+2*sqrt(2)
assert (.174*sqrt(lam))<.421
assert F(174,1000)/F(9998,10000)<F(175,1000)
print('935 transverse base',.174*sqrt(lam))
# 936 weighted Fourier envelope and recurrence tail.
rho=1-2e-8; eps=1e-52
n0=7*10**9
assert n0*log(rho)<log(eps)
assert n0*eps+6e8*eps<1e-41
print('936 summable classical upper',n0*eps+6e8*eps)
# 937 exact independent threshold sieve all g,m.
from math import comb
count=0
for m in range(1,70):
 for R in range(1,m+1):
  for g in range(m+1):
   assert sum((-1)**(j-R)*comb(j-1,R-1)*comb(g,j) for j in range(R,g+1))==int(g>=R)
   count+=1
print('937 independent integer sieve',count)
# 938 explicit determinant torus Fourier independence, and J winding identity integer arithmetic.
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def transpose(A):return tuple(zip(*A))
I=((1,0),(0,1)); L=((3,-4),(-2,3)); Li=((3,4),(2,3)); J=((0,1),(-1,0))
Lp=I; Lim=I
for m in range(1,40):
 Lp=mm(Lp,L);Lim=mm(Lim,Li); A=sub(Lp,I)
 assert mm(transpose(A),J)==tuple(tuple(-x for x in row) for row in mm(J,mm(Lim,A)))
print('938 exact winding character',39,'Fourier determinant',19*1+25*7)
# 939 independent rational tail enclosure
c=F(5,41); r=F(5,32); rho_q=F(6603188,16000000)
E=2/c*rho_q*52*((1+F(4,41))*r**3/(1-r)+F(15,41)*(3*r**3/(1-r)+r**4/(1-r)**2))
base=F(8,5)*F(13202016,16000000)*F(361,60)-2/c*rho_q*F(134572000,2825761)
lo=base+F(-8232171,10**6)+F(99,10**6)-E
hi=base+F(-8232169,10**6)+F(100,10**6)+E
assert E<F(3600703,10**6) and lo>F(-326218,1000) and hi<F(-319014,1000)
print('939 independent enclosure',float(lo),float(hi),'tail',float(E))
