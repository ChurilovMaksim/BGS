"""Finite author checks, fixed inputs, nonnative model tests explicitly separated."""
import itertools, math
from pathlib import Path
from hashlib import sha256
import numpy as np
from scipy.linalg import block_diag, expm
root=Path(__file__).resolve().parent
proof='fe1b265539a87bdc36c1bb66a5cd335ffa7d6f8e40d77d592e1f1cd50b03d9d4'
rng=np.random.default_rng(411232)
counts={}
def ck(s,t):
    if not bool(t):raise RuntimeError(s)
    counts[s]=counts.get(s,0)+1
def near(s,a,b,e=4e-8):ck(s,np.max(np.abs(np.asarray(a)-np.asarray(b)))<e)
def hs(x):return np.vdot(x,x).real
def star(x):return x.conj().T
def haar(d):
    u,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)));return u*np.exp(1j*np.angle(np.diag(r)))
def ell(E,g,P):
    return hs((np.eye(len(P))-P)@g@E)**.5
def perm(n,order):
    return np.eye(n,dtype=complex)[order,:]
def sectors(prof):
    inds=[]; t=0
    for d,k in prof:inds.append(np.arange(t,t+d*k));t+=d*k
    return inds,t
def cond(X,prof,kind):
    ii,D=sectors(prof);out=np.zeros_like(X)
    for (d,k),ix in zip(prof,ii):
        a=X[np.ix_(ix,ix)].reshape(d,k,d,k)
        if kind=='al':b=np.kron(np.trace(a,axis1=1,axis2=3)/k,np.eye(k))
        if kind=='co':b=np.kron(np.eye(d),np.trace(a,axis1=0,axis2=2)/d)
        if kind=='ce':b=np.eye(d*k)*np.trace(a.reshape(d*k,d*k))/(d*k)
        out[np.ix_(ix,ix)]=b
    return out
def central(sub,prof):
    return block_diag(*[(i in sub)*np.eye(d*k) for i,(d,k) in enumerate(prof)]).astype(complex)
def unitB(prof):
    return block_diag(*[np.kron(haar(d),np.eye(k)) for d,k in prof])
def fval(g,prof):
    ii,D=sectors(prof);s=0.
    for (d,k),ix in zip(prof,ii):
        for i,j in itertools.product(range(d),repeat=2):
            x=np.zeros((D,D),complex); m=np.zeros((d,d));m[i,j]=1;x[np.ix_(ix,ix)]=np.kron(m,np.eye(k))
            y=g@x@star(g);s+=hs(y-cond(y,prof,'al'))/(D*d)
    return s
def cov_control():
    for D in [9,16,25]:
        N=round(D**.5)
        for rep in range(10):
            # exact root eigenbasis, highly nonuniform weights and nontrivial nullspace.
            r=5+rep%3;vals=np.geomspace(1,10.**(-4-rep%5),r);vals/=sum(vals)
            U0=haar(D);Z=U0[:,:r];P=Z@star(Z);Q=(Z*vals)@star(Z);S=(Z*np.sqrt(vals))@star(Z)
            inv=(Z/np.sqrt(vals))@star(Z)
            G=haar(N); u=np.kron(G,G.conj())
            L=S@u@inv;diff=hs(u@S-S@u)
            near('true weighted transfer covariance',L@Q@star(L),S@u@P@star(u)@S)
            ck('weighted transfer positive order',np.linalg.eigvalsh(Q-L@Q@star(L))[0]>-1e-8)
            near('weighted transfer norm equality',(u-L)@S,(u@S-S@u)@P)
            ck('weighted transfer Hellinger domination',hs((u-L)@S)<=diff+1e-8)
            # Convert matrix-space coefficient row into physical variance in normalized Hilbert basis.
            X=(S.T.reshape(D,N,N))*np.sqrt(N);K=sum(a@star(a) for a in X)
            ev,V=np.linalg.eigh(K);q=(V*np.sqrt(np.maximum(ev,0)))@star(V)
            ck('actual row Hellinger contraction',hs(G@q@star(G)-q)/N<=2*diff+1e-8)
            O=(Z@perm(r,np.arange(r)[::-1])@star(Z));ck('ordinary contraction fails weighted order',np.linalg.eigvalsh(Q-O@Q@star(O))[0]<-.1)
