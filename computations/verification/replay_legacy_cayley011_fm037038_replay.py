if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations,permutations
from math import gcd,factorial

# Fibonacci ratio, exact signed pair residue and energy through N=200.
fib=[0,1];luc=[2,1]
for _ in range(1,400):
    fib.append(fib[-1]+fib[-2]);luc.append(luc[-1]+luc[-2])
v=[F(luc[i],fib[i]) for i in range(1,201)]
assert len(set(v))==200 and min(v)==1 and max(v)==3
for m,n in product(range(1,101),repeat=2):
    assert luc[m]*fib[n]+luc[n]*fib[m]==2*fib[m+n]
    assert abs(luc[m]*fib[n]-luc[n]*fib[m])==2*fib[abs(n-m)]
    assert 5*fib[m]*fib[n]==luc[m+n]-(-1)**min(m,n)*luc[abs(n-m)]
for n in (3,4,12,13,20,50,100,200):
    S=[(sg*x,i+1) for i,x in enumerate(v[:n]) for sg in (-1,1)]
    cnt=Counter(a-b for a,i in S for b,j in S if a!=b)
    assert sum(x*x for x in cnt.values())==8*n*n-6*n+32
    assert {d:m for d,m in cnt.items() if m>2}=={F(1):4,F(-1):4,F(2):3,F(-2):3,F(4):3,F(-4):3}
    assert all(max(i,j)<=3 for a,i in S for b,j in S if a!=b and cnt[a-b]>2)
print('CAYLEY011 rational Fibonacci identities, full bounded residue, extended finite anchors PASS')
# finite 199 design Q-level counts and actual cycles
p=199
def adv(a,b):return ((2*a+b)%p,(a+b)%p)
def Q(v):a,b=v;return (a*a-a*b-b*b)%p
cnt=Counter(Q(v) for v in product(range(p),repeat=2) if v!=(0,0))
assert cnt[0]==396 and all(cnt[j]==198 for j in range(1,p))
seen=set(); orbits=Counter()
for v in product(range(p),repeat=2):
    if v in seen or v==(0,0):continue
    V=set();w=v
    while w not in V:
        assert Q(w)==Q(v); V.add(w);w=adv(*w)
    assert w==v and len(V)==11
    seen|=V;orbits[Q(v)]+=1
assert len(seen)==p*p-1 and orbits[0]==36 and all(orbits[j]==18 for j in range(1,p))
assert pow(139,11,p)==1 and 139!=1 and pow(139,-1,p)==63
assert (pow(139,5,p)+pow(139,6,p))%p==123
assert 123**2%p==76**2%p==5 and 123*76%p==194
print('FM037 full p199 actual cycle enumeration PASS')
# FM038 independent physical chain coverage, endpoint valuation order, exact derivative guard and arithmetic Fourier minor Vandermonde.
for N in (7,21,49,63,343,539):
    L=N//7; h=(N+1)//2
    chains=[tuple((h+b*L+j)%N for j in range(L)) for b in range(7)]
    assert sorted(x for C in chains for x in C)==list(range(N))
    for b,C in enumerate(chains):
        for j,x in enumerate(C):
            assert ((x+h)%L==0)==(j==L-1)
            assert (-x)%N==chains[6-b][L-1-j]
        assert C[L//2]==(4+b)*L%N
    for k in range(1,min(L//2,5)+1):
        pref=set(chains[6][:k]); suff=set(chains[6][-k:])
        assert pref.isdisjoint(suff)
# bound |G''| with r0=(1−cos14πq)(1+cos2πq), A=.1+.01sin2πq
a=44;b=F(44,7)
r1=2*a+2*b;r2=2*a*a+2*a*b+2*b*b
assert a*a+F('.11')*r2+F('.02')*b*r1+F('.04')*b*b+r2/100<5000
# q=3/7 reflected maximum gap explicit rational lower (Taylor bound in source)
assert F('.02')*F('.37')*F('.06')*392*F(5,10**6)**2>F(1,10**12)
# strictly maximal generalized determinant exponents: signed clocks; rearrangement simple
for a in combinations(range(-3,4),4):
 for m in combinations(range(-3,4),4):
    v=[sum(x*y for x,y in zip(a,M)) for M in permutations(m)]
    assert max(v)==sum(x*y for x,y in zip(a,m)) and v.count(max(v))==1
print('FM038 exact native path reflection, edge constants, signed-clock rearrangement PASS')
