"""Finite actual-matrix replay of TRACE2063 temporal offset folds.
The raw finite Weyl generator and metaplectic matrix are constructed independently.
Use effective kick 3.1 for nontrivial floating controls (not the literal tiny-time
asymptotics). Exhaustively sum selected tiny complete history families; these tests
are not a numerical proof of the dimension-uniform spectral gap.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product, combinations
import numpy as np
from scipy.linalg import expm


def fixture(n):
    x = np.arange(n)
    e = lambda z: np.exp(2j*np.pi*(z % n)/n)
    r = lambda y: (1-e(7*y).real)*(1+e(y).real)
    a = np.diag(e(7*x).real+r(x)/10+r(x)*e(x).imag/100-.1).astype(complex)
    forward = (-3-4j)*r(x+pow(2,-1,n))/1000
    a[x,(x+1)%n] = forward
    a[(x+1)%n,x] = forward.conjugate()
    m = e(-pow(8,-1,n)*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))/np.sqrt(n)
    u = expm(1j*3.1*a) @ m
    q = np.kron(u,u.conj())
    assert np.linalg.norm(q.conj().T@q-np.eye(n*n),ord=2)<1e-10
    identity = np.eye(n).reshape(-1)/np.sqrt(n)
    basis = np.linalg.qr(np.column_stack((identity,np.eye(n*n)[:,1:])))[0]
    assert np.linalg.norm(q@basis[:,0]-basis[:,0])<1e-12
    return u,q,basis[:,1:]


def kron_power(a,r):
    z=np.ones((1,1),complex)
    for _ in range(r):
        z=np.kron(z,a)
    return z


def all_corr(u,m):
    n=len(u)
    inds=np.indices((n,)*m,sparse=True)
    f=np.ones((n,)*m,complex)
    for j in range(m):
        f*=u[inds[j],inds[(j+1)%m]]
    corr=np.fft.ifftn(abs(np.fft.fftn(f))**2).conj()
    assert abs(corr.sum()-abs(np.trace(np.linalg.matrix_power(u,m)))**2)<1e-9
    return f,corr


def seam_indices(base,r):
    # S(v0,...,v[r-1])=(v1,...,v[r-1],v0)
    inds=np.indices((base,)*r).reshape(r,-1)
    return np.ravel_multi_index(tuple(np.roll(inds,-1,axis=0)),(base,)*r)


def actual_fold(q,r,allowed):
    base=len(q); n=int(round(base**.5));p=len(allowed)
    rr=kron_power(q,r)
    xy=np.array(list(product(range(n),repeat=2)))
    chars=(xy[:,0]-xy[:,1])%n
    # minus sign in TRACE2057: select actual character -d.
    tuples=(-chars[np.indices((base,)*r).reshape(r,-1)]).T%n
    ids=[np.flatnonzero([tuple(t) in a for t in tuples]) for a in allowed]
    if any(len(i)==0 for i in ids):return 0j
    seam=seam_indices(base,r)
    z=np.eye(len(ids[0]),dtype=complex)
    for j in range(p):
        z=z@rr[np.ix_(ids[j],ids[j+1] if j+1<p else seam[ids[0]])]
    return np.trace(z)


def star_fold(q,v,r,allowed):
    base=len(q);n=int(round(base**.5));p=len(allowed)
    ve=kron_power(v,r)
    rr=kron_power(v.conj().T@q@v,r)
    xy=np.array(list(product(range(n),repeat=2)))
    chars=(xy[:,0]-xy[:,1])%n
    tuples=(-chars[np.indices((base,)*r).reshape(r,-1)]).T%n
    z=np.eye((base-1)**r,dtype=complex)
    for a in allowed:
        mask=np.array([tuple(t) in a for t in tuples])
        vv=ve[mask,:]
        z=z@(vv.conj().T@vv)@rr
    return sum(z[i,k] for i,k in enumerate(seam_indices(base-1,r)))


def direct(corr,r,allowed):
    p=len(allowed);n=corr.shape[0]
    total=0j
    for tup in product(*[sorted(a) for a in allowed]):
        d=tuple(tup[j][i] for i in range(r) for j in range(p))
        total+=corr[d]
    return total


def completed_onebody(q,r,good,defects):
    n=int(round(len(q)**.5));p=len(good);m=r*p
    xy=np.array(list(product(range(n),repeat=2)))
    ids=[np.flatnonzero((xy[:,0]-xy[:,1]+c)%n==0) for c in range(n)]
    result=0j
    for k in range(len(defects)+1):
        for retained in combinations(sorted(defects),k):
            selected=sorted(set(range(p))-defects|set(retained))
            for tuples in product(*(sorted(good[j]) for j in selected)):
                d={i*p+j:t[i] for j,t in zip(selected,tuples) for i in range(r)}
                z=np.eye(n*n,dtype=complex)
                for j in range(m):
                    if j in d:
                        masked=np.zeros_like(z)
                        masked[:,ids[d[j]]]=z[:,ids[d[j]]]
                        z=masked
                    z=z@q
                result+=(-1)**k*np.trace(z)
    return result


def finite_case(n,r,p,check_star=True):
    u,q,v=fixture(n);m=r*p;f,corr=all_corr(u,m)
    rng=np.random.default_rng(n*100+r*10+p)
    for _ in range(10):
        d=tuple(rng.integers(0,n,m))
        direct_c=sum(f[x]*f[tuple((a+b)%n for a,b in zip(x,d))].conj()
                     for x in product(range(n),repeat=m))
        assert abs(direct_c-corr[d])<1e-9
    offsets=rng.integers(0,n,(r,p))
    sets=[{tuple((x+offsets[i,j])%n for i in range(r))
           for x in range(n) if (x+j)%n!=n-1} for j in range(p)]
    alltuples=set(product(range(n),repeat=r))
    zero=(0,)*r
    checks=0
    for defectmask in range(1<<p):
        defects={j for j in range(p) if defectmask>>j&1}
        allowed=[alltuples-a if j in defects else a for j,a in enumerate(sets)]
        x=direct(corr,r,allowed)
        y=actual_fold(q,r,allowed)
        assert abs(x-y)<1e-8
        if check_star:
            scalar=int(all(zero in a for a in allowed))
            assert abs(y-scalar-star_fold(q,v,r,allowed))<1e-8
        z=completed_onebody(q,r,sets,defects)
        assert abs(x-z)<1e-8
        checks+=1
    # Unshifted exact repetition (commuting seam).
    same=[{(x,)*r for x in range(n)}]*p
    assert abs(direct(corr,r,same)-actual_fold(q,r,same))<1e-8
    # Affine relation with distinct integer weights, including nonunits.
    weights=list(range(1,r))+[-r*(r-1)//2]
    allowed=[{d for d in alltuples if
              (sum(a*b for a,b in zip(weights,d))-(j%2))%n==0}
             for j in range(p)]
    assert abs(direct(corr,r,allowed)-actual_fold(q,r,allowed))<1e-8
    print(f"PASS actual raw N={n}, r={r}, p={p}: {n**m} calendar amplitudes, "
          f"{checks} exact defect schedules, shifted/trimmed cosets, affine fold, "
          f"free-date completion, scalar/traceless seam={check_star}")


def mobius_case(n,m):
    u,_,_=fixture(n);_,corr=all_corr(u,m)
    divisors=[p for p in range(1,m+1) if m%p==0]
    sums={}
    for p in divisors:
        # period divides p: exactly repeat initial p-word
        sums[p]=sum(corr[t*(m//p)] for t in product(range(n),repeat=p))
    minimal={p:0j for p in divisors}
    for d in product(range(n),repeat=m):
        p=next(p for p in divisors if d==d[:p]*(m//p))
        minimal[p]+=corr[d]
    recovered={}
    for p in divisors:
        recovered[p]=sums[p]-sum(recovered[q] for q in recovered if p%q==0)
        assert abs(minimal[p]-recovered[p])<1e-8
    assert abs(sum(minimal.values())-corr.sum())<1e-8
    print(f"PASS actual N={n}, m={m}: {n**m} offsets exact divisor/minimal-period partition, primitive complement and signed inversion")


def combinatorial():
    count=0
    for r in range(2,12):
        for t in product((False,True),repeat=r):
            assert (t==t[1:]+t[:1])==(len(set(t))==1)
            count+=1
    edges=0
    for p in range(1,11):
        for d in product((0,1),repeat=p):
            good=sum(d[j]==d[j+1]==0 for j in range(p-1))
            cyc=sum(d[j]==d[(j+1)%p]==0 for j in range(p))
            assert good>=p-1-2*sum(d)
            assert cyc>=p-2*sum(d)
            edges+=1
    ncases=0
    for n in range(3,20,2):
        for b,c,x in product(range(n),repeat=3):
            y=(x+b)%n;z=(x+c)%n
            assert (y-z)%n==(b-c)%n
            ncases+=1
    print(f"PASS {count} cyclic Boolean sectors, {edges} edge schedules, {ncases} exact modular affine pair identities")


if __name__=="__main__":
    combinatorial()
    finite_case(3,2,3)
    finite_case(3,3,2)
    finite_case(5,2,2)
    finite_case(3,3,1)
    mobius_case(3,8)
    mobius_case(3,9)
    print("Scope: finite identities, not the analytic constant gaps or primitive residual.")
