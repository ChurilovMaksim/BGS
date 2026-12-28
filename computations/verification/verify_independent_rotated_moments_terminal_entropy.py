#!/usr/bin/env python3
"""Finite adversarial checks of rotated moment identifiability and OPUC terminal identities."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from math import log, factorial
    import json
    import numpy as np
    from scipy.special import exp1

    rng=np.random.default_rng(20261228)

    def vand(z,K):
        p=z[None,:]**np.arange(1,K+1)[:,None]
        return np.vstack([np.ones(len(z)),p.real,p.imag])

    def moments(z,w,K):
        return (z[None,:]**np.arange(1,K+1)[:,None])@w

    def augmented(m):return np.r_[1.,m.real,m.imag]

    def same_set(z,v,tol=2e-6):
        return len(z)==len(v) and np.max(np.min(abs(z[:,None]-v[None,:]),axis=1))<tol

    def rank(A):
        s=np.linalg.svd(A,compute_uv=False)
        return int(np.sum(s>1e-9*s[0]))

    def unique_nodes(z):
        out=[]
        for t in z:
            if all(abs(t-u)>1e-8 for u in out):out.append(t)
        return np.array(out)

    def clock(n):return np.exp(2j*np.pi*np.arange(n)/n)

    def nonregular(n):
        return np.exp(2j*np.pi*(np.arange(n)+rng.uniform(-.13,.13,n))/n)

    def derivative(Pnodes):
        return np.array([np.prod(z-np.delete(Pnodes,i)) for i,z in enumerate(Pnodes)])

    rank_checks=0; low_ambiguities=0; high_recovery=0; interlaced_exceptions=0; clock_exceptions=0; max_high_resid=0.; candidate_count=0
    for n in (3,5,7,9):
        K=(n+1)//2; K0=(n-1)//2
        supports=[clock(n),nonregular(n)]
        if n==9:
            supports.append(np.exp(1j*(np.array([.1,.42,.9])[:,None]+2*np.pi*np.arange(3)[None,:]/3)).ravel())
        for z in supports:
            # Distinct union supports under generic rotations and exact overlaps/symmetries.
            for phase in (0.,.143,2*np.pi/n,float(np.angle(z[0]/z[1])),2*np.pi/3):
                v=z*np.exp(1j*phase);u=unique_nodes(np.r_[z,v]);A=np.column_stack([vand(z,K),-vand(v,K)])
                expected=min(2*K+1,len(u));assert rank(A)==expected,(n,phase,len(u),rank(A),expected)
                rank_checks+=1
                # Extra mass=1 constraint on original weights: rank either unchanged (no feasible mass) or +1.
                aug=np.vstack([A,np.r_[np.ones(n),np.zeros(n)]])
                assert rank(aug) in (expected,expected+1)
            for _ in range(12):
                w=rng.dirichlet(np.ones(n))
                m0=moments(z,w,K0);phi=.01
                for attempt in range(30):
                    v=z*np.exp(1j*phi);wp=np.linalg.solve(vand(v,K0),augmented(m0))
                    if np.min(wp)>0:break
                    phi*=.5
                assert np.min(wp)>0 and not same_set(z,v,tol=1e-10)
                assert np.max(abs(moments(v,wp,K0)-m0))<1e-10
                low_ambiguities+=1
                # At the claimed upper threshold use an independent candidate-rotation
                # annihilator equation. For a rotated support shape, P_r(z)=prod(z-r*z_j)
                # gives sum_{j=0}^N c_j r^{N-j} m_{j-K}=0. We do not merely grid-search phi.
                m=moments(z,w,K); mp={0:1+0j}
                for k,val in enumerate(m,1):mp[k]=val;mp[-k]=val.conjugate()
                c=np.poly(z)[::-1];f=np.array([c[j]*mp[j-K] for j in range(n+1)])
                assert np.linalg.norm(f)>1e-9
                roots=np.roots(f); assert np.min(abs(roots-1))<5e-6
                seen=0
                for root in roots:
                    if abs(abs(root)-1)>2e-6:continue
                    rr=root/abs(root);v=z*rr
                    C=vand(v,K);wp=np.linalg.lstsq(C,augmented(m),rcond=None)[0]
                    err=np.linalg.norm(C@wp-augmented(m))
                    if err<2e-6 and np.min(wp)>1e-8:
                        assert same_set(z,v), (n,rr,wp,err)
                        # Symmetry permutations must reproduce the same measure, not just support.
                        perm=np.argmin(abs(z[:,None]-v[None,:]),axis=1)
                        assert np.max(abs(wp[perm]-w))<5e-6
                        max_high_resid=max(max_high_resid,float(err));seen+=1;candidate_count+=1
                assert seen>=1
                high_recovery+=1
        # Exceptional uniform clock weights invalidate any everywhere uniqueness claim.
        z=clock(n);w=np.full(n,1/n);v=z*np.exp(1j*.16/n);assert not same_set(z,v)
        assert np.max(abs(moments(z,w,n-1)-moments(v,w,n-1)))<1e-10
        clock_exceptions+=1
        # Nonregular interlaced support counterexample to everywhere uniqueness:
        # exact Lagrange kernel annihilates all powers from -(n-1) to n-1.
        z=nonregular(n);angles=np.sort(np.angle(z)%(2*np.pi));gap=np.min(np.diff(np.r_[angles,angles[0]+2*np.pi]));v=z*np.exp(1j*gap/5)
        u=np.r_[z,v];assert len(unique_nodes(u))==2*n and not same_set(z,v)
        xi=u**(n-1)/derivative(u);xi*=np.conj(xi[0])/abs(xi[0]);xi/=np.max(abs(xi))
        assert np.max(abs(xi.imag))<2e-9
        assert np.min(xi[:n].real)>0 and np.max(xi[n:].real)<0
        w=xi[:n].real/np.sum(xi[:n].real);wp=-xi[n:].real/np.sum(-xi[n:].real)
        assert np.min(w)>0 and np.min(wp)>0
        assert np.max(abs(moments(z,w,n-1)-moments(v,wp,n-1)))<2e-9
        interlaced_exceptions+=1

    # Independent monic Gram/least-squares computation, rather than evaluating the Lagrange formula twice.
    def monic(z,w,d):
        if d==0:return np.array([1+0j]),np.ones(len(z),complex),1.
        X=z[:,None]**np.arange(d)[None,:];y=z**d;s=np.sqrt(w)
        c=np.linalg.lstsq(s[:,None]*X,-s*y,rcond=None)[0]
        q=X@c+y;h=float(np.sum(w*abs(q)**2));return np.r_[c,1.],q,h

    def terminal(z,w):
        beta=1/(w*np.abs(derivative(z))**2);p=beta/np.sum(beta)
        P0=np.prod(-z);return np.conj(P0)*(p@z),beta

    term_checks=0;max_formula_error=0.;max_relative_norm_error=0.;rotation_checks=0
    for n in (2,3,4,5,6,7,9):
        for z in (clock(n),nonregular(n)):
            for typ in (0,1,2):
                for _ in range(10):
                    w=rng.dirichlet(np.ones(n)) if typ==0 else (np.full(n,1/n) if typ==1 else np.exp(rng.uniform(-7,1,n)))
                    w/=np.sum(w)
                    pred,beta=terminal(z,w);B=np.sum(beta);M=beta@z
                    c,q,h1=monic(z,w,n-1);_,_,h2=monic(z,w,n-2);actual=-np.conj(c[0])
                    err=abs(actual-pred);max_formula_error=max(max_formula_error,float(err));assert err<1e-8
                    qpred=1/(B*w*np.conj(derivative(z)));assert np.max(abs(q-qpred))<1e-7
                    normerr=max(abs(h1*B-1),abs(h2*(B-abs(M)**2/B)-1),abs(h1/h2-(1-abs(pred)**2)))
                    max_relative_norm_error=max(max_relative_norm_error,float(normerr));assert normerr<2e-7
                    phi=.321;rot,_=terminal(z*np.exp(1j*phi),w);assert abs(rot-pred*np.exp(-1j*(n-1)*phi))<2e-8
                    term_checks+=1;rotation_checks+=1

    # Entropy inequalities tested against exact E1 integral formulas (finite numeric).
    # For general deterministic positive p, no spectral model assumed. Include skew cases
    # in which ordinary p-barycenter differs substantially from entropy barycenter.
    finite_entropy=[];sim=[]
    for n in (100,2000,20000):
        z=clock(n)
        for name,p in [('uniform',np.ones(n)/n),('half-heavy',np.r_[.5,np.repeat(.5/(n-1),n-1)]),('harmonic',1/np.arange(1,n+1,dtype=float)),('skew-heavy',np.r_[.7,np.repeat(.3/(n-1),n-1)])]:
            p=p/np.sum(p); H=float(-p@np.log(p)); assert H>1.
            eps=p/H;prob=-np.expm1(-eps);means=p*exp1(eps);seconds=p*p*(np.exp(-eps)/eps-exp1(eps))
            assert np.sum(prob)<=1/H+1e-12
            assert np.max(abs(means/p-np.log(H/p)))<=1.+1e-10
            assert np.all(seconds>=0) and np.all(seconds<=H*p+1e-10)
            assert abs(np.sum(means)-(H+log(H)))<=1.+1e-9
            target=(p*(-np.log(p)))@z/H
            assert abs(means@z-H*target)<=log(H)+1.+1e-9
            finite_entropy.append({'N':n,'case':name,'H':H,'normal_barycenter_abs':float(abs(p@z)),'entropy_barycenter_abs':float(abs(target))})
            errors=[]; ratios=[];tails=0
            for _ in range(64):
                e=rng.exponential(size=n); x=p/e
                tails+=int(np.max(x)>H);ratios.append(float(np.sum(x)/H));errors.append(float(abs(x@z/np.sum(x)-target)))
            sim.append({'N':n,'case':name,'median_barycenter_error':float(np.median(errors)),'median_sum_over_H':float(np.median(ratios)),'tail_hits_of_64':tails})
    # Actual inverse derivative smooth clock and clustered-support entropy contrast.
    cluster=[]
    for n in (31,101,301):
        z=clock(n);z[1]=np.exp(1j*1e-9)
        a=1/abs(derivative(z))**2;a/=np.sum(a);H=float(-a@np.log(a));assert H<log(2)+1e-4
        cluster.append({'N':n,'H':H,'top2_mass':float(np.sum(np.sort(a)[-2:]))})

    # Finite CUE sanity comparison: no claim of native or asymptotic law.
    cue=[]
    for n in (3,5,7):
        vals=[]
        for _ in range(400):
            X=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/np.sqrt(2)
            U,R=np.linalg.qr(X);D=np.diag(R);U=U*(D/abs(D))[None,:]
            z=np.linalg.eigvals(U);z/=abs(z);w=rng.dirichlet(np.ones(n));a,_=terminal(z,w);vals.append(abs(a)**2)
        avg=float(np.mean(vals));assert abs(avg-.5)<.065
        cue.append({'N':n,'mean_squared_terminal':avg,'samples':len(vals)})

    print(json.dumps({'status':'PASS','trig_union_rank_checks':rank_checks,'strictly_positive_lower_prefix_ambiguities':low_ambiguities,'upper_threshold_full_polynomial_candidate_checks':high_recovery,'successful_rotation_candidates':candidate_count,'max_threshold_residual':max_high_resid,'clock_uniform_exceptions':clock_exceptions,'nonregular_interlaced_positive_exceptions':interlaced_exceptions,'terminal_formula_checks':term_checks,'max_complex_formula_error':max_formula_error,'max_norm_ratio_error':max_relative_norm_error,'rotation_covariance_checks':rotation_checks,'entropy_analytic_inequality_checks':finite_entropy,'entropy_finite_monte_carlo_diagnostics':sim,'clustered_support_bounded_entropy':cluster,'CUE_finite_sanity_not_a_proof':cue},sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
