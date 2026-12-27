if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd
from itertools import product
from functools import lru_cache
from collections import Counter
# rational logs by atanh series: x=2^k*y, y in [1,2), two exact endpoints.
def atanh_log(x,N=50):
    z=(x-1)/(x+1); z2=z*z
    t=z;s=F(0)
    for j in range(N):
        s+=2*t/(2*j+1);t*=z2
    return s,s+2*t/((2*N+1)*(1-z2))
ln2=atanh_log(F(2))
def ln(x):
    x=F(x); assert x>0;k=0
    while x>=2:x/=2;k+=1
    while x<1:x*=2;k-=1
    a,b=atanh_log(x)
    c,d=(ln2 if k>=0 else ln2[::-1])
    return a+k*c,b+k*d
# corrected H6 tails from archival constants, no new high-dimensional certificates.
# log K1 corrected = <=31804.6+40, 8E 5328.74+35+5log(43236/43000).
K1V=F(31845);K1E=F(5365)
assert F('31804.6')+40<K1V
assert F('5328.74')+35+5*ln(F(43236,43000))[1]<K1E
EPS=F('2.414213562373095049'); assert (EPS-1)**2>2  # outward upper
LE=ln(EPS)[1]
for name,P,K1,L,T,Lam,r2 in [
    ('8V',28500000,K1V,F('.02161766'),F('1.28359'),F('1.9656353'),F('1.052901150378770')),
    ('8E',4000,K1E,F('1.40616218'),F('1.28359'),F('.4915932'),F('1.054349577741640'))]:
    assert ln(T**3/(Lam*r2))[0]>L
    # -2log(1-lambda^-p) < .01 for all p>=P (lambda>5).
    assert 2*F(1,5**4)/(1-F(1,5**4))<F('.01') and P>=4
    c=(L-(K1+2*ln(P)[1]+F('.01'))/P)/ln2[1]
    assert c>0
    margin=c*(ln(P-1)[0]+ln(c*P)[0]-1)-LE
    assert margin>0
    print('TRACE343 corrected factorial-tail',name,P,'margin',float(margin),'PASS')
# exact Fibonacci/Pell u recurrence and ranks
def prime(p):return p>=2 and all(p%i for i in range(2,int(p**.5)+1))
def h(p):
    a,b=1,0
    for _ in range(p):a,b=a+2*b,a+b
    return a
# rank bound via stronger positive split (Pell norm −1)
for p in [p for p in range(3,2000,2) if prime(p)]:
    H=h(p);K=4*H*H+3
    assert H%2 and H%3 and H%p and gcd(H,K)==1 and h(3*p)==H*K
    if p>=5:assert K%7==0 and H%7!=0
    for q in [q for q in (3,5,7,11,13,17,19,23,29,31,41,43,47,53,59,61,71,73,79,83,89,97) if H%q==0]:
        assert q%(2*p)==1 and any(x*x%q==2 for x in range(q))
assert 4*h(3)**2+3==199
print('TRACE342/344 exact Pell residue and rank controls through p<2000 PASS')
factors={5:[7,31,31],7:[7,7,4663],11:[7,37667521],13:[7,313,4088137],17:[7,409,3610372009],19:[7,457,14593,7521721],23:[7,57887325592525441],29:[7,13921,5806729,28073057689],31:[7,2643247,7159513,4073551591]}
def ordlam(d):
    x,y=1,0
    for j in range(1,1000):
        x,y=(3*x+4*y)%d,(2*x+3*y)%d
        if (x,y)==(1,0):return j
    raise AssertionError(d)
from math import prod
actual={}
for p,qs in factors.items():
    H=h(p);K=4*H*H+3;assert prod(qs)==K and all(q%3==1 and (q==7 or q%(6*p)==1) for q in qs)
    c=Counter(qs)
    ds={prod(q**a for (q,_),a in zip(c.items(),v)) for v in product(*(range(e+1) for e in c.values()))}
    ds=sorted(d for d in ds if d not in (1,7) and d*d<=H*K)
    assert all(gcd(d,H)==1 and ordlam(d)==3*p for d in ds)
    actual[p]=ds
