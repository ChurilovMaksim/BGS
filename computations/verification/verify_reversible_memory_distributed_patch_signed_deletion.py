"""Finite controls for reversible-memory distributed patches (TRACE-2019).

Uses exact Boolean/integer/rational arithmetic and independent exhaustive
two-arc chronological replays in a small nonnative complex-unitary system.
This does not test the actual large-N native spectral gap.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import product, combinations
from math import comb
import numpy as np


def exact_checks():
    ncheck=0
    for B in range(1,28):
        for k in range(1,B+1):
            for f in range(B+1):
                a=sum((-1)**(j-k)*comb(f,j)*comb(j-1,k-1) for j in range(k,f+1))
                assert a==int(f>=k)
                ncheck+=1
            for eps in (F(0),F(1,31),F(1,4),F(1)):
                a=sum(comb(B,j)*comb(j-1,k-1)*eps**j for j in range(k,B+1))
                assert a<=comb(B,k)*eps**k*(1+eps)**(B-k)
            for j in range(k,B+1):
                assert comb(B,j)*comb(j,k)==comb(B,k)*comb(B-k,j-k)
    for n,d in ((3,2),(5,5),(11,7)):
        mod=2*d+1
        assert all((a-b)%mod==0 if a==b else (a-b)%mod!=0
                   for a,b in product(range(d+1),repeat=2))
    # Time-dependent common relabeling can change histogram equality.
    x,y=(0,1),(1,0)
    assert sorted(x)==sorted(y)
    relabel=lambda w:tuple(a^int(t==1) for t,a in enumerate(w))
    assert sorted(relabel(x))!=sorted(relabel(y))
    # A nonzero starting state returns to itself for zero count difference.
    assert (7+sum(x)-sum(y))%13==7 and (7+sum(x)-sum(y))%13!=0
    # Rational 2x2 compressed block of the actual 3D counterexample.
    u=[[F(1,2),F(-1,2)],[F(1,2),F(-1,2)]]
    x=[[u[0][j] for j in range(2)],[-u[1][j] for j in range(2)]]
    mm=lambda A,B:[[sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)] for i in range(2)]
    assert mm(u,u)==[[0,0],[0,0]] and mm(x,x)==x and x!=[[0,0],[0,0]]
    return ncheck


def op(x):
    return float(np.linalg.norm(x,2))


def close(x,y):
    np.testing.assert_allclose(x,y,rtol=4e-10,atol=4e-11)


def main():
    c=exact_checks()
    q=np.array([[3/5,(4/5)*(3+4j)/5],[-(4/5)*(3-4j)/5,3/5]],complex)
    q=np.diag([(5+12j)/13,(8-15j)/17])@q
    close(q@q.conj().T,np.eye(2))
    v=np.kron(q,q)
    C=np.eye(4).reshape(2,2,2,2).transpose(1,0,2,3).reshape(4,4)@np.kron(q,q@q)
    J=[np.diag(np.arange(4)==i).astype(complex) for i in range(4)]
    P=[np.diag(np.arange(2)==i).astype(complex) for i in range(2)]
    labels=list(product(range(2),repeat=2))
    B=2; h=3; d=B*h; m=6
    subsets=[tuple(j for j in range(B) if code>>j&1) for code in range(2**B)]
    def sector(j,u):
        # The second patch uses a genuinely different register partition.
        return (u//2) if j==0 else (u%3)
    def accept(t,xy,u):
        j=t//h; eta=sector(j,u); x,y=xy
        return (x-y)%2==int((eta+t)%3!=0)
    def update(t,xy,u):
        j=t//h; acc=accept(t,xy,u)
        if acc:
            # Common sector-preserving update; same for every accepted pair.
            sec=[w for w in range(m) if sector(j,w)==sector(j,u)]
            nxt=sec[(sec.index(u)+1+t%2)%len(sec)]
            ph=1j if (t+sector(j,u))%2 else 1.
            return nxt,ph
        # The arbitrary failure update can change the next sector. Use a
        # permutation of all failed states, depending on the actual pair.
        bad=[w for w in range(m) if not accept(t,xy,w)]
        nxt=bad[(bad.index(u)+1+xy[0]+t)%len(bad)]
        return nxt,(-1.)**(xy[1]+u+t)
    Ws=[]; Ss=[]
    for t in range(d):
        w=np.zeros((4*m,4*m),complex); s=np.zeros_like(w)
        j=t//h
        for i,xy in enumerate(labels):
            U=np.zeros((m,m),complex); A=np.zeros_like(U)
            for u in range(m):
                dest,ph=update(t,xy,u); U[dest,u]=ph
                A[u,u]=accept(t,xy,u)
            close(U.conj().T@U,np.eye(m))
            w+=np.kron(J[i],U); s+=np.kron(J[i],A)
        # Directly ensure acceptance from each sector is independent of
        # current label, as is the corresponding restricted updater.
        for eta in range(3):
            members=[u for u in range(m) if sector(j,u)==eta]
            accepted=[xy for xy in labels if accept(t,xy,members[0])]
            for xy in accepted:
                for u in members:
                    assert accept(t,xy,u)
                    dest,phase=update(t,xy,u)
                    assert dest in members and (dest,phase)==update(t,accepted[0],u)
        Ws.append(w);Ss.append(s)
    I=np.eye(4*m); V=np.kron(v,np.eye(m)); eps=[]
    for j in range(B):
        patch=I.copy()
        for t in range(j*h,(j+1)*h):
            patch=Ws[t]@Ss[t]@V@patch
        sectorbound=0.
        for eta in range(3):
            member=next(u for u in range(m) if sector(j,u)==eta)
            phys=np.eye(4,dtype=complex)
            for t in range(j*h,(j+1)*h):
                e=sum((J[i] for i,xy in enumerate(labels) if accept(t,xy,member)),np.zeros((4,4),complex))
                phys=e@v@phys
            sectorbound=max(sectorbound,op(phys))
        close(op(patch),sectorbound);eps.append(sectorbound)
        assert sectorbound<0.999
    # Extra full record exact exclusions: zero x, zero y, x=y, x=-y.
    # Here +/- can coincide (mod 2), so this checks nonindependent IE too.
    def event_flags(x,y):
        return (not any(x),not any(y),x==y,all((i+j)%2==0 for i,j in zip(x,y)))
    def filter_pair(xy,e):
        x,y=xy
        return ((not(e&1) or x==0) and (not(e&2) or y==0)
            and (not(e&4) or x==y) and (not(e&8) or (x+y)%2==0))
    def lifted(T,e):
        X=I.copy()
        for t in range(d):
            A=Ss[t] if t//h in T else I
            G=sum((J[i] for i,xy in enumerate(labels) if filter_pair(xy,e)),np.zeros((4,4),complex))
            X=Ws[t]@A@np.kron(G,np.eye(m))@V@X
        assert op(X)<=np.prod([eps[i] for i in T])+3e-12
        X=np.kron(C,np.eye(m))@X
        return sum(X[i*m:(i+1)*m,i*m] for i in range(4))
    def word(w):
        A=np.eye(2, dtype=complex)
        for a in w:
            A=P[a]@q@A
        return A
    words=list(product(range(2),repeat=d)); matrices={w:word(w) for w in words}
    brute={(T,e):np.zeros(m,complex) for T in subsets for e in range(16)}
    true_threshold={(k,e):np.zeros(m,complex) for k in (1,2) for e in (0,1)}
    group_dir={k:np.zeros(2*d+1,complex) for k in (1,2)}
    hit_count=0; changed_sectors=0
    for x,y in product(words,repeat=2):
        u=0;phase=1.;succ=[True]*B; eq=[True]*B
        for t,xy in enumerate(zip(x,y)):
            j=t//h; eta=sector(j,u)
            succ[j]&=accept(t,xy,u)
            unew,ph=update(t,xy,u)
            changed_sectors+=int(eta!=sector(j,unew));u=unew;phase*=ph
            eq[j]&=(xy[0]==xy[1])
        a=np.trace((q@q)@matrices[y]@q@matrices[x])
        a_phase=a*phase
        ev=event_flags(x,y); mask=sum((1<<j) for j in range(4) if ev[j])
        for T in subsets:
            if all(succ[j] for j in T):
                for e in range(16):
                    if mask&e==e:
                        brute[T,e][u]+=a_phase
        for k in (1,2):
            if sum(succ)>=k:
                true_threshold[k,0][u]+=a_phase
                if not any(ev):
                    true_threshold[k,1][u]+=a_phase
                    hit_count+=1
            if sum(eq)>=k:
                group_dir[k][(sum(x)-sum(y))%(2*d+1)]+=a
    assert changed_sectors>0 and hit_count>0
    vals={(T,e):lifted(T,e) for T in subsets for e in range(16)}
    for k0,expected in brute.items():
        close(vals[k0],expected)
    for k in (1,2):
        bound=sum(comb(len(T)-1,k-1)*np.prod([eps[i] for i in T]) for T in subsets if len(T)>=k)
        A=np.zeros(m,complex);A_sieved=np.zeros(m,complex)
        for T in subsets:
            if len(T)>=k:
                w=(-1)**(len(T)-k)*comb(len(T)-1,k-1)
                A+=w*vals[T,0]
                A_sieved+=w*sum((-1)**e.bit_count()*vals[T,e] for e in range(16))
        close(A,true_threshold[k,0]);close(A_sieved,true_threshold[k,1])
        assert np.linalg.norm(A)<=4*bound+1e-12
        assert np.linalg.norm(A_sieved)<=64*bound+1e-12
    # Independent character replay of the exact full additive memory.
    mod=2*d+1
    for k in (1,2):
        score=[]
        for r in range(mod):
            a=0j
            for T in subsets:
                if len(T)<k: continue
                X=np.eye(4,dtype=complex)
                for t in range(d):
                    D=np.diag([np.exp(2j*np.pi*r*(x-y)/mod) if t//h not in T or x==y else 0
                               for x,y in labels])
                    X=D@v@X
                a+=(-1)**(len(T)-k)*comb(len(T)-1,k-1)*np.trace(C@X)
            score.append(a)
        restored=np.array([sum(score[r]*np.exp(-2j*np.pi*r*z/mod) for r in range(mod))/mod
                           for z in range(mod)])
        close(restored,group_dir[k])
        close(score[0],sum(group_dir[k]))
    # Actual 3D phase obstruction, independent of exact rational compression.
    e=np.eye(3);u=(e[:,0]+e[:,1])/np.sqrt(2);w=(e[:,0]-e[:,1])/np.sqrt(2)
    U=np.outer(u,w)+np.outer(e[:,2],u)+np.outer(w,e[:,2])
    R=np.diag([1.,1.,0.]); L=np.diag([1.,-1.,1.])
    close(U.T@U,e);close(R@U@R@U@R,np.zeros((3,3)));close(op(R@U@R),1.)
    close(np.linalg.matrix_power(L@R@U@R,17),np.outer(w,w))
    print(f"PASS {c} exact threshold values; rational coefficient bounds & phase obstruction.")
    print("PASS 4096 original two-arc paired chronologies, adaptive memory partitions, 64 lifted vector/exclusion cases;")
    print("PASS exact threshold/vector norm, active sector-changing failure paths, all 26 histogram character replays.")
    print("PASS adversarial success-dependent phase kills abstract triple gap; not an actual-native counterexample.")
    print("Scope: finite algebra and nonnative unitary fixtures; no asymptotic verification.")


if __name__=="__main__":
    main()
