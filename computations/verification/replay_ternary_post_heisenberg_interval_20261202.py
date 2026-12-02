"""Independent integer enclosure of the original convolution mask and 3-adic atoms.

The common positive factor 1/(4 I^4) cancels from the reported ratios.
"""
from fractions import Fraction as Q

def require(ok,*data):
    if not ok:
        raise SystemExit(data)

def floor(q):
    return q.numerator // q.denominator

def ceil(q):
    return -floor(-q)

G=10**12
L=800
N=3**81
J=7

def bump(j):
    if abs(j)>=L:
        return 0,0
    u=Q(L*L,L*L-j*j)
    if u>=16:
        require(Q(5,2)**16>10**6,'near-edge bound')
        return 0,G//10**6
    v=s=Q(1)
    for k in range(1,81):
        v*=u/k
        s+=v
    tail=v*(u/81)/(1-u/82)
    require(tail>=0,'exp tail')
    return floor(G/(s+tail)),ceil(G/s)

b=[bump(j) for j in range(L+1)]
lo,hi={},{}
for i in range(L,2*L+1):
    a0=a1=0
    for j in range(i-L,L):
        # x increases in the cell, t-x decreases, all input coordinates nonnegative.
        a0+=b[j+1][0]*b[i-j][0]
        a1+=b[j][1]*b[i-j-1][1]
    lo[i],hi[i]=a0*a0,a1*a1
# Common denominator (L G²)² cancels. w is decreasing by interval layer cake.
WL=Q(sum(lo[i] for i in range(L+1,2*L+1)),L)
WU=Q(sum(hi[i] for i in range(L,2*L)),L)
WtL=Q(sum(i*lo[i+1] for i in range(L,2*L)),L*L)
WtU=Q(sum((i+1)*hi[i] for i in range(L,2*L)),L*L)
BL=BU=Q(0)
visited=0
for j in range(1,J+1):
    d=3**j
    for k in range(d//4+1,(d-1)//2+1):
        if k%3==0:
            continue
        x=Q(4*k*L,d)
        BL+=Q(lo[ceil(x)],9**(j-1))
        BU+=Q(hi[floor(x)],9**(j-1))
        visited+=1
BU+=hi[L]*(Q(9,4)*Q(1,3**(J+1))/Q(2,3)+Q(9,9**(J+1))/Q(8,9)+Q(1,N))
message=[f'bare ratio [{float(BL/WU):.7f}, {float(BU/WL):.7f}]',
         f'weighted time ratio [{float(WtL/WU):.7f}, {float(WtU/WL):.7f}]']
require(BL/WU>Q(1,2),message)
require(BU/WL<Q(57,100),message)
require(WtL/WU>Q(107,100),message)
require(WtU/WL<Q(116,100),message)
# Discrete weight discrepancy at most w(1)/N for the original open band.
require(Q(hi[L],N*WL)<Q(1,10**35),'finite-grid endpoint')
# Exact denominators bound e^(2t) for t<.008 without floating assumptions.
require(Q(1,1)/(1-Q(16,1000))<Q(1017,1000),'e^.016 bound')
require(Q(1017,1000)*BU/WL-Q(1)+Q(1,10**35)<-Q(42,100),message)
print('PASS',visited,'exact ternary atoms,',*message,'; Q_N<−.42W')

# Independent arithmetic for the aggregate blank-sector error.  For samples
# of a decreasing w on a progression of spacing a/N, preceding cells pay
# all but at most one sample, hence sum <= N*W/a + w(1).
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103]
pn=1
for p in primes:
    pn*=p
require(pn>2*N,'number of distinct divisors')
require(Q(hi[L],WL)<20,'bound w(1)/W')
unscaled=Q(N+20)
for s in range(81):
    unscaled+=min(9**(1+s),8*N)*(Q(N,4*3**s)+20)
blank_upper=Q(1017,1000)*4**26*unscaled/N**2
require(blank_upper<Q(81,100000),'blank-part bound',blank_upper)

# At each time imprimitive endpoint amplitudes total <2, and the bound on
# squared raw trace is summable. Thus the normalized error after deletion
# is <10^-16 W by Cauchy; the fixed cyclic lower bound is > .983 m.
err=Q(1,10**16)
require(64 < N*err**2,'primitive deletion aggregate error')
require(Q(123,124)**2>Q(983,1000), 'cyclic lower')
distinct_upper=Q(1017,1000)*BU/WL-Q(983,1000)*WtL/WU+err+blank_upper
require(distinct_upper<-Q(48,100),distinct_upper)
print('PASS independent all-time positive blank correction <0.00081 W and no-blank signed integral <−.48 W')

# Uniform negative Q across the finite tower: every smaller tower truncates
# the same atom series; its regular and Riemann errors are <=20/N in W units.
smallest=3**8
require(Q(1017,1000)*(BU/WL+Q(20,smallest))-1+Q(20,smallest)<-Q(42,100),
        'finite range 3^8 through 3^81')
print('PASS Q_N<−.42W on every literal finite tower dimension N=3^j, 8≤j≤81')

# Use the original ordinary midpoint Fourier coefficients before Weyl phases,
# bounded by their real+imaginary l1 to avoid irrational magnitude rounding.
R={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
integer_l1=0
for l in (-1,0,1):
    for k in range(-9,10):
        if l==0:
            real=2000*(abs(k)==7)+100*R.get(k,0)-400*(k==0)
            imag=-5*(R.get(k-1,0)-R.get(k+1,0))
        else:
            real=-3*R.get(k,0); imag=-4*l*R.get(k,0)
        integer_l1+=abs(real)+abs(imag)
require(Q(integer_l1,4000)==Q(593,500),'exact symbol majorant')

def exp_upper(u):
    v=S=Q(1)
    for k in range(1,29):
        v*=u/k
        S+=v
    return S+v*(u/29)/(1-u/30)

for toppower,a,margin in ((82,Q(21,500),Q(39,100)),(83,Q(19,50),Q(8,100))):
    require(Q(2*(3**toppower)**2,10**80)*Q(593,500)<a,'coupling exponent')
    tilt=Q(0)
    for j in range(1,J+1):
        d=3**j
        for k in range(d//4+1,(d-1)//2+1):
            if k%3==0:
                continue
            t=Q(4*k,d)
            tilt+=exp_upper(a*t)*Q(hi[floor(L*t)],9**(j-1))
    top=exp_upper(2*a)
    tilt+=top*hi[L]*(Q(9,4)*Q(1,3**(J+1))/Q(2,3)+Q(9,9**(J+1))/Q(8,9))
    ratio=tilt/WL+top*Q(20,3**toppower)-1+Q(20,3**toppower)
    require(ratio<-margin,toppower,ratio,margin)
    print(f'PASS one further finite N=3^{toppower}: Q_N<−{float(margin):.2f} W (upper {float(ratio):.7f} W)')
