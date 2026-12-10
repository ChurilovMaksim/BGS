#!/usr/bin/env python3
"""Exact sparse law, Vandermonde ranks, seed counts, and finite cyclic minimality."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import collections, itertools, math, random, json, hashlib, time
from pathlib import Path
rng=random.Random(102026)
def rank(A,q,add,mul,inv):
 a=[list(r) for r in A];n=len(a);k=len(a[0]);i=0
 for j in range(k):
    z=next((x for x in range(i,n) if a[x][j]),None)
    if z is None:continue
    a[i],a[z]=a[z],a[i];c=inv(a[i][j]);a[i]=[mul(c,t) for t in a[i]]
    for x in range(n):
        if x!=i and a[x][j]:
            c=a[x][j];a[x]=[add(v,mul(c,w),True) for v,w in zip(a[x],a[i])]
    i+=1
    if i==n:break
 return i
def binary64():
 # x^6+x+1 is primitive; code checks that the chosen multiplicative generator has order 63.
 def mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        a<<=1;b>>=1
        if a&64:a^=67
    return v
 def plus(a,b,subtract=False):return a^b
 return plus,mul
def five25():
 # F5[X]/(X²+X+2); encoded u+5v.
 def mul(a,b):
    x,y=a%5,a//5;z,w=b%5,b//5
    return (x*z-2*y*w)%5+5*((x*w+y*z-y*w)%5)
 def plus(a,b,subtract=False):
    k=-1 if subtract else 1
    return (a%5+k*(b%5))%5+5*((a//5+k*(b//5))%5)
 return plus,mul
def vandermonde():
 out={}
 for q,size,(add,mul),gen,label in [(5,25,five25(),5,lambda x:x%5),(8,64,binary64(),2,lambda x:x&7)]:
    exp=[1]
    for _ in range(size-2):exp.append(mul(exp[-1],gen))
    assert len(set(exp))==size-1 and mul(exp[-1],gen)==1
    log={x:n for n,x in enumerate(exp)};inv=lambda a:exp[-log[a]%(size-1)]
    arr=[]
    for x in range(size):
        y=1;l=[]
        for _ in range(8):l.append(y);y=mul(y,x)
        arr.append(l)
    tests=0
    for r in range(1,9):
        for _ in range(50):
            ids=rng.sample(range(size),r)
            assert rank([arr[i][:r] for i in ids],q,add,mul,inv)==r;tests+=1
    hist=collections.Counter()
    for a,b in itertools.product(range(size),repeat=2):
        hist[(label(add(a,mul(b,1))),label(add(a,mul(b,gen))))]+=1
    assert len(hist)==q*q and set(hist.values())=={size*size//(q*q)}
    out[str(q)]=dict(extension_size=size,checked_ranks=tests,
        exhaustively_balanced_two_site_outcomes=len(hist),seed_count_for_two_site_test=size*size)
 return out
def polys():
 n=9
 def expword(m,i,j):
    a=[0]*n;a[i]-=1;a[(i-m)%n]+=1;a[j]+=1;a[(j-m)%n]-=1;return tuple(a)
 H=collections.defaultdict(int)
 for m,A in [(-1,1),(2,2),(4,1)]:
    for i,j in itertools.product(range(n),repeat=2):H[expword(m,i,j)]+=A
 H2=collections.defaultdict(int)
 for e,c in H.items():
    for f,d in H.items():H2[tuple(x+y for x,y in zip(e,f))]+=c*d
 def means(P,den):
    Z=sum(t for e,t in P.items() if not any(e))
    def constrained(e,q):return not any((x+e[-1])%q for x in e[:-1])
    out={s:Q(sum(c for e,c in P.items() if constrained(e,s)),den) for s in (5,8)}
    assert all(v==Q(Z,den) for v in out.values())
    return str(Q(Z,den))
 h=means(H,n**2);h2=means(H2,n**4)
 # For 3-dimensional transposition H^p: Laurent coefficient of (1+z+z^-1)^(2p).
 small={}
 for order in (1,2,4):
    vv=collections.Counter({0:1})
    for _ in range(2*order):
        z=collections.Counter()
        for i,v in vv.items():
            for j in (-1,0,1):z[i+j]+=v
        vv=z
    small[order]={q:str(Q(sum(v for i,v in vv.items() if i%q==0),9**order)) for q in (2,3,4,5,8,16)}
    small[order]['circle']=str(Q(vv[0],9**order))
 assert small[2]['circle']=="19/81" and small[2][4]=="7/27" and small[2][3]=="1/3"
 assert small[2][5]==small[2][8]==small[2]['circle'] and small[4][16]==small[4]['circle']
 return dict(native_cyclic_dimension=n,degree_four_distinct_characters=len(H),
        degree_eight_distinct_characters=len(H2),exact_mean=h,exact_second_moment=h2,
        constrained_ninth_site="product of first eight, hence genuinely eight-wise but not iid",
        transposition_minimality=small)
if __name__=="__main__":
 out={"field_design":vandermonde(),"exact_moment_matching":polys()}
 print(json.dumps(dict(status='passed',results=out,
   source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
   scope="Exact finite mask and sparse-moment controls; no computation of the physical central energy."),indent=2))
