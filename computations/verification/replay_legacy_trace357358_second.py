if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import factorial,gcd
from itertools import product
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
# Exact Fourier symbol from product formula, ordinary midpoint coefficient.
r4={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
raw={}
for k,l in product(range(-9,10),(-1,0,1)):
    if l==0:z=(2000*(abs(k)==7)+100*r4.get(k,0)-400*(k==0),5*(r4.get(k+1,0)-r4.get(k-1,0)))
    else:
        t=(-1)**(k%2)*r4.get(k,0);z=(-3*t,-4*l*t)
    if z!=(0,0):raw[k,l]=z
assert len(raw)==32 and raw[1,0]==(200,-20) and raw[0,1]==(-12,-16)
mass=sum(Q(abs(a)+abs(b),4000) for a,b in raw.values())
assert mass==Q(593,500)<Q(6,5)
assert all(raw[-k,-l]==(a,-b) for (k,l),(a,b) in raw.items())
# all positive component derivative bounds: Fourier mode ∥Y∥∞ ≤ max(|k|,|l|)|g|
assert 9*mass<20 and Q(44,7)*90*mass<1000
# complex strip exp(5π/2)<2700 via upper bound π<22/7 and Taylor/geometric tail
x=Q(55,7);t=Q(1);en=t
for j in range(1,80):t=t*x/j;en+=t
en+=t*x/80/(1-x/81)
assert en<2700 and 2*9*en<60000 and 2*90*Q(44,7)*en<4000000
tau=Q(1,10**80)
assert Q(60000)*tau<Q(1,16) and Q(4000000)*60000/2<10**12
assert 2*10**12/(Q(1,16)-Q(1,20))<10**15
# exact selector coefficients for two unit frequencies
def prod_poly(roots):
    a=[1]
    for r in roots:
        b=[0]*(len(a)+1)
        for k,x in enumerate(a):b[k]-=r*x;b[k+1]+=x
        a=b
    return a
for v,w in [(1,0),(0,1)]:
    Qc=prod_poly([j for j in range(-9,10) if j!=v]);Pc=prod_poly([j for j in range(-1,2) if j!=w])
    den=1
    for j in range(-9,10):
        if j!=v:den*=v-j
    for j in range(-1,2):
        if j!=w:den*=w-j
    assert sum(abs(a*b) for a in Qc for b in Pc)<10**14*abs(den)
    assert Qc[0]*Pc[0]==0
    for k,l in product(range(-9,10),(-1,0,1)):
        val=sum(a*k**i for i,a in enumerate(Qc))*sum(b*l**j for j,b in enumerate(Pc))
        assert val==den*((k,l)==(v,w))
assert factorial(20)*Q(32,6)**20<10**33
assert 10**62*tau<Q(1,100)
assert Q(1,2560)-Q(4*40+1,40*20000)>Q(1,6000)
assert Q(1,2560)-Q(1,4000)==Q(9,64000)
print('exact symbol, all 114 selector samples, analytic strip/Cauchy envelopes and exponents PASS')
# Probe support: B transpose powers in integer coordinates
for i in [(1,0),(0,1)]:
    for sign in (-1,1):
        a,b=i
        prev=0
        for j in range(1,65):
            a,b=3*a-2*sign*b,-4*sign*a+3*b
            assert abs(b)>1 and abs(b)>prev;prev=abs(b)
# Real probe lower for ℓY(e2)λ^-1 >=1/(2400) with λ<6, and inverse composition error.
assert Q(1,2400)-Q(10**8,10**80)-Q(10**6,10**40)>Q(1,10**4)
assert 5*7*2000*tau<1 and 5*(2000*7*100+10**4)<10**8
# λ>5, d≥16+ceil log5 L; all L≥1 earlier sum < half lower.
assert Q(2000,5**16-1)<Q(1,200000)
assert Q(5**16,200000)>10**5
assert 2*Q(121,100)*201<600
print('conjugacy probe, contraction, largest-time and winding guards PASS')
# Exact sector support geometry: no simultaneously zero edges; direct check across many admissible odd N.
cnt=0
for L in range(3,22,2):
 for d in range(1,12,2):
    N=L*L*d;assert N%2==1
    # edge x midpoint shifted by 1/2 is (2x+1+N)/(2N).
    def zero(x):
        a=2*x+1+N
        return (7*a)%(2*N)==0 or (a-N)%(2*N)==0
    for x in range(N):
        assert not (zero(x) and zero((x-1)%N))
        assert len({x%L,(x-1)%L,(x+1)%L})==3
        cnt+=1
    # Torsion product phase vanishes because (N/L)^2 multiple of N.
    assert (N//L)**2%N==0 and N//L**2==d
print('exact adjacent residue/edge tests',cnt)
