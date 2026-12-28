"""Finite independent checks of the strengthened top-K normalized mass claim."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    import math
    import numpy as np
    from scipy.special import gamma, gammainc, gammaincc
    rng=np.random.default_rng(132070)
    integrals=deterministic=0
    for a in (0.03,0.1,0.25,0.5,0.75,0.99):
        C=max(1.,1/(a*gamma(a)))
        for n in (1,2,17,256,4096):
            w=np.arange(1,n+1,dtype=float)
            for p in (np.ones(n), w**(-2), np.exp(-w/10), np.exp(rng.uniform(-30.,0.,n))):
                p=np.maximum(p,1e-300)
                p/=p.sum()
                q=p/np.sum(p**a)**(1/a)
                for s in (1e-10,1e-6,1e-2,0.5,1.,10.,1e3):
                    x=q/s
                    # Integral of q/G restricted G>=q/s, using the exact gamma recurrence.
                    ig=(gamma(a)*gammaincc(a,x)-np.exp((a-1)*np.log(x)-x))/(a-1)
                    val=q*ig/gamma(a)
                    assert np.all(val>=-1e-300)
                    assert np.sum(val)<=C*s**(1-a)/(1-a)*(1+1e-10)
                    assert np.sum(gammainc(a,x))<=C*s**(-a)*(1+1e-10)
                    integrals+=1
                # Verify deterministic implications for arbitrary thresholds,
                # including repeated sites, and boundary equality of the count.
                if n>256: continue
                V=q[None,:]/rng.gamma(a,1.,size=(64,n))
                for s in (0.01,0.5,3.):
                    total=V.sum(axis=1)
                    small=(V*(V<=s)).sum(axis=1)
                    count=(V>s).sum(axis=1)
                    norm=V/total[:,None]
                    # Chosen large labels are among the top K, even ties.
                    top=np.cumsum(np.sort(norm,axis=1)[:,::-1],axis=1)
                    for K in (1,2,8,32,256):
                        if K>n: continue
                        for eps in (0.01,0.25,0.8):
                            t=0.1
                            good=(total>=t)&(small<=eps*t)&(count<=K)
                            assert np.all(top[good,K-1]>=1-eps-1e-12)
                            deterministic+=int(np.sum(good))
    print(f'PASS Eq9 truncated-expectation/count pairs={integrals}; Eq10 deterministic good-event top-K checks={deterministic}')


if __name__ == "__main__":
    main()
