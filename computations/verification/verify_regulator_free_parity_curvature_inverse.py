"""Finite exact parity curvature, inverse/collision controls, deterministic
prefix restoration and true tent-packet comparison fixtures. No asymptotic
native pair statistic is evaluated by these finite synthetic tests."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from bisect import bisect_left
from cmath import exp as ce
from fractions import Fraction as F
from itertools import permutations,product
from math import cos,exp,pi,sin,sqrt
from random import Random
import json


def parity(g,L):
    H=sum(g);points=[0]
    for v in g[:-1]:points.append(points[-1]+v)
    cuts=sorted(set([0,H]+points+[(u-L)%H for u in points]))
    out=F(0)
    for a,b in zip(cuts,cuts[1:]):
        x=F(a+b,2)
        out+=F(b-a,H)*((-1)**sum((u-x)%H<=L for u in points))
    return out


def atoms(g,R=None):
    n=len(g);out={}
    for i in range(n):
        d=0
        for h in range(1,n):
            d+=g[(i+h-1)%n]
            if R is None or d<R:out[d]=out.get(d,0)+(1 if h%2 else -1)
    return {d:v for d,v in out.items() if v}


def exact_curvature():
    rng=Random(22691742)
    knots=permtests=Freq=hidden=0
    for N in (3,5,7,9):
        B=2*N+1;M=B**(N+1)
        g=[M+B**j for j in range(N)];rng.shuffle(g)
        H=sum(g);K=atoms(g); assert len(K)==N*(N-1)
        mesh=sorted(K)
        for k,d in enumerate(mesh):
            prev=mesh[k-1] if k else 0
            nex=mesh[k+1] if k+1<len(mesh) else H
            x=F(prev+d,2);z=F(nex+d,2)
            jump=(parity(g,z)-parity(g,d))/(z-d)-(parity(g,d)-parity(g,x))/(d-x)
            assert jump==F(4*K[d],H);knots+=1
        R=max(g[i]+g[(i+1)%N] for i in range(N))+F(1,2)
        T=set(atoms(g,R))
        singles={d for d in T if not any(d-e in T for e in T if e<d)}
        assert singles==set(g)
        edges={frozenset((d,e)) for d in singles for e in singles if d!=e and d+e in T}
        assert edges=={frozenset((g[i],g[(i+1)%N])) for i in range(N)}
        points=[0]
        for x in g[:-1]:points.append(points[-1]+x)
        for m in (1,2,N-1,N,3*N//2):
            tr=sum(ce(2j*pi*m*t/H) for t in points)
            rec=N+sum(ce(2j*pi*m*d/H)*abs(v) for d,v in K.items())
            assert abs(rec-abs(tr)**2)<3e-12;Freq+=1
        if N<=7:
            for t in permutations(g[1:]):
                q=(g[0],)+t
                same=(list(q)==g or list(q)==[g[0]]+list(reversed(g[1:])))
                assert (atoms(q,R)==atoms(g,R))==same;permtests+=1
    # In a genuinely arbitrary alternate, even visible distances can cancel.
    g=(1,1,2,2,1);signed=atoms(g)
    assert 2 not in signed and g.count(2)==2
    for d in range(1,sum(g)):
        x=F(2*d-1,2);z=F(2*d+1,2)
        j=2*(parity(g,z)-2*parity(g,d)+parity(g,x))
        assert j==F(4*signed.get(d,0),sum(g));hidden+=1
    # All arbitrary integer three-point competitors, not just gap permutations.
    inv=0;good=0;ref=(3,4,5);target=atoms(ref,F(19,2));T=sum(ref)
    for a in range(1,T):
        for b in range(1,T-a):
            c=T-a-b; q=(a,b,c)
            eq=atoms(q,F(19,2))==target
            assert eq==(sorted(q)==sorted(ref));inv+=1;good+=int(eq)
    return dict(exact_parity_curvature_knots=knots,short_range_gap_order_permutations=permtests,
                all_integer_three_gap_competitors=inv,dihedral_matches=good,
                direct_trace_curvature_Fourier=Freq,hidden_collision_ordinates=hidden)


def solve(A,h):
    n=len(h);a=[row[:]+[x] for row,x in zip(A,h)]
    for i in range(n):
        k=max(range(i,n),key=lambda j:abs(a[j][i]));a[i],a[k]=a[k],a[i]
        p=a[i][i];assert abs(p)>.009
        for j in range(i,n+1):a[i][j]/=p
        for k in range(n):
            if k!=i:
                p=a[k][i]
                for j in range(i,n+1):a[k][j]-=p*a[i][j]
    return [v[-1] for v in a]


def prefix_and_packet():
    rng=Random(6321219);cases=traces=positive_pairs=0;worst=0.;lower=1e5
    for N in (251,503,997):
        truth=[2*pi*(j+.03*sin(14*pi*j/N)+.015*cos(8*pi*j/N))/N for j in range(N)]
        J=2;k=round(.16*N**.75);H=N**.125
        for s0 in (.375,1.15):
            # Cut cleared arc near first cluster, then remove other labels.
            y=0.;rem={j for j,t in enumerate(truth) if abs((N*t/(2*pi)+N/2)%N-N/2)<=3*H}
            extra=list(set(range(N))-rem);rng.shuffle(extra)
            assert len(rem)<2*k;rem.update(extra[:2*k-len(rem)])
            xs=[t for j,t in enumerate(truth) if j not in rem]
            xs += [2*pi/N*(q+1e-5*(j+.5)/k) for q in (0,s0) for j in range(k)]
            rot=(sum(truth)-sum(xs)+pi)%(2*pi)-pi
            xs=[t+rot/N for t in xs]
            b=lambda t:[1.,cos(t),sin(t),cos(2*t),sin(2*t)]
            h=lambda t:[t,sin(t),-cos(t),sin(2*t)/2,-cos(2*t)/2]
            bs=[b(t) for t in xs]
            target=[sum(h(t)[j] for t in truth)/N for j in range(5)]
            target[0]=sum(xs)/N
            v=[0.]*5
            for it in range(9):
                mapped=[t+sum(a*z for a,z in zip(B,v)) for t,B in zip(xs,bs)]
                f=[sum(h(t)[j] for t in mapped)/N-target[j] for j in range(5)]
                if max(map(abs,f))<2e-14:break
                bt=[b(t) for t in mapped]
                A=[[sum(U[i]*B[j] for U,B in zip(bt,bs))/N for j in range(5)] for i in range(5)]
                corr=solve(A,f);v=[z-c for z,c in zip(v,corr)]
            assert abs(ce(1j*sum(mapped))-ce(1j*sum(truth)))<2e-9
            for m in (1,2):
                e=abs(sum(ce(1j*m*t) for t in mapped)-sum(ce(1j*m*t) for t in truth))/N
                assert e<2e-13;worst=max(worst,e);traces+=1
            delta=sqrt(sum(vv*vv for vv in v))*sqrt(1+4)
            assert delta<.74
            u=[N*t/(2*pi) for t in mapped];p1=u[-2*k:-k];p2=u[-k:]
            pairs=[(b-a)%N for a,b in product(p1,p2)]
            assert all(abs(q-s0)<delta*s0+3e-5 for q in pairs);positive_pairs+=len(pairs)
            def w(t):return 16*max(0.,1-4*abs(t-1.5))**2
            def phi(t):
                x=(t-1.5)/.19
                return 0. if abs(x)>=1 else exp(-1/(1-x*x))
            E=nrm=0.;wave=0j;y=sum(p1)/k
            for m in range(5*N//4+1,7*N//4+1):
                t=m/N;ww=w(t);pp=phi(t)
                z=sum(ce(1j*m*q) for q in mapped)
                E+=ww*abs(z/N)**2
                if pp:
                    nrm+=pp*pp/ww;wave+=pp/N*z*ce(-2j*pi*m*y/N)
            assert abs(wave)**2<=E*nrm+1e-10
            assert abs(wave)/k>.009
            lower=min(lower,E*N/(k*k));cases+=1
    return dict(exact_prefix_numeric_transport_fixtures=cases,restored_complex_clocks=traces,
                normalized_complex_prefix_error=round(worst,17),cleared_positive_separation_pairs=positive_pairs,
                min_measured_tent_energy_in_k2_over_N=round(lower,8))


def main():
    return dict(scope="rational kink/graph fixtures and smooth-correction packet controls; not a native pair-limit proof",
                **exact_curvature(),**prefix_and_packet())
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