def center_controls():
    asym=[];cases=0
    profiles=[[(2,2),(1,3)],[(1,1),(3,3)],[(1,1),(1,2),(1,4)],[(2,1),(2,3),(1,1)],[(3,1),(1,4),(2,2)]]
    for prof in profiles:
        ii,D=sectors(prof);t=len(prof);eye=np.eye(D);A=unitB(prof)
        for mode in range(5):
            if mode==0:g=A
            elif mode==1:
                h=haar(D);g=expm(.03*(h-star(h)))@A
            elif mode==2:g=perm(D,rng.permutation(D))
            else:g=haar(D)
            fg=fval(g,prof);fb=fval(star(g),prof);asym.append(abs(fg-fb))
            if mode==0:near('nonnative exact invariant chart',fg+fb,0)
            for _ in range(4):
                X=haar(D)
                near('block expectations commute',cond(cond(X,prof,'al'),prof,'co'),cond(X,prof,'ce'))
                near('block expectations commute',cond(cond(X,prof,'co'),prof,'al'),cond(X,prof,'ce'))
                B=unitB(prof);x=g@B@star(g)
                ck('pointwise uniform forward Haar upgrade',hs(x-cond(x,prof,'al'))/D<=4*fg+1e-8)
                x=star(g)@B@g
                ck('pointwise uniform inverse Haar upgrade',hs(x-cond(x,prof,'al'))/D<=4*fb+1e-8)
            for mask in itertools.product([0,1],repeat=t):
                P=central({i for i,x in enumerate(mask) if x},prof);H=g@P@star(g)
                B=cond(H,prof,'ce');E=np.diag((np.diag(B).real>=.5).astype(complex))
                near('true central spectral rounding',hs(H-E),np.trace(B+E-2*B@E).real)
                ck('central spectral variance',hs(H-E)<=2*np.trace(B-B@B).real+1e-8)
                ck('two-sided central projection bound',hs(H-E)/D<=20*(fg+fb)+1e-8)
                near('center commutator vanishes',P@E,E@P)
                ck('central cut true commutator',hs(P@H-H@P)/D<=4*hs(H-E)/D+1e-8)
                if np.trace(P).real>3*D/4 and sum(mask)==1:
                    ck('giant projection stays close',hs(H-P)/D<=10*hs(H-E)/D+1e-8)
                for b in [-1,1]:
                    N=D+b
                    if N<D:
                        W=haar(D)[:,:N];F=star(W)@P@W
                        val,V=np.linalg.eigh(F);RR=(V*(val>=.5))@star(V)
                        ck('larger virtual trace defect',np.trace(F-F@F).real<=D-N+1e-8)
                        ck('larger virtual pullback bounded',hs(P-W@RR@star(W))<=5*(D-N)+1e-8)
                    else:
                        W=haar(N)[:D,:];RR=star(W)@P@W
                        near('smaller virtual exact physical projection',RR@RR,RR)
                    ck('physical virtual rank transfer',abs(np.trace(P).real-np.trace(RR).real)<=7*abs(N-D)+1e-8)
                    cases+=1
    ck('inverse Haar defect not generally equal',max(asym)>.01)
    return cases,max(asym)
def masses():
    # A finite 1-design with independent signs checks orthogonal block sums without replacing one sample by two.
    for n in range(2,7):
        a=haar(n)
        v=np.arange(1,n+1,dtype=float);v/=v.sum()
        for subset in itertools.product([0,1],repeat=n):
            flags=np.array(subset);Y=a*(np.sqrt(v)*flags)
            val=np.mean([hs(Y@np.array(signs)) for signs in itertools.product([-1,1],repeat=n)])
            near('independent block phase Parseval',val,float(v@flags))
    for D in range(5,42):
        for m in range(1,D+1):
            p=m/D
            for z in [0,.001,.02]:
                w=((1-z)*p+z/2)
                if p>.75:
                    ck('giant original/virtual Hellinger mass',abs((1-w)**.5-(1-p)**.5)<=np.sqrt(z)+1e-10)
    # central diffuse exact representation of abelian A, perfectly preserved by diagonal gates:
    # without genuine dispersion (1) is false.
    for N in [3,5,7,9]:
        X=np.diag(np.exp(2j*np.pi*rng.random(N)));g=np.diag(np.exp(2j*np.pi*rng.random(N)))
        P=np.diag(np.arange(N)%2);near('dispersion is required by central countermodel',g@X@star(g),X);near('dispersion is required by central countermodel',P@(g@P@star(g)),(g@P@star(g))@P)
def main():
    ck('frozen note sha',sha256((root/'native_all_weighted_soft_algebra_tangents.md').read_bytes()).hexdigest()==proof)
    cov_control();c,m=center_controls();masses()
    print('source sha256',proof)
    for t in sorted(counts):print(f'{t}: {counts[t]}')
    print(f'PASS: {sum(counts.values())} finite controls; {c} rounded/pulled central-cut dimension cases; largest forward/inverse Haar asymmetry {m:.8f}.')
if __name__=='__main__':main()
