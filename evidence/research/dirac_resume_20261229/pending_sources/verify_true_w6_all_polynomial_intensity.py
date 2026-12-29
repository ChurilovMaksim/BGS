"""Finite projective, multiscale and full-label TV tests; analytic all-power conclusions are not sampled."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter
from random import Random
from math import gcd
import json

def matmul(u,v):
    a,b,c,d=u;e,f,g,h=v;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def projective(rng):
    tests=literal=seg=0;worst=0
    for i in range(48):
        T=(1,0,0,1)
        for n in range(1,14):
            # Literal bare matrix and rational area-preserving shears are separate controls.
            she=F() if i%4==0 else F(rng.randrange(-2,3),100)
            step=matmul((1,she,0,1),(3,-4,-2,3));T=matmul(step,T)
            a,b,c,d=T;assert a*d-b*c==1
            v=F(rng.randrange(-9,-1),13);w=F(rng.randrange(-11,-1),15)
            den=a+b*v;denw=a+b*w
            vv=(c+d*v)/den;ww=(c+d*w)/denw
            assert vv-ww==(v-w)/(den*denw)
            assert den>0 and denw>0
            quarter=F(1,4)
            assert (1/(den*den))*den**2==1
            # Same-segment stable/unstable vectors: the full oriented parallelogram area is invariant.
            s=F(rng.randrange(2,7),7)
            Ss=(c+d*s)/(a+b*s) if a+b*s else None
            if Ss is not None:
                assert den*(a+b*s)*(Ss-vv)==s-v
                seg+=1
            tests+=1;literal+=int(i%4==0)
            if den>1:worst=max(worst,n)
    assert worst==13
    return tests,literal,seg

def periodic_centers(rng):
    checks=notraw=cycle=0
    for m in range(2,16):
        for depth in range(1,8):
            real=[F() for _ in range(m)];imag=[F() for _ in range(m)];raw_real=raw_im=F();base=F()
            for u in range(m):
                for n in range(depth+1):
                    old=F(rng.randrange(1,13),11);dr=F(rng.randrange(-5,6),17)
                    di=F(rng.randrange(-5,6),19);new=old+dr
                    ens=[rng.randrange(1,12) for _ in range(n+1)];d=sum(ens)
                    for j,e in enumerate(ens):
                        wi=F(e,d);real[(u+j)%m]+=wi*(new-old);imag[(u+j)%m]+=wi*di;checks+=1
                    raw_real+=dr;raw_im+=di;base+=old
            assert sum(real)==raw_real and sum(imag)==raw_im
            assert sum(real)!=raw_real+base;notraw+=1;cycle+=1
    return checks,notraw,cycle

def depth_comparison():
    # Finite Gibbs product comparison to area on dyadic intervals; p-norm constants are exact here.
    count=events=signed=0
    for n in range(2,10):
        for p in (F(1,2),F(51,100),F(3,5)):
            weights=[p**k*(1-p)**(n-k) for k in range(n+1)]
            floor=(2*min(p,1-p))**n
            den=2**n
            for w in range(den):
                v=weights[w.bit_count()]
                assert v>=floor/F(den)
                if p!=F(1,2) and v!=F(1,den):signed+=1
                count+=1
            for j in range(1,5):
                lo=den//(j+2);hi=min(den,lo+max(2,den//(j+1)))
                mu=sum(weights[w.bit_count()] for w in range(lo,hi))
                assert mu>=F(hi-lo,den)*floor
                events+=1
    return count,events,signed

def totals(obs,nat):
    out=Counter()
    for k,v in nat.items():out[obs[k]]+=v
    return out

def tv(a,b):
    return sum(abs(a[k]-b[k]) for k in set(a)|set(b))/2

def floorfrac(q):return q.numerator//q.denominator
def cell_report(q,edges):
    q=q%1
    return sum(q>=e for e in edges)

def full_measurements(rng):
    systems=records=aliases=outcomes=failed_indep=0
    for q in (13,19,29):
        for trial in range(9):
            m=(4,6,9)[trial%3]
            keys=[(i,j) for i in range(q) for j in range(q)]
            forms=[((1,0),[F(1,4),F(1,2),F(3,4)],F()),((2,0),[F(1,2)],F())]
            for j in range(3+trial%3):
                a,b=(rng.randrange(-5,6),rng.randrange(-5,6))
                if not (a or b):a=1
                edges=sorted({F(rng.randrange(1,12),12) for _ in range(2)})
                forms.append(((a,b),edges,F(rng.randrange(0,7),7)))
            forms.append(forms[-1])
            disc={(i,j):F(1,q*q) for i,j in keys}
            raw={(i,j):rng.randrange(1,13) for i,j in keys};s=sum(raw.values())
            nat={k:F(w,s) for k,w in raw.items()}
            cube={(i,j):(i*m//q,j*m//q) for i,j in keys}
            def label(x,y):
                return tuple(cell_report(a*x+b*y+c,edges) for ((a,b),edges,c) in forms)
            sm={k:label(F(2*cube[k][0]+1,2*m),F(2*cube[k][1]+1,2*m)) for k in keys}
            full={(i,j):label(F(i,q),F(j,q)) for i,j in keys};records+=len(keys)
            # If a cube has different reported labels at a fine point, place that cube in the bad set.
            bad={cube[k] for k in keys if sm[k]!=full[k]}
            B0=sum(w for k,w in disc.items() if cube[k] in bad)
            B1=sum(w for k,w in nat.items() if cube[k] in bad)
            h0=totals(cube,disc);h1=totals(cube,nat);dif=tv(h0,h1)
            assert B1<=B0+dif
            pred=tv(totals(sm,nat),totals(sm,disc));assert pred<=dif
            cf=totals(full,disc);cn=totals(full,nat)
            assert tv(cn,cf)<=B0+B1+pred<=2*(B0+dif)
            assert all(k[-1]==k[-2] for k in cn);aliases+=len(cn)
            # The first two channels are never treated as independent.
            assert all(not (k[0]==0 and k[1]==1) for k in cf)
            assert sum(v for k,v in cf.items() if k[0]==0)*sum(v for k,v in cf.items() if k[1]==1)>0
            failed_indep+=1
            # Every nonzero form in these finite prime controls pushes uniform to the uniform residue law.
            for (a,b),edges,c in forms:
                assert gcd(gcd(abs(a),abs(b)),q)==1
                counts=Counter((a*i+b*j)%q for i,j in keys)
                assert len(counts)==q and set(counts.values())=={q}
            outcomes+=len(cf);systems+=1
    return systems,records,aliases,outcomes,failed_indep

def budgets():
    checks=0
    for p in range(2,10):
        for C in (1,5,20,1000):
            for D in (1,9,1000):
                e=D+p*(C+D+1)+2;A=e+C+4
                assert p*(C+D+1)-e<=-D-2 and C-(C+D+1)<-D
                assert A>e+2+C;checks+=1
    assert 5010>1000+2*(1000+1000+1)+1 and 6020>5010+2+1000
    assert (10**50)*F(1,10**52)<1 and F(1,10**59)<F(1,10**52)
    return checks

def main():
    rng=Random(967803);a,l,s=projective(rng);c,f,cy=periodic_centers(rng)
    n,i,p=depth_comparison();sy,r,al,o,ni=full_measurements(rng)
    print(json.dumps(dict(status='PASS',exact_unimodular_projective_derivative_secants=a,literal_bare_cat_segments=l,
      stable_unstable_same_segment_area_products=s,independent_temporal_center_distributions=c,
      periodic_real_and_imaginary_sum_preservations=cy,missing_baseline_counterexamples=f,
      exact_Gibbs_cylinder_ratios=n,physical_interval_union_controls=i,nonarea_cylinder_inequalities=p,
      asserted_complete_measurement_systems=sy,prime_torus_observation_records=r,
      all_alias_preserving_label_atoms=al,complete_output_tuple_atoms=o,independent_channel_counterexamples=ni,
      quantitative_grid_and_frequency_budgets=budgets(),scope='Finite physical/categorical algebra and explicitly nonnative Gibbs models, not verification of the full asymptotics by finite sampling.'),sort_keys=True))
if __name__=='__main__':main()
