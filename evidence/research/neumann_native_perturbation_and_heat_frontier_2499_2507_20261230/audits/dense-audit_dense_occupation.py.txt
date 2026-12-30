#!/usr/bin/env python3
"""Independent finite audit: rational weighted forests and genuine complex-Gaussian quadrature."""
if not __debug__:raise RuntimeError('No optimized verifier mode.')
import itertools as it, math, json
from fractions import Fraction as F
from collections import Counter
import numpy as np
rng=np.random.default_rng(763984);count=Counter()
def ck(v,k):
    if not bool(v):raise AssertionError(k)
    count[k]+=1
def near(a,b,t=2e-9):return abs(a-b)<t*(1+max(abs(a),abs(b)))
def graphs():
    m=3;edges=list(it.product(range(m),repeat=2))
    E=[tuple(e for i,e in enumerate(edges) if mask>>i&1) for mask in range(1<<len(edges))]
    verts=[frozenset({i for i,j in es}|{~j for i,j in es}) for es in E]
    def conn(q):
        if not E[q]:return False
        s={next(iter(verts[q]))}
        for _ in range(6):s.update({k for i,j in E[q] if i in s or ~j in s for k in (i,~j)})
        return s==verts[q]
    good=list(map(conn,range(512)))
    for rep in range(9):
        w={e:F(int(rng.integers(0,20)),7+rep%4) for e in edges}
        wt=[math.prod(w[e] for e in el) for el in E]
        for S in set(verts[1:]):
            cs=[k for k in range(1,512) if good[k] and verts[k]==S]
            trees=[k for k in cs if len(E[k])==len(S)-1]
            C=sum(wt[k] for k in cs)
            WS=[e for e in edges if e[0] in S and ~e[1] in S]
            T=sum(wt[k]*math.prod(1+w[e] for e in WS if e not in E[k]) for k in trees)
            ck(C<=T,'rational_dense_connected_spanning_tree_majorant')
            if C<T:count['strict_multiple_tree_overcount']+=1
        D=max(max(sum(w[i,j] for j in range(3)) for i in range(3)),max(sum(w[i,j] for i in range(3)) for j in range(3)))
        for s in range(1,4):
            for J in it.combinations(range(3),s):
                a=sum(wt[k] for k in range(512) if set(i for i,j in E[k])==set(J) and len(E[k])==len(set(j for i,j in E[k]))==s)
                ck(a<=D**s,'weighted_matching_distinctness_after_row_bound')
def gauss():
    n=2;q=4;g=np.array([1+.1j,-.2+.65j]);g/=np.linalg.norm(g);j=np.arange(n)
    V=np.array([np.roll(g,a)*np.exp(2j*np.pi*j*b/n) for a,b in it.product(range(n),repeat=2)])
    E=V[:,:,None]*V.conj()[:,None,:]/2;U=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    h,ww=np.polynomial.hermite.hermgauss(4);ww/=np.sqrt(np.pi)
    grid=np.array(list(it.product(range(4),repeat=8)));X=h[grid[:,::2]]+1j*h[grid[:,1::2]];W=np.prod(ww[grid],axis=1)
    greal=np.array(list(it.product(range(4),repeat=4)));xr=np.sqrt(2)*h[greal];wr=np.prod(ww[greal],axis=1)
    for lam in (.005,.016):
        s=np.sqrt(lam/n)
        H=np.einsum('rk,kab->rab',np.exp(s*X),E)@U
        Hr=np.einsum('rk,kab->rab',np.exp(s*xr),E)@U
        Hu=np.broadcast_to(np.eye(2),(len(X),2,2));Hru=np.broadcast_to(np.eye(2),(len(xr),2,2))
        for m in (1,2,3,4):
            Hu=H@Hu;Hru=Hr@Hru;pc=np.trace(Hu,axis1=-2,axis2=-1);pr=np.trace(Hru,axis1=-2,axis2=-1)
            p=np.trace(np.linalg.matrix_power(U,m))
            words=np.array(list(it.product(range(q),repeat=m)));A=[]
            for w in words:
                a=np.eye(n)
                for k in w:a=E[k]@U@a
                A.append(np.trace(a))
            a=np.array(A);counts=np.eye(q)[words].sum(1)
            z=np.sum(a[:,None]*a.conj()[None,:]*np.exp(s*s*(counts@counts.T)))
            ck(near(np.dot(W,pc),p,1.3e-7),'circular_quadrature_unbiased_mean')
            ck(near(np.dot(W,abs(pc)**2),z,2e-7),'circular_quadrature_dense_all_date_second')
            ck(near(np.dot(W,abs(pc-p)**2),z-abs(p)**2,2e-7),'static_all_clock_quadrature_variance')
            ck(abs(np.dot(wr,pr)-p)>1e-6,'real_Gaussian_wrong_self_contractions')
graphs();gauss()
print(json.dumps({'scope':'exact rational graph sums and finite Gaussian-quadrature operator controls only','checks':dict(sorted(count.items())),'total':sum(count.values())},sort_keys=True,indent=2))
