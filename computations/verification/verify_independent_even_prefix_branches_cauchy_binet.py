#!/usr/bin/env python3
"""Independent 100-decimal even critical-branch and complementary Gram checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from itertools import combinations
    from random import Random
    import json
    import mpmath as mp
    mp.mp.dps=100
    r=Random(2067);TOL=mp.mpf('1e-60')

    def features(t,k):return [mp.mpf(1)]+[mp.cos(j*t) for j in range(1,k+1)]+[mp.sin(j*t) for j in range(1,k+1)]
    def V(ts,k):return mp.matrix(len(features(ts[0],k)),len(ts)) if len(ts)==0 else mp.matrix(list(map(list,zip(*(features(t,k) for t in ts)))))
    def dot(a,b):return mp.fsum(x*y for x,y in zip(a,b))
    def jac(ts,p,k):
        n=len(ts);cols=[]
        v=[features(t,k)[1:] for t in ts]
        for i in range(n-1):cols.append([a-b for a,b in zip(v[i],v[-1])])
        cols.append([-dot(p,[j*mp.sin(j*t) for t in ts]) for j in range(1,k+1)]+[dot(p,[j*mp.cos(j*t) for t in ts]) for j in range(1,k+1)])
        return mp.matrix(list(map(list,zip(*cols))))

    def f(ts,t):return mp.fprod(mp.sin((t-s)/2) for s in ts)
    def jets(ts):
        u=[mp.mpf('.5')*mp.fprod(mp.sin((t-s)/2) for j,s in enumerate(ts) if i!=j) for i,t in enumerate(ts)]
        v=[u[i]*mp.fsum(mp.cot((t-s)/2) for j,s in enumerate(ts) if i!=j) for i,t in enumerate(ts)]
        return u,v

    branches=[];regular=0;smaller=0;all_dets=0;max_deter=mp.mpf(0);max_prefix=mp.mpf(0)
    for n in (2,4,6,8):
        k=n//2
        for trial in range(3):
            ts=sorted([2*mp.pi*i/n+mp.mpf(r.randrange(-60,61))/100/n for i in range(n)])
            u,v=jets(ts)
            candidates=[];delta=mp.mpf('.01')/n;remaining=1-n*delta
            for i in range(n):
                for j in range(i+1,n):
                    if u[i]*u[j]>=0:continue
                    a=(-delta*mp.fsum(u)-remaining*u[j])/(u[i]-u[j]);b=remaining-a
                    if min(a,b)<=0:continue
                    p0=[delta]*n;p0[i]+=a;p0[j]+=b
                    candidates.append((abs(dot(v,p0)),p0,i,j))
            mag,p0,i,j=max(candidates,key=lambda x:x[0]);assert mag>mp.mpf('1e-10');assert abs(dot(u,p0))<TOL
            assert min(p0)>0
            for ee in (mp.mpf('1e-6'),mp.mpf('-1e-6'),mp.mpf('2e-6')):
                p=p0[:];p[i]+=ee;p[j]-=ee
                assert min(p)>0;guess=2*dot(u,p)/dot(v,p)
                def F(phi):return dot(p,[f(ts,t-phi) for t in ts])
                def G(phi):return -dot(u,p) if phi==0 else F(phi)/phi
                phi=mp.findroot(G,(guess*mp.mpf('.9'),guess*mp.mpf('1.1')),tol=TOL**2,maxsteps=40)
                assert abs(phi)>mp.mpf('1e-12') and abs(phi)<mp.mpf('.01')
                rhs=V(ts,k)*mp.matrix(p);VR=V([t+phi for t in ts],k)
                q=list(mp.lu_solve(VR.T*VR,VR.T*rhs));err=max(abs(x) for x in VR*mp.matrix(q)-rhs)
                assert min(q)>0 and abs(mp.fsum(q)-1)<TOL;assert err<TOL
                assert abs(dot(u,p))>mp.mpf('1e-12') and abs(dot(u,q))>mp.mpf('1e-12')
                Jp=mp.det(jac(ts,p,k));Jq=mp.det(jac([t+phi for t in ts],q,k))
                assert abs(Jp)>mp.mpf('1e-12') and abs(Jq)>mp.mpf('1e-12')
                # Both distinct regular branches: no shared node for sufficiently small nonzero phi.
                assert min(abs(mp.exp(1j*t)-mp.exp(1j*(s+phi))) for t in ts for s in ts)>mp.mpf('1e-12')
                max_prefix=max(max_prefix,err)
                branches.append({'n':n,'phi':mp.nstr(phi,8),'min_p':mp.nstr(min(p),6),'min_q':mp.nstr(min(q),6),'det_p':mp.nstr(Jp,8),'det_q':mp.nstr(Jq,8)})
        # Even regular support at K=n/2: alternating moment determines rotation modulo exact symmetry.
        ts=[mp.mpf('.217')+2*mp.pi*i/n for i in range(n)]
        for trial in range(8):
            p=[mp.mpf(r.randrange(1,1000)) for i in range(n)];tot=mp.fsum(p);p=[x/tot for x in p]
            if abs(dot(p,[(-1)**i for i in range(n)]))<mp.mpf('1e-8'):continue
            m=dot(p,[mp.exp(1j*k*t) for t in ts]);P0=mp.fprod(-mp.exp(1j*t) for t in ts)
            # P_r(lambda)=lambda^n + P0 r^n; m_k+P0 r^n conjugate(m_k)=0
            rpow=-m/(P0*mp.conj(m));assert abs(rpow-1)<TOL
            regular+=1
            # All lower prefixes share positive perturbation with exact same origin.
            ep=min(p)/4; q=[w+ep*(-1)**i for i,w in enumerate(p)]
            assert min(q)>0 and max(abs(x) for x in V(ts,k-1)*(mp.matrix(p)-mp.matrix(q)))<TOL
            smaller+=1

    # Complementary Cauchy-Binet determinants, with unnormalized dual Gram matrices and
    # independent exact weighted subset expansion. Both regular and clustered nodes.
    def Gram(z,w,k):
        if k==0:return mp.mpf(1)
        G=mp.matrix(k)
        for a in range(k):
            for b in range(k):G[a,b]=mp.fsum(w[i]*z[i]**b*mp.conj(z[i]**a) for i in range(len(z)))
        return mp.re(mp.det(G))
    def CB(z,w,k):
        return mp.fsum(mp.fprod(w[i] for i in I)*mp.fprod(abs(z[i]-z[j])**2 for i,j in combinations(I,2)) for I in combinations(range(len(z)),k))
    cb=0
    for n in (3,4,5,6,7,8):
        for shape in ('clock','clustered'):
            t=[2*mp.pi*i/n for i in range(n)]
            if shape=='clustered':t[1]=mp.mpf('1e-9')
            z=[mp.exp(1j*x) for x in t];w=[mp.exp(mp.mpf(r.randrange(-1200,0))/100) for _ in range(n)];tw=mp.fsum(w);w=[x/tw for x in w]
            pp=[mp.fprod(z[i]-z[j] for j in range(n) if j!=i) for i in range(n)]
            dual=[1/(w[i]*abs(pp[i])**2) for i in range(n)];D_n=CB(z,w,n)
            for k in range(n+1):
                d1=CB(z,dual,k);d2=CB(z,w,n-k)/D_n;d3=Gram(z,dual,k)
                err=max(abs(d1/d2-1),abs(d3/d2-1));max_deter=max(max_deter,err);assert err<TOL
                cb+=1
    print(json.dumps({'status':'PASS','decimal_precision':mp.mp.dps,'nonregular_even_two_regular_positive_branches':len(branches),'N2_included':any(x['n']==2 for x in branches),'sample_min_branch_jacobian_abs':min(min(abs(float(b['det_p'])),abs(float(b['det_q']))) for b in branches),'max_prefix_error':mp.nstr(max_prefix,8),'regular_even_threshold_checks':regular,'regular_even_lower_prefix_ambiguities':smaller,'complementary_Cauchy_Binet_checks':cb,'max_relative_determinant_error':mp.nstr(max_deter,8)},sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
