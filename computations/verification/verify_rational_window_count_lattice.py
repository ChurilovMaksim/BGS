"""Finite exact stop-loss, cyclic charge-lattice and lower-bound controls.
Analytic transcendence of the genuine spectral monomials is a separate input."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from cmath import exp as ce
from fractions import Fraction as F
from math import gcd, pi, sin, cos, log
from random import Random
import json


def rank(cols):
    A=[list(map(F,row)) for row in zip(*cols)]
    if not A:return 0
    j=0
    for k in range(len(cols)):
        p=next((i for i in range(j,len(A)) if A[i][k]),None)
        if p is None:continue
        A[j],A[p]=A[p],A[j]
        b=A[j][k]
        A[j]=[x/b for x in A[j]]
        for i in range(j+1,len(A)):
            b=A[i][k]
            if b:A[i]=[x-b*y for x,y in zip(A[i],A[j])]
        j+=1
    return j


def histogram(points,L):
    n=len(points)
    cs=sorted(set([F(0),F(n)]+points+[(u-L)%n for u in points]))
    out=[F(0)]*(n+1)
    for a,b in zip(cs,cs[1:]):
        x=(a+b)/2
        q=sum((u-x)%n<L for u in points)
        out[q]+=(b-a)/n
    assert sum(out)==1 and sum(j*x for j,x in enumerate(out))==L
    return out


def exact():
    q=Random(1941474); cases=knots=ranks=cones=samples=uniform=0
    for n in range(3,14):
        B=2*n+1;M=B**(n+1)
        w=[M+B**j for j in range(n)];q.shuffle(w)
        d=[F(n*t,sum(w)) for t in w];p=[F(0)]
        for t in d[:-1]:p.append(p[-1]+t)
        v=[u-i for i,u in enumerate(p)]
        positive=[0]*n
        for r in range(1,n):
            D=[(p[(i+r)%n]-p[i])%n for i in range(n)]
            assert sum(D)==n*r and len(set(D))==n
            g=gcd(r,n)
            for c in range(g):
                assert sum(D[c::g])==r*n//g
            order=sorted(range(n),key=lambda j:D[j])
            S=[[int(D[i]<=D[k])-int(D[(i-r)%n]<=D[k]) for i in range(n)] for k in order[:-1]]
            assert rank(S)==n-g
            for col in S:
                for c in range(g):assert sum(col[c::g])==0
            nested=[[0]*n]+S+[[0]*n]
            for j,k in enumerate(order):
                edge=[int(i==k)-int((i-r)%n==k) for i in range(n)]
                assert [b-a for a,b in zip(nested[j],nested[j+1])]==edge
                knots+=1
            if r==1:
                last=F(n)
                for j in range(1,n):
                    L=(D[order[j-1]]+D[order[j]])/2
                    o=histogram(p,L)[0]
                    tail=n*o+(n-j)*L
                    assert last-tail==D[order[j-1]]
                    last=tail
                    samples+=1
                assert last==D[order[-1]]
            Ls={F(r),F(r)-F(1,7),F(r)+F(1,11),
                (D[order[0]]+D[order[1]])/2,(D[order[-1]]+D[order[-2]])/2}
            for L in Ls:
                C=histogram(p,L)
                G=sum(max(0,k-r)*x for k,x in enumerate(C))
                J=[i for i in range(n) if D[i]<L]
                charge=[int(i in J)-int((i-r)%n in J) for i in range(n)]
                assert G==sum(max(0,L-t) for t in D)/n
                excess=G-max(0,L-r); active=0<len(J)<n
                assert (excess>0)==active
                vx=sum(x*y for x,y in zip(v,charge))
                assert vx==sum(r-D[i] for i in J) and (vx>0)==active
                lifted=F(len(J),n)*L+sum(p[i]*charge[i] for i in range(n))/n
                assert (lifted-G).denominator==1
                if active:
                    c=q.randrange(1,20)
                    positive=[a+c*b for a,b in zip(positive,charge)]
                    cones+=1
                if L==r:
                    m=max(i for i,x in enumerate(C) if x)
                    var=sum(x*(i-r)**2 for i,x in enumerate(C))
                    assert 2*G==sum(x*abs(i-r) for i,x in enumerate(C))
                    assert var<=m*G
                    for j in range(1,2*n):
                        tr=abs(sum(ce(2j*pi*j*float(t)/n) for t in p))
                        assert tr*abs(sin(pi*j*r/n))/(2*pi*j)<=float(G)+4e-14
                    kmax=6*n; vv=0
                    for j in range(1,kmax+1):
                        tr=abs(sum(ce(2j*pi*j*float(t)/n) for t in p))
                        vv+=2*(tr*sin(pi*j*r/n)/(pi*j))**2
                    assert vv<=float(var)+8e-13
                    if r==1:assert G==C[0]
                    uniform+=1
                cases+=1
            ranks+=1
        assert sum(a*b for a,b in zip(v,positive))>0
    return dict(integrated_rank_windows=cases,directed_basis_edges=knots,
                gcd_lattice_ranks=ranks,strict_convex_cone_terms=cones,
                exact_tail_differences=samples,all_mode_tests=uniform)


def metrics():
    # A true first complex trace alone cannot force a positive limiting void:
    # moving one long arc of a clock gives exactly two non-unit gaps.
    fixed=0;high=0
    for n in (31,43,61,83,101):
        ell=n//2
        for delta in (.12,.28,.49,.79):
            p=[j+delta*(j<ell) for j in range(n)]
            d=[(p[(i+1)%n]-p[i])%n for i in range(n)]
            H=sum(max(0,x-1) for x in d)/n
            tr=abs(sum(ce(2j*pi*t/n) for t in p))
            assert abs(H-delta/n)<2e-15
            assert abs(tr-2*sin(pi*delta/n)*sin(pi*ell/n)/sin(pi/n))<3e-13
            fixed+=1
        for k in (3,5,7):
            p=[j for j in range(n-k)]+[.00037*j for j in range(1,k+1)]
            p.sort()
            d=[(p[(i+1)%n]-p[i])%n for i in range(n)]
            H=sum(max(0,x-1) for x in d)/n
            M=max(sum((t-(a-1e-8))%n<1 for t in p) for a in p)
            V=0.
            for j in range(n,2*n+1):
                w=16*max(0,1-4*abs(j/n-1.5))**2
                V+=w*abs(sum(ce(2j*pi*j*t/n) for t in p))**2/n**2
            assert H+1e-13>=V/(49*pi*pi*M)
            high+=1
    return dict(sharp_one_clock_fixtures=fixed,complete_positive_band_fixtures=high)


def para():
    # Check d arg(z^(N-k) A#/A)=N-2 Re(z A'/A) without a formal-only
    # exponential replacement, and all quantiles from one exact polynomial.
    errs=[]
    for N in (53,97,163,271):
        k=15;p=(.42+.1j,-.16+.2j,.09-.08j)
        a=[1+0j]
        for j in range(1,k+1):
            a.append(-sum(p[h-1]*a[j-h] for h in range(1,min(j,len(p))+1))/j)
        def A(z):return sum(x*z**j for j,x in enumerate(a))
        def phase(t):
            z=ce(1j*t);w=A(z)
            from math import atan2
            return N*t-2*atan2(w.imag,w.real)
        roots=[]
        for j in range(N+1):
            lo=-.2;hi=2*pi+.2
            for _ in range(52):
                m=(lo+hi)/2
                if phase(m)<2*pi*j+.27:lo=m
                else:hi=m
            roots.append((lo+hi)/2)
        gaps=[(t-s)*N/(2*pi) for s,t in zip(roots,roots[1:])]
        assert max(abs(1-x) for x in gaps)<2.1/N
        for j,pj in enumerate(p,1):
            assert abs(sum(ce(-1j*j*t) for t in roots[:-1])-pj)<7e-12
        vals=[]
        for h in range(151):
            t=2*pi*(h+.2)/151;z=ce(1j*t)
            derivative=N-2*(sum(j*x*z**j for j,x in enumerate(a))/A(z)).real
            direct=(phase(t+1e-6)-phase(t-1e-6))/(2e-6)
            assert abs(derivative-direct)<3e-7
            vals.append(abs(derivative-N-2*sum(pj*z**j for j,pj in enumerate(p,1)).real))
        errs.extend(vals)
    return dict(paraorthogonal_roots=53+97+163+271,outer_derivative_points=len(errs),
                short_prefixes=4)


def run():
    return dict(**exact(),**metrics(),**para())


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
