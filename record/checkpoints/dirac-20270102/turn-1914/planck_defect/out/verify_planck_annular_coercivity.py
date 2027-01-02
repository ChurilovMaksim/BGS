"""Finite discrete Gaussian/Fourier, rank and scalar-free pin checks, plus small physical eigenspaces.

The proof is analytic. Floating tests of constituents include arbitrary small odd N, not
claims about very large N. Unfolded Gaussians truncated beyond a Gaussian tail smaller
than 1e-18 by construction. Deterministic stress seed. See JSON for coverage.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np, mpmath as mp, json
from itertools import product
from math import ceil, sqrt, pi, exp, log
rng=np.random.default_rng(20270102)
def literal(n):
    # Independent high-precision position midpoint: ordinary half displacement plus
    # raw modular midpoint parity shift 1/2 for each of the two odd steps.
    mp.mp.dps=190
    tau=mp.mpf('1e-80');j=mp.j;p=mp.pi
    def cc(t):return (1-mp.cos(14*p*t))*(1+mp.cos(2*p*t))
    H=mp.matrix(n);M=mp.matrix(n)
    for x in range(n):
        xx=mp.mpf(x)/n
        H[x,x]=mp.cos(14*p*xx)+cc(xx)*(mp.mpf('0.1')+mp.sin(2*p*xx)/100)-mp.mpf('0.1')
        for h in [-1,1]:
            H[x,(x+h)%n]=cc(xx+mp.mpf(h)/(2*n)+mp.mpf('0.5'))*(-3-4*j*h)/1000
        for y in range(n):M[x,y]=mp.exp((2*p*j/n)*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n))/sqrtmp(n)
    U=mp.expm(j*tau*n*H)*M
    assert mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-170') and mp.norm(U-M)>tau
    z,V=mp.eig(U);out=[]
    for i,zz in enumerate(z):
        v=V[:,i];v=v/mp.norm(v);assert mp.norm(U*v-zz*v)<mp.mpf('1e-155')
        out.append(np.asarray([complex(e) for e in v]))
    return out
def sqrtmp(x):return mp.sqrt(x)
def main():
    stats={k:0 for k in ['states','weyl_labels','gaussian_reciprocals','pure_derivatives','rank_inequalities','two_scale_comparisons','macwilliams_entries','native_eigenvectors','scalar_free_zeros','large_rank_adverse','compact_floor_tests']}
    worst=0.; floors=[]
    for n in [3,5,7,9,13,17,25,41]:
        z=np.arange(n);om=np.exp(2j*np.pi/n)
        # CP table b with exact physical positivity; sqrtR factor for arbitrary PSD weights
        W=np.asarray([np.exp(2j*np.pi/n*(y*(z+x/2)))[:,None]*np.eye(n)[(z+x)%n] for x,y in product(range(n),repeat=2)])
        xs=np.array([(int(i+n//2)%n-n//2,int(j+n//2)%n-n//2) for i,j in product(z,z)])
        zz=np.sum(xs**2,axis=1);pm=round(sqrt(65*27/pi/n))+2
        q=np.stack([pi*np.sum((xs+np.array((i*n,j*n)))**2,axis=1)/n for i,j in product(range(-pm,pm+1),repeat=2)])
        ks=lambda t:np.exp(-q/t).sum(axis=0)
        eye=np.eye(n);out=[]
        for r in sorted(set([1,2,min(3,n),min(5,n)])):
            v=np.linalg.qr(rng.normal(size=(n,r))+1j*rng.normal(size=(n,r)),mode='reduced')[0];ww=np.arange(r,0,-1);ww=ww/ww.sum()
            out += [((vs*ww)@vs.conj().T,r) for vs in (v,eye[:,:r],np.fft.fft(eye[:,:r],axis=0)/np.sqrt(n))]
        if n in [3,5,9]:
            vs=literal(n);out += [(np.outer(v,v.conj()),1) for v in vs];stats['native_eigenvectors']+=len(vs)
        for A,r in out:
            a=abs(np.einsum('ij,kji->k',A,W))**2
            # diagonal block view factorization and batched normalized trace
            v,d=np.linalg.eigh(A);L=d[:,v>1e-12]*np.sqrt(v[v>1e-12])
            small=L.conj().T@W@L
            b=np.sum(abs(small)**2,axis=(1,2))
            f=np.fft.fft(np.fft.ifft(a.reshape(n,n),axis=1),axis=0).T.reshape(-1)
            err=np.max(abs(f-b));assert err<1e-11
            stats['macwilliams_entries']+=n*n
            assert np.min(r*b-a)>-5e-12;stats['rank_inequalities']+=n*n
            stats['states']+=1;stats['weyl_labels']+=n*n
            if r==1:
                err=max(err,abs(np.dot((q*np.exp(-q)).sum(axis=0),a)-.5*ks(1)@a))
                assert err<1e-10
                stats['pure_derivatives']+=1
            for s,t in [(1.2,2.1),(2.,3.),(.5,.8)]:
                T=max(2*r+1.,t+1.,1/s+1);S=ks(s)@a;St=ks(t)@a;ST=ks(T)@a
                c0=(T/r-1)/(1+(T/r)*(T-1/s)/(1/s-1/T))
                assert ST-S>=c0*S-1e-11
                assert St<=t/s*S+1e-11
                assert ST<=T/s*S+1e-11
                for u in [t,s,T]:
                    err=max(err,abs(ks(u)@a-u*(ks(1/u)@b)))
                    stats['gaussian_reciprocals']+=1
                eps=sqrt(log(1+c0/4)/(pi*(1/s-1/T)))
                B=sqrt(2*T/pi*log(8*T/(s*c0)))
                if B*sqrt(n)<n/2:
                    sel=(zz>=n*eps**2)&(zz<=n*B**2)
                    # ratio lower bound: g_t-g_s over g_T-g_s >= exp(-x/t+x/T)*(1/s-1/t)/(1/s-1/T)
                    cm=.5*c0*exp(-pi*B**2*(1/t-1/T))*(1/s-1/t)/(1/s-1/T)
                    assert np.sum((ks(t)-ks(s))[sel]*a[sel])>=cm*S-1e-12;stats['compact_floor_tests']+=1
                bb=ks(t)-ks(s);bb[0]=0
                val=bb@a;assert val>1e-4 or r==n
                if r<n:floors.append(val/S)
                stats['two_scale_comparisons']+=1
            assert err<4e-11
            worst=max(worst,float(err))
        ident=np.eye(n)/n
        aa=abs(np.einsum('ij,kji->k',ident,W))**2
        assert np.sum(aa[1:])<1e-23 and abs(aa[0]-1)<1e-13
        stats['large_rank_adverse']+=1;stats['scalar_free_zeros']+=n*n-1
    # Large finite-N compact cutoff case without dense Weyl matrices: the position pure ray
    # has a=1 on the modulation line and zero elsewhere. Test classes mixtures rank 1,3,7
    # on actual integer parameters where the generous annulus fits on the principal cell.
    from math import prod
    for n in [169,641,1241,2501]:
        k=np.arange(n);kk=(k+n//2)%n-n//2;x=pi*kk**2/n
        for r in [1,3,7]:
            a=abs(np.exp(2j*pi*np.arange(r)[:,None]*k/n).mean(axis=0))**2
            for s,t in [(1.2,2.1),(2.,3.)]:
                T=max(2*r+1.,t+1.);c0=(T/r-1)/(1+(T/r)*(T-1/s)/(1/s-1/T))
                eps=sqrt(log(1+c0/4)/(pi*(1/s-1/T)));B=sqrt(2*T/pi*log(8*T/(s*c0)))
                if B*sqrt(n)>=n/2:continue
                sel=(abs(kk)>=eps*sqrt(n))&(abs(kk)<=B*sqrt(n));cm=.5*c0*exp(-pi*B**2*(1/t-1/T))*(1/s-1/t)/(1/s-1/T)
                delta=np.exp(-x/t)-np.exp(-x/s);S=np.exp(-x/s)@a
                assert delta[sel]@a[sel]>=cm*S
                stats['compact_floor_tests']+=1
    print(json.dumps({**stats,"worst_abs_error":worst,"smallest_observed_signed_ratio":min(floors),"status":"PASS","native_scope":"N=3,5,9; 190-decimal literal midpoint power, eigenvector residual below 1e-155; response checks double precision. Others synthetic physical Weyl fixtures."},sort_keys=True))
if __name__=="__main__":main()
