"""Independent finite replay for BGS-TRACE-2022.

Checks exact weighted partition identities, entire original chronologies,
heterogeneous patch failure vectors, multivariate contour Parseval, and
different histogram targets for different failure masks.  Nonnative units
are deliberate finite algebra controls, not a large-native-gap test.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import product
from math import prod
import numpy as np


def exact_checks():
    checks=0
    for ws in ((2,), (2,3), (2,2,4,5), (3,7,2,4,6,3), (2,3,2,5,4,6,2,3,5)):
        B=len(ws); radii=[F(1,2**w) for w in ws]
        for j,rho in enumerate(radii):
            lam=4*rho
            assert 0<lam<=1
            assert 1-lam+rho*(2-lam)<=1-lam/2
        masses=[(sum(w for bit,w in zip(x,ws) if bit),
                 prod([r for bit,r in zip(x,radii) if bit], start=F(1)))
                 for x in product((False,True),repeat=B)]
        assert sum(r for _,r in masses)==prod(1+r for r in radii)
        assert sum(r*r for _,r in masses)==prod(1+r*r for r in radii)
        for R in range(sum(ws)+1):
            assert sum(1/(r*r) for l,r in masses if l<=R)<=2**(3*R)*prod(1+r for r in radii)
            assert sum(1/r for l,r in masses if l<=R)<=2**(3*R)*prod(1+r*r for r in radii)
            checks+=1
    # Grouping by count is not total variation for arbitrary masks.
    coefficients={(0,):F(1),(1,):F(-1)}
    assert sum(coefficients.values())==0
    assert sum(abs(v) for v in coefficients.values())==2
    # Exact Cauchy-Schwarz weighting of two arbitrary heterogeneous masks.
    a,b,p,q=F(5,7),F(4,3),F(1,4),F(1,16)
    assert (a*a*p*p+b*b*q*q)*(1/p**2+1/q**2)-(a+b)**2==(a*p/q-b*q/p)**2
    return checks


def close(x,y):
    np.testing.assert_allclose(x,y,rtol=3e-10,atol=4e-11)


def op(x):
    return float(np.linalg.norm(x,2))


def main():
    exact=exact_checks()
    q=np.array([[5/13,(12/13)*(5+12j)/13],[-(12/13)*(5-12j)/13,5/13]],complex)
    q=np.diag([(3+4j)/5,(8+15j)/17])@q
    close(q@q.conj().T,np.eye(2))
    V=np.kron(q,q)
    C=np.eye(4).reshape(2,2,2,2).transpose(1,0,2,3).reshape(4,4)@np.kron(q@q,q)
    labels=list(product(range(2),repeat=2))
    J=[np.diag(np.arange(4)==i).astype(complex) for i in range(4)]
    P=[np.diag(np.arange(2)==i).astype(complex) for i in range(2)]
    d=7; m=6; B=2; patch_ranges=(range(3),range(3,7)); masks=tuple(range(4))
    patch=lambda t:0 if t<3 else 1
    sector=lambda t,u:(u//2) if t<3 else (u%3)
    accept=lambda t,xy,u:(xy[0]-xy[1])%2==int((sector(t,u)+t)%3==0)
    def update(t,xy,u):
        if accept(t,xy,u):
            S=[a for a in range(m) if sector(t,a)==sector(t,u)]
            return S[(S.index(u)+1+t%2)%len(S)],(-1j if (t+sector(t,u))%2 else 1.)
        S=[a for a in range(m) if not accept(t,xy,a)]
        return S[(S.index(u)+xy[0]+t+1)%len(S)],(-1.)**(xy[1]+u)
    VV=np.kron(V,np.eye(m)); I=np.eye(4*m,dtype=complex)
    Ws=[]; S0=[]
    for t in range(d):
        w=np.zeros_like(I); s=np.zeros_like(I)
        for i,xy in enumerate(labels):
            U=np.zeros((m,m),complex); G=np.zeros_like(U)
            for u in range(m):
                dest,ph=update(t,xy,u); U[dest,u]=ph;G[u,u]=accept(t,xy,u)
            close(U.conj().T@U,np.eye(m))
            w+=np.kron(J[i],U);s+=np.kron(J[i],G)
        Ws.append(w);S0.append(s)
    def fpair(xy,e):
        x,y=xy
        return ((not(e&1) or x==0) and (not(e&2) or y==0)
            and (not(e&4) or x==y) and (not(e&8) or (x+y)%2==0))
    def block(j,e,ok):
        X=I.copy()
        G=np.kron(sum((J[i] for i,xy in enumerate(labels) if fpair(xy,e)),np.zeros((4,4),complex)),np.eye(m))
        for t in patch_ranges[j]:
            A=S0[t] if ok else I
            X=Ws[t]@G@A@VV@X
        return X
    Us={(j,e):block(j,e,False) for j in range(B) for e in range(16)}
    Ss={(j,e):block(j,e,True) for j in range(B) for e in range(16)}
    lam=[float(1-op(Ss[j,0])) for j in range(B)]
    assert min(lam)>1e-4 and abs(lam[0]-lam[1])>1e-4
    rho=[x/4 for x in lam]
    Gsum=sum(lam)
    for j,e in Ss:
        assert op(Us[j,e])<=1+3e-12
        assert op(Ss[j,e])<=1-lam[j]+3e-12
    def tracevec(X):
        X=np.kron(C,np.eye(m))@X
        return sum(X[i*m:(i+1)*m,i*m] for i in range(4))
    lifted={}
    for mask,e in product(masks,range(16)):
        X=I.copy()
        for j in range(B):
            U,S=Us[j,e],Ss[j,e]
            block0=(U-S if mask>>j&1 else S)
            X=block0@X
        lifted[mask,e]=tracevec(X)
    # Independent exhaustive enumeration of 16384 literal chronological
    # two-arc amplitudes and their deterministic exact failure paths.
    def word(w):
        A=np.eye(2,dtype=complex)
        for a in w:
            A=P[a]@q@A
        return A
    words=list(product(range(2),repeat=d)); matrices={w:word(w) for w in words}
    brute={(k,e):np.zeros(m,complex) for k,e in lifted}
    group=2*d+1
    hist={k:np.zeros(group,complex) for k in masks}
    direct_sieved={k:np.zeros(m,complex) for k in masks}
    count=[0]*4
    for x,y in product(words,repeat=2):
        u=0;ph=1.;mask=0;hm=0
        for t,xy in enumerate(zip(x,y)):
            if not accept(t,xy,u): mask|=1<<patch(t)
            unew,p=update(t,xy,u);u=unew;ph*=p
            if xy[0]!=xy[1]: hm|=1<<patch(t)
        a=np.trace(q@matrices[y]@(q@q)@matrices[x])
        e0=int(not any(x)) + 2*int(not any(y)) + 4*int(x==y) + 8*int(all((i+j)%2==0 for i,j in zip(x,y)))
        for e in range(16):
            if e&e0==e:
                brute[mask,e][u]+=a*ph
        if not e0: direct_sieved[mask][u]+=a*ph
        hist[hm][(sum(x)-sum(y))%group]+=a
        count[mask]+=1
    assert min(count)>0
    for k,e in lifted:
        close(brute[k,e],lifted[k,e])
    for k in masks:
        close(sum((-1)**e.bit_count()*lifted[k,e] for e in range(16)),direct_sieved[k])
    def pol(z,e=0):
        X=I.copy()
        for j in range(B):
            S=Ss[j,e];X=(S+z[j]*(Us[j,e]-S))@X
        return tracevec(X)
    def coeffpol(z,e=0):
        return sum(lifted[k,e]*prod(z[j] for j in range(B) if k>>j&1) for k in masks)
    for z in product((-.2, .4j, .7-.1j),repeat=B):
        close(pol(z),coeffpol(z))
    # Exact discrete torus quadrature already integrates every polynomial
    # of degree <=1 per variable times its conjugate on two roots of unity.
    lhs=0.
    for signs in product((-1,1),repeat=B):
        z=[r*a for r,a in zip(rho,signs)]
        lhs+=float(np.linalg.norm(pol(z))**2)/2**B
        assert np.linalg.norm(pol(z))<=4*np.exp(-Gsum/2)+1e-12
    rhs=sum(float(np.linalg.norm(lifted[k,0])**2)*prod(rho[j]**2 for j in range(B) if k>>j&1) for k in masks)
    close(lhs,rhs)
    assert lhs<=16*np.exp(-Gsum)+1e-12
    costs=[sum(np.log(1/rho[j]) for j in range(B) if k>>j&1) for k in masks]
    for R in costs:
        weighted=sum(np.linalg.norm(lifted[k,0]) for k in masks if costs[k]<=R+1e-13)
        assert weighted<=4*np.exp(-3*Gsum/8+3*R/2)+1e-12
    # Weighted-count univariate coefficient extraction independently of
    # multivariate interpolation, on a DFT of order exceeding total cost.
    ws=[int(np.ceil(np.log2(1/r))) for r in rho]; L=sum(ws)+1
    b=np.zeros((L,m),complex)
    for k in masks:
        b[sum(ws[j] for j in range(B) if k>>j&1)]+=lifted[k,0]
    sample=[pol([(.5*np.exp(2j*np.pi*t/L))**w for w in ws]) for t in range(L)]
    restored=np.fft.fft(np.array(sample),axis=0)/L
    close(restored,b*(.5**np.arange(L))[:,None])
    # Each mask has its own histogram target and arbitrary mask weight.
    # Character transfer for the fixed equality patches, independent of
    # the deterministic-register experiment above.
    chars=np.zeros((4,group),complex)
    for k,r in product(masks,range(group)):
        A=np.eye(4,dtype=complex)
        for j in range(B):
            S=np.eye(4,dtype=complex); U=np.eye(4,dtype=complex)
            for t in patch_ranges[j]:
                phase=np.diag([np.exp(2j*np.pi*r*(x-y)/group) for x,y in labels])
                eq=np.diag([int(x==y) for x,y in labels])
                U=phase@V@U;S=eq@phase@V@S
            A=(U-S if k>>j&1 else S)@A
        chars[k,r]=np.trace(C@A)
    for k in masks:
        close(np.fft.fft(chars[k])/group,hist[k])
    targets=(0,1,2,group-1)
    target_check=sum(abs(np.fft.fft(chars[k])[targets[k]]/group) for k in masks)
    close(target_check,sum(abs(hist[k][targets[k]]) for k in masks))
    print(f"PASS {exact} exact heterogeneous partition-function budgets, contour slack and adverse count grouping.")
    print("PASS 16384 original chronological word pairs, all 64 exact adaptive-memory failure/exclusion vectors.")
    print("PASS multivariate vector Parseval, weighted count DFT, 60 failure-specific occupation-character computations.")
    print("PASS separately chosen terminal histogram targets; finite nonnative controls only.")


if __name__=="__main__":
    main()
