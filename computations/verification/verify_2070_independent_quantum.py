"""Independent finite checks of reciprocal-Gamma tail/normalization bounds."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    import math
    import numpy as np
    from scipy.special import gammainc, gammaincc, gamma
    from scipy.integrate import quad

    rng = np.random.default_rng(20261228)
    tail_checks = max_checks = cap_checks = finite_mean_checks = 0
    for a in (0.03, 0.1, 0.25, 0.5, 0.75, 0.99):
        C = max(1., 1/(a*gamma(a)))
        c = math.exp(-1)/(a*gamma(a))
        for u in np.geomspace(1e-10, 1e15, 151):
            v = float(gammainc(a,1/u))
            h = min(1., u**(-a))
            assert c*h <= v*(1+1e-12)
            assert v <= C*h*(1+1e-12)
            tail_checks += 1
        for n in (1, 2, 17, 256, 4096):
            w = np.arange(1,n+1,dtype=float)
            arrays = (np.ones(n), w**(-2), np.exp(-w/10), np.exp(rng.uniform(-30,0,n)))
            for p in arrays:
                p = np.maximum(p,1e-300)
                p /= p.sum()
                q = p / (np.sum(p**a)**(1/a))
                assert abs(np.sum(q**a)-1) < 1e-10
                for t in (0.9,0.3,1e-2,1e-4,1e-8):
                    required = np.minimum(1.,(q/t)**a)
                    with np.errstate(divide='ignore'):
                        logcdf = np.sum(np.log(gammaincc(a,q/t)))
                    upper = max(float(gammaincc(a,1/math.sqrt(t))), math.exp(-c*t**(-a/2)))
                    assert math.exp(logcdf) <= upper*(1+1e-10) + 1e-300
                    if max(q)<math.sqrt(t):
                        assert np.all(required+1e-300 >= (q/math.sqrt(t))**a*(1-1e-12))
                        assert np.sum(required) >= t**(-a/2)*(1-1e-10)
                    max_checks += 1
                for L in (1,10,1e3,1e6):
                    # Exact cap expectation p E[G^-1;G>=p/L]+L P(G<p/L).
                    # Incomplete-Gamma recurrence valid at negative a-1.
                    x=q/L
                    ug = gamma(a)*gammaincc(a,x)
                    ig = (ug - np.exp((a-1)*np.log(x)-x))/(a-1)
                    cap = q*ig/gamma(a) + L*gammainc(a,x)
                    assert np.all(cap >= 0)
                    assert cap.sum() <= C*L**(1-a)/(1-a)*(1+1e-9)
                    assert np.sum(gammainc(a,x)) <= C*L**(-a)*(1+1e-10)
                    cap_checks += 1

    for a in (1.01, 1.1, 1.5, 2., 2.5, 4., 10.):
        mu=1/(a-1)
        assert abs(gamma(a-1)/gamma(a)/mu-1)<1e-12
        for T in (1., 2., 10., 1e2, 1e4):
            # Direct integral of truncated inverse-Gamma second moment.
            zz=quad(lambda u: math.exp((a-3)*math.log(u)-u)/gamma(a),1/T,np.inf,epsabs=1e-8)[0]
            eps=mu*gammainc(a-1,1/T)
            truncated_mean=mu*gammaincc(a-1,1/T)
            assert abs(eps+truncated_mean-mu)<1e-10*mu
            assert zz <= T*truncated_mean*(1+1e-8)
            finite_mean_checks+=1

    # Normalizer and repeated-site adverse fixtures, not a proof of asymptotics.
    for a in (0.25,0.5,0.9,1.1,1.5,2.,4.):
        p=np.ones(256)/256
        if a<1:
            p[0]=0.5; p[1:]=0.5/(len(p)-1)
        G=rng.gamma(a,1.,size=(128,len(p)))
        W=(p/G); W/=W.sum(axis=1,keepdims=True)
        assert np.max(np.abs(W.sum(axis=1)-1))<1e-12
        z=np.exp(2j*np.pi*(np.arange(len(p))%7)/7)
        for r in (1,2,7,23):
            m=np.stack([W@(z**j) for j in range(1,r)],axis=1) if r>1 else np.empty((len(W),0))
            B=(r+2*(np.abs(m)**2@np.arange(r-1,0,-1)))/r**2
            grouped=np.stack([W[:,np.arange(len(p))%7==j].sum(axis=1) for j in range(7)],axis=1)
            assert np.all(B+1e-12>=np.max(grouped,axis=1)**2)
            assert np.all(B<=1+1e-12)

    print(f"PASS tail={tail_checks}; max-CDF={max_checks}; capped moment/union={cap_checks}; finite-mean moment={finite_mean_checks}; repeated-site Fejer={7*4*128}")


if __name__ == "__main__":
    main()
