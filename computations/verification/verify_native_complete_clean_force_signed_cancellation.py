"""Finite constituent checks for TRACE-2064, not a proof of native asymptotics."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product
import numpy as np

def main():
    rng=np.random.default_rng(20261228)

    def haar(n):
        z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        q,r=np.linalg.qr(z)
        return q@np.diag(np.diag(r)/np.abs(np.diag(r))).conj()

    def force(a,n):
        return (6*a-np.roll(a,1,axis=-1)-np.roll(a,-1,axis=-1))%n

    def amp(edges):
        m=len(edges); n=edges[0].shape[0]
        g=np.indices((n,)*m)
        f=np.ones((n,)*m,complex)
        for i,U in enumerate(edges):
            f*=U[g[i],g[(i+1)%m]]
        return f

    def corr(f,g):
        return np.fft.ifftn(np.fft.fftn(f).conj()*np.fft.fftn(g)).conj()

    def push(C,n,m):
        coords=np.array(list(product(range(n),repeat=m)),dtype=int)
        r=force(coords,n)
        B=np.zeros((n,)*m,complex)
        np.add.at(B,tuple(r.T),C.ravel())
        return B,coords,r

    def W(n,l,k):
        a=np.zeros((n,n),complex)
        x=np.arange(n)
        a[x,(x+l)%n]=np.exp(2j*np.pi*((k*(x+l*pow(2,-1,n)))%n)/n)
        return a

    def M(n):
        x=np.arange(n)[:,None]; y=np.arange(n)[None,:]
        return np.exp(2j*np.pi*((-(3*x*x-2*x*y+3*y*y)*pow(8,-1,n))%n)/n)/np.sqrt(n)

    ff=pf=kernel=cyclic=0
    for n,m in [(3,3),(3,4),(5,3),(7,3),(9,3)]:
        U=haar(n)
        f=amp([U]*m)
        C=corr(f,f)
        B,coords,r=push(C,n,m)
        flat=np.ravel_multi_index(tuple(r.T),(n,)*m)
        count=np.bincount(flat,minlength=n**m)
        K=count[0]
        assert K<=n*n and np.all(count[count!=0]==K)
        kernel+=1
        assert abs(np.sum(B)-abs(np.trace(np.linalg.matrix_power(U,m)))**2)<1e-10
        # FFT sign is negative: Bhat(v) with sign plus is n^m ifft(B).
        Bhat=np.fft.ifftn(B)*n**m
        for v in coords:
            marks=-force(v,n)
            V=np.eye(n,dtype=complex)
            for b in marks:
                V=V@np.diag(np.exp(2j*np.pi*b*np.arange(n)/n))@U
            assert abs(Bhat[tuple(v)]-abs(np.trace(V))**2)<2e-10
            ff+=1
        assert abs(np.sum(abs(B)**2)-np.mean(abs(Bhat)**2))<1e-10
        for i in range(m):
            other=tuple(j for j in range(m) if j!=i)
            G=np.fft.ifftn(B,axes=other)*n**(m-1)
            high=np.array([min(h,n-h)>=1 for h in range(n)])
            Bcut=np.take(B,np.flatnonzero(high),axis=i)
            Gcut=np.take(G,np.flatnonzero(high),axis=i)
            assert abs(np.sum(abs(Bcut)**2)-np.sum(abs(Gcut)**2)/n**(m-1))<1e-10
            # All local prescribed high values at one Fourier test.
            gt=np.moveaxis(Gcut,i,0).reshape(np.count_nonzero(high),-1)
            assert np.all(np.sum(abs(gt)**2,axis=0)<=np.sum(abs(gt),axis=0)**2+1e-10)
            pf+=1
        # The cyclic second order gauge, using a symplectic basis (b,Tb).
        T=np.array([[3,4],[2,3]])
        b=np.array([0,1]); Tb=T@b
        assert np.gcd(round(np.linalg.det(np.stack([b,Tb],axis=1))),n)==1
        for y in coords:
            x=np.roll(y,-1)-6*y
            h=np.roll(y,-2)-6*np.roll(y,-1)+y
            a=(x[:,None]*b+y[:,None]*Tb)%n
            assert np.array_equal(np.roll(a,-1,axis=0),(a@T.T+h[:,None]*b)%n)
            assert np.array_equal(h%n,(-np.roll(force(y,n),-1))%n)
            cyclic+=1

    # Actual native bare kernel one-bin controls for fixed histories at one
    # named time: untouched edges are arbitrary unitaries, site Fourier
    # tests on every other force date are retained. The test includes a
    # negative control where the wrong force bin is nonzero if the kick
    # phase Ward sign were reversed, but the exact predicted bin survives.
    ward=0; nontrivial=0; max_wrong=0.0
    for n,m in [(3,3),(5,3),(5,4),(9,3)]:
        free=M(n)
        assert np.linalg.norm(free@free.conj().T-np.eye(n))<1e-10
        for i in range(m):
            for _ in range(5):
                positive=[haar(n) for _ in range(m)]
                negative=[haar(n) for _ in range(m)]
                pred=0
                for sign,es in [(1,positive),(-1,negative)]:
                    j=i
                    l,k=map(int,rng.integers(0,n,size=2))
                    es[j]=W(n,l,k)@free
                    pred+=sign*(-4*k+3*l)
                    j=(i-1)%m
                    l,k=map(int,rng.integers(0,n,size=2))
                    es[j]=W(n,l,k)@free
                    pred+=sign*(-l)
                pred%=n
                C=corr(amp(positive),amp(negative))
                B,coords,r=push(C,n,m)
                sums=np.moveaxis(B,i,0).reshape(n,-1)
                # This exact local support applies to one FIXED insertion
                # history; no such support is claimed for physical C itself.
                wrong=np.delete(sums,pred,axis=0)
                max_wrong=max(max_wrong,float(np.max(abs(wrong))))
                assert np.max(abs(wrong))<1e-10, (n,m,i,pred,np.max(abs(wrong)))
                v=rng.integers(0,n,size=m);v[i]=0
                g=np.zeros(n,complex)
                for rr,value in zip(coords,B.ravel()):
                    g[rr[i]]+=value*np.exp(2j*np.pi*(rr@v)/n)
                assert np.max(abs(np.delete(g,pred)))<1e-10
                nontrivial+=int(abs(g[pred])>1e-8)
                ward+=1
    assert nontrivial>20
    print(f'PASS force fibre counts={kernel}, exact Fourier/marked word tests={ff}, partial Parseval={pf}, cyclic gauge recurrences={cyclic}')
    print(f'PASS native fixed-history local Ward with arbitrary other-force Fourier tests={ward}, nonzero selected bin={nontrivial}, maximum wrong-bin magnitude={max_wrong:.3g}')

    # Exact cyclic translated-kick intensity readout (3), with nonzero
    # initial gauge allowed and the literal bare covariance checked directly.
    cyclic_word=0
    for n,m in [(3,4),(5,5),(9,4)]:
        T=np.array([[3,4],[2,3]])
        b=np.array([0,1]); Tb=T@b
        free=M(n); K0=haar(n); U=K0@free
        for l,k in product(range(n),repeat=2):
            target=T@np.array([l,k])%n
            assert np.linalg.norm(free@W(n,l,k)@free.conj().T-W(n,*target))<1e-10
        for _ in range(10):
            y=rng.integers(0,n,size=m); x=np.roll(y,-1)-6*y
            h=(np.roll(y,-2)-6*np.roll(y,-1)+y)%n
            a=(x[:,None]*b+y[:,None]*Tb)%n
            marked=np.eye(n,dtype=complex); trans=marked.copy()
            for j in range(m):
                marked=W(n,0,h[j])@U@marked
                ta=T@a[j]%n
                H=W(n,*ta)
                trans=(H.conj().T@K0@H@free)@trans
            assert abs(abs(np.trace(marked))**2-abs(np.trace(trans))**2)<1e-9
            cyclic_word+=1

    # Integer raw source lattice/deck check with exact modular inverse, for
    # fully fixed histories. Nonliftability must imply a raw wrap; clean
    # wrap-free profiles cannot acquire an invented deck obstruction.
    from math import gcd
    wrapped=0; deck_nonzero=0; deck_checks=0
    for n,m in [(5,3),(7,4),(9,4),(11,5)]:
        h=gcd(4,3**m-1)
        vw=np.array([pow(3,m-1-j,h) for j in range(m)])
        for _ in range(150):
            l=rng.integers(-7,8,size=(2,m)); k=rng.integers(-4,5,size=(2,m))
            H=-4*(k[0]-k[1])+3*(l[0]-l[1])-np.roll(l[0]-l[1],1)
            assert int(vw@H)%h==0
            r=(H+n//2)%n-n//2
            w=(H-r)//n
            obstruction=(int(vw@r)*pow(n,-1,h))%h
            assert obstruction==(-int(vw@w))%h
            assert obstruction==0 or np.any(w!=0)
            wrapped+=int(np.any(w))
            deck_nonzero+=int(obstruction!=0)
            deck_checks+=1
    assert deck_nonzero>0
    print(f'PASS exact cyclic translated-kick word intensity checks={cyclic_word}, integer deck source/alias checks={deck_checks}, nonzero deck negative controls={deck_nonzero}, wrapped histories={wrapped}')
    for n,m in [(101,3),(103,4)]:
        h=gcd(4,3**m-1)
        vw=np.array([pow(3,m-1-j,h) for j in range(m)])
        for _ in range(50):
            l=rng.integers(-1,2,size=(2,m)); k=rng.integers(-1,2,size=(2,m))
            H=-4*(k[0]-k[1])+3*(l[0]-l[1])-np.roll(l[0]-l[1],1)
            assert np.all(abs(H)<n/2)
            assert (int(vw@H)*pow(n,-1,h))%h==0
    print('PASS wrap-free local source controls=100')

if __name__ == "__main__":
    main()
