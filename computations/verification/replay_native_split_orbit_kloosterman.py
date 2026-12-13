"""Exact 7-adic cyclotomic and signed echo checks; no floating point."""
from random import Random

def req(p):
    if not p:
        raise ArithmeticError('orbit Kloosterman check')

def cyclo(poly, n):
    # Phi_{7^s}(X)=1+X^(n/7)+...+X^(6n/7).
    r = list(poly)
    d=n//7
    for j in range(n-1,6*d-1,-1):
        a=r[j]
        if a:
            for k in range(7):
                r[j-k*d]-=a
    return tuple(r[:6*d])

def magnitude_squared(counts):
    n=len(counts)
    q=[0]*n
    active=[(i,x) for i,x in enumerate(counts) if x]
    for i,x in active:
        for j,y in active:
            q[(i-j)%n]+=x*y
    return q

R=Random(1940727)
ky=0
for s in (2,3,4,5):
    n=7**s
    H=list(x for x in range(n) if x%7 in (1,2,4))
    inverses=[pow(x,-1,n) for x in H]
    all_pairs = [(A,B) for A in range(n) for B in range(n)] if s==2 else [(R.randrange(n),R.randrange(n)) for _ in range(24)]
    for A,B in all_pairs:
        if A%7==0 and B%7==0: continue
        active=A%7 and B%7 and (B*pow(A,-1,7))%7 in (1,2,4)
        counts=[0]*n
        for x, y in zip(H,inverses):
            counts[(A*x+B*y)%n]+=1
        # Treat stationary and nonstationary outcome in exact cyclotomic representation.
        if not active:
            req(not any(cyclo(counts,n)))
        else:
            q=magnitude_squared(counts)
            q[0]-=n
            req(not any(cyclo(q,n)))
        ky+=1
# Compare exact Fourier bridge with direct matrix-word echo for monomial fixtures.
ee=0
for n in (7,49):
    for fixture in range(4):
        perm=list(range(n));R.shuffle(perm)
        phase=[R.randrange(n) for _ in range(n)]
        inv2=pow(2,-1,n)
        powers={}
        for a in range(n):
            entries=[x for x in range(n) if (perm[x]-x)%n==a]
            for b in range(n):
                poly=[0]*n
                for x in entries:poly[(phase[x]-b*(x+a*inv2))%n]+=1
                sq=magnitude_squared(poly)
                if any(sq): powers[a,b]=[(x,y) for x,y in enumerate(sq) if y]
        for s,t in [(R.randrange(n),R.randrange(n)) for _ in range(24)]:
            direct=[0]*n; via=[0]*n
            for x in range(n):
                y=(x+s)%n
                if (perm[y]-perm[x]-s)%n==0:
                    direct[(phase[x]-phase[y]+t*(perm[x]-x))%n]+=n
            for (a,b),poly in powers.items():
                for x,y in poly:via[(x+t*a-s*b)%n]+=y
            req(cyclo([x-y for x,y in zip(direct,via)],n)==(0,)*(6*n//7))
            ee+=1
print(f'PASS: {ky} exact primitive Kloosterman magnitudes and {ee} signed monomial echoes')

# Independent complex sanity check of the coherent-frame formula, including
# the difference z-v and the external compensating Weyl character.
import numpy as np
rng=np.random.default_rng(907)
checks=0
for n in (3,7,9):
    I=np.eye(n); u=np.exp(2j*np.pi/n)
    def T(a,b):
        return np.roll(I,a,axis=0)*u**(b*(np.arange(n)+a*pow(2,-1,n)))[None,:]
    rows=[(a,b) for a in range(n) for b in range(n)]
    B=np.array([T(a,b) for a,b in rows])
    V,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    psi=rng.normal(size=n)+1j*rng.normal(size=n);psi/=np.linalg.norm(psi)
    Y=B@psi
    C=np.einsum('zi,kij,zj->kz',Y.conj(),V@B,Y)
    req(abs(np.linalg.norm(C)**2/n**3-1)<1e-10)
    for va,vb in rows:
        Tv=T(va,vb)
        E=np.trace(Tv@V@Tv.conj().T@V.conj().T)/n
        zp=np.array([((i-va)%n)*n+(j-vb)%n for i,j in rows])
        chi=np.array([u**(vb*i-va*j) for i,j in rows])
        rep=np.sum(chi.conj()[:,None]*C[:,zp]*C.conj())/n**3
        req(abs(rep-E)<1e-9)
        checks+=1
print(f'PASS: {checks} independent numerical complex coherent-echo identities')
