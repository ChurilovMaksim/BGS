if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import product, combinations
import numpy as np
rng=np.random.default_rng(20261230)


def static(n):
    U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));Q=np.kron(U,U.conj());ext=[i*n+j for i in range(n) for j in range(n) if i!=j]
    E=np.zeros((n*n,n-1),complex)
    for k in range(1,n):
        E[np.arange(k)*(n+1),k-1]=1/np.sqrt(k*(k+1));E[k*(n+1),k-1]=-k/np.sqrt(k*(k+1))
    D=Q[np.ix_(ext,ext)];A=E.conj().T@Q@E;B=(E.conj().T@Q)[:,ext];C=(Q@E)[ext,:]
    S=D+C@np.linalg.solve(np.eye(n-1)-A,B);assert np.linalg.norm(S.conj().T@S-np.eye(len(D)))<1e-10
    return S,[(p//n,p%n) for p in ext]


def kron_all(xs):
    out=np.array([[1]],complex)
    for X in xs:out=np.kron(out,X)
    return out


def comps(n,k):
    if k==1:
        if n>=1:yield (n,)
    else:
        for a in range(1,n-k+2):
            for b in comps(n-a,k-1):yield (a,)+b


def logcoef(series,n):
    ans=0j
    for k in range(1,n+1):
        for c in comps(n,k):ans+=(-1)**(k+1)/k*np.trace(kron_prod([series[j] for j in c]))
    return ans


def kron_prod(xs):
    out=np.eye(len(xs[0]),dtype=complex)
    for x in xs:out=out@x
    return out


def minre(H):
    return np.linalg.eigvalsh((H+H.conj().T)/2).min() if len(H) else 1.


def character_checks():
    identities=logs=orbit_checks=0
    for n,r in ((4,2),(3,3),(2,4)):
        S,labs=static(n);L=len(S);D=L**r;V=kron_all([S]*r);tuples=list(product(range(L),repeat=r));lookup={x:i for i,x in enumerate(tuples)}
        shift=np.array([lookup[(x[-1],)+x[:-1]] for x in tuples]);R=np.zeros((D,D))
        for i,j in enumerate(shift):R[j,i]=1
        E=np.array([len({t for j in x for t in labs[j]})==2*r for x in tuples]);EI=np.flatnonzero(E);FI=np.flatnonzero(~E)
        seen=set();orbits=[]
        for i in range(D):
            if i in seen:continue
            o=[];j=i
            while j not in o:o.append(j);seen.add(j);j=int(shift[j])
            orbits.append(o)
        A=V[np.ix_(EI,EI)];ER=R[np.ix_(EI,EI)];full=V.copy();coeff={}
        pows=[np.eye(D,dtype=complex)]
        for k in range(1,5):pows.append(V@pows[-1])
        for l in range(r):
            zeta=np.exp(2j*np.pi*l/r);fe=[];ee=[];reg=[];short=[];reps=[]
            for o in orbits:
                if abs(zeta**len(o)-1)>1e-10:continue
                f=np.zeros(D,complex)
                for t,j in enumerate(o):f[j]=zeta**(-t)/np.sqrt(len(o))
                assert np.linalg.norm(R@f-zeta*f)<1e-10
                if E[o[0]]:ee.append(f)
                else:
                    fe.append(f)
                    if len(o)==r:reg.append(f);reps.append(o[0])
                    else:short.append(f)
            F=np.column_stack(fe) if fe else np.zeros((D,0),complex);J=np.column_stack(ee) if ee else np.zeros((D,0),complex)
            allc=np.column_stack([J,F]);VZ=allc.conj().T@V@allc;AZ=J.conj().T@V@J
            # Jacobi with complex z, independently using reduced direct inverse.
            for w in (.21+.37j, -.34+.12j):
                G=np.linalg.inv(np.eye(D)-w*V);H=F.conj().T@G@F
                assert minre(H)>=.5-1e-11
                lhs=np.linalg.det(np.eye(len(AZ))-w*AZ)
                rhs=np.linalg.det(np.eye(len(VZ))-w*VZ)*np.linalg.det(H)
                assert abs(lhs-rhs)<1e-8*(1+abs(lhs));identities+=1
                if reg:
                    JR=np.column_stack(reg);HR=JR.conj().T@G@JR
                    HF=sum(zeta**(-s)*G[np.ix_(reps,np.linalg.matrix_power(R,s).argmax(axis=0)[reps])] for s in range(r))
                    assert np.max(abs(HR-HF))<1e-10;orbit_checks+=1
                    if short:
                        JS=np.column_stack(short);Krr=HR;Kss=JS.conj().T@G@JS;Ksr=JS.conj().T@G@JR;Krs=JR.conj().T@G@JS
                        shortSchur=Kss-Ksr@np.linalg.solve(Krr,Krs);assert minre(shortSchur)>=.5-1e-11
            q=len(fe);chi=(len(FI)+sum(zeta**(-k)*L**np.gcd(r,k) for k in range(1,r)))/r
            assert abs(q-chi)<1e-8
            Hs=[F.conj().T@P@F for P in pows];coeff[l]=[logcoef(Hs,d) for d in range(1,5)]
        for d in range(1,5):
            lhs=np.trace(ER@np.linalg.matrix_power(A,d));rhs=np.trace(np.linalg.matrix_power(S,r*d))-d*sum(np.exp(2j*np.pi*l/r)*coeff[l][d-1] for l in range(r))
            assert abs(lhs-rhs)<5e-9;logs+=1
    return identities,logs,orbit_checks


def part(x):
    a={}
    for i,k in enumerate(x):a.setdefault(k,set()).add(i)
    return list(a.values())


def bit(a,b):
    return any(len(A)>1 and len(B)>1 and ((A&B and A!=B) or (A==B and len(A)>=3)) for A in a for B in b)


def mulpoly(A,B):
    out=[np.zeros_like(A[0]) for _ in range(len(A)+len(B)-1)]
    for i,a in enumerate(A):
        for j,b in enumerate(B):out[i+j]+=a@b
    return out


def poly_power(A,n):
    out=[np.eye(len(A[0]),dtype=complex)]
    for _ in range(n):out=mulpoly(A,out)
    return out


def grid_independent():
    S,labs=static(3);V=np.kron(S,S);D=len(V);seq=[a+b for a,b in product(labs,repeat=2)];pts=[part(x) for x in seq]
    flags=np.array([[bit(a,b) for a in pts] for b in pts]);B=flags*V;C=(~flags)*V;T=[C,B]
    # Pair-existence tracking via dynamic program, not author's polynomial inclusion-exclusion.
    codes=np.array([(int(x[0]==x[2]))+2*int(x[1]==x[3]) for x in seq]);count=0
    for L,n in ((2,3),(2,5),(3,6),(3,7)):
        h,t=divmod(n,L);Q=[codes&1!=0,codes&2!=0];Y=[np.zeros_like(V) for _ in range(L+1)]
        for a,b in [(Q[0],1),(Q[1],1),(Q[0]&Q[1],-1)]:
            P=poly_power([a[:,None]*M for M in T],L)
            for k,M in enumerate(P):Y[k]+=b*M
        full=poly_power(T,L);Z=[X-y for X,y in zip(full,Y)];expected=mulpoly(poly_power(T,t),poly_power(Z,h))
        dp={(0,3):np.eye(D,dtype=complex)}
        for j in range(n):
            nxt={};in_full=j<h*L
            for (k,c),A in dp.items():
                for q,M in enumerate(T):
                    W=M@A
                    if not in_full:
                        key=(k+q,0);nxt[key]=nxt.get(key,np.zeros_like(V))+W;continue
                    for code in range(4):
                        b=c&code;end=(j+1)%L==0
                        if end and b:continue
                        key=(k+q,3 if end else b);WW=(codes==code)[:,None]*W;nxt[key]=nxt.get(key,np.zeros_like(V))+WW
            dp=nxt
        for k,X in enumerate(expected):
            Yd=sum((A for (q,c),A in dp.items() if q==k),np.zeros_like(V));assert np.max(abs(X-Yd))<1e-10;count+=1
        # Independent exact Fourier extraction sampling degree+1 nodes on complex circle.
        rad=1.8;nodes=[rad*np.exp(2j*np.pi*t/(n+1)) for t in range(n+1)];vals=[sum(w**k*X for k,X in enumerate(expected)) for w in nodes];cap=max(np.linalg.norm(Y,2) for Y in vals)
        for k,X in enumerate(expected):
            ext=sum(np.exp(-2j*np.pi*k*t/(n+1))*Y for t,Y in enumerate(vals))/(n+1)/rad**k
            assert np.max(abs(ext-X))<1e-10 and np.linalg.norm(X,2)<=cap/rad**k+1e-10
    return count

print('independent complex character Jacobi/log coefficient/orbit Fourier-Schur controls:',character_checks())
print('independent dynamic-bit/no-bad-window polynomial and complex coefficient recovery:',grid_independent())
