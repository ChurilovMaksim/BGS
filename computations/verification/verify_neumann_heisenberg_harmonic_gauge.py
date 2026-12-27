#!/usr/bin/env python3
"""Independent noncommuting finite guard for collective commutator and
cumulative gauge/harmonic-corridor proof. Synthetic internal fibre only,
no simulation of the actual growing native arithmetic orbit or BGS."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from fractions import Fraction as F
from random import Random
import collections,math
import numpy as np
from scipy.linalg import expm,expm_frechet
rng=np.random.default_rng(411891);cnt=collections.Counter();err=collections.Counter()
norm=lambda A:float(np.linalg.norm(A,2)); comm=lambda A,B:A@B-B@A
# Exact algebra and contraction splitting. Large kinetic step allowed.
for n in (2,3,5,8):
    for _ in range(40):
        A,B,C,D=[rng.integers(-3,4,(n,n)) for j in range(4)]
        assert np.array_equal(comm(A@B,C@D),A@comm(B,C)@D+A@C@comm(B,D)+comm(A,C)@D@B+C@comm(A,D)@B);cnt['exact_commutator']+=1
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));G=X@X.conj().T;H=Y@Y.conj().T
        # Include singular PSD matrices; large ||sG|| demonstrates no smallness requirement.
        if _%3==0:G-=np.min(np.linalg.eigvalsh(G))*np.eye(n)
        for s in (.0001,.02,.4,4.):
            v=norm(expm(-s*G)@expm(-s*H)-expm(-s*(G+H)));rhs=.5*s*s*norm(comm(G,H));assert v<=rhs+5e-13
            cnt['contractive_split']+=1
# Collective 2d signed unitary legs, with same/right/left combinations and exact
# full finite periodic bare orbit (synthetic). Local discrepancies measured on
# at most two tensor legs, then compare whole-fibre commutator via overlap count.
def randunitary(n):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,R=np.linalg.qr(A); return Q@np.diag(np.exp(1j*np.angle(np.diag(R))))
def embed(A,i,D):
    z=np.array([[1.]],complex)
    for t in range(D):z=np.kron(z,A if t==i else np.eye(2))
    return z
for d in (1,2,3):
    D=2*d;n=2**D;I=np.eye(n);period=7;c=[.37,.63];W=[randunitary(2),randunitary(2)];Q=randunitary(2);M=Q@np.diag([1,np.exp(2j*np.pi/period)])@Q.conj().T
    locals=[];Gs=[]
    for j in range(period):
        U=np.linalg.matrix_power(M,j);a=[];G=np.zeros((n,n),complex)
        for v,w in enumerate(W):
            z=U@w@U.conj().T;L=[z]*d+[-z.T]*d;a.append(L);C=sum(embed(A,i,D)for i,A in enumerate(L));G+=c[v]*(C.conj().T@C)
        locals.append(a);Gs.append(G)
    bar=sum(Gs)/period
    # Guard exact full collective differential commutator estimate across labels, adjoints, and times.
    Cs=[sum(embed(A,i,D)for i,A in enumerate(L))for a in locals for L in a]
    for Ai in Cs:
        for Bj in Cs:
            for A,B in ((Ai,Bj),(Ai.conj().T,Bj)):
                assert norm(A)<=2*d+1e-12 and norm(comm(A,B))<=4*d+1e-11;cnt['collective_commutator']+=1
    def local_pair(j,v,i,k):
        A,B=locals[j][v][i],locals[j][v][k]
        if i==k:return A.conj().T@B
        return np.kron(A.conj().T,B) if i<k else np.kron(B,A.conj().T)
    J=[(v,i,k)for v in range(len(W))for i,k in product(range(D),repeat=2)]
    mean={q:sum(local_pair(j,*q)for j in range(period))/period for q in J}
    for start,length,rev in ((0,3,False),(1,5,False),(4,6,True),(5,4,True)):
        order=[(start+j)%period for j in range(length)];order=order[::-1]if rev else order
        # all pair cumulative discrepancies at endpoints, linear interpolation
        # in between, and max norm M valid by convexity.
        cum={q:np.zeros_like(mean[q])for q in J};Mpair=0.;Fsum=np.zeros((n,n),complex);Fs=[Fsum.copy()]
        for j in order:
            for q in J:
                cum[q]+=local_pair(j,*q)-mean[q];Mpair=max(Mpair,norm(cum[q]));cnt['pair_prefix']+=1
            Fsum+=Gs[j]-bar;Fs.append(Fsum.copy())
        for Fmat in Fs:
            assert norm(Fmat)<=4*d*d*Mpair+2e-10
            for G in Gs+[bar]:
                assert norm(comm(G,Fmat))<=64*d**3*Mpair+3e-10;cnt['support_local_commutator']+=1
        amp=max(norm(Fmat)for Fmat in Fs);s=.4/max(amp,1.);assert max(s*norm(x)for x in Fs)<=.4+1e-12
        P=I.copy()
        for j0,j in enumerate(order):
            G=Gs[j]
            for t in (.2,.7,1.):
                time=j0+t;Fmat=Fs[j0]+t*(G-bar);Fprime=G-bar;Pt=expm(-s*t*G)@P
                E,dE=expm_frechet(s*Fmat,s*Fprime);Ein=expm(-s*Fmat);Y=E@Pt
                Rmat=dE@Ein-s*E@G@Ein+s*bar
                exact_bound=s*s*math.exp(2*s*norm(Fmat))*(.5*norm(comm(Fmat,Fprime))+norm(comm(Fmat,G)))
                assert norm(Rmat)<=exact_bound+5e-11
                Yprime=dE@Pt-s*E@G@Pt
                residual=norm(Yprime+s*bar@Y-Rmat@Y);assert residual<1e-10;err['ODE']=max(err['ODE'],residual)
                assert norm(Y)<=math.e+1e-11 and norm(Pt)<=1+1e-11
                # Uniform finite-block theorem from 64d^3 M overlap constant,
                # exp factors, plus actual endpoint gauge floor.
                bound=s*4*d*d*Mpair*math.e+128*math.e**4*s*s*d**3*time*Mpair
                assert norm(Pt-expm(-s*time*bar))<=bound+2e-10
                cnt['gauge_ODE']+=1;cnt['block_partial']+=1
            P=expm(-s*G)@P
# Exact rational adaptive corridor examples and existence on a grid.
for i in range(1,125):
    gamma=F(i,1000);assert gamma<F(1,8)
    # choose u halfway between gamma and the most restrictive upper bound.
    U=min(F(3,5)-F(18,5)*gamma,F(1,2)-2*gamma,F(1,2)-3*gamma,F(5,8)-F(7,2)*gamma)
    assert U>gamma;u=(U+gamma)/2
    assert gamma<u and u+F(18,5)*gamma<F(3,5)and u+2*gamma<F(1,2)and u+3*gamma<F(1,2)and u+F(7,2)*gamma<F(5,8)
    cnt['rational_corridor']+=1
assert F(1,8)+3*F(2,17)==F(65,136)<F(1,2)
print('PASS independent commutator/gauge finite controls',dict(cnt),'max ODE residual',err['ODE'])
