"""Independent finite adversarial controls for the positive-edge and transport notes."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

def main():
    import math
    import random
    import mpmath as mp

    mp.mp.dps=140
    rng=random.Random(286122026)
    C=12*mp.pi
    c=mp.log(4)/(32*mp.pi)

    spectra=edges_checked=phase_checks=cut_checks=transport_checks=0
    max_phase=mp.mpf(0); max_cut=mp.mpf(0); max_bound_ratio=mp.mpf(0)
    min_offdiag=mp.mpf(1)

    def check(t):
        nonlocal spectra,edges_checked,phase_checks,cut_checks,transport_checks,max_phase,max_cut,max_bound_ratio,min_offdiag
        t=sorted(mp.mpf(x) for x in t)
        n=len(t)
        assert n%2==1 and max(t)-min(t)<2*mp.pi
        assert all(t[i+1]>t[i] for i in range(n-1))
        # Log-domain normalization, avoiding raw huge/small derivatives.
        loga=[-sum(mp.log(2*abs(mp.sin((t[i]-t[j])/2))) for j in range(n) if i!=j) for i in range(n)]
        mx=max(loga)
        a=[mp.exp(x-mx) for x in loga]
        norm=mp.sqrt(sum(x*x for x in a));a=[x/norm for x in a]
        b=[sum((-1)**j*a[(i-j)%n] for j in range(n))/2 for i in range(n)]
        tol=mp.mpf('1e-110')
        assert max(abs(a[i]-b[i]-b[(i-1)%n]) for i in range(n))<tol
        assert min(b)>-tol  # tiny positive exact values may be below working precision
        g=[t[i+1]-t[i] if i<n-1 else t[0]+2*mp.pi-t[i] for i in range(n)]
        for i in range(n):
            rhs=C*mp.exp(-c*n*g[i])
            assert b[i]<=rhs+tol
            max_bound_ratio=max(max_bound_ratio,b[i]/rhs)
            edges_checked+=1
        # Half-integer jump cancellation and piecewise-constant integral,
        # on the t0 cut and on a shifted cut splitting a nontrivial gap.
        for k in range(n-1):
            ell=mp.mpf(k)-mp.mpf(n-2)/2
            jump=sum((-1)**i*a[i]*mp.exp(1j*ell*t[i]) for i in range(n))
            assert abs(jump)<tol
            max_phase=max(max_phase,abs(jump));phase_checks+=1
            def integ(i,l,r):
                return (-1)**i*b[i%n]*(mp.exp(1j*ell*r)-mp.exp(1j*ell*l))/(1j*ell)
            base=sum(integ(i,t[i],t[i]+g[i]) for i in range(n))
            assert abs(base)<tol
            q=(n//2)
            cut=t[q]+mp.mpf('0.37')*g[q]
            pieces=integ(q,cut,t[q]+g[q])
            for j in range(q+1,q+n):
                i=j%n; cycle=j//n
                l=t[i]+cycle*2*mp.pi
                pieces+=integ(j,l,l+g[i])
            pieces+=integ(q+n,t[q]+2*mp.pi,cut+2*mp.pi)
            assert abs(base-pieces)<tol and abs(pieces)<tol
            max_cut=max(max_cut,abs(base-pieces));cut_checks+=1
        # Independent reversible transport arithmetic.
        p=[x*x for x in a]
        w=[b[i]*min(a[i],a[(i+1)%n]) for i in range(n)]
        assert min(p[i]-w[i]-w[(i-1)%n] for i in range(n))>-tol
        offdiag=2*sum(w)
        assert offdiag>=mp.mpf(2)/3-tol and offdiag<=1+tol
        min_offdiag=min(min_offdiag,offdiag)
        H=-sum(x*mp.log(x) for x in p if x>0)
        mean=2*sum(w[i]*n*g[i] for i in range(n))
        assert mean <= 2/c*(H+1/mp.e+mp.log(C)/2)+tol
        for i in range(n):
            if p[i]<mp.mpf('1e-90'): continue
            j=(i+1)%n if b[i]>=b[(i-1)%n] else (i-1)%n
            gi=g[i] if j==(i+1)%n else g[(i-1)%n]
            assert p[j]>=p[i]/4-tol
            assert n*gi<=mp.log(2*C/mp.sqrt(p[i]))/c+tol
        spectra+=1;transport_checks+=1

    for n in [3,5,7,17,31,53,101]:
        # Uniform with a nonstandard real lift/origin.
        check([mp.mpf('-1.73')+2*mp.pi*i/n for i in range(n)])
        # Distinct uneven circle with deterministic seed.
        check([mp.mpf(str(x))*2*mp.pi for x in sorted(rng.random() for _ in range(n))])
        # All states in a short arc: one giant forward wrap gap.
        check([mp.mpf('-0.3')+mp.mpf('0.4')*(mp.mpf(i)/(n-1))**2 for i in range(n)])
        # Near-colliding three-node cluster, remaining positions far away.
        t=[-mp.mpf('1e-24'),mp.mpf(0),mp.mpf('1e-24')]
        if n>3: t += [mp.mpf('0.5')+mp.mpf('4.4')*(i+1)/(n-2) for i in range(n-3)]
        check(t)

    # Near-sharp cluster sequence independently checks attainable pmax and
    # actual coupling off-diagonal mass, not just abstract positive edges.
    sharp=[]
    for eps in [mp.mpf('1e-2'),mp.mpf('1e-5'),mp.mpf('1e-12'),mp.mpf('1e-24')]:
        t=[-eps,mp.mpf(0),eps,mp.mpf(1.7),mp.mpf(4.5)]
        a=[1/mp.fprod(2*abs(mp.sin((t[i]-t[j])/2)) for j in range(5) if i!=j) for i in range(5)]
        norm=mp.sqrt(sum(x*x for x in a));a=[x/norm for x in a]
        b=[sum((-1)**j*a[(i-j)%5] for j in range(5))/2 for i in range(5)]
        p=[x*x for x in a];offdiag=2*sum(b[i]*min(a[i],a[(i+1)%5]) for i in range(5))
        sharp.append((max(p),offdiag))
    assert abs(sharp[-1][0]-mp.mpf(2)/3)<mp.mpf('1e-20')
    assert abs(sharp[-1][1]-mp.mpf(2)/3)<mp.mpf('1e-20')

    # Integer m,L budget, threshold/gap edge cases, and analytic kernel
    # bounds including actual Fourier-polynomial half-integer range.
    kernel_checks=0
    for n in [3,5,15,17,19,31,101,501,1001,5001]:
        gaps=[mp.mpf('1e-10'),2*mp.pi*(1-mp.mpf('1e-14')),
              min(2*mp.pi*(1-mp.mpf('1e-14')),32*mp.pi/n),
              min(2*mp.pi*(1-mp.mpf('1e-14')),32*mp.pi/n*(1+mp.mpf('1e-12')))]
        gaps += [4*mp.pi/(j+mp.mpf('1e-10')) for j in (3,7,20,50)]
        for g in gaps:
            if n*g<32*mp.pi:
                assert C*mp.exp(-c*n*g)>1
                continue
            L=int(mp.ceil(4*mp.pi/g));m=(n-3)//(2*(L-1))
            assert L>=3 and m>=n*g/(32*mp.pi) and m>=1
            assert m*(L-1)<=mp.mpf(n-3)/2
            assert 4*mp.pi<=L*g<6*mp.pi
            assert 1/mp.mpf(L*m)<g/2
            for x in [mp.mpf(0),mp.mpf('.3')/(L*m),1/mp.mpf(L*m)]:
                ratio=1 if x==0 else mp.sin(L*x/2)/(L*mp.sin(x/2))
                assert ratio**(2*m)>=mp.mpf(11)/12
                assert mp.cos(x/2)>mp.mpf('.5')
            for x in [g/2,(g/2+mp.pi)/2,mp.pi]:
                actual=(mp.sin(L*x/2)/(L*mp.sin(x/2)))**(2*m)
                bound=(mp.pi/(L*x))**(2*m)
                assert actual<=bound+mp.mpf('1e-120')
            kernel_checks+=1
    print('PASS spectra',spectra,'actual edges',edges_checked,'signed half-frequency tests',phase_checks,'shift-cut tests',cut_checks,'transport',transport_checks)
    print('PASS maximum signed phase residual',mp.nstr(max_phase,5),'shifted-cut discrepancy',mp.nstr(max_cut,5),'maximum localization ratio',mp.nstr(max_bound_ratio,5))
    print('PASS sharp cluster final pmax/offdiag',mp.nstr(sharp[-1][0],28),mp.nstr(sharp[-1][1],28),'minimum offdiag',mp.nstr(min_offdiag,28),'kernel threshold controls',kernel_checks)


if __name__ == "__main__":
    main()
