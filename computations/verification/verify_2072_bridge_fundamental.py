"""Independent numerical checks of TRACE2072 reciprocal-edge bridge and clock tangent."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from random import Random
    import mpmath as mp
    mp.mp.dps=70
    rng=Random(20722)

    # Fourier convention and independent normalization by direct one-variable integration.
    def ker(s): return 1/(2*mp.cosh(s/2))
    for xi in [mp.mpf(v)/3 for v in range(-9,10)]:
        # Use real cosine transform and exponential tails; 100 is enough at 1e-19 precision.
        got=2*mp.quad(lambda s:ker(s)*mp.cos(xi*s),[0,1,5,15,40,100])
        assert abs(got-mp.pi/mp.cosh(mp.pi*xi))<mp.mpf('1e-19')
    for n in (3,5,7,9,13,21):
        m=(n-1)//2
        conv = mp.pi**(n-2)/2*mp.quad(lambda v:mp.sech(v)**n,[-mp.inf,0,mp.inf])
        target=mp.pi**(2*m)*mp.binomial(2*m,m)/4**m
        assert abs(2*conv/target-1)<mp.mpf('1e-60')
        C=mp.fprod((r-mp.mpf('.5'))**2 for r in range(1,m+1))
        assert abs(C*(2*mp.pi)**(n-1)/mp.factorial(n-1)/target-1)<mp.mpf('1e-60')
    print('PASS numerical Fourier transform 19 and bridge normalizations 6')

    # Log-B coordinate Jacobian and exact pointwise cancellation, checked using direct derivatives.
    for n in (3,5,7,11,15):
        for _ in range(10):
            x=[mp.mpf(0)]+[mp.mpf(rng.randrange(-100,101))/13 for j in range(1,n)]
            c=mp.mpf(rng.randrange(1,31))/17
            B=[c*mp.exp(v)/sum(mp.exp(w) for w in x) for v in x]
            J=mp.matrix([[B[j]*((1 if j==k else 0)-B[k]/c) for k in range(1,n)] for j in range(1,n)])
            got=mp.det(J); want=mp.fprod(B)/c
            assert abs(got/want-1)<mp.mpf('1e-60')
            assert abs((got/mp.fprod(B[j-1]+B[j] for j in range(n)))/(mp.fprod(ker(x[j]-x[j-1]) for j in range(n))/c)-1)<mp.mpf('1e-60')
    print('PASS bridge pointwise log-coordinate cancellation 50')

    # Every discrete cotangent Fourier symbol and multiplier, plus direct random tangent test.
    mode=0
    for n in (3,5,7,9,13,21,41,81):
        for k in range(1,n):
            z=mp.fsum(mp.cot(mp.pi*j/n)*mp.exp(-2j*mp.pi*k*j/n) for j in range(1,n))
            # Avoid accidental binary floating complex because -2j is purely integral and multiplies mp.pi.
            assert abs(z+1j*(n-2*k))<mp.mpf('1e-60')
            h=mp.mpf(n)*abs(1+mp.exp(-2j*mp.pi*k/n))/(2*mp.pi*abs(z))
            xx=abs(1-mp.mpf(2*k)/n)
            assert abs(h-mp.sin(mp.pi*xx/2)/(mp.pi*xx))<mp.mpf('1e-60')
            assert 1/mp.pi<h<mp.mpf('.5')
            mode+=1
        # Direct coordinate tangent q->h, no Fourier decomposition used for inversion.
        E=mp.matrix([[(1 if j==k else 0)+(1 if (j-1)%n==k else 0) for k in range(n)] for j in range(n)])
        K=mp.matrix([[0 if j==k else mp.cot(mp.pi*(j-k)/n) for k in range(n)] for j in range(n)])
        for _ in range(5):
            q=[mp.mpf(rng.randrange(-100,101)) for j in range(n)]
            mean=sum(q)/n; q=mp.matrix([x-mean for x in q])
            if mp.norm(q)==0: continue
            h=mp.lu_solve(E,(2*mp.pi/n)*(K*q))
            ratio=mp.norm(q)/mp.norm(h)
            assert abs(sum(h))<mp.mpf('1e-60') and 1/mp.pi<=ratio<=mp.mpf('.5')
    print('PASS clock cotangent symbols and uniform multiplier bounds',mode,'and random tangent inequalities')


if __name__ == "__main__":
    main()
