#!/usr/bin/env python3
"""Exact native smooth-force cumulant hierarchy tests through order six.
Connected sorted clocks are certified finite by the Pell projection proof.
No finite field, cancellation tolerance, numerical integration, or floats."""
import hashlib
import json
from collections import defaultdict, Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, comb
from pathlib import Path
import replay_edge_sine_variance as sine

coeff, atan_bounds, fixed, need = sine.coeff, sine.atan_bounds, sine.fixed, sine.need


def add(z,w):return z[0]+w[0],z[1]+w[1]
def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
@lru_cache(None)
def power(s):
    if s==0:return 1,0
    a,b=power(abs(s)-1)
    return 3*a+4*b, (1 if s>0 else -1)*(2*a+3*b)
def image(n,s):
    a,b=power(s); k,l=n
    return a*k+b*l,2*b*k+a*l


def native():
    raw={}
    for k in range(-9,10):
        for l in (-1,0,1):
            a,b=coeff(k,l)
            if (k-l)*(abs(a)+abs(b)):raw[k,l]=(-(k-l)*b,(k-l)*a)
    return raw
RAW=native()


@lru_cache(None)
def fourier(clocks):
    # All transported force factors have these clocks in one common coordinate.
    if len(clocks)==1:return {image(n,clocks[0]):z for n,z in RAW.items()}
    tab=fourier(clocks[:-1]);end=fourier(clocks[-1:])
    out=defaultdict(lambda:(0,0))
    for (k,l),z in tab.items():
        for (u,v),w in end.items():
            n=k+u,l+v
            out[n]=add(out[n],mul(z,w))
    return {n:z for n,z in out.items() if z!=(0,0)}


def moment(clocks):
    m=len(clocks)//2; left=clocks[:m]; right=clocks[m:]
    # Two dictionaries on either side of the middle gap. Use the smaller
    # right/left size in the iteration; negative clocks and inverse matrix
    # are exact inverse transforms over Z².
    a,b=left[-1],right[0]; g=b-a
    ltab=fourier(tuple(t-a for t in left));rtab=fourier(tuple(t-b for t in right))
    if len(ltab)<len(rtab):
        ltab,rtab=rtab,ltab;g=-g
    aa,bb=power(g); cc=2*bb
    x=y=0
    lookup=ltab.get
    for (k,l),(u,v) in rtab.items():
        z=lookup((-aa*k-bb*l,-cc*k-aa*l))
        if z is not None:
            xx,yy=z;x+=xx*u-yy*v;y+=xx*v+yy*u
    need(y==0,'imaginary moment vanished by Hermitian symmetry')
    return x


def partitions(seq):
    if not seq:yield ();return
    first,*other=seq
    for p in partitions(other):
        yield ((first,),)+p
        for i,b in enumerate(p):
            yield p[:i]+((first,)+b,)+p[i+1:]


def proper_nontrivial(p):
    return [b for b in partitions(tuple(range(p))) if len(b)>1 and all(len(a)>=2 for a in b)]


def offset(ts):
    return tuple(t-ts[0] for t in ts)


def signed_fixed(q,d,up=False):
    if q<0:return '-'+fixed(-q,d,not up)
    return fixed(q,d,up)


def finite_quartic(T):
    c=defaultdict(lambda:(0,0))
    for t in range(T):
        for n,z in RAW.items():
            label=image(n,t);c[label]=add(c[label],z)
    pair=defaultdict(lambda:(0,0))
    for (k,l),z in c.items():
        for (u,v),w in c.items():
            label=k+u,l+v;pair[label]=add(pair[label],mul(z,w))
    v0=pair[0,0]
    need(v0[1]==0,'variance is real')
    return sum(a*a+b*b for a,b in pair.values())-3*v0[0]**2


def direct_higher(T):
    one=defaultdict(lambda:(0,0))
    for t in range(T):
        for n,z in RAW.items():
            label=image(n,t);one[label]=add(one[label],z)
    def conv(left,right):
        out=defaultdict(lambda:(0,0))
        for (k,l),z in left.items():
            for (p,q),w in right.items():
                n=k+p,l+q;out[n]=add(out[n],mul(z,w))
        return {n:z for n,z in out.items() if z!=(0,0)}
    two=conv(one,one);three=conv(two,one)
    def norm(P):return sum(x*x+y*y for x,y in P.values())
    m5=sum(x*u+y*v for n,(x,y) in two.items() for u,v in [three.get(n,(0,0))])
    M=[1,0,two[0,0][0],three.get((0,0),(0,0))[0],norm(two),m5,norm(three)]
    K=[0]
    for j in range(1,7):
        K.append(M[j]-sum(comb(j-1,k-1)*K[k]*M[j-k] for k in range(1,j)))
    return {p:K[p] for p in (5,6)}


