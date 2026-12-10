#!/usr/bin/env python3
"""Exact pairwise root-band/cumulative controls, finite fields, and a separate floating Gauss check."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import collections, hashlib, json, math, random, time
from pathlib import Path
import numpy as np
rng=random.Random(14122026)
roots=((1,0),(0,1),(-1,0),(0,-1))
def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a):return a[0],-a[1]
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def minus(a,b):return a[0]-b[0],a[1]-b[1]
def sc(t,a):return t*a[0],t*a[1]
def cmag(a):return a[0]**2+a[1]**2
def cs(seq):
 x=y=0
 for a,b in seq:x+=a;y+=b
 return x,y
def qfixture():
 n=4; cache={}
 for zz in product(range(4),repeat=n):
    w=[roots[x] for x in zz]
    masses=[Q(cmag(cs(cm(c,roots[(-k*i)%4]) for i,c in enumerate(w))),16) for k in range(n)]
    b=[sc(Q(1,4),cs(cm(cj(c),w[(i-m)%4]) for i,c in enumerate(w))) for m in range(4)]
    cache[zz]=(w,max(masses),b)
 pairchecks=cumchecks=0
 for _ in range(420):
    z0=tuple(rng.randrange(4) for _ in range(4));z1=tuple(rng.randrange(4) for _ in range(4))
    w,d,b=cache[z0];z,e,c=cache[z1];M=rng.randrange(-40,40);N=rng.randrange(1,16)
    a=[Q(rng.randrange(6),5) for _ in range(N)]
    A=max(a); hz=sum(a[j]*cmag(b[(M+j)%4]) for j in range(N))
    hw=sum(a[j]*cmag(c[(M+j)%4]) for j in range(N))
    hd=sum(a[j]*cmag(minus(b[(M+j)%4],c[(M+j)%4])) for j in range(N))
    # Exact reverse triangle for roots, eliminating irrational square roots.
    assert hz+hw<=hd or (hz+hw-hd)**2<=4*hz*hw
    dist=sum(Q(cmag(minus(x,y)),4) for x,y in zip(w,z))
    assert hd<=2*A*4*math.ceil(N/4)*(d+e)*dist
    pairchecks+=1
    xs=[Q(M+i,4) for i in range(N)]
    dd=[a[j]*(cmag(b[(M+j)%4])-int((M+j)%4==0)-Q(1,4)) for j in range(N)]
    f=[Q(rng.randrange(-4,5),4)]
    for j in range(1,N):f.append(min(Q(1),max(Q(-1),f[-1]+Q(rng.randrange(-1,2),4))))
    vals=[];s=Q()
    for x in dd:s+=x;vals.append(s)
    exact=sum(x*y for x,y in zip(dd,f))
    assert exact==f[-1]*s-sum(vals[i]*(f[i+1]-f[i]) for i in range(N-1))
    assert abs(exact)<=abs(s)+sum(abs(vals[i])*(xs[i+1]-xs[i]) for i in range(N-1));cumchecks+=1
 return dict(exact_good_pair_gram_and_root_bounds=pairchecks,exact_stieltjes_Lipschitz_controls=cumchecks)
def field(d):
 q=5**d
 def digits(x):return [(x//(5**i))%5 for i in range(d)]
 def fromdig(x):return sum(u*5**i for i,u in enumerate(x))
 # Search primitive polynomial by cycling its indeterminate; full distinct
 # nonzero orbit simultaneously certifies all nonzero ring elements are units.
 for P in product(range(5),repeat=d):
    if not P[0]:continue
    def timesX(x):
        a=digits(x);top=a[-1];return fromdig([((a[i-1] if i>0 else 0)-top*P[i])%5 for i in range(d)])
    powers=[];seen=set();x=1
    while x and x not in seen:
        seen.add(x);powers.append(x);x=timesX(x)
    if len(seen)==q-1 and x==1:return P,powers
 raise ArithmeticError("no primitive field polynomial")
def chars(d):
 q=5**d;K=d;P,powers=field(d);ex=[0]*q
 for a,x in enumerate(powers):ex[x]=(2*(a%K)+int(a%3!=0))%(2*K)
 num=collections.Counter(ex)
 assert num=={i:((q-1)//(3*K))*(1 if i%2==0 else 2)+int(i==0) for i in range(2*K)}
 rank=sum(num[i] for i in range(0,2*K,2));p=Q(rank,q);M=2*K*(q//(2*K));pri=[Q(num[i],q) for i in range(2*K)]
 C=M*sum(x*x for x in pri);L=Q(M,q);mean=C+L*(1-sum(x*x for x in pri))
 assert 0<mean-C<=1 and p>Q(1,3)
 # Every additively transformed multiplicative character has absolute norm sqrt(q)
 # at all nonzero Fourier labels; per short power verify also the actual combined bound.
 vals=[]
 for r in range(1,K):
    for j in range(3):
        z=np.zeros(q,complex)
        for a,x in enumerate(powers):z[x]=np.exp(2j*np.pi*((a*r)%K/K+((a*j)%3)/3))
        zz=np.fft.fftn(z.reshape([5]*d)).ravel()
        assert abs(zz[0])<2e-10 and np.max(np.abs(abs(zz[1:])-math.sqrt(q)))<2e-10
    z=np.exp(2j*np.pi*r*np.array(ex)/(2*K));zz=np.fft.fftn(z.reshape([5]*d)).ravel()
    f=float(np.max(abs(zz))/math.sqrt(q));assert f<=4 and abs(zz[0]-1)<2e-10;vals.append(f)
 return dict(N=q,K=K,native_bin_counts=[num[i] for i in range(2*K)],primitive_mod5_polynomial=list(P)+[1],
   fixture_group_variance=str(p*(1-p)/q),contiguous_band=M,exact_central_energy=str(C),exact_expected_energy=str(mean),
   largest_SqrtN_entry_each_short_power=vals)
if __name__=="__main__":
 out={"finite_bounds":qfixture(),"finite_fields":[chars(2),chars(4)]}
 print(json.dumps(dict(status='passed',results=out,
   source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
   scope="Exact fixed finite algebra, field counts and separate floating Gauss sums; no BGS microscopic form-factor evaluation."),indent=2))
