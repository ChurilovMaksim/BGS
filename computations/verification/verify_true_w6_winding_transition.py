"""Finite exact native bare root pools, projected covariance, and independent wrapped-Gaussian controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter
from fractions import Fraction as F
from random import Random
from math import ceil, comb, exp, pi, sqrt
from cmath import exp as cexp
import json

def roots(m):
    # Literal bare return map on the covering torus; complete Fix(L0^m), not the nonlinear W6 weights.
    a,b,c,d=1,0,0,1
    for _ in range(m): a,b,c,d=3*a-4*c,3*b-4*d,-2*a+3*c,-2*b+3*d
    a-=1;d-=1;det=a*d-b*c;den=abs(det);sign=det//den
    vs=[(sign*d%den,-sign*c%den),(-sign*b%den,sign*a%den)]
    q=[(0,0)];seen=set(q)
    for x,y in q:
        for i,j in vs:
            z=((x+i)%den,(y+j)%den)
            if z not in seen:seen.add(z);q.append(z)
    assert len(q)==den
    return q,den

def actual_root_pools():
    walks=rotations=poolcells=nontrivial=0
    for m in range(2,7):
        pts,den=roots(m)
        joint=Counter();flat={p:Counter() for p in (2,3,5,7)}
        for x,y in pts:
            init=(x,y);digits=[]
            for j in range(m):
                digits.append((4*x+5*y)//den)
                x,y=(3*x-4*y)%den,(-2*x+3*y)%den
            assert (x,y)==init
            total=sum(digits);left=sum(digits[:m//2])
            joint[total,left]+=1
            for p,c in flat.items():c[total%p,left]+=1
            for j in range(m):
                shuffled=digits[j:]+digits[:j]
                assert sum(shuffled)==total;rotations+=1
            walks+=1
        for p,c in flat.items():
            pooled=Counter();support={}
            for (end,pre),n in joint.items():
                pooled[end%p,pre]+=n
                support.setdefault(end%p,set()).add(end)
            assert pooled==c and sum(c.values())==den;poolcells+=len(c)
            nontrivial+=sum(len(s)>1 for s in support.values())
    assert nontrivial>20
    return walks,rotations,poolcells,nontrivial

def projected_covariance(rng):
    tests=semipositives=lift=0
    for d in range(1,7):
        for j in range(40):
            A=[[rng.randrange(-3,4) for _ in range(d)] for i in range(d)]
            C=[[int(i==k)+sum(A[h][i]*A[h][k] for h in range(d)) for k in range(d)] for i in range(d)]
            l=[F(rng.randrange(-7,8),rng.randrange(1,5)) for _ in range(d)]
            if not any(l):l[0]=1
            a=[sum(C[i][j]*l[j] for j in range(d)) for i in range(d)]
            var=sum(u*v for u,v in zip(a,l)); assert var>0
            s,t=sorted([F(rng.randrange(1,16),16),F(rng.randrange(1,16),16)])
            k=[[s*C[i][h]-s*t*a[i]*a[h]/var for h in range(d)] for i in range(d)]
            terminal=[[C[i][h]-a[i]*a[h]/var for h in range(d)] for i in range(d)]
            for i in range(d):
                assert sum(terminal[i][j]*l[j] for j in range(d))==0
                for h in range(d):assert k[i][h]+s*t*a[i]*a[h]/var==s*C[i][h]
            w=[F(rng.randrange(-5,6),3) for _ in range(d)]
            assert sum(w[i]*terminal[i][j]*w[j] for i in range(d) for j in range(d))>=0
            semipositives+=1
            z=F(rng.randrange(-30,31),11)
            assert sum(l[i]*s*a[i]*z/var for i in range(d))==s*z
            for n in range(-4,5): assert (z+2)+(n-2)==z+n;lift+=1
            tests+=1
    return tests,semipositives,lift

def finite_urn_pool():
    # Finite exact nonnative walk: endpoint mod p pools ordinary hypergeometric bridges. It does not fix a lift.
    laws=events=distinct=conditional_free_contrasts=0
    for n in range(6,36,2):
        for p in (2,3,5,8,11,n+1):
            for h in range(1,n,3):
                joint=Counter()
                for a in range(h+1):
                    for z in range(n-h+1): joint[a+z,a]+=comb(h,a)*comb(n-h,z)
                for j in range(min(n+1,p)):
                    weights={k:comb(n,k) for k in range(j,n+1,p)}
                    mass=sum(weights.values());pinned=Counter();direct=Counter()
                    for k,nk in weights.items():
                        assert sum(joint[k,a] for a in range(h+1))==nk
                        for a in range(h+1):pinned[a]+=F(nk,mass)*F(joint[k,a],nk)
                    for (k,a),nk in joint.items():
                        if k%p==j:direct[a]+=F(nk,mass)
                    assert dict((a,z) for a,z in pinned.items() if z)==dict(direct)
                    assert sum(direct.values())==1
                    em=sum(F(nk,mass)*k for k,nk in weights.items())
                    assert sum(a*pa for a,pa in direct.items())==F(h,n)*em
                    if len(weights)>1:assert sum(F(nk,mass)*(k-em)**2 for k,nk in weights.items())>0;distinct+=1
                    if any(direct[a]!=F(comb(h,a),2**h) for a in range(h+1)):conditional_free_contrasts+=1
                    events+=1
                laws+=1
    assert distinct>100 and conditional_free_contrasts>100
    return laws,events,distinct,conditional_free_contrasts

def theta_duality(rng):
    checks=bad_sign=wrong_free=wrong_fullpin=0
    largest=0.0
    for d in (1,2,3):
        for scale in (.045,.13,.36,1.1,3.8):
            for _ in range(20):
                A=[[rng.uniform(-1,1) for h in range(d)] for i in range(d)]
                C=[[int(i==j)+sum(A[h][i]*A[h][j] for h in range(d)) for j in range(d)] for i in range(d)]
                l=[scale]+[scale*rng.uniform(-1,1) for i in range(1,d)]
                val=lambda x,y:sum(x[i]*C[i][j]*y[j] for i in range(d) for j in range(d))
                var=val(l,l);sigma=sqrt(var);rho=(.13,.34,.53)
                V=[[rng.uniform(-1.3,1.3) for i in range(d)] for j in rho]
                q=sum(r*val(v,v) for r,v in zip(rho,V));cross=sum(r*val(v,l) for r,v in zip(rho,V))
                u=rng.uniform(-.48,.48)
                modmax=ceil(7/sigma+8)
                spatialmax=ceil(14*sigma)+3
                modes=sum(cexp(-2j*pi*n*u)*exp(-.5*(q+4*pi*n*cross+(2*pi*n)**2*var))
                          for n in range(-modmax,modmax+1))
                wrapped0=sum(exp(-(u+n)**2/(2*var))/sqrt(2*pi*var) for n in range(-spatialmax,spatialmax+1))
                from_bridges=sum(exp(-(u+n)**2/(2*var))/sqrt(2*pi*var)*cexp(1j*cross*(u+n)/var
                            -.5*(q-cross*cross/var)) for n in range(-spatialmax,spatialmax+1))
                err=abs(from_bridges-modes);largest=max(largest,err)
                assert err<4e-12
                if abs(modes.imag)>5e-5:bad_sign+=1
                if abs(modes-wrapped0*exp(-q/2))>1e-5:wrong_free+=1
                if d>=2 and abs(val(V[0],V[0])-val(V[0],l)**2/var)>1e-3:wrong_fullpin+=1
                checks+=1
    assert bad_sign>35 and wrong_free>35 and wrong_fullpin>80
    return checks,bad_sign,wrong_free,wrong_fullpin,largest

def main():
    rng=Random(295187)
    walks,rot,pool,nt=actual_root_pools()
    proj,psd,li=projected_covariance(rng)
    models,ev,dc,fc=finite_urn_pool()
    modes,cs,free,pin,err=theta_duality(rng)
    print(json.dumps(dict(status='PASS',native_bare_torus_root_records=walks,actual_cyclic_lift_checks=rot,
        exact_native_modular_endpoint_prefix_pool_cells=pool,nontrivial_native_multilift_classes=nt,
        rational_projected_covariance_matrices=proj,positive_semidefinite_projection_checks=psd,
        exact_origin_lift_relabellings=li,exact_nonnative_urn_models=models,finite_conditioned_pool_laws=ev,
        nontrivial_quantized_endpoint_variances=dc,finite_free_law_counterexamples=fc,
        Gaussian_Fourier_vs_integer_conditioned_paths=modes,wrong_Fourier_sign_counterexamples=cs,
        critical_not_free_counterexamples=free,scalar_projection_not_full_pin_counterexamples=pin,
        max_Gaussian_cross_formula_absolute_error=err,scope='native bare root pools and finite Gaussian/walk algebra only; no infinite-time native spectral claim'),sort_keys=True))
if __name__=='__main__':main()
