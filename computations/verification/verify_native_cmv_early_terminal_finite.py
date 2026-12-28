#!/usr/bin/env python3
"""Independent exact finite reciprocal derivative / mirror OPUC
duality, determinant complements and illustrative auxiliary-clock
Gaussian/entropy numerical controls. No native local law inferred."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from fractions import Fraction as F
    from itertools import combinations
    import numpy as np
    import json

    ZERO=(F(0),F(0)); ONE=(F(1),F(0))
    def z(a=0,b=0):return F(a),F(b)
    def add(a,b):return a[0]+b[0],a[1]+b[1]
    def neg(a):return -a[0],-a[1]
    def sub(a,b):return add(a,neg(b))
    def cj(a):return a[0],-a[1]
    def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def sc(a,t):return a[0]*t,a[1]*t
    def n2(a):return a[0]**2+a[1]**2
    def div(a,b):return sc(mul(a,cj(b)),1/n2(b))
    def pw(a,k):
        if k<0:return pw(cj(a),-k) # for unit circle points
        r=ONE
        for _ in range(k):r=mul(r,a)
        return r
    def csum(v):
        r=ZERO
        for a in v:r=add(r,a)
        return r
    def evalp(c,x):return csum(mul(y,pw(x,j)) for j,y in enumerate(c))
    def circle(t):return div(z(1,t),z(1,-t))
    def solve(A,y):
        K=len(A);T=[list(row)+[rhs] for row,rhs in zip(A,y)]
        for j in range(K):
            k=next(k for k in range(j,K) if T[k][j]!=ZERO)
            T[j],T[k]=T[k],T[j]
            p=T[j][j];T[j]=[div(v,p) for v in T[j]]
            for k in range(K):
                if k!=j:
                    p=T[k][j];T[k]=[sub(a,mul(p,b)) for a,b in zip(T[k],T[j])]
        return [row[-1] for row in T]
    def monic(nodes,w,k):
        if k==0:return [ONE]
        m=lambda j:csum(sc(pw(x,j),y) for x,y in zip(nodes,w))
        A=[[m(j-i) for j in range(k)] for i in range(k)]
        b=[neg(m(k-i)) for i in range(k)]
        return solve(A,b)+[ONE]
    def alpha(nodes,w,k):return neg(cj(monic(nodes,w,k+1)[0]))
    def delta2(nodes,I):
        r=F(1)
        for i,j in combinations(I,2):r*=n2(sub(nodes[i],nodes[j]))
        return r
    def gramdet(nodes,w,k):
        s=F(0)
        for I in combinations(range(len(nodes)),k):
            q=F(1)
            for i in I:q*=w[i]
            s+=q*delta2(nodes,I)
        return s
    def primeprod(vals):
        r=ONE
        for v in vals:r=mul(r,v)
        return r
    cases=[
        ([circle(F(j,7)) for j in (-3,1,4)],[1,2,5]),
        ([z(1),z(0,1),z(-1),z(0,-1)],[1,3,7,2]),
        ([circle(F(j,9)) for j in (-5,-1,0,2,7)],[2,1,9,3,4]),
        ([circle(F(j,11)) for j in (-7,-3,-1,0,2,4,8)],[2,12,1,3,8,7,6]),
    ]
    checks=0;det_checks=0;interp_checks=0
    for nodes,ww in cases:
        n=len(nodes);w=[F(k,sum(ww)) for k in ww]
        assert len(set(nodes))==n and all(n2(x)==1 for x in nodes)
        P0=primeprod(neg(x) for x in nodes)
        deriv=[primeprod(sub(x,y) for j,y in enumerate(nodes) if j!=i) for i,x in enumerate(nodes)]
        wh=[1/(a*n2(b)) for a,b in zip(w,deriv)]
        t=[q/sum(wh) for q in wh]
        tt=[1/(a*n2(b)) for a,b in zip(t,deriv)];tt=[q/sum(tt) for q in tt]
        assert tt==w
        D=gramdet(nodes,w,n)
        for k in range(n+1):
            assert gramdet(nodes,w,n-k)/D==gramdet(nodes,wh,k)
            det_checks+=1
        for k in range(n-1):
            ah=alpha(nodes,wh,k);a=alpha(nodes,w,n-k-2)
            assert a==mul(cj(P0),cj(ah))
            checks+=1
            G=monic(nodes,wh,k);h=sum(wi*n2(evalp(G,x)) for x,wi in zip(nodes,wh))
            Phi=monic(nodes,w,n-k-1)
            for i,x in enumerate(nodes):
                expected=div(cj(evalp(G,x)),sc(cj(deriv[i]),h*w[i]))
                assert evalp(Phi,x)==expected
                interp_checks+=1
        assert alpha(nodes,w,n-1)==alpha(nodes,t,n-1)==neg(cj(P0))

    # Auxiliary perfect-clock numerical sanity check for fixed early prefix
    # and entropy-tail concentration, not an actual native asymptotic test.
    rng=np.random.default_rng(2068)
    clock=[]
    for n in (256,1024,4096):
        zeta=np.exp(2j*np.pi*np.arange(n)/n)
        batches=2000
        S=np.zeros((3,3),complex);U=np.zeros((3,3),complex)
        tail2=0.;tailmean=0.;count=0
        for _ in range(10):
            E=rng.exponential(size=(batches//10,n))
            W=E/E.sum(axis=1)[:,None]
            M=W@np.stack([zeta,zeta**2,zeta**3],axis=1)
            # Numerical exact finite monic orthogonalization for k=1,2,3.
            vals=[]
            for row in M:
                def mm(k):
                    if k==0:return 1.
                    return row[k-1] if k>0 else row[-k-1].conjugate()
                a=[]
                for k in (1,2,3):
                    G=np.array([[mm(j-i) for j in range(k)] for i in range(k)])
                    b=np.array([mm(k-i) for i in range(k)])
                    c=np.linalg.solve(G,-b)
                    a.append(-c[0].conjugate())
                vals.append(a)
            a=np.sqrt(n)*np.array(vals)
            S+=a.conj().T@a;U+=a.T@a
            reciprocal=1/E
            tail=np.abs((reciprocal@zeta)/reciprocal.sum(axis=1))
            tail2+=(tail**2).sum();tailmean+=tail.sum();count+=E.shape[0]
        cov=S/count;pseudo=U/count
        # Deliberately loose finite statistical guard; no assertion of a
        # rate or extrapolation to actual native spectrum.
        assert np.max(np.abs(cov-np.eye(3)))<.25
        assert np.max(np.abs(pseudo))<.25
        # CUE terminal uniform disk has E|alpha|²=1/2, sharply separated
        # from clock terminal reciprocal weight observations here.
        assert tail2/count<.35
        clock.append({"n":n,"early_cov_max_error":float(np.max(np.abs(cov-np.eye(3)))),
                      "early_pseudocov_max":float(np.max(np.abs(pseudo))),
                      "terminal_modulus_mean":float(tailmean/count),
                      "terminal_second_moment":float(tail2/count)})
    print(json.dumps({"result":"PASS","exact_complex_mirror_checks":checks,
                      "exact_complement_Gram_det_checks":det_checks,
                      "exact_interpolation_values":interp_checks,
                      "clock_auxiliary_sanity":clock,"scope":"finite identities and nonnative clock diagnostics only"},sort_keys=True))


if __name__ == "__main__":
    main()
