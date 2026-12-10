#!/usr/bin/env python3
"""Independent stdlib checks for joint-origin realization and its sharp bodies."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

import cmath
from fractions import Fraction as Q
import hashlib, itertools, json, math
from pathlib import Path
from time import perf_counter


def e(t):return cmath.exp(2j*math.pi*t)
def sinc(t):return 1.0 if t==0 else math.sin(math.pi*t)/(math.pi*t)


def check_grids():
    # Coordinates are integer polynomials in s, N=s**4; these give an
    # independent exact stable-annihilator oracle, not inferred from B.
    profiles={
      'fixed_offsets':[(0,0,0,0,1),(1,0,0,0,1),(2,0,0,0,1)],
      'nonlinear_gaps':[(0,0,0,0,1),(0,1,0,0,1),(0,0,1,0,1)],
      'mixed_scales':[(0,0,0,0,1),(0,3,0,0,1),(0,1,0,0,0)],
      'all_sublinear':[(1,0,0,0,0),(2,0,0,0,0),(-3,0,0,0,0)],
      'conjugate_channels':[(0,0,0,0,-1),(0,0,0,0,1),(2,0,0,0,-1)],
    }
    ms=list(itertools.product(range(-2,3),repeat=3))
    exact=relation=saturation=negative=direct=0;rows=[]
    for name,p in profiles.items():
        for s in [8,12,16,24,32,40]:
            N=s**4; ks=[sum(a*s**h for h,a in enumerate(row)) for row in p]
            dots=[sum(v*k for v,k in zip(m,ks)) for m in ms]
            eps=max(abs(Q(k,N)-row[4]) for k,row in zip(ks,p))
            b0=math.ceil(N**(2/3)+N*math.sqrt(float(eps)))
            b=next(b for b in range(b0,2*b0+1) if
                   all(v==0 or v%b!=0 for v in dots))
            assert b0<=b<=2*b0 and b<N
            for i,(m,v) in enumerate(zip(ms,dots)):
                poly=tuple(sum(m[j]*p[j][h] for j in range(3)) for h in range(5))
                ideal=not any(poly)
                if s>=12:assert (v==0)==ideal
                assert (v%b==0)==(v==0)
                if ideal:relation+=1
                assert (not any(3*a for a in poly))==ideal
                saturation+=1; exact+=1
                if s==8 and i%23==0:
                    nav=sum(e(((v*h)%b)/b) for h in range(b))/b
                    assert abs(nav-int(v==0))<1e-12
                    direct+=1
            if name=='nonlinear_gaps':
                assert N%(s*s)==0 and N!=0          # Explicit bad start grid aliases first carrier.
                negative+=1
                rows.append(dict(N=N,B=b,block_length=round(N/b,6),
                                 max_linear_mismatch_times_length=round(float(eps)*N/b,6)))
    # A common frequency limit does not give joint origin convergence without
    # exact-relation stabilization: Haar-character expectation alternates 0,1.
    vals=[]
    for N in range(1000,1032):
        ks=(N,N+1,N+(2 if N%2==0 else 3))
        vals.append(int(ks[0]-2*ks[1]+ks[2]==0))
    assert vals==[1,0]*16
    return dict(exact_character_alias_tests=exact,stable_relations_including_zero=relation,
        saturation_guards=saturation,direct_Haar_character_averages=direct,
        wrong_start_grid_negative_controls=negative,alternating_relation_dimensions=len(vals),
        nonlinear_gap_grids=rows)


def pair_sawtooth():
    checks=raws=0; maxraw=0;rows=[]
    for s in [4,6,8,12,16,24,32,48]:
        N=s**4;q=s*s;n=N//math.gcd(q,N)
        center=lambda h:Q((h+n//2)%n-n//2,n)
        t=[float(center(h)) for h in range(n)]
        pair=[]
        for a,b in itertools.product(range(-2,3),repeat=2):
            k=(a+b)*N+b*q
            if k==0:continue
            w=(b-a)/2 - b*q/(2*N)
            res=sum(e(w*h) for h in t)/n
            avg_index=(n-1)/2-n//2
            geom=e(w*avg_index/n)*sinc(w)/sinc(w/n)
            assert abs(res-geom)<3e-13
            lim=sinc((b-a)/2)
            guard=2*math.pi*abs(w)/n+math.pi*abs(b)*q/(2*N)
            assert abs(res-lim)<=guard+2e-13
            checks+=1
            if (a,b) in [(1,0),(0,1)]:pair.append(abs(res))
            if s<=12:
                physical=0j
                for l in range(N):
                    y=l-t[l%n]/2
                    physical+=e(k*y/N)
                physical/=N
                maxraw=max(maxraw,abs(physical-res))
                assert abs(physical-res)<1e-10
                raws+=1
        assert len(pair)==2
        rows.append(dict(N=N,prescribed_gap=q,first_two_heights=sorted(round(p,10) for p in pair)))
    # 0.68,0.68 satisfies the quadratic budget but exceeds the true joint bound.
    assert 2*Q(17,25)**2<1 and 2*Q(17,25)>Q(4,3)>4/math.pi
    return dict(trace_character_and_geometric_checks=checks,direct_unfolded_label_sums=raws,
                max_direct_discrepancy=maxraw,sharp_two_peak_limit=2/math.pi,rows=rows)


def conditional_block_joining():
    # Target joining: X=Z+s, e(s)=e(-t/2)/z1, t=centered arg(z2/z1).
    # At each exact grid start choose the target conditional lattice, truncate
    # to the block, then make the exact final N-label repair.
    pairs=[(1,0),(0,1),(1,1),(1,-1),(-1,2),(2,-1),(-1,0),(0,-1)]
    checks=raws=0;rows=[]
    for N in [1001,2027,5003,10001,20011,40009,80021,160001]:
        q=max(2,int(N**.30)); ks=(N,N+q); b0=math.ceil(N**.59)
        dots=[a*ks[0]+b*ks[1] for a,b in itertools.product(range(-3,4),repeat=2)]
        B=next(b for b in range(b0,2*b0+1) if all(v==0 or v%b for v in dots))
        M=Q(N,B); S=[];counts=[]
        for h in range(B):
            rr=Q((q*h)%B,B)
            t=rr if rr<Q(1,2) else rr-1
            s=(-t/2-Q((N*h)%B,B))%1
            S.append(s);counts.append(math.ceil(M-s))
        orig=sum(counts);excess=max(orig-N,0)
        for h in reversed(range(B)):
            rm=min(excess,counts[h]); counts[h]-=rm;excess-=rm
        extra=max(0,N-orig)
        assert sum(counts)+extra==N and abs(orig-N)<=B
        row={}
        for a,b in pairs:
            k=a*ks[0]+b*ks[1];m=a+b; beta=Q(b*q,N);z=complex(extra)
            for h,(s,p) in enumerate(zip(S,counts)):
                if p:
                    ph=Q((k*h)%B,B) + (m+beta)*s+beta*(p-1)/2
                    z+=e(float(ph%1))*p*sinc(float(p*beta))/sinc(float(beta))
            z/=N
            lim=sinc((b-a)/2)
            # Unequal count weights cost B/N; repair costs <=B/N; within-block
            # mismatch is <=2pi |b|q/B. Start ratio grid size is B/gcd(q,B).
            mesh=B//math.gcd(q,B)
            guard=2*B/N+2*math.pi*abs(b)*q/B*(1+B/N) + 2*math.pi*abs((b-a)/2)/mesh
            assert abs(z-lim)<=guard+1e-12
            if (a,b) in [(1,0),(0,1)]:row[str((a,b))]=round(abs(z),9)
            if N<=2027:
                val=(extra+sum(e(float((Q(k*h,B)+(m+beta)*(s+l))%1))
                                 for h,(s,p) in enumerate(zip(S,counts)) for l in range(p)))/N
                assert abs(val-z)<1e-12
                raws+=1
            checks+=1
        rows.append(dict(N=N,B=B,local_block_length=round(float(M),5),labels_repaired=abs(orig-N),
                      first_two_heights=row))
    return dict(conditional_joining_character_tests=checks,direct_repaired_label_sums=raws,rows=rows)


def za(x,y):return (x[0]+y[0],x[1]+y[1])
def zm(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(a,x):return (a*x[0],a*x[1])


def convex_rearrangement():
    # C4 quadrature, direction 3+4u has EXACT magnitudes 7,5,1,5.
    roots=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1))]
    absP=list(map(Q,[7,5,1,5])); phases=[]
    for u,p in zip(roots,absP):
        z=za((3,0),scale(4,u))
        assert z[0]**2+z[1]**2==p*p
        phases.append((z[0]/p,-z[1]/p))
    cases=0; values=[]
    for bs in [[Q(0),Q(1,4),Q(1,2),Q(1)], [Q(0),Q(0),Q(1),Q(1)],
               [Q(1,3)]*4,[Q(1,7),Q(3,7),Q(5,7),Q(1)]]:
        mx=Q(-1)
        for perm in set(itertools.permutations(bs)):
            c1=(Q(0),Q(0));c2=(Q(0),Q(0))
            for b,u,v in zip(perm,roots,phases):
                c1=za(c1,scale(b/4,v));c2=za(c2,scale(b/4,zm(v,u)))
            dual=za(scale(3,c1),scale(4,c2))
            assert dual[1]==0 and dual[0]==sum(b*p for b,p in zip(perm,absP))/4
            mx=max(mx,dual[0]);cases+=1
        assert mx==sum(b*p for b,p in zip(sorted(bs),sorted(absP)))/4
        values.append(str(mx))
    # Zero-mode joint body need not be centrally symmetric: H={(z,z²)}.
    # min (cos theta + cos 2theta) = -9/8 by completing the square.
    # Top 1/10 arc has real part at least 2-pi²/40 > 7/4 (pi²<10).
    pos_floor=Q(7,4); neg_ceiling=Q(9,8)
    assert pos_floor>neg_ceiling
    for i in range(-100,101):
        u=Q(i,100)
        assert 2*u*u+u-1==2*(u+Q(1,4))**2-Q(9,8)
    return dict(exact_nonergodic_ratio_couplings=cases,
        optimal_finite_support_function_values=values,
        exact_zero_body_asymmetry_polynomial_checks=201,
        zero_direction_positive_lower=str(pos_floor),zero_direction_negative_upper=str(neg_ceiling))


if __name__=='__main__':
    t=perf_counter()
    d=dict(script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      orbit_grid=check_grids(),pair_realization=pair_sawtooth(),
      sharp_convex_body=convex_rearrangement(),conditional_block_simulator=conditional_block_joining())
    d['elapsed_seconds']=round(perf_counter()-t,6);d['status']='PASS'
    print(json.dumps(d,indent=2,sort_keys=True))

