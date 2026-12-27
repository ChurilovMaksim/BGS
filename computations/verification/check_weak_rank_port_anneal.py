if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import product, combinations
import sympy as s
I=s.I
R=s.Rational

def exact(M):
    return M.applyfunc(s.expand)

def adj(Z):
    return exact(s.kronecker_product(Z,Z.conjugate()))

def scalar_proj(n):
    v=s.Matrix([int(i==j) for i in range(n) for j in range(n)])
    return v*v.T/n

def port_design(n):
    for j in range(n):
        P=s.zeros(n); P[j,j]=1
        yield P,R(1,n*(n+1))
    phases=[1,-1,I,-I]
    for q in product(phases,repeat=n-1):
        v=s.Matrix([1,*q]); P=exact(v*v.conjugate().T/n)
        yield P,R(n,(n+1)*4**(n-1))

def random_phase_channel(n, ports, law):
    T=s.zeros(n*n); B=s.zeros(n); total=0
    for P,w in ports:
        for phase,p in law:
            Z=s.eye(n)+(phase-1)*P
            T+=w*p*adj(Z); B+=w*p*Z; total+=w*p
    assert total==1
    return exact(T), exact(B)

def coord_ports(n,r,basis=None):
    if basis is None: basis=s.eye(n)
    subsets=list(combinations(range(n),r))
    for J in subsets:
        P=s.diag(*[int(i in J) for i in range(n)])
        yield exact(basis*P*basis.conjugate().T),R(1,len(subsets))

def diag_channel(n,basis=None):
    if basis is None: basis=s.eye(n)
    out=s.zeros(n*n)
    for P,_ in coord_ports(n,1,basis):
        out+=adj(P)
    return exact(out)

def unitary(n):
    O=s.eye(n)
    for j in range(n-1):
        V=s.eye(n);V[j,j]=V[j+1,j+1]=R(3,5);V[j,j+1]=R(4,5);V[j+1,j]=-R(4,5)
        O=O*V
    O=O*s.diag(*([I,-1]+[1]*(n-2)))
    assert exact(O*O.conjugate().T)==s.eye(n)
    return O

uniform=[(1,R(1,2)),(-1,R(1,2))]
biased=[(1,R(3,4)),(I,R(1,4))]
channels=0; powers=0; coord_checks=0; brute_checks=0
for n in (2,3,4):
    S=scalar_proj(n); Id=s.eye(n*n); U=unitary(n); Q=adj(U)
    for law in (uniform,biased):
        mu=sum(z*w for z,w in law)
        T,B=random_phase_channel(n,list(port_design(n)),law)
        a=1-2*(1-s.re(mu))/(n+1); b=1-(1-mu)/n
        assert T==S+a*(Id-S)
        assert B==b*s.eye(n)
        channels+=1
        for m in (1,2,3,5):
            p=s.trace(U**m); intensity=s.expand(p*p.conjugate())
            assert s.expand(s.trace((T*Q)**m))==s.expand(1+a**m*(intensity-1))
            assert s.expand(s.trace((B*U)**m))==s.expand(b**m*p)
            powers+=1
    for r in range(n+1):
        for basis in (s.eye(n),U):
            T,B=random_phase_channel(n,list(coord_ports(n,r,basis)),uniform)
            alpha=1-R(2*r*(n-r),n*(n-1))
            assert T==alpha*Id+(1-alpha)*diag_channel(n,basis)
            assert B==R(n-r,n)*s.eye(n)
            coord_checks+=1
        alpha=1-R(2*r*(n-r),n*(n-1))
        T1=alpha*Id+(1-alpha)*diag_channel(n)
        T2=alpha*Id+(1-alpha)*diag_channel(n,U)
        for m in (2,3):
            Ts=[T1 if j%2==0 else T2 for j in range(m)]
            M=Id
            for T in Ts: M=exact(T*Q*M)
            p=s.trace(U**m); intensity=s.expand(p*p.conjugate())
            mean=s.expand(s.trace(M)); assert s.im(mean)==0
            aa=alpha**m; centered=abs(mean-(1+aa*(intensity-1)))
            assert centered<=(n-1)*(1-aa)
            coord_checks+=1

# Separate direct path enumeration, not relying on superoperator identity.
n=2;U=unitary(n)
for ports in (list(port_design(n)),list(coord_ports(n,1))):
    zs=[(s.eye(n)+(z-1)*P,w*p) for P,w in ports for z,p in uniform]
    mean=0; trmean=0
    T,B=random_phase_channel(n,ports,uniform)
    for (Z1,w1),(Z2,w2) in product(zs,repeat=2):
        Y=exact(Z2*U*Z1*U);tr=s.trace(Y)
        mean+=w1*w2*s.expand(tr*tr.conjugate()); trmean+=w1*w2*tr
        brute_checks+=1
    assert s.expand(mean)==s.expand(s.trace((T*adj(U))**2))
    assert s.expand(trmean)==s.expand(s.trace((B*U)**2))
print('exact Gaussian-rational isotropic channels / first+second trace powers:',channels,powers)
print('coordinate subset and varying-basis centered rank bounds:',coord_checks)
print('direct two-step weighted path enumerations:',brute_checks)
print('PASS: auxiliary finite identities only; literal native U at Heisenberg scale not simulated.')
