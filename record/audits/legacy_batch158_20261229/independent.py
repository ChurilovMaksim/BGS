from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import factorial
import json
cnt=Counter()
def ck(v,k):
    if not v: raise RuntimeError(k)
    cnt[k]+=1
# Exact rational modulus estimates on dense rational unit-circle points.
def norm2(z):return z[0]**2+z[1]**2
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def scl(a,x):return (a*x[0],a*x[1])
def mul(x,y):return(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def power(z,k):
    out=(F(1),F(0))
    while k:
        if k&1:out=mul(out,z)
        z=mul(z,z);k//=2
    return out
for K in range(1,31):
 t=F(1,200*K*K)
 for u in range(-100,101):
    a=F(u,31);z=((1-a*a)/(1+a*a),2*a/(1+a*a))
    ck(norm2(z)==1,'rational_circle')
    E=add(scl(F(1,2),add((1,0),z)),scl(-t,power(z,K)))
    ck(norm2(E)<=(1-t/2)**2,'dual_witness_circle')
# Nonfactorized plateau dual functional, exact support and arbitrary interior complex values.
for h in range(1,7):
 t=F(1,1800)
 vals=(0,1,3)
 # A={0,1}, K=3, B={0,1,2}; mixed interior values beyond tested tensor supports arbitrary.
 weight={0:F(1,2),1:F(1,2),3:-t}
 s=sum((F(0) if 3 in x else F(1))*__import__('functools').reduce(lambda a,b:a*b,(weight[v] for v in x),F(1)) for x in product(vals,repeat=h))
 ck(s==1,'nonfactorized_tensor_dual')
 tv=sum(abs(__import__('functools').reduce(lambda a,b:a*b,(weight[v] for v in x),F(1))) for x in product(vals,repeat=h))
 ck(tv==(1+t)**h,'tensor_tv')
# Exact finite Fourier inequality test via Z/4 Gaussian integer characters.
root=(F(0),F(1));roots=[power(root,k) for k in range(4)]
for vals in product((-2,-1,0,1,2),repeat=2):
 # exact plateau 0,1 fixed; x=2K for K=2
 f=[(F(1),F(0)),(F(1),F(0)),(F(vals[0]),F(0)),(F(vals[1]),F(0))]
 a=[]
 for k in range(4):
    q=(F(0),F(0))
    for j in range(4):q=add(q,mul(f[j],roots[(-j*k)%4]))
    a.append(scl(F(1,4),q))
 # upper estimate A via sum L1 real/imag sufficient check when coefficients axes only
 if all(x*y==0 for x,y in a):
    A=sum(abs(x)+abs(y) for x,y in a)
    ck(norm2(add((1,0),scl(-1,f[2])))<=32*A*(A-1),'plateau_inequality')
# Exact exponent threshold equivalences and mixed interpolation.
for s0 in range(2,17):
 s=F(s0,2)
 for k in range(2,10):
  for p0 in range(2,80):
    p=F(p0,2)
    D=p*(s+1)-1
    if D<=0 or p<=1:continue
    C=p*(s+1-k)-k*(s-1)-1
    b=F(k)*(p-1)/D
    ck(s*b-(k-1)==C/D,'arrival_exponent_identity')
    ck(s*(p-k)/(p-1)-(k-1)==C/(p-1),'source_exponent_identity')
    if k<s+1 and C>=0:
      q=p/(p-k+1);theta=1-F(k)/p
      ck(p>k and 1<q<=k and 1/q==theta+(1-theta)/k,'interpolation')
      ck(s*theta+(k-1)/p>=k-1,'mixed_linear_threshold')
    if k<=s+1:ck(s*k/(s+1)>=k-1 and s>=k-1,'cap_threshold')
# Exact local factorial interval common-origin integration via breakpoints.
def local(x,N,k):
 cuts={F(0),F(N)}
 for p in x:cuts|={p%N,(p-1)%N}
 cuts=sorted(cuts); tot=F(0)
 for a,b in zip(cuts,cuts[1:]):
    u=(a+b)/2;count=sum(0<=(p-u)%N<1 for p in x)
    prodv=1
    for j in range(k):prodv*=count-j
    tot+=(b-a)*prodv
 return tot/N
for k in range(2,8):
 for blocks in range(2,8):
    N=k*blocks;x=[F(k*j)+F(i,2*(k-1)) for j in range(blocks) for i in range(k)]
    for eps in (F(1,10),F(1,100),F(1,1000)):
      y=[a+eps if j%k==k-1 else a for j,a in enumerate(x)]
      ck(local(y,N,k)-local(x,N,k)==-factorial(k-1)*eps,'sharp_factorial_exact')
# Failing p regime alpha existence exact rational witnesses (strict inequalities).
for s0 in range(2,15):
 s=F(s0,2)
 for p0 in range(2,50):
    p=F(p0,2)
    if p*(s-1)>=2*s-1:continue
    lo=max(F(0),(p-2)/(2*(p-1))) if p>1 else F(0)
    hi=min(F(1,2),1/(2*s))
    a=(lo+hi)/2
    ck(0<a<hi and p/2-(p-1)*a<=1 and s*a<F(1,2),'sharp_failure_alpha')
# Literal compact tent-square exactly sampled sum tends to 8/3 by quadrature (rational check).
def w(x):return 16*max(F(0),1-4*abs(x-F(3,2)))**2
for N in (40,80,160,320):
    ss=sum(w(F(m,N)) for m in range(N,2*N))/N
    ck(abs(ss-F(8,3))<=F(100,N*N),'literal_integral')
# Negative generic representative: 1_Q on [5/4,7/4], zero a.e., but N=4k grid samples equal 1.
# phi=pi, geometric alternating sum of odd many adjacent grid terms has modulus 1.
for N in (40,80,160,320,640,1280):
    m0=5*N//4;m1=7*N//4
    val=sum((-1)**m for m in range(m0,m1+1))
    ck(abs(val)==1,'negative_sampled_representative')
print(json.dumps(dict(sorted(cnt.items())),sort_keys=True));print('total',sum(cnt.values()))
