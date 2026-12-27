#!/usr/bin/env python3
"""Independent actual finite Weyl Taylor-cut tests for arbitrary relative
gauge. Tiny toy symbols / radii with exact same no-alias inequality, NOT a
claim that numerical literal tau=1e-80 production cutoff was simulated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict, Counter
import itertools, math
import numpy as np
rng=np.random.default_rng(4131170)
T=np.array([[3,2],[4,3]],dtype=int); R=T.T
terms={(1,0):.3+0.07j,(-1,0):.3-0.07j,(0,1):.16-.09j,(0,-1):.16+.09j}
beta=.35; sN=2
def mod(v,N):return tuple(int(x)%N for x in v)
def raw(d,N):
    """Polynomial kick commutator after bare Weyl transport; retain raw sum."""
    td=tuple(T@np.array(d))
    cur={(0,0):1+0j}; result=dict(cur)
    for k in range(1,sN+1):
        nxt=defaultdict(complex)
        for u,w in cur.items():
            a,b=td[0]+u[0],td[1]+u[1]
            for (p,q),g in terms.items():
                # Standard modular-half convention (ordinary scalar Weyl
                # changes do not affect base phase covariance).
                det=(p*b-q*a)*pow(2,-1,N)%N
                ph=np.exp(2j*np.pi*det/N)
                nxt[u[0]+p,u[1]+q]+=w*g*(ph-ph.conjugate())*1j*beta/k
        cur=nxt
        for u,w in cur.items():result[u]=result.get(u,0)+w
    return td,result
def cut_column(d,s,N):
    td,E=raw(d,N);out=defaultdict(complex)
    for u,w in E.items():
        out[mod((td[0]+u[0],td[1]+u[1]),N)]+=w*np.exp(2j*np.pi*np.dot(u,s))
    return out
def local(center,D,N):
    center=np.array(center);v=[center+np.array(q) for q in itertools.product(range(-D,D+1),repeat=2)]
    v=[x for x in v if rng.integers(3)!=0]
    if not v:v=[center]
    return np.array(v)
err=0;bad=0;checks=0
N=101;D=1;assert 2*sN+16*D<N
for hcase in range(80):
    m=int(rng.integers(1,9));z=rng.random(2)
    ss=[z.copy()]
    for _ in range(m-1):ss.insert(0,R@ss[0]%1)
    centers=[rng.integers(-N,N,size=2)]
    for _ in range(m):centers.append((T@centers[-1]+rng.integers(-1,2,size=2))%N+N*rng.integers(-2,3,size=2))
    if hcase%11==0:centers[-1]+=np.array([N//3,0])
    E=[local(c,D,N) for c in centers]
    M=np.eye(len(E[0]),dtype=complex);M0=M.copy();theta=1+0j
    for j in range(m):
        A=np.zeros((len(E[j+1]),len(E[j])),complex);B=A.copy();res=set()
        for u,d in enumerate(E[j]):
            td,raws=raw(mod(d,N),N)
            co=cut_column(mod(d,N),ss[j],N)
            co0=cut_column(mod(d,N),np.zeros(2),N)
            for v,dp in enumerate(E[j+1]):
                A[v,u]=co.get(mod(dp,N),0);B[v,u]=co0.get(mod(dp,N),0)
                hit=[w for w in raws if mod(np.array(td)+np.array(w)-dp,N)==(0,0)]
                if hit:
                    assert len(hit)==1
                    residue=(np.array(hit[0])-dp+T@d)
                    assert np.all(residue%N==0)
                    res.add(tuple(residue//N));checks+=1
        if not res:
            assert np.linalg.norm(A)+np.linalg.norm(B)<1e-10
            bad+=1
        else:
            assert len(res)==1;q=np.array(next(iter(res)))
            th=np.exp(2j*np.pi*np.dot(N*q,ss[j]));theta*=th
            a=np.exp(2j*np.pi*(E[j+1]@ss[j]))
            b=np.exp(-2j*np.pi*(E[j]@(R@ss[j])))
            err=max(err,np.linalg.norm(A-th*a[:,None]*B*b[None,:]))
        M=A@M;M0=B@M0
    a=np.exp(2j*np.pi*(E[-1]@ss[-1]))
    b=np.exp(-2j*np.pi*(E[0]@(R@ss[0])))
    err=max(err,np.linalg.norm(M-theta*a[:,None]*M0*b[None,:]))
    if min(M.shape)>0:
        assert np.linalg.norm(np.linalg.svd(M,compute_uv=False)-np.linalg.svd(M0,compute_uv=False))<1e-10
assert err<2e-10
print("Arbitrary masks including seam lifts:",checks,"feasible endpoints",bad,"zero edges",err)

# Closed half-character trace, exact q-parity grouping in actual cut words.
N=23;assert 2*sN+16*D<N;half=np.array([.5,0.])
V=list(itertools.product(range(N),repeat=2))
lift=lambda v: np.array(v,dtype=int) # uniform 2x2 partition lifts inside ordinary integer square
raw_cache={z:raw(z,N) for z in V}
edges={}
for z,(td,raws) in raw_cache.items():
    out=[]
    for u,w in raws.items():
        dp=mod(np.array(td)+np.array(u),N)
        q=(np.array(u)-lift(dp)+T@lift(z))//N
        assert np.all((np.array(u)-lift(dp)+T@lift(z))%N==0)
        out.append((dp,int(q[0])%2,w))
    edges[z]=out
half_cache={z:cut_column(z,half,N) for z in V}
for m in (1,2,3,4):
    C0=0j;C1=0j;signed=np.zeros(2,complex);parities=Counter()
    for d in V:
        layer={(d,0):1+0j}
        direct={d:1+0j}
        for j in range(m):
            nxt=defaultdict(complex);direct_nxt=defaultdict(complex)
            for (z,k),a in layer.items():
                for dp,q,w in edges[z]:
                    nxt[dp,(k+q)%2]+=a*w
            for z,a in direct.items():
                for dp,w in half_cache[z].items():direct_nxt[dp]+=a*w
            layer=nxt;direct=direct_nxt
        for k in (0,1):
            signed[k]+=layer.get((d,k),0);parities[k]+=int((d,k) in layer)
        C1+=direct.get(d,0)
    C0=sum(signed)
    assert abs(C1-C0+2*signed[1])<2e-9
    print("Closed half-cut trace m",m,"signed parity residual",abs(C1-C0+2*signed[1]),"return parity classes",dict(parities))
print("All arbitrary-mask gauge controls passed.")
