#!/usr/bin/env python3
"""Independent exact normalization-, resonance- and variance-gate replay for
sharp-weak-haar-threshold.md. Quantitative asymptotics are mathematical limits,
not direct simulations of the astronomical physical fibres."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import math
import numpy as np
from itertools import product

p=41
def R(k):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(k),0)
co={}
for b in range(-10,11):
    for d in (-1,0,1):
        if d==0: z=(2000*(abs(b)==7)+100*R(b)-400*(b==0),5*(R(b+1)-R(b-1)))
        else:
            e=-1 if b%2 else 1
            z=(-3*e*R(b),-4*d*e*R(b))
        if z!=(0,0):co[b,d]=z
assert len(co)==32
assert co[7,0]==co[-7,0]==(1800,0)
def cat(v):x,y=v;return 3*x+2*y,4*x+3*y
def cbar_mul(a,b):x,y=a;z,w=b;return (x*z+y*w,x*w-y*z)
n2=sum(x*x+y*y for x,y in co.values())
lag=[cbar_mul(co[cat(v)],z) for v,z in co.items() if cat(v) in co]
cc=(sum(z[0] for z in lag),sum(z[1] for z in lag))
assert n2==6603300 and cc==(-56,0)
for v in co:
    x,y=cat(cat(v))
    assert x*y>0 and abs(y)>=7
sigma=Q(n2+2*cc[0],4000**2)
k=Q(55,41); aa=2*k*sigma
assert sigma==Q(1650797,4000000) and aa==Q(18158767,16400000)
assert Q(4,aa)==Q(65600000,18158767)
assert k*sigma==Q(18158767,32800000)
assert Q(36125,10000)<Q(4,aa)<Q(36126,10000)
print("Actual native variance",sigma,"critical one-body HS lower exponent",aa/2,"quartic strong exponent",aa,
       "strong divergence log cutoff",Q(4,aa))

def mm(A,B,M):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%M,(a*f+b*h)%M,(c*e+d*g)%M,(c*f+d*h)%M)
def mp(e,M):
    out=(1,0,0,1);a=(3,2,4,3)
    while e:
        if e%2:out=mm(out,a,M)
        a=mm(a,a,M);e//=2
    return out
for n in (1,2,3,4,8,16,34,41,60,90):
    N=p**n; T=5*N//41; m=11*T
    assert 4*m>=5*N and 4*m<=7*N and Q(m,N)==k
    assert mp(T,N)==(1,0,0,1) and mp(m,N)==(1,0,0,1)
    if n>=2:assert mp(T//p,N)!=(1,0,0,1)
    assert mp(m,2)==(1,0,0,1)

# Uniform Taylor relative budget at exact critical subsequences:
# choose N to be an even power, beta = j/sqrt(N), so N beta²=j² exactly.
# The displayed remainder bound (3) and the conic scalar tail are inputs,
# not fitted to these examples.
for n in (24,34,40,60):
    N=p**n; K=p**(n//2);m=55*N//41
    for j in (0,1,2,3,10):
        be=Q(j,K); x=N*be*be
        assert x==j*j and m*be*be==k*x
        E=Q(3*10**6)*be**3/(1-1000*be)
        # Exact separation of true O(beta³) from the nontrivial m beta².
        if j:assert m*E< Q(1,1000000000)
        assert Q(2)*m*(sigma*be*be/2+E)**2<Q(1,10**18)
print("Period, true band, full covariance and critical relative scale gates passed.")

# Normalized vs physical trace and superoperator rank in actual finite unitary
# mixtures: independent small-matrix adversarial fixtures, not a surrogate
# assertion about the BGS law at the giant levels.
rng=np.random.default_rng(413469)
for N in (2,3,4):
    swap=np.eye(N*N).reshape(N,N,N,N).transpose(1,0,2,3).reshape(N*N,N*N)
    D=N**4
    I=np.eye(N*N)
    x=I.flatten(order='F')/N
    y=swap.flatten(order='F')/N
    y=y-np.vdot(x,y)*x;y/=np.linalg.norm(y)
    H=np.outer(x,x.conj())+np.outer(y,y.conj())
    x1=np.eye(N).flatten(order='F')/math.sqrt(N)
    H1=np.outer(x1,x1.conj())
    embeds=[]
    for i in range(N*N):
        v=np.zeros(N*N);v[i]=1;yy=v.reshape(N,N,order='F')
        embeds.append(np.kron(yy,np.eye(N)).flatten(order='F')/math.sqrt(N))
    emb=np.column_stack(embeds)
    assert np.linalg.norm(emb.conj().T@emb-np.eye(N*N))<1e-10
    assert np.linalg.norm(H@emb-emb@H1)<1e-10
    A=[];U=[]
    for i in range(5):
        if i==0:Q0=np.exp(.37j)*np.eye(N)  # arbitrary centered chart phase
        else:
            v=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
            Q0,R=np.linalg.qr(v)
            Q0=Q0@np.diag(np.exp(-1j*np.angle(np.diag(R))))
        q=np.kron(Q0,Q0); A.append(np.kron(q.conj(),q));U.append(Q0)
    # Check Haar invariant complement, Jensen, and all N^4 factors separately.
    for weights in ([1,0,0,0,0],[.65,.10,.10,.10,.05],[.02,.18,.3,.2,.3]):
        M=sum(x*a for x,a in zip(weights,A)); E=M-H
        mixed=sum(w*abs(np.trace(u))**4 for w,u in zip(weights,U))
        cm=sum(w*np.trace(u)/N for w,u in zip(weights,U))
        vals=np.linalg.svd(E,compute_uv=False)
        oo=vals[0];tr=vals.sum()
        assert np.linalg.norm(E@H,ord=2)<1e-10
        assert abs(np.trace(M)-mixed)<3e-11
        assert abs(np.trace(E)-(mixed-2))<3e-11
        assert oo<=1+1e-10 and D*abs(cm)**4<=mixed+1e-10
        assert max(0.,D*abs(cm)**4-2)<=tr+3e-10
        assert tr<=(D-2)*oo+1e-9
        M1=sum(w*np.kron(u.conj(),u) for w,u in zip(weights,U)); E1=M1-H1
        assert np.linalg.norm(E@emb-emb@E1)<1e-9
        oo1=np.linalg.norm(E1,ord=2)
        assert oo1<=oo+1e-10
        assert abs(np.trace(E1)-sum(w*abs(np.trace(u))**2 for w,u in zip(weights,U))+1)<1e-10
        assert max(0,N**2*abs(cm)**2-1)/(N**2-1)<=oo1+1e-10
        if weights[0]==1:
            assert abs(oo-1)<1e-10 and abs(tr-(D-2))<1e-8
    print("Genuine small-matrix normalized trace / Haar rank audit",N,D)
print("All sharp-threshold finite tests passed.")

