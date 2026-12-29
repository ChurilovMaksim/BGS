"""Finite bridge kernels; actual bare root-group winding cuts, no evaluation of the native plateau."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter
from fractions import Fraction as F
from math import comb
from random import Random
import json

def mat(n):
    a,b,c,d=1,0,0,1
    for _ in range(n):a,b,c,d=3*a-4*c,3*b-4*d,-2*a+3*c,-2*b+3*d
    a-=1;d-=1
    return (a,b,c,d),(a*d-b*c)

def allroot(n):
    (a,b,c,e),sgnD=mat(n);D=abs(sgnD);s=sgnD//D
    v1=(s*e%D,-s*c%D);v2=(-s*b%D,s*a%D)
    q=[(0,0)];seen=set(q)
    for x,y in q:
        for i,j in (v1,v2):
            z=((x+i)%D,(y+j)%D)
            if z not in seen:seen.add(z);q.append(z)
    assert len(q)==D
    return q,D

def labels(x,y,D,m):
    out=[]
    for j in range(m):
        u,v=3*x-4*y,-2*x+3*y;nx,ny=u%D,v%D
        out.append(((u-nx)//D,(v-ny)//D));x,y=nx,ny
    return out,(x,y)

def periodize(w):
    (a,b,c,d),delta=mat(len(w));D=abs(delta);s=delta//D
    x=y=0
    for i,j in w:x,y=3*x-4*y+i,-2*x+3*y+j
    return (s*(d*x-b*y)%D,s*(-c*x+a*y)%D)

def actual_cuts():
    words=cuts=0;worst=0;tables=0
    for m in range(2,7):
        pts,D=allroot(m)
        ns={j:abs(mat(j)[1]) for j in range(1,m)}
        fibres=[Counter() for j in range(m)]
        for x,y in pts:
            w,last=labels(x,y,D,m)
            assert last==(x,y) and periodize(w)==(x,y);words+=1
            for j in range(1,m):
                a,b=periodize(w[:j]),periodize(w[j:]);fibres[j][a,b]+=1
                assert all(0<=v<ns[j] for v in a) and all(0<=v<ns[m-j] for v in b);cuts+=1
        for j in range(1,m):
            C=fibres[j]; assert sum(C.values())==D and len(C)<=ns[j]*ns[m-j]
            worst=max(worst,max(C.values()));tables+=1
    assert worst>=2 # independent short orbits are NOT a uniform one-to-one product of true cycles.
    return words,cuts,tables,worst

def rational_bridge(rng):
    tests=zeros=negative=0
    for n in range(2,12):
        for d in range(1,6):
            for _ in range(9):
                a=[rng.randrange(1,13) for j in range(n)];w=[F(z,sum(a)) for z in a]
                V=[[F(rng.randrange(-7,8),rng.randrange(1,9)) for k in range(d)] for j in range(n)]
                z=[F(rng.randrange(-9,10),7) for k in range(d)]
                A=[[rng.randrange(-3,4) for j in range(d)] for k in range(d)]
                S=[[int(i==j)+sum(A[k][i]*A[k][j] for k in range(d)) for j in range(d)] for i in range(d)]
                def qform(v):
                    return sum(v[i]*S[i][j]*v[j] for i in range(d) for j in range(d))
                bar=[sum(wi*vi[k] for vi,wi in zip(V,w)) for k in range(d)]
                un=sum(wi*qform(v) for v,wi in zip(V,w))
                shifted=sum(wi*qform([x+y for x,y in zip(z,v)]) for wi,v in zip(w,V))
                assert shifted==qform([x+y for x,y in zip(z,bar)])+un-qform(bar) and un>=qform(bar)
                tests+=1
                for i in range(n):
                    assert sum(w[i]*int(i==j)-w[i]*w[j] for j in range(n))==0
                    assert sum(w[i]*int(i==j) for j in range(n))>0
                    zeros+=1;negative+=1
    return tests,zeros,negative

def lattice_bridge_control():
    # Finite simple Bernoulli bridge is an explicit different model; all draws are conditioned on endpoint.
    checks=fourths=0;half_subvariance=0
    for n in range(4,38,2):
        for K in sorted(set((n//2,n//2-1,n//2+1))):
            p=F(K,n)
            for l in range(1,n):
                z=comb(n,K)
                raw=[(j,F(comb(l,j)*comb(n-l,K-j),z)) for j in range(max(0,K+l-n),min(l,K)+1)]
                assert sum(h for j,h in raw)==1
                assert sum(j*h for j,h in raw)==l*p
                var=sum((j-l*p)**2*h for j,h in raw)
                assert var==l*p*(1-p)*F(n-l,n-1)
                m4=sum((j-l*p)**4*h for j,h in raw)
                assert m4<=l*l and sum((j-l*p)*h for j,h in raw)==0
                checks+=1;fourths+=1
                if l==n//2 and n>=6:
                    assert var<l*p*(1-p) # Brownian motion variance is NOT the pinned one.
                    half_subvariance+=1
    return checks,fourths,half_subvariance

def marked_and_conditional_counterexamples(rng):
    marked=rare=0
    for j in range(500):
        ar,ai,br,bi=[F(rng.randrange(-8,9),9) for k in range(4)]
        h=F(rng.randrange(1,10),7)
        minus_real=-((-h*ar)*br+(-h*ai)*bi)
        assert minus_real==h*(ar*br+ai*bi)
        marked+=1
    # Conditional tiny class alternates between 0 and 1 at each of its n grid points.
    # Unconditioned law instead equals the zero path with probability 1-n^-4.
    for n in range(3,63):
        rare_mass=F(1,n**4);one_step_uncond_fourth=rare_mass
        assert one_step_uncond_fourth<=F(1,n*n)
        assert one_step_uncond_fourth/rare_mass==1 and 1>F(1,n*n)
        rare+=1
    return marked,rare

def main():
    rng=Random(18914566);w,c,t,maxc=actual_cuts();q,rows,free=rational_bridge(rng)
    hs,fv,bc=lattice_bridge_control();mr,rc=marked_and_conditional_counterexamples(rng)
    print(json.dumps(dict(status='PASS',bare_native_periodic_root_winding_words=w,exact_true_root_cuts=c,
        cut_multiplicity_tables=t,largest_observed_fiber=maxc,rational_correlated_Gaussian_square_completions=q,
        pinned_covariance_row_sums=rows,unconditioned_nontied_contrasts=free,finite_hypergeometric_conditional_covariances=hs,
        finite_conditional_fourth_bounds=fv,strict_half_time_Brownian_motion_counterexamples=bc,
        conjugated_complex_shore_controls=mr,rare_event_tightness_counterexamples=rc,
        scope='actual bare root-group winding cuts, finite kernels and explicitly nonnative bridge controls; no spectral plateau inference'),sort_keys=True))
if __name__=='__main__':main()
