if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import json,runpy,contextlib,io
from pathlib import Path
from fractions import Fraction as F
from math import gcd,perm,factorial
from itertools import product,combinations
R=Path(__file__).resolve().parents[2]
# Re-run archived rational grid, tighten exact inequality (not only floor rounding).
with contextlib.redirect_stdout(io.StringIO()):
    z=runpy.run_path(str(R/'computations/verification/bgs_f_november/spacings/certify.py'))
N=z['pell'](207); pure=z['covariance_sum'](N); speed=z['sqrt_upper'](pure)+z['err']
c=1-(207*z['tau']*N*speed)**2/2
val=z['w_min']*c*c-z['cue'];assert c>F('0.65530') and val>F(6121,250000)
print('strict h207 exact margins',float(c),float(val),float(val-F(6121,250000)))
# Independently read 4 diagonal outputs; compare to exact stored central and verify scalar margins.
D=R/'computations/verification/bgs_f_november/research/data'
Q=2**61; rr=ii=0
for f in sorted(D.glob('diag*.txt')):
    for l in f.read_text().splitlines():a,b=map(int,l.split());rr+=a;ii+=b
assert (rr,ii)==(42155281424489,2359315878140)
N=z['pell'](209);e=F('1.368e-7');c=F('1.8173e-5')
assert F(rr*rr+ii*ii,Q*Q)>(c+e)**2
T=10**6;s=1-F(4*209*T,N)**2/6
assert c*s*s/2-F(1,4*T)>F('8.83e-6')
assert (1-F(2*209*T,N))*c*c-F(1,4*T*T)>F('3.29e-10')
assert c*c-F(209,N)>F('3.30e-10')
print('exact h209 scalar strict margins (archived diagonal, external error cap)')
# independent occupancy checks and actual pairwise circular diameter (not only star neighborhoods)
def fall(n,k):return perm(n,k) if n>=k else 0
def dist(a,b,N):return min((a-b)%N,(b-a)%N)
cnt=0
for N in range(3,7):
    for xs in product(range(N),repeat=N):
        if tuple(sorted(xs))!=xs:continue
        for k in range(2,min(4,N)+1):
            for dr in (F(1,2),F(1),F(2)):
                for Rr in (F(1),F(2),F(3)):
                    P=D=0
                    for j in combinations(range(N),k):
                        dia=max(dist(xs[a],xs[b],N) for a,b in combinations(j,2))
                        P+=factorial(k)*(dia<=dr)
                        D+=factorial(k)*(dia<=Rr and 0 in j)
                    q=(dr.denominator+dr.numerator-1)//dr.numerator;dR=2*int(Rr)+3
                    # theorem only dr<=1
                    if dr>1:continue
                    assert D<=k*dR**(k-1)*q**(k-1)*((2*(k-1))**(k-1)+2**k*P)
                    cnt+=1
print('exact full-diameter sparse cases',cnt)
# Literal mark orbit norm and sufficient finite window arithmetic.
r4={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
R4=lambda k:r4.get(k,0)
marks={}
for l in (-1,0,1):
 for k in range(-9,10):
    x=(2000*(abs(k)==7)+100*(R4(k)-4*(k==0))) if l==0 else -3*R4(k)
    y=-5*(R4(k-1)-R4(k+1)) if l==0 else -4*l*R4(k)
    if x or y:marks[l,k]=(x,y)
assert sum(abs(x)+abs(y) for x,y in marks.values())==4744
assert max(gcd(a,b) for a,b in marks)==9
for r in range(17,98,2):
    N=z['pell'](r)
    o={}
    for w,(a,b) in marks.items():
        v=(w[0]%N,w[1]%N);seen=[]
        for _ in range(r):
            seen.append(v);x,y=v; v=((3*x+4*y)%N,(2*x+3*y)%N)
            if v==seen[0]:break
        assert v==seen[0] and r%len(seen)==0
        key=min(seen);A,B,L=o.get(key,(0,0,len(seen)));o[key]=(A+a,B+b,L)
    assert sum(F(r*(a*a+b*b),L*4000**2) for a,b,L in o.values())==F(1650797,4000000)
for r in range(37,92,2):
    N=z['pell'](r)
    assert N>=256*r and N*N>=8*r**3 and N**3>=57600*r**5
    assert N**7>=115200*r**5*10**80 and 819200*N*N*r*r<=10**80
    loss=F(N**5,6400*r*r*10**160)
    if r==89:assert loss>13
    if r==91:assert loss>85807
print('exact 41 Weyl orbit variances, 28 pinned windows and endpoints')
# BGS_TRACE364 weight lower & full CUE subtraction arithmetic
assert F(8192,2048)-F(27,32)==F(101,32)
# TRACE361 height simplification conservative inequalities from explicit scalar constants,
# a finite spot check only; analytic proof in review.
from math import log,lgamma
for N in range(3,1000,2):
    u=log(10*N); lD=log(8*N)+lgamma(N+1); lW=N*(log(N)+lD+2*log(5000));lL=log(2*N**3)+lW
    ba=log(4000)+80*log(10)+lW+log(N*5000);lC=log(10**4)+(N+2)*(log(9*N)+lD)+log(1+ba+log(9*N)+lD)
    assert lD<2*N*u and lW<5*N*N*u and lL<6*N*N*u and ba<13*N*N*u and lC<8*N*N*u
print('effective height constants scalar spot checks odd N <=999 (float, proof separate)')
