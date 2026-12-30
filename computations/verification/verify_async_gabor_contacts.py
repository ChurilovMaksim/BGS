if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Finite algebra tests only. Never estimates native V_N at asymptotic N."""
import itertools as it
import json
import math
from collections import Counter
import numpy as np
rng=np.random.default_rng(20261230)
C=Counter()
def ck(v, label):
    if not bool(v):
        raise AssertionError(label)
    C[label]+=1
def near(a,b,t=2e-10):
    return abs(a-b)<=t*(1+max(abs(a),abs(b)))
def close(a,b,t=2e-10):
    return np.max(np.abs(a-b))<=t*(1+np.max(np.abs(b)))
def frame(n):
    j=np.arange(n)
    # Genuine normalized torus Gaussian Weyl orbit; scalar phases cancel in E.
    g=sum(np.exp(-np.pi*(j+q*n)**2/n) for q in range(-5,6))
    g=g/np.linalg.norm(g)
    return np.array([np.roll(g,a)*np.exp(2j*np.pi*b*j/n) for a,b in it.product(range(n),repeat=2)]).T
def graphs(m):
    if m==2:return [[(0,1),(1,0)],[(0,1),(0,0),(1,0),(1,1)]]
    return [[(0,2),(1,0),(2,1)],[(0,0),(0,1),(1,1),(2,1)],[(0,1),(1,2),(2,0),(1,0)]]
def subg_comps(H):
    vs={i for i,j in H}|{~j for i,j in H}
    comp=[]
    while vs:
        root=next(iter(vs)); todo=[root]; vs.remove(root); verts={root}
        while todo:
            x=todo.pop()
            for a,b in H:
                b=~b
                if x!=a and x!=b:continue
                y=b if x==a else a
                if y in vs:
                    todo.append(y);vs.remove(y);verts.add(y)
        comp.append(len(verts))
    return sorted(comp)
def one(n,m,kind):
    g=frame(n); D=n*n; j=np.arange(n)
    if kind=='id':U=np.eye(n)
    elif kind=='rec':U=np.exp(2j*np.pi*j[:,None]*j[None,:]/n)/np.sqrt(n)
    else:
        z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(z)[0]
    ck(close(g@g.conj().T,n*np.eye(n)),'tight')
    E=np.array([v[:,None]*v.conj()[None,:]/n for v in g.T]); Q=np.kron(U,U.conj())
    M=sum(np.kron(e,e.conj()) for e in E)
    ck(near(np.trace(M),1),'trace-one')
    ns=np.arange(13)
    O=[g.conj().T@np.linalg.matrix_power(U,t)@g for t in ns]
    P=[abs(o)**2/n for o in O]
    r=np.array([np.sum(abs(o)**4)/n**3 for o in O])
    k=np.array([sum(abs(np.diag(o))**2)/D for o in O])
    for t in ns:
        qt=np.linalg.matrix_power(Q,int(t))
        ck(near(r[t],n*np.trace(M@qt@M@qt.conj().T)),'fourth-positive-operator')
        ck(near(k[t],np.trace(M@qt)),'second-positive-operator')
        ck(near(r[t],np.sum(P[t]**2)/n),'Frobenius-normalization')
        ck(close(P[t].sum(axis=1),np.ones(D)) and close(P[t].sum(axis=0),np.ones(D)),'doubly-stochastic')
    for s in [3,5,8]:
        for h in (r,k):
            toa=h[np.abs(np.arange(s)[:,None]-np.arange(s)[None,:])]
            ck(np.linalg.eigvalsh(toa).min()>-1e-10,'Fourier-positive-definite')
    if kind=='rec':
        ck(near(k[4],1) and near(r[4],r[0]),'long-return-control')
    lists={}
    def words(h):
        if h not in lists:lists[h]=np.array(list(it.product(range(D),repeat=h)))
        return lists[h]
    def amp(J):
        J=sorted(J); h=len(J); W=words(h); v=np.ones(len(W),dtype=complex)
        gaps=[]
        for i in range(h):
            nxt=(i+1)%h; l=(J[nxt]-J[i])%m or m;gaps.append(l)
            v*=O[l][W[:,nxt],W[:,i]]/n
        tp=np.eye(D)
        for l in gaps:tp=P[l]@tp
        norm2=np.vdot(v,v).real
        ck(near(norm2,np.trace(tp)/n**h),'chronological-gap-kernel')
        if h>=2: ck(norm2<=n**(1-h)*np.mean(r[gaps])+2e-12,'two-gap-average')
        else: ck(near(norm2,k[m]),'singleton-return')
        return v
    A=amp(range(m));W=words(m);p=np.trace(np.linalg.matrix_power(U,m))
    ck(near(sum(A),p),'unmarked-trace'); outer=A[:,None]*A.conj()[None,:]
    if kind=='id':
        # Every singleton equal-label term is one, despite full signed contraction.
        eq=W[:,0,None]==W[None,:,0];ck(near(outer[eq].sum(),1),'identity-counterexample')
    for G in graphs(m):
        masks=[]
        for edge in G:
            perm=rng.permutation(D)
            b=np.zeros((D,D),dtype=bool)
            b[np.arange(D),perm]=True
            if (edge[0]+edge[1])%2:b[np.arange(D),(perm+1)%D]=True
            masks.append(b)
        directly=[b[W[:,i,None],W[None,:,j]] for (i,j),b in zip(G,masks)]
        fullfree=outer[~np.logical_or.reduce(directly)].sum()
        incl=0j; touched=set()
        for bits in range(1<<len(G)):
            selected=[i for i in range(len(G)) if bits>>i&1]
            H=[G[i] for i in selected]
            if not H:
                incl=abs(p)**2;continue
            val=outer[np.logical_and.reduce([directly[i] for i in selected])].sum()
            Jp=sorted(set(i for i,j in H));Jm=sorted(set(j for i,j in H))
            ap=amp(Jp);am=amp(Jm);wp=words(len(Jp));wm=words(len(Jm))
            kern=np.ones((len(ap),len(am)),dtype=bool)
            d=max(max(masks[i].sum(axis=0).max(),masks[i].sum(axis=1).max()) for i in selected)
            d=int(d)
            for i in selected:
                u,v=G[i];kern &= masks[i][wp[:,Jp.index(u),None],wm[None,:,Jm.index(v)]]
            ck(near(val,np.sum((ap[:,None]*am.conj()[None,:])*kern)),'all-shore-collapse-vs-brute')
            ck(kern.sum(axis=1).max()<=d**len(Jm) and kern.sum(axis=0).max()<=d**len(Jp),'temporal-overlap-schur-rows')
            ck(abs(val)<=n*(d/n)**((len(Jp)+len(Jm))/2)+2e-10,'all-temporal-topologies')
            if len(Jp)==len(H)==len(Jm):
                ck(abs(val)<=d**len(H)*np.linalg.norm(ap)*np.linalg.norm(am)+2e-10,'asynchronous-matching-operator')
            else:ck(max(subg_comps(H))>=3,'nonsimple-component')
            incl+=(-1)**len(H)*val
            touched.add(tuple(subg_comps(H)))
        ck(near(incl,fullfree),'complete-inclusion-exclusion')
        if len(G)>m:ck(any(any(x>=3 for x in comp) for comp in touched),'overlap-actually-tested')
    # Nonchronological permutation is essential when stages are not equispaced.
    subJ=range(m)
    if kind=='generic' and m>=3:
        shifted=A.reshape([D]*m).transpose(0,2,1).ravel()
        ck(np.max(np.abs(A-shifted))>1e-6,'wrong-permutation-negative')
for n in (2,3):
    for m in (2,3):
        for kind in ('generic','rec','id'):one(n,m,kind)
for m in range(3,13):
    for h in range(2,m+1):
        cs=Counter()
        for J in it.combinations(range(m),h):
            for i in range(h):cs[(J[(i+1)%h]-J[i])%m]+=1
        for ell in range(1,m):
            target=0 if m-ell-1<h-2 else m*math.comb(m-ell-1,h-2)
            ck(cs[ell]==target,'circular-gap-exact-count')
            ck(cs[ell]*(m-1)<=h*math.comb(m,h)*(h-1),'gap-probability-cap')
print(json.dumps({"status":"finite constituent checks, not asymptotic BGS","checks":dict(sorted(C.items())),"total":sum(C.values())},indent=2))

