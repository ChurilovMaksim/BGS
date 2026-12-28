#!/usr/bin/env python3
"""Finite controls only: explicit Weyl pairing amplitudes, exact torsion Fourier,
transposition first correction, actual native closed r=1 weights at literal tau,
and synthetic nondegenerate CP chronology. Never certifies an asymptotic gap."""
if not __debug__:
    raise RuntimeError("Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.")
import itertools,math,json
from collections import Counter
from functools import reduce
import numpy as np
import mpmath as mp

def need(ok,why):
    if not ok: raise ValueError(why)
def cycledata(p,s,r):
    t=len(p); inv=[0]*t
    for i,x in enumerate(s): inv[x]=i
    u=[inv[x] for x in p]; seen=set(); es=[]
    for i in range(t):
        if i in seen:continue
        cur=i;e=0
        while cur not in seen:
            seen.add(cur);e+=int(cur<r)-int(p[cur]<r);cur=u[cur]
        es.append(e)
    return len(es),reduce(math.gcd,map(abs,es),0)
def cross(p,r):return any(p[a]>=r for a in range(r))
def cyclozero(h,p):
    n=len(h);d=n//p
    return all(h[k]==h[k+b*d] for k in range(d) for b in range(1,p))
def gramfixtures(n,r,p,vs,pairs):
    s=2*r; tuples=np.array(list(itertools.product(range(n),repeat=s)),dtype=np.int64)
    out=0
    for a,b in vs:
        np_,nm=tuples.copy(),tuples.copy(); np_[:,:r]=(np_[:,:r]-b)%n
        for x,y in pairs:
            # u_y is the source, u_x the bra; raw midpoint half phases cancel.
            nm[:,y]=tuples
            exp=(a*(tuples[:,:r].sum(1)-nm[:,:r].sum(1)))%n
            nm[:,:r]=(nm[:,:r]-b)%n
            ok=np.all(np_==nm[:,x],axis=1)
            h=np.bincount(exp[ok],minlength=n).tolist()
            cycles,d=cycledata(x,y,r)
            if (d*a)%n==0 and (d*b)%n==0:h[0]-=n**cycles
            need(cyclozero(h,p),('gram',n,r,a,b,x,y));out+=1
    return out

