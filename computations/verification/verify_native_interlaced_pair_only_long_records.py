"""Finite actual-matrix replay of the interlaced pair-only record companion.
Exhaustive small-N calendar comparisons with arbitrary interlaced partitions,
free remainders, shifts, Möbius exact-pattern reconstruction and near-class masks.
The effective kick 3.1 tests the finite native structural identities, not literal
tiny-time asymptotics. Avoid building the full k-tape tensor matrix.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product, combinations
import numpy as np
from scipy.linalg import expm


def fixture(n):
    x=np.arange(n)
    e=lambda z:np.exp(2j*np.pi*(z%n)/n)
    r=lambda y:(1-e(7*y).real)*(1+e(y).real)
    a=np.diag(e(7*x).real+r(x)/10+r(x)*e(x).imag/100-.1).astype(complex)
    forward=(-3-4j)*r(x+pow(2,-1,n))/1000
    a[x,(x+1)%n]=forward;a[(x+1)%n,x]=forward.conjugate()
    m=e(-pow(8,-1,n)*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))/np.sqrt(n)
    u=expm(1j*3.1*a)@m
    q=np.kron(u,u.conj())
    identity=np.eye(n).reshape(-1)/np.sqrt(n)
    v=np.linalg.qr(np.column_stack((identity,np.eye(n*n)[:,1:])))[0][:,1:]
    labels=np.array(list(product(range(n),repeat=2)))
    chars=(labels[:,0]-labels[:,1])%n
    projectors=[np.diag((chars==-c%n).astype(float)) for c in range(n)]
    return u,q,v,projectors


def corr(u,m):
    n=len(u);inds=np.indices((n,)*m,sparse=True)
    f=np.ones((n,)*m,complex)
    for j in range(m):f*=u[inds[j],inds[(j+1)%m]]
    c=np.fft.ifftn(abs(np.fft.fftn(f))**2).conj()
    assert abs(c.sum()-abs(np.trace(np.linalg.matrix_power(u,m)))**2)<1e-10
    return c


def kron_all(items):
    a=np.ones((1,1),complex)
    for item in items:a=np.kron(a,item)
    return a


def partitions(k):
    if k==0:yield ()
    else:
        for p in partitions(k-1):
            yield p+((k-1,),)
            for i in range(len(p)):
                yield p[:i]+(p[i]+(k-1,),)+p[i+1:]


def equality_partition(records):
    out={}
    for i,w in enumerate(records):out.setdefault(w,[]).append(i)
    return tuple(tuple(b) for b in out.values())


def coarser(p,q):
    # q coarser than p
    return all(any(set(a)<=set(b) for b in q) for a in p)


def direct_info(n,k,d,shifts,full):
    exact={p:0j for p in partitions(k)}
    for g in product(range(n),repeat=full.ndim):
        rec=[tuple((g[i*d+j]-shifts[i,j])%n for j in range(d)) for i in range(k)]
        exact[equality_partition(rec)]+=full[g]
    return exact


def class_product(q,ps,n,d,group,shifts,maxdef=0):
    r=len(group);D=len(q);qr=kron_all([q]*r)
    good=[]
    for j in range(d):
        rj=sum((kron_all([ps[(x+shifts[i,j])%n] for i in group]) for x in range(n)),
               np.zeros((D**r,D**r),complex))
        good.append(rj)
    if r==1:return np.linalg.matrix_power(q,d)
    total=np.zeros((D**r,D**r),complex)
    for count in range(maxdef+1):
        for bad in combinations(range(d),count):
            a=np.eye(D**r,dtype=complex)
            for j in range(d):a=a@(np.eye(D**r)-good[j] if j in bad else good[j])@qr
            total+=a
    return total


def seam_fold(q,ps,n,k,d,r0,pi,shifts,maxdef=0):
    D=len(q);args=[]
    for group in pi:
        a=class_product(q,ps,n,d,group,shifts,maxdef)
        # One original cyclic seam, with k+1 factors including the remainder:
        args += [a.reshape((D,)*(2*len(group))), list(group)+[i+1 for i in group]]
    args += [np.linalg.matrix_power(q,r0),[k,0],[]]
    return complex(np.einsum(*args,optimize="greedy"))


def near_direct(n,k,d,pi,shifts,full,maxdef):
    ans=0j
    for g in product(range(n),repeat=full.ndim):
        good=True
        for group in pi:
            if len(group)<=1:continue
            bad=sum(len({(g[i*d+j]-shifts[i,j])%n for i in group})>1 for j in range(d))
            if bad>maxdef:good=False;break
        if good:ans+=full[g]
    return ans


def case(n,k,d,r0):
    m=k*d+r0;u,q,v,ps=fixture(n);full=corr(u,m)
    rng=np.random.default_rng(4130+k*10+m)
    shifts=rng.integers(0,n,(k,d))
    exact=direct_info(n,k,d,shifts,full)
    perms=list(partitions(k))
    broad={p:sum(val for pp,val in exact.items() if coarser(p,pp)) for p in perms}
    recon={}
    for p in sorted(perms,key=len):
        recon[p]=broad[p]-sum(val for pp,val in recon.items() if coarser(p,pp))
        assert abs(recon[p]-exact[p])<1e-9
    f={p:rng.uniform(-1,1)+1j*rng.uniform(-1,1) if any(len(b)==2 for b in p) else 0 for p in perms}
    a=sum(f[p]*exact[p] for p in perms)
    b=sum(f[p]*recon[p] for p in perms)
    assert abs(a-b)<1e-9
    starq=v.conj().T@q@v;starps=[v.conj().T@p@v for p in ps]
    tested=0
    for p in perms:
        if max(map(len,p))>2:continue
        y=seam_fold(q,ps,n,k,d,r0,p,shifts)
        assert abs(y-broad[p])<1e-9
        zero=equality_partition([tuple(-shifts[i,j]%n for j in range(d)) for i in range(k)])
        z=seam_fold(starq,starps,n,k,d,r0,p,shifts)
        assert abs(y-z-int(coarser(p,zero)))<1e-9
        if d>=2 and any(len(b)>1 for b in p):
            near=seam_fold(q,ps,n,k,d,r0,p,shifts,maxdef=1)
            assert abs(near-near_direct(n,k,d,p,shifts,full,1))<1e-8
        tested+=1
    print(f"PASS raw native N={n}, m={m}, k={k}, d={d}, remainder={r0}: "
          f"{n**m} calendar sums, all {len(perms)} exact-pattern Möbius classes, "
          f"{tested} arbitrary doubleton/singleton folded seams (including crossed), near-class defect masks")


if __name__=="__main__":
    case(3,4,2,0)
    case(3,4,2,1)
    case(5,4,1,1)
    # J is monotone under mergers; check every pair of finite partitions.
    count=0
    for k in range(1,7):
        ps=list(partitions(k))
        for p,q in product(ps,repeat=2):
            if coarser(p,q):
                j=lambda z:sum(len(b) for b in z if len(b)>1)
                assert j(p)<=j(q)
                count+=1
    print(f"PASS {count} finite partition-coarsening J monotonicities.")
    print("Scope: finite interlaced exact identities, not the analytic two-tape gap or BGS.")
