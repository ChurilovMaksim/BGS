"""Finite integer and rational controls, not a physical large-N proof."""
from fractions import Fraction as Q
import itertools

def require(test, label):
    if not test: raise ArithmeticError(label)

def wide(q,p):
    return (q != 0 or p != 0) and (9*p*p <= 8*q*q or 9*q*q <= 2*p*p)
def thin(q,p):
    return (q != 0 or p != 0) and (800*p*p <= q*q or 3200*q*q <= p*p)
def T(q,p): return 3*q+2*p,4*q+3*p

counts=[]
for cone in (thin,wide):
    table=[]
    for R in (32,64,128,256):
        count=sum(cone(q,p) for q,p in itertools.product(range(-R,R+1),repeat=2))
        table.append(count)
    counts.append(table)
require(counts[0]==[144,464,1784,7008],'narrow cone cardinalities')
for R,sz in zip((32,64,128,256),counts[1]):
    # More than 2/3 of the square at these fixture radii.
    require(3*sz > 2*(2*R+1)**2,'broad cone area sanity')

def widest(q,p):
    return (q != 0 or p != 0) and (289*p*p <= 512*q*q or 289*q*q <= 128*p*p)

wcounts=[]
for R in (32,64,128,256):
    sz=sum(widest(q,p) for q,p in itertools.product(range(-R,R+1),repeat=2))
    wcounts.append(sz)
    if R >= 64: require(20*sz > 19*(2*R+1)**2,'wider cone 95 percent area sanity')
wide_two=0
for q,p in itertools.product(range(-55,56),repeat=2):
    if not widest(q,p): continue
    q,p=T(q,p)
    for _ in range(12):
        q,p=T(q,p)
        require(not widest(q,p),'wider cone has no returns at lags two and above')
        wide_two+=1

no_returns=[0,0]
for family,cone in enumerate((thin,wide)):
    for q,p in itertools.product(range(-100,101),repeat=2):
        if not cone(q,p): continue
        for _ in range(16):
            q,p=T(q,p)
            require(not cone(q,p),'bare power must exit and never return')
            no_returns[family]+=1

# Strict algebra in λ=3+2√2 by certified rational brackets; exponents
# for factorial estimates use e<3 or the exact integer upper power.
lam_lo=Q(29,5); root2_hi=Q(10,7)
require(lam_lo**2>25,'cone expansion')
require((lam_lo-30/lam_lo)*2/(7*root2_hi)>Q(54,450),'bad output jump')
require((lam_lo-25/lam_lo)/(3*root2_hi)>Q(54,160),'direct jump')
require((lam_lo-5/lam_lo)/(3*root2_hi)>1,'favorable input end')
require(5*Q(7,5)/7==1,'favorable output end boundary')
require(3*50*(7*450+9)<10**6,'bad output unweighted Taylor base')
require(Q(68,25)**57<10**25,'exp(56.25) upper by e<68/25')
require(2*450*4*(450+1)*Q(1,10**49)<Q(2,10**43),'absolute bad-tail sum')
require(1+Q(2,1)/Q(1,10)+Q(1,1)/Q(1,10)**2<131,'positive lag series margin')

# Rational majorant for the no-wrap bound; the true metric starts
# no larger than 2R and the forcing has radius ≤.1r+J0.
nowrap=0
for N in (10001,100001,1000001,10000001):
    J0=30 # a conservative fixed additive cap for these finite fixtures
    for R in range(1,N//55,1+N//1000):
        s,t=1,0
        while 50*(R+J0)*s*6<=N:
            s*=6;t+=1
        if t==0: continue
        r=Q(2*R)
        for _ in range(t):
            r=6*r+J0
            require(25*r<N,'strict centered no-wrap majorant')
            nowrap+=1
print('cone ranks thin/wide:',counts)
print('bare no-return fixtures:',no_returns)
print('no-wrap majorant fixtures:',nowrap)
print('widest cone ranks and lag>=2 tests:',wcounts,wide_two)