def resolved(n,r):
    pp=list(itertools.permutations(range(2*r))); pp.sort(key=lambda p:cross(p,r)); m=sum(not cross(p,r) for p in pp)
    G=np.empty((len(pp),len(pp)));Ds=np.empty(G.shape,dtype=int)
    for i,p in enumerate(pp):
        for j,q in enumerate(pp):
            c,d=cycledata(p,q,r);G[i,j]=n**(c-2*r);Ds[i,j]=d
    sch=G[m:,m:]-G[m:,:m]@np.linalg.solve(G[:m,:m],G[:m,m:]);D=Ds[m:,m:]; off=0.; g=np.gcd(D,n)
    for w in set([(0,1),(1,0),(1,1),(0,n//3),(0,n//5)]):
        if w==(0,0):continue
        # G_N[d]^perp consists of both coordinates divisible by gcd(N,d).
        h=g*g*((w[0]%g)==0)*((w[1]%g)==0)*G[m:,m:]
        B=np.linalg.cholesky(sch); a=np.linalg.solve(B,h); A=np.linalg.solve(B,a.T).T
        off=max(off,float(np.max(abs(np.linalg.eigvalsh(A)-1))))
    return off

def actual(n,tau):
    z=lambda a:mp.e**(2j*mp.pi*int(a%n)/n)
    F={};R={0:1,7:-mp.mpf('.5'),-7:-mp.mpf('.5')}
    r={}
    for k,c in R.items():
        for j,v in [(0,1),(-1,mp.mpf('.5')),(1,mp.mpf('.5'))]: r[k+j]=r.get(k+j,0)+c*v
    def add(k,l,z):F[k,l]=F.get((k,l),0)+z
    add(7,0,mp.mpf('.5'));add(-7,0,mp.mpf('.5'));add(0,0,-mp.mpf('.1'))
    for k,c in r.items():
        add(k,0,c/10);add(k+1,0,c/(200j));add(k-1,0,-c/(200j));add(k,1,c*(-3-4j)/(5*200));add(k,-1,c*(-3+4j)/(5*200))
    G=list(itertools.product(range(n),repeat=2)); W={}
    for a,b in G:W[a,b]=mp.matrix(n,n)
    for a,b in G:
        for x in range(n): W[a,b][x,(x+b)%n]=z(a*(x+pow(2,-1,n)*b))
    A=mp.matrix(n,n)
    for (a,b),c in F.items():A+=c*W[a%n,b%n]
    need(mp.norm(A-A.H)<mp.mpf('1e-108'),'literal generator is Hermitian')
    M=mp.matrix(n,n)
    for i in range(n):
        for j in range(n):M[i,j]=z(-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))/mp.sqrt(n)
    U=mp.expm(1j*n*tau*A)*M;need(mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-108'),'literal U unitarity')
    V=G[1:]; Q=mp.matrix(len(V),len(V));
    for j,b in enumerate(V):
        B=U*W[b]*U.H
        for i,a in enumerate(V):Q[i,j]=sum((W[a].H*B)[k,k] for k in range(n))/n
    return np.array([[complex(Q[i,j]) for j in range(len(V))] for i in range(len(V))]),mp.nstr(mp.norm(U-M),9)

def paths(Q):
    n=3;G=list(itertools.product(range(n),repeat=2)); W=G[1:]; idx={w:i for i,w in enumerate(W)}; m=4; d=len(W);T=abs(Q)**2
    idxplus=lambda i,delta:idx.get(tuple((x+y)%n for x,y in zip(W[i],delta)),-1)
    tests=0; raw={}; total=0.; direct={};
    for g in itertools.product(range(d),repeat=m):
        F=math.prod([Q[g[j],g[(j+1)%m]] for j in range(m)]);raw[g]=F
        key=(g[0],g[2]);direct[key]=direct.get(key,0.)+abs(F)**2;total+=abs(F)**2
    t2=T@T
    for (a,b),val in direct.items():need(abs(val-t2[a,b]*t2[b,a])<3e-12,'two-date joint CP trace');tests+=1
    need(abs(total-np.trace(np.linalg.matrix_power(T,m)))<5e-12,'closed normalization');tests+=1
    for k in range(9):
        O=[G[(k*(j+1))%9] for j in range(m)];A=[{w for i,w in enumerate(W) if (k+j+i)%5} for j in range(m)]
        def shifted(g):return tuple(idxplus(x,y) for x,y in zip(g,O))
        ans=sum(f*np.conjugate(raw.get(shifted(g),0j)) for g,f in raw.items() if all(W[g[j]] in A[j] for j in range(m)))
        # Independent restricted doubled-block construction; kron indices (first,second).
        U=np.kron(Q,np.conjugate(Q)); inds=[]
        for j in range(m):inds.append([i*d+p for i in range(d) if W[i] in A[j] and (p:=idxplus(i,O[j]))>=0]);
        B=np.eye(len(inds[0]),dtype=complex)
        for j in range(m): B=B@U[np.ix_(inds[j],inds[(j+1)%m])]
        need(abs(ans-np.trace(B))<3e-12,'masked signed-offset trace');tests+=1
    return tests

def go():
    rng=np.random.default_rng(10819);const=0;tr=0;gram=0;ff=0
    for r in [1,2,3,4]:
        perms=list(itertools.permutations(range(2*r))) if r<4 else [tuple(rng.permutation(2*r)) for _ in range(256)]
        for p in perms:
            for i,j in itertools.combinations(range(2*r),2):
                q=list(p);q[i],q[j]=q[j],q[i];q=tuple(q)
                if cross(p,r) and cross(q,r):need(cycledata(p,q,r)[1]==1,('distance-one',r,p,q));tr+=1
    for n,r,p in [(3,1,3),(3,2,3),(5,1,5),(5,2,5),(9,1,3),(9,2,3)]:
        perms=list(itertools.permutations(range(2*r))); pairs=list(itertools.product(perms,repeat=2));V=list(itertools.product(range(n),repeat=2))
        if n>3 and r==2:pairs=[pairs[i] for i in rng.choice(len(pairs),36,replace=False)];V=[(0,0),(1,0),(0,1),(1,1),(n//3,n//3)]
        gram+=gramfixtures(n,r,p,V,pairs)
        for d in range(7):
            G=list(itertools.product(range(n),repeat=2));ks=[x for x in G if not any((d*y)%n for y in x)];g=math.gcd(d,n)
            for w in G:
                h=np.bincount([(w[0]*x+w[1]*y)%n for x,y in ks],minlength=n).tolist();h[0]-=g*g*int(all(y%g==0 for y in w));need(cyclozero(h,p),'annihilator DFT');ff+=1
    rel={n:resolved(n,2) for n in [5,7,9,15,21,41,81,123]};need(max(v*n*n for n,v in rel.items())<8,'relative Rayleigh stress');
    mp.mp.dps=120; probe={};ncal=0
    for tau in [mp.mpf('1e-80'),mp.mpf('0.157')]:
        Q,dist=actual(3,tau);need(np.linalg.norm(Q.conj().T@Q-np.eye(8))<2e-14,'physical traceless adjoint');ncal+=paths(Q);probe[str(tau)]={'distance_to_bare':dist}
    return {'status':'PASS','exact_pairing_amplitudes':gram,'exact_cyclotomic_annihilators':ff,'distance_one_cross_controls':tr,'relative_nonzero_weight_errors_r2':rel,'actual_and_stress_calendar_identities':ncal,'native_tau_and_declared_comparator':probe,'boundary':'Finite identities only; native dimension 3 at 120 digits for U, direct calendar checks use double. No asymptotic gap, Heisenberg pin or empirical fit certified.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
