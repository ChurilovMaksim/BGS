import json, math
import numpy as np
from scipy.linalg import toeplitz
rng=np.random.default_rng(312026)
maxv=maxa=maxj=maxf=maxphi=0.0
nt=0
# Independent moments -> Schur extraction via direct monic orthogonality.
def alpha_from_w(z,w,K):
    out=[]
    for j in range(1,K+1):
        A=np.array([[np.sum(w*z**(s-r)) for s in range(j)] for r in range(j)])
        b=np.array([np.sum(w*z**(j-r)) for r in range(j)])
        poly=np.linalg.solve(A,-b)
        out.append(-np.conj(poly[0]))
    return np.array(out)
def realvec(x):
    return np.stack((x.real,x.imag),axis=-1).ravel()
for N in (3,5,7,9,11):
    K=(N-1)//2
    for _ in range(12):
        z=np.exp(1j*(2*np.pi*np.arange(N)/N+rng.normal(0,.1,N)))
        w=rng.uniform(.8,1.2,N);w=w/w.sum()
        A=np.stack([realvec(z[i]**np.arange(1,K+1)-z[-1]**np.arange(1,K+1)) for i in range(N-1)],axis=1)
        ld=np.linalg.slogdet(A)[1]
        vand=sum(math.log(abs(z[j]-z[i])) for i in range(N) for j in range(i+1,N))
        maxv=max(maxv,abs(ld-(vand-K*math.log(2))))
        alpha=alpha_from_w(z,w,K)
        d=1e-6
        J=[]
        for i in range(N-1):
            v=np.zeros(N);v[i]=d;v[-1]=-d
            J.append(realvec((alpha_from_w(z,w+v,K)-alpha_from_w(z,w-v,K))/(2*d)))
        lJ=np.linalg.slogdet(np.array(J).T)[1]
        ell=-np.log1p(-abs(alpha)**2)
        log_tri=sum(-2*(K-1-j)*ell[j] for j in range(K))
        maxa=max(maxa,abs(ld-lJ-log_tri))
        logf=math.lgamma(N)-(vand-K*math.log(2))+log_tri
        logg=sum(math.log((N-j-1)/math.pi)-(N-j-2)*ell[j] for j in range(K))
        maxj=max(maxj,abs(logf-logg-(math.lgamma(K+1)+K*math.log(2*math.pi)-vand+sum((j+1)*ell[j] for j in range(K)))))
        j=K+1
        G=np.array([[np.mean(z**(s-r)) for s in range(j)] for r in range(j)])
        eig=np.linalg.eigvalsh(G)
        # Scalar inequality with a factor 1/2 is sufficient.
        assert np.all(eig-1-np.log(eig)+1e-13>=0.5*(eig-1)**2/(eig+1))
        t=2*np.pi*np.arange(8192)/8192
        v=np.exp(-1j*np.arange(j)[:,None]*t)/np.sqrt(j)
        X=np.einsum('it,ij,jt->t',v.conj(),G,v).real
        assert np.mean(abs(X-1)) <= np.mean(abs(eig-1))+1e-10
        maxf=max(maxf,abs(np.mean(X)-1))
        nt+=1
assert maxv<1e-9 and maxa<1e-6 and maxj<1e-9 and maxf<1e-9
# Exact lifted phase recursion using continuous step within a small angular interval.
# Since automorphism lift is u-2 arg(1-a exp(iu)), no branch crossing in this arg.
clock=[]
for N in (257,1021,4099,16381):
    for c in (.25,.5,.75,.9):
        k=int(c*N)
        theta=np.linspace(.4,2*np.pi-.4,1001)
        x=2*np.pi*1.25
        phi=theta.copy();th2=theta+x/N;phi2=th2.copy()
        for j in range(k):
            a=(N-j)**-.5
            phi+=theta-2*np.angle(1-a*np.exp(1j*phi))
            phi2+=th2-2*np.angle(1-a*np.exp(1j*phi2))
        err=float(np.max(abs(phi2-phi-c*x)))
        clock.append(dict(N=N,c=c,max_error=err,scaled=err*np.sqrt(N)))
        assert err*np.sqrt(N)<100
# terminal floor monotonicity check includes wrap-lift recursion.
for _ in range(500):
    a=rng.uniform(0,.999)
    t=rng.uniform(-30,30);s=t+rng.uniform(0,100)
    f=lambda y:y-2*np.angle(1-a*np.exp(1j*y))
    assert math.floor((f(s)-f(t)+1e-12)/(2*np.pi))>=math.floor((s-t)/(2*np.pi))
# Fejer entropy low depth analytic coefficient ratio.
for c in (.01,.02,.05,.1,.2):
    F=c+(1-c)*math.log(1-c);h=(1+c)*math.log(1+c)-c
    assert abs((F-h)/c**3-1/3)<.01
print(json.dumps(dict(jacobian_cases=nt,half_depth_vandermonde_log_max_error=maxv,triangular_jacobian_log_max_error=maxa,entropy_ratio_max_error=maxj,fejer_mean_error=maxf,clock_cases=clock,terminal_floor_cases=500),indent=2))
