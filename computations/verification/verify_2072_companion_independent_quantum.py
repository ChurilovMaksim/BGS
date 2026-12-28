"""Independent exact differential determinants and numerical bridge/clock checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from fractions import Fraction as F
    import math
    import random
    import numpy as np
    from scipy.special import beta
    from scipy.integrate import quad
    from scipy.signal import fftconvolve

    def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    def conj(z):return(z[0],-z[1])
    def w_from_v(v):return ((1-v*v)/(1+v*v),2*v/(1+v*v))
    def det(M):
        M=[list(r) for r in M]; d=F(1)
        for j in range(len(M)):
            k=next((k for k in range(j,len(M)) if M[k][j]),None)
            if k is None:return F(0)
            if k!=j:M[j],M[k]=M[k],M[j];d=-d
            p=M[j][j];d*=p
            for k in range(j+1,len(M)):
                if M[k][j]:
                    f=M[k][j]/p
                    for l in range(j+1,len(M)):M[k][l]-=f*M[j][l]
                    M[k][j]=F(0)
        return d

    r=random.Random(20722072)
    detchecks=projective=volume=0
    for n in (3,5,7,9,11,13):
        CN=math.prod(F(2*k-1,2)**2 for k in range(1,(n+1)//2))
        m=(n-1)//2
        assert CN*F(2)**(n-1)/math.factorial(n-1)==F(math.comb(2*m,m),4**m)
        volume+=1
        # direct full cyclic map and its restriction to affine tail coordinates
        L=[[F((i==j)+(j==(i-1)%n)) for j in range(n)] for i in range(n)]
        assert det(L)==2
        LT=[[L[i][j]-L[i][0] for j in range(1,n)] for i in range(1,n)]
        assert det(LT)==1
        for fixture in range(4):
            if fixture==0:vs=[F(i) for i in range(n)]
            elif fixture==1:vs=sorted([F(0)]+[F(i,10**(i+2)) for i in range(1,n)])
            elif fixture==2:vs=[F(0)]+[F(10**i) for i in range(1,n)]
            else:vs=[F(0)]+sorted(set(F(r.randint(1,100),r.randint(1,100)) for _ in range(3*n)))[:n-1]
            w=[w_from_v(v) for v in vs]
            aa=[1/math.prod(2*abs(mul(wi,conj(wj))[1]) for j,wj in enumerate(w) if i!=j) for i,wi in enumerate(w)]
            A=[a/sum(aa) for a in aa]
            # Independent derivative directly from log absolute chord products,
            # without the signed half-integer nullspace.
            J=[]
            for i in range(n):
                row=[]
                for j in range(n):
                    if i==j:
                        row.append(-sum(F(1,2)*u[0]/u[1] for l in range(n) if l!=i for u in [mul(w[i],conj(w[l]))]))
                    else:
                        u=mul(w[i],conj(w[j])); row.append(F(1,2)*u[0]/u[1])
                J.append(row[1:])
            weighted=[sum(A[i]*J[i][j] for i in range(n)) for j in range(n-1)]
            JA=[[A[i]*(J[i][j]-weighted[j]) for j in range(n-1)] for i in range(1,n)]
            JL=[[J[i][j]-J[0][j] for j in range(n-1)] for i in range(1,n)]
            assert abs(det(JA))==CN*math.prod(A)
            assert abs(det(JL))==CN
            detchecks+=2
            for c in (F(1,3),F(1,2),F(2),F(17,11)):
                b=[F(r.randint(1,100)) for i in range(n)]
                b=[v*c/sum(b) for v in b]
                db=[[b[i]*(i==j)-b[i]*b[j]/c for j in range(1,n)] for i in range(1,n)]
                assert det(db)==math.prod(b)/c
                x=np.log(np.asarray([float(v/b[0]) for v in b]))
                k=1/(2*np.cosh((x-np.roll(x,1))/2))
                exact=math.prod(b)/math.prod(b[i-1]+b[i] for i in range(n))
                assert abs(float(exact)-np.prod(k))<1e-13
                projective+=1

    # Numerical Fourier transforms via integration of the real even function.
    def k(x):return 1/(2*np.cosh(x/2))
    ftchecks=0
    for xi in (0.,.01,.1,.25,.5,1.,2.,3.):
        h=2*quad(lambda x: k(x)*math.cos(xi*x),0,100,epsabs=1e-12)[0]
        assert abs(h-math.pi/math.cosh(math.pi*xi))<2e-10
        ftchecks+=1
    # Direct convolution on an evenly spaced grid, independent of beta functions.
    dx=.015; u=np.arange(-4000,4001)*dx; K=k(u)
    C=K.copy(); convolution=0
    for n in range(2,12):
        C=fftconvolve(C,K)*dx
        direct=C[len(C)//2]
        analytical=math.pi**(n-2)*beta(.5,n/2)/2
        assert abs(direct/analytical-1)<2e-10
        if n%2:
            m=(n-1)//2
            assert abs(2*direct/(math.pi**(2*m)*math.comb(2*m,m)/4**m)-1)<2e-10
        convolution+=1
    # Clock symbol and inverse tangent multiplier in true physical space.
    clock=0
    rng=np.random.default_rng(2072)
    for n in (3,5,7,11,41,101,301,501):
        v=np.zeros(n); rr=np.arange(1,n); v[1:]=1/np.tan(np.pi*rr/n)
        sym=np.fft.fft(v)
        assert abs(sym[0])<2e-10*n
        assert np.max(abs(sym[1:]+1j*(n-2*rr)))<2e-10*n
        multiplier=n*(1+np.exp(-2j*np.pi*rr/n))/(2*np.pi*sym[1:])
        x=np.abs(1-2*rr/n)
        assert np.max(abs(np.abs(multiplier)-np.sin(np.pi*x/2)/(np.pi*x)))<1e-9
        assert np.min(np.abs(multiplier))>1/np.pi-1e-9
        assert np.max(np.abs(multiplier))<.5+1e-9
        h=rng.normal(size=n); h-=h.mean()
        Q=np.r_[0.,multiplier*np.fft.fft(h)[1:]]
        q=np.fft.ifft(Q)
        assert max(abs(q.imag))<1e-9
        # Exact differential relation in coordinates; convolution physically.
        physical=np.array([sum(v[(j-l)%n]*q[l].real for l in range(n)) for j in range(n)])*np.pi/n
        assert np.max(abs(physical-(h+np.roll(h,1))/2))<1e-9
        assert np.linalg.norm(q)/np.linalg.norm(h)>=1/np.pi-1e-9
        assert np.linalg.norm(q)/np.linalg.norm(h)<=.5+1e-9
        clock+=n-1
    print(f'PASS rational direct determinants={detchecks}; affine/projective chart checks={projective}; factorial volume={volume}; direct Fourier quadratures={ftchecks}; direct convolutions={convolution}; clock modes={clock}')


if __name__ == "__main__":
    main()
