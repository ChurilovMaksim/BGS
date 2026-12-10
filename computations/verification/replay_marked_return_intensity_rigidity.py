#!/usr/bin/env python3
"""Exact native shifts, finite Weyl first-return jets, and rational enclosures."""
import json
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import lcm


def need(v, msg):
    if not v:
        raise ArithmeticError(msg)


@lru_cache(None)
def pell(n):
    if n < 0:
        u,v = pell(-n); s = (-1)**(-n)
        return s*u, -s*v
    if n == 0:
        return 1,0
    a,b = pell(n//2)
    a,b = a*a+2*b*b,2*a*b
    return (a+2*b,a+b) if n%2 else (a,b)


def add(a,b): return a[0]+b[0], a[1]+b[1]
def mul(a,b): return a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def neg(a): return -a[0],-a[1]


def shift(m, j):
    u,v = pell(m); a,b = pell(m-2*j)
    return (Q(a,2*u),-Q(b,2*u)) if m%2 else (Q(b,2*v),-Q(a,4*v))


def shift_control():
    count = 0
    for m in range(1,111):
        u,v=pell(m); den=add((1,0),neg(pell(-2*m)))
        curr = shift(m,0); word_den=1
        for j in range(m):
            x,y=shift(m,j); need((x,y)==curr,"toral recurrence")
            curr=3*x+4*y,2*x+3*y
            a,b=pell(-2*j),pell(-2*(m-j))
            # Compare before division to exact original geometric expression in Q(sqrt(2)).
            need(mul((x,0),den)==mul((Q(1,2),0),add(a,neg(b))),"two physical x arms")
            need(mul((y,0),den)==mul((0,-Q(1,4)),add(a,b)),"two physical y arms")
            word_den=lcm(word_den,x.denominator,y.denominator); count+=1
        x,y=shift(m,0)
        need(x==Q(1,2) and curr==(x-1,y) and curr==shift(m,m),"wrap shift")
        need(word_den==(2*u if m%2 else 4*v),"least entire-word denominator")
    return count


def raw():
    # r=(1-cos(7q))(1+cos q), times the native finite trigonometric kick.
    h={0:Q(1),1:Q(1,2),7:-Q(1,2),6:-Q(1,4),8:-Q(1,4)}
    def a(k):return h.get(abs(k),Q(0))
    c={}
    for k in range(-9,10):
        for l in (-1,0,1):
            if l: z=-3*a(k)/1000,-4*l*a(k)/1000
            else:z=a(k)/10+(Q(1,2) if abs(k)==7 else 0)-(Q(1,10) if not k else 0),-(a(k-1)-a(k+1))/200
            if z!=(0,0):c[k,l]=z
    need(len(c)==32 and c[7,0]==(Q(9,20),0),"native 32 Weyl terms")
    return c


def cos_coeffs(r,m):
    """Expand actual transported raw symbols and compare squared HS norms.
    Returns cosine coefficients of D_m/N^2, not the proof's endpoint approximation."""
    N=pell(r)[0]; c=raw(); sh=[shift(m,j) for j in range(m)]
    bins=defaultdict(list)
    for (k,l),(a,b) in c.items():
        w=(k%N,l%N)
        for x,y in sh:
            bins[w].append((a,b,(k*x+l*y)/N))
            w=((3*w[0]+2*w[1])%N,(4*w[0]+3*w[1])%N)
        need(w==(k%N,l%N),"whole returned raw orbit")
    d=defaultdict(Q)
    for v in bins.values():
        for i,(a,b,t) in enumerate(v):
            for e,f,s in v[:i]:
                h=(t-s)%1
                h=min(h,1-h)
                if h: d[h]+=2*(a*e+b*f)
    return {h:c for h,c in d.items() if c}


def jet_interval(N, d):
    # Global x²/2-x⁴/24 ≤ 1-cos x ≤ x²/2; fixed rational bounds on pi.
    plo,phi=Q(314159,100000),Q(355,113)
    lo,hi=Q(0),Q(0)
    for h,c in d.items():
        a=2*plo**2*h**2-(2*phi*h)**4/24; b=2*phi**2*h**2
        if c<0:a,b=b,a
        lo+=c*a;hi+=c*b
    return N*N*lo,N*N*hi


def main():
    sh=shift_control()
    # Sparse cyclotomic word jets in the actual native dimensions, not giant dense matrices.
    rows=[]; words=pairs=0
    for r,qs in [(23,(1,2,3,7)),(25,(1,2,3)),(27,(1,2)),(47,(1,2,3)),(73,(1,2)),(105,(1,2))]:
        N=pell(r)[0]; last=None; row=[]
        for q in qs:
            d=cos_coeffs(r,q*r);lo,hi=jet_interval(N,d)
            if q==1:
                need(d=={Q(1,N):-Q(7,10**6)},"exact complete first-return cosine polynomial")
                need(-Q(14,100000)<lo<hi<0,"negative jet")
            else:
                need(0<lo<hi,"further-return positive jet")
            if last:
                need(lo-last[1]>79*(q-last[0]),"strictly separated exact jet intervals");pairs+=1
            last=(q,hi);words+=1
            row.append([q,len(d),int(lo*10**6//1),int(-(-hi*10**6//1))])
        rows.append({"r":r,"N":str(N),"q_nonzero_cosine_terms_jet_lower_upper_millionths":row})
    need(52000*23*40 < 5**11,"0.025 peak")
    need(2*1025*8200 < pell(23)[0]**2 and 32800+18433<52000,"endpoint constants")
    need(2*Q(3969,100)-Q(1,20)>79,"adjacent return lower bound")
    need(-14*Q(355,113)**2/10**6 > -Q(14,100000),"first-return size")
    return {"rational_shifts_verified":sh,"exact_word_denominators_verified":110,
        "finite_native_word_jets":words,"strict_return_jumps":pairs,"rows":rows,
        "units":"D is the tau^2 coefficient of the raw physical energy contrast divided by N^2. No coupling-value sign is asserted."}


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
