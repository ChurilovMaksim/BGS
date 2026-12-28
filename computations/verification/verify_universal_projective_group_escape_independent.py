"""Independent ordered tracial measure, torsion witness and boosted lattice graph guards (e579cbc0)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import math
import mpmath as mp
import numpy as np
rng=np.random.default_rng(413248)
# Actual dual B and physical L=B^-T.
B=np.array([[3,2],[4,3]],dtype=object);Bi=np.array([[3,-2],[-4,3]],dtype=object);L=Bi.T
assert np.array_equal(B@Bi,np.eye(2,dtype=object))
# Small and arbitrary order cyclic subgroups, explicit active-element counting and odd shortest-half step.
torsion=0;half=0
for q in [2,3,5,7,9,11,17,31,41,81,101,123,401,997,1681,3001,8093]:
  for _ in range(12):
    while True:
        a,b=map(int,rng.integers(0,q,2))
        if math.gcd(q,math.gcd(a,b))==1:break
    vv=np.stack([np.arange(q)*a%q,np.arange(q)*b%q],axis=1).astype(object);times=np.zeros(q,dtype=int);A=vv.copy()
    for j in range(13):
        centered=np.minimum(A,q-A);active=np.max(centered,axis=1)*10>=q
        assert np.count_nonzero(active)*2>=q
        times+=np.asarray(active,dtype=int);A=(A@L.T)%q
    assert max(times)*4>=13
    torsion+=1
    if q%2 and q>2:
        d=np.max(np.minimum(vv,q-vv),axis=1);i=1+int(np.argmin(d[1:]));x=vv[i];yp=vv[(i*((q+1)//2))%q]
        # exact distance to a nonzero half-period in numerator units modulo 2q
        hpts=[np.array([q,0],object),np.array([0,q],object),np.array([q,q],object)]
        ds=[max(np.minimum(abs(2*yp-h),2*q-abs(2*yp-h))) for h in hpts]
        assert min(ds)<=d[i]
        assert d[i]<=3*math.sqrt(q)
        half+=1
# Exact 2D product torsion groups (not only cyclic).
for q,r in [(2,3),(3,7),(5,11),(31,17),(41,41)]:
    den=math.lcm(q,r);A=np.array([(i*(den//q),j*(den//r)) for i in range(q) for j in range(r)],dtype=object)
    total=np.zeros(len(A),int)
    for _ in range(15):
        act=np.max(np.minimum(A,den-A),axis=1)*10>=den
        assert np.count_nonzero(act)*2>=len(A);total+=np.asarray(act,dtype=int);A=(A@L.T)%den
    assert max(total)*4>=15;torsion+=1

# True ordered two-unitary tracial measure, with internal noncommuting block maps.
def haar(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
ordered=0;moments=0;orbit=0
for a,b,d in [(2,3,2),(3,3,2),(3,4,3),(5,2,2),(2,2,4)]:
    k=a*b;N=k*d
    sig=np.array([((i//b+1)%a)*b+i%b for i in range(k)]);pi=np.array([(i//b)*b+(i%b+1)%b for i in range(k)])
    assert np.array_equal(sig[pi],pi[sig])
    for _ in range(4):
        U=np.zeros((N,N),complex);V=U.copy()
        for i in range(k):
            U[sig[i]*d:(sig[i]+1)*d,i*d:(i+1)*d]=haar(d)
            V[pi[i]*d:(pi[i]+1)*d,i*d:(i+1)*d]=haar(d)
        assert np.linalg.norm(U@V-V@U)>1e-3
        ev1,E=np.linalg.eig(U);ev2,F=np.linalg.eig(V)
        # Generic internal matrices give simple physical spectra within roundoff.
        assert np.linalg.norm(E.conj().T@E-np.eye(N))<1e-9 and np.linalg.norm(F.conj().T@F-np.eye(N))<1e-9
        mass=abs(E.conj().T@F)**2/N;assert np.min(mass)>=0 and abs(np.sum(mass)-1)<1e-11
        for p in range(-4,5):
            for q in range(-4,5):
                lhs=np.trace(np.linalg.matrix_power(U,p)@np.linalg.matrix_power(V,q))/N
                rhs=np.sum(mass*np.outer(ev1**p,ev2**q))
                assert abs(lhs-rhs)<2e-10
                if p%a or q%b:assert abs(lhs)<1e-12;orbit+=1
                moments+=1
        ordered+=1

# Positive anti-Wick Stinespring exact product remainder for arbitrary positive frame.
frame=0
for n in [3,5,9,17]:
    for _ in range(15):
        J=haar(3*n)[:,:n];f=np.exp(1j*rng.normal(size=3*n));u=rng.uniform(size=3*n)*np.exp(1j*rng.normal(size=3*n))
        AW=lambda z:J.conj().T@(z[:,None]*J)
        leak=(np.eye(3*n)-J@J.conj().T)@(f[:,None]*J)
        assert abs(np.linalg.norm(leak)**2/n-(1-np.linalg.norm(AW(f))**2/n))<1e-13
        assert np.linalg.norm(AW(u)@AW(f)-AW(u*f))/math.sqrt(n)<=np.linalg.norm(leak)/math.sqrt(n)+1e-12
        frame+=1

# Exact integer bounded-digit graph with high precision to round irrational projections only.
mp.mp.dps=200;lam=3+2*mp.sqrt(2);Pm=mp.matrix([[3,2],[4,3]]);Pu=(Pm-mp.eye(2)/lam)/(lam-1/lam);Ps=mp.eye(2)-Pu
lattice=0
for n in [1,2,5,9,17,31,50,80]:
    R=41**n
    for _ in range(10):
        # use deterministic exact integer choices over full physical radius
        h=np.array([(-1 if rng.integers(0,2) else 1)*(R*int(rng.integers(0,10**6))//10**6) for i in range(2)],object)
        v=mp.matrix([int(q) for q in h]);u=Pu*v;s=Ps*v;roundv=lambda w:np.array([int(mp.nint(z)) for z in w],object)
        up=roundv(u);sp=roundv(s);recon=h-up-sp;num=sum(map(abs,recon));length=num;Bp=np.eye(2,dtype=object);Bm=Bp.copy()
        for j in range(1+math.ceil(math.log(10*(2+R),float(lam)))):
            un=roundv(u/(lam**(j+1)));sn=roundv(s/(lam**(j+1)));du=up-B@un;ds=sp-Bi@sn
            assert max(*map(abs,du),*map(abs,ds))<=5
            recon+=Bp@du+Bm@ds;num+=sum(map(abs,du))+sum(map(abs,ds));length+=sum(abs(z) for z in (Bp@np.diag(du)).reshape(-1))+sum(abs(z) for z in (Bm@np.diag(ds)).reshape(-1))
            Bp=Bp@B;Bm=Bm@Bi;up=un;sp=sn
        assert not any(up) and not any(sp) and np.array_equal(recon,h)
        assert num<=100*(1+math.log(R)) and length<=100*R
        lattice+=1
print('PASS torsion active groups',torsion,'shortest-half controls',half,'noncommuting ordered spectral measures',ordered,'Fourier moments',moments,'annihilator zeros',orbit,'frame-product guards',frame,'actual signed digit paths',lattice)
print('Finite group/measure identities only, not a primitive finite-group classification or full balanced gap.')
