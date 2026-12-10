#!/usr/bin/env python3
"""Finite exact checks for reducing distinct-frequency joinings to static transport."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
from fractions import Fraction as Q
import hashlib, itertools, json, math
from pathlib import Path
from time import perf_counter


def add(z,w):return (z[0]+w[0],z[1]+w[1])
def sub(z,w):return (z[0]-w[0],z[1]-w[1])
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def sm(c,z):return (c*z[0],c*z[1])
def norm2(z):return z[0]**2+z[1]**2
def sq(z):return mul(z,z)
roots=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1))]
zero=(Q(0),Q(0));one=(Q(1),Q(0))


def transport_symmetrization():
    # Finite Haar analog of two distinct frequencies, 1 and 2, on H=C4²;
    # K acts with the first and SECOND powers (not two identical signs).
    # A represented by (orbit_number,s), z represented by (phase1,phase2).
    centers=[((Q(1,7),Q(0)),(Q(1,7),Q(0))),
             ((Q(2,5),Q(1,5)),(Q(-3,10),Q(1,10)))]
    def val(key):
        o,s,p,q=key
        return (mul(centers[o][0],roots[(p-s)%4]),
                mul(centers[o][1],roots[(q-2*s)%4]))
    def rot(key,v):
        o,s,p,q=key
        return (o,(s+v)%4,(p+v)%4,(q+2*v)%4)
    couplings=products=kernels=0
    for amp in range(1,16,2):
        for off in range(16):
            raw=[]
            for j in range(16):
                idx=(amp*j+off)%16
                raw.append((j//8,j%4,idx//4,idx%4))
            M=Counter(raw)
            Mbar=Counter(rot(k,v) for k in raw for v in range(4))
            assert sum(M.values())==16 and sum(Mbar.values())==64
            for z in itertools.product(range(4),repeat=2):
                assert sum(n for k,n in Mbar.items() if k[2:]==z)==4
            for a in itertools.product(range(2),range(4)):
                assert sum(n for k,n in Mbar.items() if k[:2]==a)==8
            for key in raw:
                for v in range(4):
                    assert val(key)==val(rot(key,v));products+=1
            for key,n in Mbar.items():
                for v in range(4):
                    assert Mbar[rot(key,v)]==n
                    # All equal source row sums above: equality is exactly
                    # equivariance of z|a for this finite disintegration.
                    kernels+=1
            couplings+=1
    return dict(exact_arbitrary_couplings=couplings,pointwise_mixed_product_checks=products,
                exact_conditional_kernel_equivariances=kernels)


def chord_moments():
    dirs=[roots[2]]
    for t in map(Q,[-3,-2,-1,Q(-1,2),0,Q(1,3),Q(1,2),1,2,3]):
        dirs.append(((1-t*t)/(1+t*t),2*t/(1+t*t)))
    assert all(norm2(x)==1 for x in dirs)
    boundary=inner=0
    for x,y in itertools.combinations(dirs,2):
        if x==y:continue
        for p in (Q(1,7),Q(2,7),Q(1,2),Q(4,5)):
            u=add(sm(p,x),sm(1-p,y));v=add(sm(p,sq(x)),sm(1-p,sq(y)))
            assert norm2(sub(v,sq(u)))==(1-norm2(u))**2
            boundary+=1
    for x,y in dirs:
        if y==0:continue
        for t in (Q(1,7),Q(1,4),Q(1,2),Q(2,3),Q(4,5)):
            raw=[(t*(1+x)/2,one),(t*(1-x)/2,roots[2]),((1-t)/2,(x,y)),((1-t)/2,(x,-y))]
            for point in dirs:
                u=zero;v=zero
                for p,z in raw:
                    h=mul(z,point)
                    u=add(u,sm(p,h));v=add(v,sm(p,sq(h)))
                assert u==sm(x,point)
                assert norm2(sub(v,sq(u)))<(1-norm2(u))**2
                assert v==mul(sq(point),(x*x+(2*t-1)*(1-x*x),0))
                inner+=1
    return dict(exact_harmonic_boundary_chords=boundary,exact_harmonic_disk_interior_measures=inner)


def remainder36(terms):
    # Phi_36(x)=x^12 - x^6 + 1. Mod x^36-1 first.
    p=[0]*36
    for i,w in terms:p[i%36]+=w
    for d in reversed(range(12,36)):
        c=p[d];p[d]=0;p[d-6]+=c;p[d-12]-=c
    return tuple(p[:12])


def spectral_motif():
    motif=[0,2,14,26,4,16,28]
    # Seven distinct positions in a period-seven cell, in 36ths of that period.
    assert len(set(motif))==7
    for m in (1,2):
        assert remainder36([(a*m,1) for a in motif])==(1,)+(0,)*11
    exact=0
    for M in (1,2,5,16,41):
        for weights in [(1,0,0,0),(1,1,0,0),(1,0,1,0),(2,3,5,4),(1,2,3,4),(7,3,1,5)]:
            # One large contiguous domain for each quarter-phase; only O(1)
            # seams as M grows. Circle length N=7M*sum(weights).
            for m in (1,2):
                actual=[(m*(x+9*s),M*w) for s,w in enumerate(weights) for x in motif]
                expected=[(m*9*s,-M*w) for s,w in enumerate(weights)]
                assert remainder36(actual+expected)==(0,)*12
                exact+=1
    a=Q(1,7);raw_defect=abs(-a-a*a);raw_budget=1-a*a
    assert raw_defect<raw_budget and abs(Q(-1)-Q(1)**2)>1-Q(1)**2
    return dict(exact_motif_raw_harmonics=2,exact_phase_domain_trace_identities=exact,
                forbidden_profile=['1/7','-1/7'],raw_defect=str(raw_defect),
                raw_budget=str(raw_budget),normalized_defect='2',normalized_budget='0')


def zcon(z):return (z[0],-z[1])
def zdiv(x,y):return sm(Q(1)/norm2(y),mul(x,zcon(y)))
def zpow(z,n):
    if n<0:return zcon(zpow(z,-n))
    u=one
    for _ in range(n):u=mul(u,z)
    return u


def detz(A):
    A=[list(r) for r in A];D=one;n=len(A)
    for i in range(n):
        pos=next((k for k in range(i,n) if A[k][i]!=zero),None)
        if pos is None:return zero
        if pos!=i:A[i],A[pos]=A[pos],A[i];D=sm(-1,D)
        a=A[i][i];D=mul(D,a)
        for k in range(i+1,n):
            if A[k][i]==zero:continue
            u=zdiv(A[k][i],a)
            for l in range(i+1,n):A[k][l]=sub(A[k][l],mul(u,A[i][l]))
            A[k][i]=zero
    return D


def toeplitz_completion():
    nodes=[one,roots[1],roots[2],roots[3],(Q(3,5),Q(4,5)),(Q(-5,13),Q(12,13))]
    checks=zero_dets=ranks=shifts=0
    for d in range(1,6):
        for count in range(1,7):
            denom=Q(count*(count+1)//2)
            ms=[]
            for l in range(d+1):
                u=zero
                for j in range(count):u=add(u,sm(Q(j+1)/denom,zpow(nodes[j],l)))
                ms.append(u)
            T=[[ms[s-r] if s>=r else zcon(ms[r-s]) for s in range(d+1)] for r in range(d+1)]
            for r in range(d):
                for s in range(d):
                    assert T[r+1][s+1]==T[r][s];shifts+=1
            rk=0
            for n in range(1,d+2):
                for ix in itertools.combinations(range(d+1),n):
                    v=detz([[T[r][s] for s in ix] for r in ix])
                    assert v[1]==0 and v[0]>=0
                    checks+=1
                    if v[0]>0:rk=max(rk,n)
                    else:zero_dets+=1
            assert rk==min(d+1,count);ranks+=1
    # Phi_12(x)=x^4-x²+1. Five exact simple motif positions, for which
    # the normalized first harmonic is hidden while latent m1 is forced to 1.
    def rem12(m):
        p=[0]*12
        for e0 in [0,4,8,3,9]:p[(m*e0)%12]+=1
        for i in reversed(range(4,12)):
            c=p[i];p[i]=0;p[i-2]+=c;p[i-4]-=c
        return p[:4]
    assert [rem12(m) for m in (1,2,3)]==[[0,0,0,0],[-2,0,0,0],[3,0,0,0]]
    bad=[[one,one,one],[one,one,zero],[one,zero,one]]
    assert detz(bad)==(-1,0)
    good=[[one for j in range(4)] for i in range(4)]
    assert detz(good)==zero
    return dict(exact_PSD_principal_minors=checks,vanishing_minors=zero_dets,
                rank_and_support_checks=ranks,exact_Gram_shift_equalities=shifts,
                missing_harmonic_motif=['0','-2/5','3/5'],
                invalid_fill_principal_minor='-1',required_latent_first_moment='1')


if __name__=='__main__':
    t=perf_counter()
    d=dict(script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     static_coupling=transport_symmetrization(),harmonic_disk=chord_moments(),actual_periodic_motif=spectral_motif(),toeplitz=toeplitz_completion())
    d['elapsed_seconds']=round(perf_counter()-t,6);d['status']='PASS'
    print(json.dumps(d,indent=2,sort_keys=True))

