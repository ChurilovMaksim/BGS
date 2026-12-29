"""Finite constituent checks for TRACE-2066; not native asymptotic gap proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product, combinations
from math import gcd
import numpy as np

def main():
    rng=np.random.default_rng(20261228)

    def force(a,n):
        return (6*a-np.roll(a,1,axis=-1)-np.roll(a,-1,axis=-1))%n

    def shift(a,p):
        return np.roll(a,-p,axis=-1)

    def key(a):
        return tuple(map(int,a))

    def proper_divisors(m):
        return [p for p in range(1,m) if m%p==0]

    def mu(k):
        a=k; f=0; d=2
        while d*d<=a:
            if a%d==0:
                a//=d; f+=1
                if a%d==0: return 0
            d+=1
        if a>1: f+=1
        return (-1)**f

    fiber_checks=mobius_checks=primitive_offsets_imprimitive_forces=non_p_periodic_offsets=0
    for n,m in [(3,4),(3,6),(5,4),(5,5),(7,3),(9,4)]:
        G=np.array(list(product(range(n),repeat=m)),dtype=np.int64)
        R=force(G,n)
        is0=np.all(R==0,axis=1)
        K=np.count_nonzero(is0)
        assert K<=n*n
        Gkeys={key(d) for d in G}
        # Arbitrary signed exact integer scores, to test sum and Moebius
        # independently of the unproved BGS plateau.
        C=rng.integers(-19,20,size=len(G),dtype=np.int64)
        B={key(r):0 for r in G}
        for r,c in zip(R,C): B[key(r)]+=int(c)
        good=lambda r: all(min(x,n-x)<=n//3 for x in r) and sum(r)%2==0
        whole=sum(b for r,b in B.items() if good(r))
        A={m:whole}
        primitive_direct=0
        for r,b in B.items():
            if good(r) and all(key(np.roll(r,-p))!=r for p in proper_divisors(m)):
                primitive_direct+=b
        primitive_offset=np.ones(len(G),dtype=bool)
        for q in proper_divisors(m):
            primitive_offset &= ~np.all(shift(G,q)==G,axis=1)
        for p in proper_divisors(m):
            H=shift(G,p)-G;H%=n
            allowed=np.all(shift(R,p)==R,axis=1)
            criterion=np.all(force(H,n)==0,axis=1)
            assert np.array_equal(allowed,criterion)
            kernel=np.all(shift(G,p)==G,axis=1)
            non_p_periodic_offsets+=np.count_nonzero(allowed & ~kernel)
            primitive_offsets_imprimitive_forces+=np.count_nonzero(allowed & primitive_offset)
            labels={key(h) for h in H[allowed]}
            assert len(labels)<=K
            sums=0
            for h in labels:
                inds=np.all(H==h,axis=1)
                d0=G[np.flatnonzero(inds)[0]]
                shifted=(G[kernel]+d0)%n
                assert {key(d) for d in shifted}=={key(d) for d in G[inds]}
                assert bool(np.any(inds & np.all(G==0,axis=1))) == (not any(h))
                sums+=sum(map(int,C[inds]))
                fiber_checks+=1
            direct=sum(b for r,b in B.items() if key(np.roll(r,-p))==r)
            assert sums==direct
            A[p]=sum(b for r,b in B.items() if good(r) and key(np.roll(r,-p))==r)
        assert primitive_direct==sum(mu(m//p)*a for p,a in A.items())
        assert whole-primitive_direct==sum(b for r,b in B.items() if good(r) and any(key(np.roll(r,-p))==r for p in proper_divisors(m)))
        mobius_checks+=1
    assert primitive_offsets_imprimitive_forces>0

    # Norm-one annihilator Fourier mask, including a composite odd modulus.
    mask_checks=0
    for n,m in [(3,4),(5,3),(9,2)]:
        G=np.array(list(product(range(n),repeat=m)),dtype=int)
        for p in proper_divisors(m):
            H=np.all(shift(G,p)==G,axis=1)
            Hwords=G[H]
            # The finite annihilator is independent of primality.
            K=G[np.all((G@Hwords.T)%n==0,axis=1)]
            assert len(K)*len(Hwords)==len(G)
            recovered=np.mean(np.exp(2j*np.pi*((G@K.T)%n)/n),axis=1)
            assert np.max(abs(recovered-H))<1e-12
            signed=rng.normal(size=len(G))+1j*rng.normal(size=len(G))
            tested=np.array([np.sum(signed*np.exp(2j*np.pi*((G@v)%n)/n)) for v in K])
            assert abs(np.sum(signed[H])-np.mean(tested))<1e-10
            mask_checks+=1

    # Actual native bare kernel: multiple named sites and overlapped touched
    # edges. The full force Fourier character is retained before testing
    # every required local bin. Other edges are arbitrary unitaries.
    def haar(n):
        z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        q,r=np.linalg.qr(z)
        return q@np.diag(np.diag(r)/np.abs(np.diag(r))).conj()

    def W(n,l,k):
        x=np.arange(n);a=np.zeros((n,n),complex)
        a[x,(x+l)%n]=np.exp(2j*np.pi*((k*(x+l*pow(2,-1,n)))%n)/n)
        return a

    def M(n):
        x=np.arange(n)[:,None]; y=np.arange(n)[None,:]
        return np.exp(2j*np.pi*((-(3*x*x-2*x*y+3*y*y)*pow(8,-1,n))%n)/n)/np.sqrt(n)

    def amp(edges):
        m=len(edges);n=len(edges[0]);a=np.indices((n,)*m);f=np.ones((n,)*m,complex)
        for j,U in enumerate(edges):
            f*=U[a[j],a[(j+1)%m]]
        return f

    def corr(f,g):
        return np.fft.ifftn(np.fft.fftn(f).conj()*np.fft.fftn(g)).conj()

    def force_push(C,n,m):
        G=np.array(list(product(range(n),repeat=m)),dtype=int)
        R=force(G,n);B=np.zeros((n,)*m,complex)
        np.add.at(B,tuple(R.T),C.ravel())
        return G,B.ravel()

    ward_checks=wrongmax=ward_nonzero=union_checks=0
    for n,m in [(3,3),(3,4),(5,3),(5,4),(9,3)]:
        free=M(n)
        for k in range(1,m+1):
            for I in combinations(range(m),k):
                touched=set(I)|{(i-1)%m for i in I}
                edges=[[haar(n) for _ in range(m)] for _ in range(2)]
                pred=np.zeros(m,dtype=int)
                for color in range(2):
                    sign=1 if color==0 else -1
                    for j in touched:
                        l,u=map(int,rng.integers(0,n,size=2))
                        edges[color][j]=W(n,l,u)@free
                        pred[j]+=sign*(-4*u+3*l)
                        pred[(j+1)%m]-=sign*l
                pred%=n
                C=corr(amp(edges[0]),amp(edges[1]))
                G,B=force_push(C,n,m)
                Iidx=list(I)
                bins={tuple(h):0j for h in product(range(n),repeat=k)}
                for v in [np.zeros(m,dtype=int),rng.integers(0,n,size=m)]:
                    for h in bins: bins[h]=0j
                    weighted=B*np.exp(2j*np.pi*((G@v)%n)/n)
                    for r,z in zip(G,weighted): bins[key(r[Iidx])]+=z
                    expected=key(pred[Iidx]); score=bins[expected]
                    wrong=max((abs(z) for h,z in bins.items() if h!=expected),default=0)
                    wrongmax=max(wrongmax,wrong)
                    assert wrong<2e-10,(n,m,I,pred,wrong)
                    assert abs(score-np.sum(weighted))<2e-10
                    ward_nonzero+=int(abs(score)>1e-8)
                    ward_checks+=1
        # Fully signed exact union test with all subgroup masks retained.
        U=haar(n)
        G,B=force_push(corr(amp([U]*m),amp([U]*m)),n,m)
        bad=np.minimum(G,n-G)>=max(1,n//3)
        for v in [np.zeros(m,dtype=int),rng.integers(0,n,size=m)]:
            weight=B*np.exp(2j*np.pi*((G@v)%n)/n)
            for p in proper_divisors(m)+[m]:
                H=np.all(shift(G,p)==G,axis=1)
                direct=np.sum(weight[H & np.any(bad,axis=1)])
                inc=0j
                for k in range(1,m+1):
                    for I in combinations(range(m),k):
                        inc+=(-1)**(k+1)*np.sum(weight[H & np.all(bad[:,I],axis=1)])
                assert abs(direct-inc)<2e-10
                union_checks+=1
    assert ward_nonzero>20
    print(f'PASS signed affine force-period fibres={fiber_checks}, divisor Mobius={mobius_checks}, non-p-periodic-offset controls={non_p_periodic_offsets}, primitive-offset/imprimitive-force controls={primitive_offsets_imprimitive_forces}, norm-one subgroup masks={mask_checks}')
    print(f'PASS multi-site native Ward with full ordinary force characters={ward_checks}, selected bins nonzero={ward_nonzero}, wrong-bin max={wrongmax:.3g}, complete signed bad unions with subgroup mask={union_checks}')

if __name__ == "__main__":
    main()