assert [len(actual[p]) for p in factors]==[2,2,0,3,3,10,0,10,12]
for d,p,x,y,floor in [(3437426497,19,-208,0,278),(24061985479,19,227,227,5),(2735635252619983,29,-89,0,133)]:
    assert d in actual[p] and h(3*p)//(d*d)==floor
    assert gcd(x*x-2*y*y,d)==1
    # all local prime factors, twists actual period
    X,Y=1,0;t=[]
    for _ in range(3*p):
        t.append(2*(x*X+2*y*Y)%d);X,Y=(3*X+4*Y)%d,(2*X+3*Y)%d
    assert (X,Y)==(1,0)
    assert all(any(t[j]!=t[(j+1)%len(t)] for j in range(len(t))) for _ in [0])
    assert all(any(t[j]!=t[(j+s)%len(t)] for j in range(len(t))) for s in (1,3,p))
print('TRACE345 exact factorizations products, all inclusion sets, orders, norm-unit beta and twists PASS')
# 346 finite section centres invariant and rounding no ties; archived CA bounds verify only eigenvalue lower.
import json
from pathlib import Path
root=Path(__file__).resolve().parents[2]
Llo,Lhi=F('5.82842712474619'),F('5.82842712474620')
assert (Llo-3)**2<8<(Lhi-3)**2
for a,n in product(range(-3,4),range(-16,17)):
    z1,z2=sorted([F(a+n)/Llo,F(a+n)/Lhi])
    c=(z1+F(1,2)).numerator//(z1+F(1,2)).denominator
    assert -3<=c<=3 and z1>c-F(1,2)+F('1e-8') and z2<c+F(1,2)-F('1e-8')
A=json.loads((root/'computations/verification/h7_scope/logs/h7_multidisc_enclose.json').read_text(),parse_float=F)
print('TRACE346 section core invariance and no half-integer ambiguity PASS')
# Existing TRACE230 split bound restores old 8V threshold under corrected norm conversion.
P=28424695
c=(F('.02161766')-(K1V+2*ln(P)[1]+F('.01'))/P)/ln2[1]
margin=c*(ln(2*P)[0]+ln(c*P)[0]-1)-LE
assert c>0 and margin>0
print('TRACE343 old 8V threshold preserved via prior positive rank bound',float(margin),'PASS')
# archive-only Newton enclosure checks: each concerns one eigenvalue, not spectral radius upper.
for row in A['results'] if 'results' in A else A.get('orbits',[]):
    if row['d'] not in (3437426497,24061985479,2735635252619983):continue
    assert row['newton']['ok'] and row['newton']['h']<F('1.8e-14')
    assert row['newton']['lo']>F('1.42785')
print('TRACE346 archived enclosure status checked; eigenvalue lower only')
# 340 exact combinatorial decoration factorization, independent finite truncation of model-cluster alphabet.
from itertools import combinations
B=range(4);C=range(3)
bad_incompat={frozenset((0,1)),frozenset((2,3))}
inc={0:{0,2},1:{1,2},2:{0,3}} # cluster -> bad neighbors
w=[F(1,10),F(-1,20),F(2,15),F(1,9)];f=[F(-1,7),F(1,5),F(1,11)]
def subsets(S):return [frozenset(x) for n in range(len(S)+1) for x in combinations(S,n)]
def compat_bad(S):return not any(e<=S for e in bad_incompat)
from math import prod
lhs=sum(prod(w[b] for b in S)*prod(1+f[c] for c in C if inc[c]&S) for S in subsets(B) if compat_bad(S))
decor=[]
for S in subsets(B):
 if not S or not compat_bad(S):continue
 for T in subsets(C):
    if any(not(inc[c]&S) for c in T):continue
    vs={('b',b) for b in S}|{('c',c) for c in T}
    seen={next(iter(vs))}
    while True:
      v=seen|{('b',b) for b in S for c in T if ('c',c) in seen and b in inc[c]}|{('c',c) for c in T if any(('b',b) in seen for b in inc[c]&S)}
      if v==seen:break
      seen=v
    if seen==vs:decor.append((S,T,prod(w[b] for b in S)*prod(f[c] for c in T)))
def dcompat(a,b):
    S,T,_=a;Ss,Ts,_=b
    return not (S&Ss or T&Ts or not compat_bad(S|Ss) or any(inc[c]&Ss for c in T) or any(inc[c]&S for c in Ts))
def dfs(i,chosen):
    val=F(1)
    for j in range(i,len(decor)):
        if all(dcompat(decor[j],x) for x in chosen):
            val+=decor[j][2]*dfs(j+1,chosen+[decor[j]])
    return val
assert lhs==dfs(0,[])
print('TRACE340 exact finite decorated-component factorization PASS')