def main():
    s0,s1=Q(1414,1000),Q(1415,1000); la=3+2*s0
    need(s0*s0<2<s1*s1 and Q(5)<la,'chosen rigorous unit lower bound')
    for k,l in RAW:
        for i in (-1,1):
            a,b=sorted((s0*k+i*l,s1*k+i*l))
            need(max(abs(a),abs(b))<13 and (b<-Q(2,5) or a>Q(2,5)),'all absolute outer projections')
    # For p=2, all unequal clocks have vanishing covariance; already
    # independently implied by tested native support/weight on the first lag.
    need(all(image(n,1) not in RAW for n in RAW) and la**2>13/Q(2,5),'exact pair lag cutoff')
    connected={2:{(0,0):sum(x*x+y*y for x,y in RAW.values())}}
    refs={};rowinfo={}
    alllags={2:sum(connected[2].values())}
    for p in range(3,7):
        limits=[]
        for a in range(1,p):
            b=p-a
            B=13*13*a*b
            if min(a,b)==1:B=min(B,Q(13*max(a,b),Q(2,5)))
            j=0
            while la**(j+1)<=B:j+=1
            limits.append(j)
        table={};nrows=0; weighted=0;constant=0; parts=proper_nontrivial(p)
        for gaps in product(*(range(1+m) for m in limits)):
            times=[0]
            for g in gaps:times.append(times[-1]+g)
            ts=tuple(times);value=moment(ts);nrows+=1
            for part in parts:
                term=1
                for indices in part:
                    q=offset(tuple(ts[j] for j in indices))
                    term*=connected[len(indices)].get(q,0)
                    if not term:break
                value-=term
            if value:
                table[ts]=value
                m=factorial(p)
                for n in Counter(ts).values(): m//=factorial(n)
                weighted+=m*value
                constant-=ts[-1]*m*value
        connected[p]=table;alllags[p]=weighted
        refs[p]=Q(weighted,4000**p)
        rowinfo[p]=dict(adjacent_gap_limits=limits,enumerated_sorted_rows=nrows,
                        nonzero_connected_sorted_rows=len(table),
                        affine_from_T_ge=max(ts[-1] for ts in table),integer_slope=weighted,
                        integer_intercept=constant,
                        cumulant_over_pi_to_order=str(refs[p]))
    need(refs[3]==Q(776607,400000000) and refs[4]==Q(-37214766588597297,64000000000000),
         'independent prior skew and quartic values')
    # Separate exact finite-T Haar square/convolution without clock/cumulant table.
    check={}
    for T in (1,5,8,9,10,11,13):
        true=finite_quartic(T)
        cmp=0
        for ts,z in connected[4].items():
            m=24
            for n in Counter(ts).values():m//=factorial(n)
            cmp+=max(0,T-ts[-1])*m*z
        need(cmp==true,'independent direct fourth finite-time cumulant')
        check[T]=true
    extra={}
    for T in (1,3,5):
        d=direct_higher(T)
        for p,true in d.items():
            cmp=0
            for ts,z in connected[p].items():
                m=factorial(p)
                for n in Counter(ts).values():m//=factorial(n)
                cmp+=max(0,T-ts[-1])*m*z
            need(cmp==true,'independent direct fifth/sixth finite cumulant')
        extra[T]=d
    a,b=atan_bounds(Q(1,5),48);d,e=atan_bounds(Q(1,239),20)
    pi0,pi1=16*a-4*e,16*b-4*d
    # Refined joint source and pressure polydisk guards in the analytic note.
    # exp(.07)<1/(1-.07), primitive sup≤2*(44/7)*5*exp(.07).
    bound=2*Q(44,7)*5/(1-Q(7,100))
    need(bound<70 and 2*(Q(44,7)*10)**2/(1-Q(7,100))<9000,'Fourier strip source and Hessian')
    need(2*(Q(44,7)**2)*50/(1-Q(7,100))*2*3<50000 and 9000*Q(2,10**19)<Q(1,10),'short flow derivative')
    need(200**3*50000<800**4 and 100+800+5+1<1000,'Holder interpolation')
    need(1000*(1+Q(8,5))/(1-Q(3,10))<4000 and Q(200,1-Q(1,5))==250,'full phase bounds')
    need(32000+251*4000<1100000 and Q(1,1000)>Q(2,10**19)*4000,'cosine source bounds')
    need(2**2*4000**3*2<10**(38-26),'sine correction C^alpha < 1e-26')

    # w=100*(1e11*2R + 3.3e6*2Sc + 3000*2Ss) <.00127.
    w=100*(Q(2,10**8)+Q(66,10**7)+Q(6,10**6))
    need(w<Q(127,10**5) and 9*w/(1-w)<Q(1,80),'fixed-code joint perturbation')
    z0=Q(1,10**9);t_ratio=Q(1,10**61)
    allbounds={}
    for p,coef in refs.items():
        err=Q(6,100)*factorial(p)*z0**(-p)*t_ratio/(1-t_ratio)
        x,y=sorted((coef*pi0**p,coef*pi1**p));lo,hi=x-err,y+err
        need(lo>0 or hi<0,'literal signs independently enclosed')
        allbounds[p]=dict(bare_outward=[signed_fixed(x,17),signed_fixed(y,17,True)],
                          literal_outward=[signed_fixed(lo,15),signed_fixed(hi,15,True)],
                          literal_error_bound_exact=str(err),sign=('positive' if lo>0 else 'negative'))
    # Standardized *fourth* cumulant, negative. Use positive magnitudes.
    q=refs[4];e4=Q(6,100)*24*z0**(-4)*t_ratio/(1-t_ratio)
    vals=sorted((q*pi0**4,q*pi1**4));lo4,hi4=vals[0]-e4,vals[1]+e4
    v=Q(3196587,160000);e2=Q(6,100)*2*z0**(-2)*t_ratio/(1-t_ratio)
    vlo,vhi=v*pi0**2-e2,v*pi1**2+e2
    ex=(lo4/vlo**2,hi4/vhi**2)
    need(Q(-145681,100000)<ex[0]<ex[1]<Q(-145680,100000),'actual excess kurtosis coefficient')
    print(json.dumps(dict(status='PASS',native_support=len(RAW),orders=rowinfo,physical=allbounds,
        finite_direct_quartic_integers=check,finite_direct_fifth_and_sixth_integers=extra,
        literal_excess_kurtosis_coefficient_outward=[signed_fixed(ex[0],14),signed_fixed(ex[1],14,True)],
        non_claim='Bare harmonic algebra and literal pressure margins only. No numerical proof of limiting law or eigenphase statistics.',
        self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2,sort_keys=True))


if __name__=='__main__':main()
