"""Independent actual raw-Weyl signed autocorrelation and antiperiodic seam checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
import numpy as np
from scipy.linalg import expm


def fixture(N):
    x=np.arange(N);half=pow(2,-1,N);i8=pow(8,-1,N)
    e=lambda z:np.exp(2j*np.pi*(z%N)/N)
    r=lambda y:(1-e(7*y).real)*(1+e(y).real)
    A=np.diag(e(7*x).real+r(x)/10+r(x)*e(x).imag/100-.1).astype(complex)
    forward=(-3-4j)*r(x+half)/1000
    A[x,(x+1)%N]=forward;A[(x+1)%N,x]=forward.conjugate()
    M=e(-i8*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))/np.sqrt(N)
    U=expm(1j*3.1*A)@M
    labels=tuple(product(range(N),repeat=2));idx={a:i for i,a in enumerate(labels)};L=N*N
    def w(k):
        a,b=k
        V=np.zeros((N,N),complex);V[x,(x+a)%N]=e(b*(x+half*a))
        return V
    W=np.array([w(k) for k in labels])
    Y=np.array([U@v@U.conj().T for v in W])
    Q=W.reshape(L,L).conj()@Y.reshape(L,L).T/N
    minus=np.array([idx[((-a)%N,(-b)%N)] for a,b in labels])
    assert np.max(abs(Q[np.ix_(minus,minus)]-Q.conjugate()))<1e-11
    return U,Q,W,labels,idx


def add(a,b,N):return tuple((u+v)%N for u,v in zip(a,b))
def neg(a,N):return tuple((-u)%N for u in a)


def correlation(N,m):
    U,Q,W,labels,idx=fixture(N);D=N*N
    f=np.zeros((N,N)*m,complex)
    paths=list(product(labels,repeat=m))
    for path in paths:
        f[sum(path,())]=np.prod([Q[idx[path[j]],idx[path[(j+1)%m]]] for j in range(m)])
    # Full character Fourier over both axes at every date.
    hat=np.fft.fftn(f)
    corr=np.fft.ifftn(abs(hat)**2).conj()
    # Direct actual Fourier word traces with inherited symplectic relabel.
    rng=np.random.default_rng(4137+m)
    for _ in range(12):
        v=tuple((int(a),int(b)) for a,b in rng.integers(0,N,(m,2)))
        qmark=np.eye(N,dtype=complex)
        for a,b in v:
            # exp(-2pi i v·character/N) => W_(−b,a) under raw sign.
            qmark=qmark@W[idx[((-b)%N,a)]]@U
        assert abs(hat[sum(v,())]-abs(np.trace(qmark))**2)<1e-9
    def sum_block(s,t):
        vin=np.array([idx[add(s,neg(a,N),N)] for a in labels])
        vout=np.array([idx[add(t,neg(a,N),N)] for a in labels])
        return Q*Q[np.ix_(vin,vout)]
    for d in [tuple(labels[0] for _ in range(m))]+[tuple(labels[t] for t in rng.integers(0,D,m)) for _ in range(20)]:
        direct=sum(f[sum(p,())]*f[sum(tuple(add(pj,dj,N) for pj,dj in zip(p,d)),())].conj() for p in paths)
        v=tuple(neg(t,N) for t in d)
        B=np.eye(D,dtype=complex)
        for j in range(m):B=B@sum_block(v[j],v[(j+1)%m])
        assert abs(np.trace(B)-direct)<1e-9
        assert abs(corr[sum(d,())]-direct)<1e-9
    assert abs(np.sum(abs(corr)**2)-np.mean(abs(hat)**4))<1e-8
    assert abs(corr.sum()-abs(np.trace(np.linalg.matrix_power(U,m)))**4)<1e-9
    print(f"PASS raw native N={N}, clock={m}: {len(paths)} complete calendars, signed tensor convolution, Fourier marks and Parseval.")


def seam(N):
    U,Q,W,labels,idx=fixture(N);D=N*N
    Q2=np.kron(Q,Q)
    sw=np.array([j*D+i for i,j in product(range(D),repeat=2)])
    def ids(w):
        return np.array([idx[a]*D+idx[add(a,w,N)] for a in labels])
    paths=[((0,0),(0,0),(0,0)),((1,0),(2,1),(-1%N,0)),((1,0),(2,1),(1,0))]
    for w0,w1,w2 in paths:
        a,b,c=map(ids,(w0,w1,w2))
        B=Q2[np.ix_(c,b)]@Q2[np.ix_(b,a)]
        got=sum(B[i,j] for i,u in enumerate(c) for j,v in enumerate(a) if sw[u]==v)
        if w2!=neg(w0,N):assert abs(got)<1e-13
        else:
            assert abs(got-sum(B[idx[add(t,w0,N)],idx[t]] for t in labels))<1e-12
            if w0==w1==w2==(0,0):assert abs(B[0,0]-1)<1e-12
    print(f"PASS actual signed two-leg antiperiodic seam at N={N}, wrong endpoint kills exactly and scalar appears only zero calendar.")


if __name__=="__main__":
    correlation(3,3);correlation(5,2);seam(5)
    print("Scope: true signed finite identities, not the remaining broad coherent asymptotics.")


def singlebody(N,m):
    U,_,_,_,_=fixture(N)
    f=np.zeros((N,)*m,complex)
    paths=list(product(range(N),repeat=m))
    for path in paths:
        f[path]=np.prod([U[path[j],path[(j+1)%m]] for j in range(m)])
    hat=np.fft.fftn(f)
    corr=np.fft.ifftn(abs(hat)**2).conj()
    # Full all-offset library on this small problem, with true rank-one paths.
    for d in paths:
        direct=sum(f[g]*f[tuple((a+b)%N for a,b in zip(g,d))].conj() for g in paths)
        B=np.eye(N,dtype=complex);x=np.arange(N)
        for j in range(m):
            # One-axis eigencharacter = first minus second phase label.
            B=B@(U*U[np.ix_((x+d[j])%N,(x+d[(j+1)%m])%N)].conj())
        assert abs(direct-np.trace(B))<1e-10
        assert abs(direct-corr[d])<1e-10
    for v in paths:
        Y=np.eye(N,dtype=complex)
        for t in v:Y=Y@(np.exp(-2j*np.pi*t*np.arange(N)/N)[:,None]*U)
        assert abs(hat[v]-np.trace(Y))<1e-10
    assert abs(np.sum(abs(corr)**2)-np.mean(abs(hat)**4))<1e-9
    assert abs(corr.sum()-abs(np.trace(np.linalg.matrix_power(U,m)))**2)<1e-10
    print(f"PASS all {len(paths)} single-body calendars and offsets N={N}, clock={m}; exact scalar trace and fourth-power calibration.")


if __name__=="__main__":
    singlebody(3,3);singlebody(5,2);singlebody(7,3)
