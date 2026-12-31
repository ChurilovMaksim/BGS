import itertools
import numpy as np
from check_pauli_saturation import basis, compound, gamma, lap, unitary, real

rng=np.random.default_rng(202612312)

def probabilities(void,m):
    out={}
    whole=(1<<m)-1
    for a in range(whole+1):
        z=whole^a; s=a; total=0.
        while True:
            total+=(-1)**s.bit_count()*void[z|s]
            if not s: break
            s=(s-1)&a
        out[a]=total
    assert abs(sum(out.values())-1)<1e-8
    assert min(out.values())>-1e-8
    return out

def tv(a,b): return .5*sum(abs(a[x]-b[x]) for x in a)

count=0; m_ext=1.; m_int=1.; m_adj=1.
for d in range(2,7):
  for n in range(1,min(d,3)+1):
    for rank in range(1,d+1):
      for rep in range(2):
        u=unitary(d); P=u[:,:rank]@u[:,:rank].conj().T; Q=np.eye(d)-P; size=len(basis(d,n))
        z=rng.normal(size=(size,min(size,rep+1)))+1j*rng.normal(size=(size,min(size,rep+1)))
        rho=z@z.conj().T; rho/=np.trace(rho); g=gamma(rho,d,n)
        loc=list(rng.choice(d,size=min(d,3),replace=False)); m=len(loc)
        T=np.diag([float(j in loc) for j in range(d)])
        a=max(0., real(np.trace(g@Q@T@Q))); c0=max(0.,real(np.trace(g@P@T@P)))
        h=P-P@g@P; b=max(0.,real(np.trace(h@T))); beta=max(np.diag(P).real[loc])
        void1={}; void0={}; voidp={}
        for mask in range(1<<m):
            S=[loc[j] for j in range(m) if mask>>j&1]
            Ts=np.diag([float(j in S) for j in range(d)])
            void1[mask]=lap(rho,Ts,n)
            void0[mask]=lap(rho,P@Ts@P,n)
            voidp[mask]=real(np.linalg.det(np.eye(rank)-u[:,:rank].conj().T@Ts@u[:,:rank]))
        l1,l0,lp=(probabilities(x,m) for x in [void1,void0,voidp])
        m_ext=min(m_ext,2*np.sqrt(a*c0)+a-tv(l1,l0))
        m_int=min(m_int,b*(1+2*beta*m)*np.exp(2*beta*m)-tv(l0,lp))
        assert min(m_ext,m_int)>-1e-8
        # Direct inclusion probabilities vs adjugate upper bound, including rank-deficient tuples.
        for mask in range(1,1<<m):
            inds=[loc[j] for j in range(m) if mask>>j&1]; k=len(inds)
            deficit=sum(lp[x]-l0[x] for x in lp if x&mask==mask)
            bound=k*beta**(k-1)*sum(h[i,i].real for i in inds)
            m_adj=min(m_adj,deficit,bound-deficit)
            assert deficit>-1e-8 and deficit<bound+1e-8,(deficit,bound)
        count+=1
print('TV PASS cases',count,'min ext/int/adj',m_ext,m_int,m_adj)

# Exact integer spectral cost in rational units (4π²/N²), plus fractional interpolants.
kin=0; frac=0
for N in range(1,120,2):
    M=(N-1)//2
    energies_inside=sorted([k*k for k in range(-M,M+1)],reverse=True)
    energies_outside=sorted([k*k for k in range(-M-N,M+N+1) if abs(k)>M])
    cost=0
    for r in range(1,N+1):
        cost+=energies_outside[r-1]-energies_inside[r-1]
        assert 2*cost==N*(r*r+(r%2))
        kin+=1
        for j in range(1,10):
            # fractional r−1+j/10, minimum linearly interpolated in integer units
            c0=cost-(energies_outside[r-1]-energies_inside[r-1]); dc=cost-c0
            num=10*c0+j*dc; rr=10*(r-1)+j
            assert 20*num>=N*rr*rr
            frac+=1
print('kinetic exact PASS integer',kin,'fractional',frac)
