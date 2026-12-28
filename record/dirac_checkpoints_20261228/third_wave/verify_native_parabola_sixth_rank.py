#!/usr/bin/env python3
"""BGS-TRACE-2020 finite controls: exact offset pair energy and integer
rigidity, all composite square classes, structural six-power adverse
matching and a true native N=1681 Fourier stationary-support cross-check.
Finite observations are not a proof of the asymptotic factorial limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from fractions import Fraction as F
import json
from math import gcd, isqrt

import numpy as np


def factors(n):
    v = n; out = {}; p = 2
    while p*p <= v:
        while v % p == 0:
            out[p] = out.get(p,0)+1; v//=p
        p += 1
    if v>1: out[v]=1
    return out


def root_modulus(b):
    B=1; fs=factors(b)
    for p,a in fs.items(): B *= p**((a+1)//2)
    return B,len(fs)


def composite_square_tests():
    checked=0; four=0
    for b in list(range(1,501))+[1024,2187,256*9,8*9*25*7,16*27*7,3*5*7*11]:
        B,w=root_modulus(b); assert B*B>=b and b%B==0
        by=defaultdict(set)
        for x in range(b): by[x*x%b].add(x%B)
        maxc=max(map(len,by.values()))
        assert maxc<=4**w
        four+=int(maxc>=4)
        checked+=b
    assert four>0
    return checked,four


def divisors(n):
    out=[]
    for j in range(1,isqrt(n)+1):
        if n%j==0:
            out.append(j)
            if j*j!=n: out.append(n//j)
    return out


def differences(m, bound):
    """All (d1,d2) for d1²-d2²=m using factors, not enumerating pairs."""
    if m==0:
        for i in range(-bound,bound+1):
            yield i,i
            if i: yield i,-i
        return
    for h in divisors(abs(m)):
        for a in (h,-h):
            b=m//a
            if (a+b)%2: continue
            d1,d2=(a+b)//2,(b-a)//2
            if max(abs(d1),abs(d2))<=bound: yield d1,d2


def offsets(h):
    return [k for k in range(-2*h,2*h+1) if h<=1+abs(k)<2*h]


def independent_energy(X,Y,Q,lam2):
    """Independent coefficient reconstruction: t determines integer m, then
    divisor pairs determine slopes and the narrow base coordinate. No list
    grouping by a cut j and no exhaustive enumeration of pair-of-pairs."""
    xs,ys=offsets(X),offsets(Y); xset,yset=set(xs),set(ys)
    H=max(X,Y); db=2*(H+min(X,Y))
    inv=pow(lam2,-1,Q); ans=0
    for t in range(-2*db,2*db+1):
        m=(inv*t)%Q
        if 2*m>Q:m-=Q
        if abs(m)>db*db:continue
        for d1,d2 in differences(m,db):
            axis=xs if X<=Y else ys
            for z in axis:
                if X<=Y: x1,y1=z,z+d1
                else: x1,y1=z-d1,z
                if x1 not in xset or y1 not in yset: continue
                v2=x1+y1+t
                if (v2-d2)%2:continue
                x2=(v2-d2)//2; y2=(v2+d2)//2
                if x2 in xset and y2 in yset:ans+=1
    return ans


def local_rigidity(vals, X,Y,Q):
    H,h=max(X,Y),min(X,Y)
    ell=min(H, isqrt(h*h*H)+int(isqrt(h*h*H)**2 != h*h*H))
    chunks=defaultdict(list)
    for x,y in vals:
        narrow,long=(x,y) if X<=Y else (y,x)
        chunks[narrow<0, long//ell].append((y-x,x+y,narrow))
    detailed=nonlinear=0; mx=0
    for group in chunks.values():
        d0,v0,_=group[0]
        vec=[(d*d-d0*d0,v-v0) for d,v,_ in group]
        anchor=next(((m,t) for m,t in vec if m),None)
        if anchor is None:
            assert len(group)<=2 and all(t==0 for m,t in vec)
            continue
        m0,t0=anchor; assert t0!=0
        for m,t in vec:
            assert (m*t0-t*m0)%Q==0
            assert abs(m*t0-t*m0)<Q
            assert m*t0==t*m0
        slope=F(t0,m0);a,b=slope.numerator,slope.denominator
        B,w=root_modulus(b); rc=defaultdict(list)
        for d,v,narrow in group:
            assert (d*d-d0*d0)%b==0
            assert b*(v-v0)==a*(d*d-d0*d0)
            rc[d%B].append((d,v,narrow))
        assert len(rc)<=4**w
        assert abs(F(a*B*B,2*b))>=F(1,2)
        for rr,branch in rc.items():
            # Exact polynomial realizes EACH recorded integer edge.
            for d,v,narrow in branch:
                z=(d-rr)//B
                s=F(v0)+slope*((rr+B*z)**2-d0*d0)
                val=(s-d)/2 if X<=Y else (s+d)/2
                assert val==narrow
                detailed+=1
            assert len(branch)<=2*(2+isqrt(4*h))
        nonlinear+=int(len(group)>=3)
        mx=max(mx,len(group))
    return detailed,nonlinear,mx


def incidence_cases():
    counts=energy_num=details=nonlinear=cuts=0; peaks=[]
    for X,Y,num,den in [(1,64,1,1),(32,1,3,7),(4,32,-1,3),(8,64,1,8),
                         (16,8,7,9),(16,16,1,1),(32,32,1,1),(32,32,3,8),
                         (8,64,1,32),(64,16,1,2),(4,128,3,11)]:
        H,h=max(X,Y),min(X,Y)
        p=41; Q=1
        while Q<256*H*H*h*h: Q*=p
        lam=num*pow(den,-1,Q)%Q
        lam2=2*lam%Q
        assert gcd(lam2,Q)==1 and Q>32*H*H
        beta=17; iv=pow(2,-1,Q)
        hits=defaultdict(list)
        for x in offsets(X):
            for y in offsets(Y):
                j=(beta+(x+y)*iv+lam*(y-x)**2)%Q
                hits[j].append((x,y));counts+=1
        e2=sum(len(v)**2 for v in hits.values())
        assert e2==independent_energy(X,Y,Q,lam2)
        energy_num+=e2
        ranks=[]
        for vals in hits.values():
            # Exact upper certificate of any complex numerical rank.
            R=min(len({x for x,y in vals}),len({y for x,y in vals}))
            ranks.append(R)
            assert R<=len(vals) and R<=2*h
            if h**3>=H:
                ds,ns,_=local_rigidity(vals,X,Y,Q)
                details+=ds;nonlinear+=ns
            else:
                assert h**4<=H*h
        # Direct 6th-rank majorant and interpolation invariants for the fixture.
        m6=sum(v**6 for v in ranks)
        assert m6<=max(ranks)**4*e2
        peaks.append([X,Y,max(ranks),m6]); cuts+=len(hits)
    assert nonlinear and details and energy_num
    return counts,energy_num,details,nonlinear,cuts,peaks


def native_stationary_graph(a,b):
    """Direct Fourier projections of unit Weyl from/to primitive cycles at
    N=41². A non-square discriminant gives no stationary root mod 41 and
    a vanishing entire Fourier block. This checks orientation and the tooth
    coefficient of (x+y)/2 numerically on the actual native dilation."""
    p=41; N=p*p; T=5*p
    rt=next(x for x in range(17,N,p) if x*x%N==2)
    lam=(3+2*rt)%N
    nu=(pow(lam,5,N)-1)//p%p; kap=pow(nu,-1,p)
    cycles=[]; at={}
    for x in range(1,N):
        if x%p==0 or x in at:continue
        c=[];y=x
        while y not in at:
            at[y]=(len(cycles),len(c));c.append(y);y=lam*y%N
        assert y==x and len(c)==T
        cycles.append(c)
    assert len(cycles)==8
    gs=np.zeros((T,T),float)
    for cs in cycles:
        for ic in range(8):
            w=np.zeros((T,T),complex)
            for k,x in enumerate(cs):
                r=at.get((x+a)%N)
                if r is not None and r[0]==ic:
                    w[r[1],k]=np.exp(2j*np.pi*((x*b)%N)/N)
            ff=np.fft.ifft(np.fft.fft(w,axis=0),axis=1)
            gs+=abs(ff)**2
    ls=np.arange(T)
    delta=((a*b-kap*(ls[:,None]-ls))**2-4*a*b*kap*ls)%p
    sq={x*x%p for x in range(p)}
    nc=~np.isin(delta,list(sq))
    assert np.max(gs[nc])<1.e-20 and np.max(gs[delta==0])>1.e-4
    qlam=kap*pow(4*a*b,-1,p)%p
    beta=a*b*pow(4*kap,-1,p)%p
    for j in (0,T//2,T-1):
        x=j-ls[:,None];y=j-ls
        para=(beta+(x+y)*pow(2,-1,p)+qlam*(y-x)**2-j)%p
        assert np.array_equal(para==0,delta==0)
    return [int(np.sum(nc)),int(np.sum(delta==0)),float(np.max(gs[nc]))]


def structural_adverse():
    out=[]
    for H in (4096,16384,65536,262144):
        ds=[d for d in range(2,2*isqrt(H)+2,2) if 12*H<=10*d*d<=13*H]
        assert len(ds)>=isqrt(H)//120
        count=61*H//20-3*H+1
        Q=41**(H.bit_length());assert Q>H**4
        for j in (3*H,3*H+7,61*H//20):
            pairs=[(j-d*d-d//2,j-d*d+d//2) for d in ds]
            assert len({x for x,y in pairs})==len({y for x,y in pairs})==len(ds)
            assert all(H<=1+x<2*H and H<=1+y<2*H for x,y in pairs)
            assert all((2*j-x-y-2*(y-x)**2)%Q==0 for x,y in pairs)
        assert count*len(ds)**6>0
        out.append([H,count,len(ds)])
    return out


def main():
    squares,multi=composite_square_tests()
    offsets0,ener,details,nonlinear,cuts,peaks=incidence_cases()
    check=[native_stationary_graph(1,1),native_stationary_graph(2,-1)]
    adverse=structural_adverse()
    print(json.dumps({"composite_square_residues":squares,"composite_four_class_examples":multi,
            "signed_dyadic_offsets":offsets0,"exact_paired_energy":ener,"occupied_cuts":cuts,
            "verified_progression_points":details,"nonlinear_chunk_controls":nonlinear,
            "native_1681_nonsquare_zero_blocks_and_caustics":check,"box_peaks":peaks,
            "structural_adverse_H_cuts_matching":adverse,"scope":"finite controls only"},
            sort_keys=True))


if __name__=="__main__":
    main()
