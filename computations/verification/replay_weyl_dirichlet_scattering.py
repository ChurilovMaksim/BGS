#!/usr/bin/env python3
"""Independent exact one-path shooting, bounded-discrepancy counts and complete bare two-ended Weyl transport."""
from collections import defaultdict,Counter
from itertools import product
import random,json

def ck(ok,ctx):
    if not ok:raise ArithmeticError(ctx)
def seq(l):
    s=[0,1]
    for _ in range(l):s.append(6*s[-1]-s[-2])
    return s
def ct(x,n):
    x%=n;return x if 2*x<n else x-n
def wave(v):return (3*v[0]+2*v[1],4*v[0]+3*v[1])
def support(n,l,vv,hs):
    u=seq(l);U=u[l];V=u[l-1];(k,z)=vv[0];(K,Z)=vv[-1];A=-z;B=-Z;H=[0]+[4*hs[i-1][0]-3*hs[i-1][1]+hs[i][1] for i in range(1,l)]+[0];d1=-vv[1][1]
    src=sum(u[l-i]*H[i] for i in range(1,l));pre=U*d1-V*A-B-src;ck(pre%n==0,'unwrapped label integer');t=pre//n%U
    rs=V*A+B+n*t+src;ck(rs%U==0 and (rs//U-d1)%n==0,'true two-ended lifted orbit')
    dr=U*(-vv[-2][1])-A-V*(B+n*t)-sum(u[i]*H[i] for i in range(1,l));ck(dr%(n*U)==0,'right Green endpoint congruence')
    j=max([0]+[max(abs(p),abs(y)) for p,y in hs]);m=n*U
    r1=abs(ct(n*t+U*(4*k-3*A)+V*A+B,m));r2=abs(ct(n*V*t+(V-3*U)*B+A-4*K*U,m));
    ck(r1<=4*j*U and r2<=11*j*U,'two endpoint bands with native tested maximum norm')
    bad=abs(ct(n*V*t+(V-3*U)*B+A+4*K*U,m))>11*j*U
    return t,bad

def random_cases():
    rng=random.Random(155121);rows=[];choices=[(s*k,v) for k in [0,1,6,7,8] for s in (-1,1) for v in (-1,1)]+[(s*k,0) for k in (1,5,6,7,8,9) for s in (-1,1)]
    for n in (3,9,83,1009,65537,1000000007):
        nstep=wrong=active=0
        for l in (2,3,7,20,61,103):
            for i in range(120):
                k,z=ct(rng.randrange(n),n),ct(rng.randrange(n),n);vv=[(k,z)];hs=[]
                for _ in range(l):
                    K,Z=wave((k,z));ht=(0,0)
                    for _ in range(rng.randrange(4)):
                        h=rng.choice(choices);p,w=h
                        if (p*Z-w*K)%n:K+=p;Z+=w;ht=(ht[0]+p,ht[1]+w);active+=1
                    k,z=ct(K,n),ct(Z,n);vv.append((k,z));hs.append(ht)
                t,bad=support(n,l,vv,hs);wrong+=bad;nstep+=l
        rows.append(dict(N=n,flights=nstep,nonzero_native_insertions=active,wrong_exit_sign_outside_band=wrong))
    return rows

def raw_t(n,l,x,y):
    u=seq(l);d=[a-b for a,b in zip(x,y)];A=ct(d[0],n);B=ct(d[-1],n);r=[ct(6*d[i]-d[i-1]-d[i+1],n) for i in range(1,l)];s=sum(u[l-i]*r[i-1] for i in range(1,l));q=u[l]*d[1]-u[l-1]*A-B-s;ck(q%n==0,'true centered geometric label');return q//n%u[l]
def red(v,n):
    p=([1,-1,1] if n==3 else [1,-1,1,-1,1] if n==5 else [1,-1,1,-1,1,-1,1] if n==7 else [1,0,0,-1,0,0,1]);a=list(v);h=len(p)-1
    for i in range(2*n-1,h-1,-1):
        t=a[i]
        if t:
            for j,c in enumerate(p):a[i-h+j]-=t*c
    return tuple(a[:h])
def bare(n,l):
    w=list(product(range(n),repeat=l+1));iv=pow(8,-1,n);p0=[(-iv*sum(3*b*b-2*a*b+3*a*a for a,b in zip(x,x[1:])))%n for x in w];group=defaultdict(Counter);U=seq(l)[l]
    for i,x in enumerate(w):
        for j,y in enumerate(w):
            z=ct(y[0]-x[0],n);Z=ct(y[-1]-x[-1],n);t=raw_t(n,l,x,y);group[z,Z,t][x[0],x[-1],(p0[i]-p0[j])%n]+=1
    keys=0;good=0;deep=0;actual=set();false=0
    for (z,Z,t),v in group.items():
        for k in map(lambda x:ct(x,n),range(n)):
            vv=[(k,z)];v0=(k,z)
            for _ in range(l):v0=wave(v0);vv.append(tuple(ct(zv,n) for zv in v0))
            expected,_=support(n,l,vv,[(0,0)]*l);Kp,Zp=vv[-1];a=(v0[0]-Kp)//n;b=(v0[1]-Zp)//n;sign=(-1 if (Kp*b+Zp*a+n*a*b)%2 else 1)
            for K in map(lambda x:ct(x,n),range(n)):
                h=[0]*(2*n)
                for (i,j,vp),s in v.items():h[(2*vp+k*(2*i+z)-K*(2*j+Z))%(2*n)]+=s
                r=red(h,n);apply=(K==Kp and Z==Zp and t==expected);want=sign*n**(l+1) if apply else 0
                ck(r==(want,)+tuple(0 for a in range(len(r)-1)),'complete individual bare Weyl transport in exact t and sign')
                if apply:actual.add((k,z));good+=1;deep+=bool(t)
                keys+=1
    ck(len(actual)==n*n and good==n*n,'no missing state');return dict(N=n,ell=l,doubled_spatial_words=len(w)**2,full_character_cells=keys,allowed=good,nonprincipal=deep)

def discrepancy():
    rg=random.Random(99119);tested=0;maxer=[0,1];max_digit=0
    for l in (2,3,4,5,6,7,8):
        u=seq(l);U=u[l];V=u[l-1]
        for _ in range(18):
            x=rg.randrange(U);a=rg.randrange(1,U+1);y=rg.randrange(U);b=rg.randrange(1,U+1)
            count=sum((V*(x+j)-y)%U<b for j in range(a));en=abs(U*count-a*b);ck(en<=60*(1+l)*U,'uniform two-window discrepancy')
            if en*maxer[1]>maxer[0]*U:maxer=[en,U]
            L=a
            for u0 in reversed(u[1:l+1]):
                q,L=divmod(L,u0);max_digit=max(max_digit,q)
            ck(L==0,'greedy interval partition');tested+=1
    return dict(integer_rectangles=tested,maximum_absolute_discrepancy_rational=maxer,maximum_greedy_digit=max_digit)
if __name__=='__main__':
    r=random_cases();b=[bare(n,l) for n,l in [(3,2),(3,3),(3,4),(5,2),(5,3),(7,2),(9,2)]]
    print(json.dumps(dict(scope='exact physical Lie-path endpoint filters and full bare signed Weyl matrices on actual centered spatial path labels, including all quarter phases',real_native_flights=sum(z['flights'] for z in r),random_paths=r,
         bare_doubled_words=sum(z['doubled_spatial_words'] for z in b),bare_exact_weyl_cells=sum(z['full_character_cells'] for z in b),bare=b,discrepancy=discrepancy()),indent=2))
