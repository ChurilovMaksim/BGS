#!/usr/bin/env python3
"""Independent full finite cyclotomic signed alias partition, not a rescaled-kick run."""
from itertools import product
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
import json
def ck(v,s):
    if not v:raise ArithmeticError(s)
@lru_cache(None)
def cyc(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            b=cyc(d);z=[0]*(len(a)-len(b)+1)
            for i in reversed(range(len(z))):
                z[i]=a[i+len(b)-1]
                for j,q in enumerate(b):a[i+j]-=z[i]*q
            ck(not any(a),'cyclotomic polynomial recursion');a=z
    return tuple(a)
def red(x,n):
    p=cyc(n);a=list(x);l=len(p)-1
    for i in reversed(range(l,len(a))):
        q=a[i]
        for j,c in enumerate(p):a[i-l+j]-=q*c
    return tuple(a[:l])
def conv(x,y):
    n=len(x);z=[0]*n
    for i,a in enumerate(x):
        for j,b in enumerate(y):z[(i+j)%n]+=a*b
    return z
def star(x):return [x[-i%len(x)] for i in range(len(x))]
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def L(x):return tuple(6*v-x[(i-1)%len(x)]-x[(i+1)%len(x)] for i,v in enumerate(x))
def std(x,n):
    x%=n;return x if x<=n//2 else x-n

def case(n,m,ng):
    # For native trace 6, real L^{-1}: m=1 => 1/4; m=2 => [[6,2],[2,6]]/32.
    if m==1:G=4;adj=[[1]];h=2
    else:G=32;adj=[[6,2],[2,6]];h=4
    b=-4;D=n*G;w=tuple(3**((-i)%m) for i in range(m)); char=tuple(dot(row,ng) for row in adj)
    tauword=lambda x,j:(x**2+(j+1)*x**3+2*j*x)%n # finite diagonal unitary, not literal physical kick
    W=list(product(range(n),repeat=m))
    def bare(x):return dot(x,L(x))*pow(2*b,-1,n)%n
    ang={(x,j):tauword(x,j) for x,j in product(range(n),range(m))}
    def tag(r):
        r=tuple(std(t,n) for t in r)
        return (pow(n,-1,h)*dot(w,r)%h,tuple(t if abs(t)>=2 else None for t in r))
    phys=defaultdict(lambda:[0]*D); expd=defaultdict(lambda:[0]*D); pure=defaultdict(lambda:[0]*D)
    for x,y in product(W,repeat=2):
        dz=tuple(z-zp for z,zp in zip(x,y));ld=L(dz);r=tuple(std(z,n) for z in ld)
        wind=tuple((a-g)//n for a,g in zip(ld,r))
        q=tuple(dot(row,wind) for row in adj)
        uu=bare(x)-bare(y)+sum(ang[x[(j+1)%m],j]-ang[y[(j+1)%m],j] for j in range(m))
        phys[tag(r)][(G*uu+n*dot(ng,q))%D]+=1
    def dft(j,k):
        z=[0]*n
        for x in range(n):z[(ang[x,j]-k*x)%n]+=1
        return z
    records=[]
    for ks in W:
        # Distinct signed representatives of inputs on the integer Weyl lattice.
        ks=tuple(std(k,n) for k in ks)
        cc=[1]+[0]*(n-1)
        for j,k in enumerate(ks):cc=conv(cc,dft(j,k))
        hist=[0]*n
        for x in W:
            hist[(bare(x)+sum(k*x[(j+1)%m] for j,k in enumerate(ks))+dot(ng,x))%n]+=1
        hz=tuple(b*ks[i-1] for i in range(m))
        records.append((hz,conv(cc,hist)))
    possible=wrapped=nonlift=0
    for (a,wa),(b0,wb) in product(records,repeat=2):
        H=tuple(k-j for j,k in zip(a,b0));r=tuple(std(u,n) for u in H);wrap=tuple((u-v)//n for u,v in zip(H,r))
        kk,rr=tag(r);ck(kk==(-dot(w,wrap))%h,'physical deck is the wrap label')
        shift=-dot(char,r);vv=conv(wa,star(wb))
        out=expd[kk,rr];z=pure[kk,rr]
        for i,k in enumerate(vv):
            out[(G*i+shift)%D]+=k
            if not any(wrap):z[(G*i+shift)%D]+=k
        possible+=1;wrapped+=any(wrap);nonlift+=bool(kk)
    keys=set(phys)|set(expd);nz=0
    for k in keys:
        left=red([u*n**(2*m) for u in phys[k]],D);right=red(expd[k],D)
        ck(left==right,'exact signed physical profile = independent Weyl/alias decomposition')
        if k[0]:ck(not any(red(pure[k],D)),'no-alias words can never feed a nontrivial deck')
        if k[0] and any(left):nz+=1
    return dict(N=n,m=m,shadow_character=ng,physical_doubled_words=len(W)**2,weyl_pairs=possible,
                exact_profile_bins=len(keys),aliases=wrapped,nonzero_holonomy_history_pairs=nonlift,
                nonvanishing_exact_nonliftable_profile_bins=nz)
rows=[case(n,m,k) for n,m,ks in [(3,1,[(0,),(1,)]),(5,1,[(0,),(3,)]),(7,1,[(0,),(1,)]),
              (3,2,[(0,0),(1,3)]),(5,2,[(0,0),(-3,4)]),(7,2,[(0,0),(2,-5)])] for k in ks]
print(json.dumps(dict(scope='entire signed profile of explicit finite diagonal-kick unitary is verified in cyclotomic rings; this non-asymptotic toy is not the literal Hamiltonian',
 full_original_double_words=sum(x['physical_doubled_words'] for x in rows),whole_weyl_history_pairs=sum(x['weyl_pairs'] for x in rows),
 exact_joint_deck_censored_bins=sum(x['exact_profile_bins'] for x in rows),nonzero_nonliftable_bins=sum(x['nonvanishing_exact_nonliftable_profile_bins'] for x in rows),rows=rows),indent=2))
