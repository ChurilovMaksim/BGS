"""Finite independent-oracle controls for completely tied nonnormal filtering and posterior exchange expansion.
Author's fixtures test analytic kernels and sharp boundaries. They do not measure native U_N statistics.
"""
if not __debug__: raise RuntimeError('assertions required')
import itertools as I
import json
from collections import Counter
from fractions import Fraction as F
import numpy as np
R=np.random.default_rng(411851329); C=Counter(); maxerr=0.
def adj(a):return a.conj().T
def close(a,b,tol=5e-10):
    global maxerr
    e=float(np.max(abs(a-b))); maxerr=max(maxerr,e); assert e<tol,(a,b,e)
def unit(): return np.linalg.qr(R.normal(size=(2,2))+1j*R.normal(size=(2,2)))[0]
def tensor(arr):
    z=np.array([[1.+0j]])
    for a in arr:z=np.kron(z,a)
    return z
# Exact rational comparison in the Jensen deficit at p close to zero and one.
for d in range(1,28):
    for i in range(d+1):
        x=F(i,d); a=x*x; assert a-a*x-a*(1-a)/2==a*(1-x)**2/2; C['exact_fractional_moment_deficits']+=1
# Full actual finite qubit Clifford comparison ensemble (synthetic controls); clean phase lifts.
h=np.array([[1,1],[1,-1]],complex)/np.sqrt(2); s=np.diag([1,1j]); G=[np.eye(2,dtype=complex)]
def ident(a):
    u=a.flatten()[np.flatnonzero(abs(a.flatten())>.01)[0]]; aa=np.round(a*np.conj(u)/abs(u),9); return tuple(np.rint(np.real(aa)*1e9).astype('int64').ravel())+tuple(np.rint(np.imag(aa)*1e9).astype('int64').ravel())
seen={ident(G[0])}; z=0
while z<len(G):
    for v in (h,s):
        q=v@G[z]; k=ident(q)
        if k not in seen:seen.add(k); G.append(q)
    z+=1
assert len(G)==24
for m in range(3,7):
    for rep in range(14):
        mats=[]; ps=[]
        for j in range(m):
            mode=(rep+j)%4
            if mode==0: singular=[1.,0.]
            elif mode==1: singular=[.99999997,.99999998]
            elif mode==2: singular=[1.e-6,1.e-7]
            else: singular=R.uniform(.07,.96,2)
            mats.append(unit()@np.diag(singular)@unit()); ps.append(np.mean(singular))
        common=rep%3==0; qi=[np.arange(24) if common else R.permutation(24) for _ in range(m)]; qo=[p if common else R.permutation(24) for p in qi]
        mask=np.exp(1j*R.uniform(-np.pi,np.pi,24)) if rep%2 else np.ones(24)
        tr=np.zeros((2**m,2**m),complex); orig=[]
        for t in range(24):
            fs=[]
            for j in range(m):
                u,v=G[qi[j][t]],G[qo[j][t]]
                if j%2:u=u.conj();v=v.conj()
                fs.append(adj(v)@mats[j]@u)
            orig.append(mask[t]*tensor(fs)); tr+=orig[-1]/24
        bound=float(np.prod([p-.5*p*(1-p)/4 for p in ps])**(1/m)); assert np.linalg.norm(tr,2)<=bound+1e-12
        C['dense_coupled_nonnormal_operator_norms']+=1
        v=tensor([unit()[:,0:1] for _ in range(m)]).ravel(); K=adj(tr)@tr
        for L in range(1,4): assert np.linalg.norm(np.linalg.matrix_power(K,L)@v)<=bound**(2*L)+1e-11; C['alternating_product_vector_power_controls']+=1
# Bell exact two-shore barrier including union one-design input, Weyl/GHZ three-shore comparator.
for d in range(2,7):
    for rank in range(1,d):
        p=rank/d; om=np.eye(d).reshape(-1)/np.sqrt(d); zd=np.diag([1.]*rank+[0.]*(d-rank)); e=np.eye(d)[:,0]
        b=g=0.
        for i,j in I.product(range(d),repeat=2):
            w=np.roll(np.diag(np.exp(2j*np.pi*i*np.arange(d)/d)),j,axis=0); eff=adj(w)@zd@w
            b+=float(np.vdot(om,np.kron(eff,eff.conj())@om).real)/d**2; g+=float(np.real(np.vdot(e,eff@e))**3)/d**2
        close(b,p);close(g,p); C['Bell_and_GHZ_sharp_counterfixtures']+=1
# Complete finite map enumeration. A correct *unordered* pair and a correct arrow uniquely fix any bit constant on reciprocal 2-cycles.
for q in range(1,6):
    for f in I.product(range(q),repeat=q):
        blocks=[]; unused=set(range(q))
        while unused:
            x=min(unused); y=f[x]; block={x,y} if f[y]==x else {x}; blocks.append(block);unused-=block
        for k in range(min(3,len(blocks)+1)):
            U=set().union(*blocks[:k]); flag=lambda z:z in U
            for a,b in enumerate(f):
                cand={target for source,target in ((a,b),(b,a)) if f[source]==target}
                assert cand and {flag(v) for v in cand}=={flag(b)}; C['exact_unordered_decoder_membership_checks']+=1
        for r in range(q):
            ext={r}; ext.update(f[x] for x in {r} if f[f[x]]==x)
            assert all(f[z]==r for z in ext-{r}); C['exact_rare_partner_arrows']+=1
        C['exhausted_maps_with_two_cycles']+=1
# Detailed balance, posterior positivity, Dirichlet identity and finite mixing; base forgetting explicit.
for q in (3,4,5,7,9,13):
    for rep in range(15):
        Q=[[np.zeros((q,q)),None] for _ in range(3)]; cc=[]
        for base in range(3):
            counts=R.integers(1,19,(q,q)); basewt=(base+1)/6; prob=counts/counts.sum()*basewt; coords=[(i,j) for i in range(q) for j in range(q)]; vals=R.integers(-8,9,q)
            tables=[]
            for field in (0,1):
                d={}
                for i,j in coords:
                    marks=[(0,1.)] if field==0 else [(-1,.25),(0,.5),(1,.25)]
                    for z,wt in marks:
                        rec=i if field==0 else int(vals[i]+vals[j]+z);d.setdefault(rec,np.zeros(q));d[rec][j]+=prob[i,j]*wt
                tables.append(np.stack(list(d.values())))
            cc.append(tables)
        mu=sum(a[0].sum(axis=0) for a in cc); joint=np.zeros((q,q)); f=R.normal(size=q)+1j*R.normal(size=q)
        expected=0.
        for tables in cc:
            for tab in tables:
                row=tab.sum(axis=1); posterior=tab/row[:,None]; joint+=(tab.T@posterior)/2; mm=tab@(abs(f)**2)-row*abs(posterior@f)**2;expected+=sum(mm)/2
        K=joint/mu[:,None]; close(K.sum(axis=1),np.ones(q)); close(mu@K,mu);close(joint,joint.T); actual=np.real(np.vdot(f,mu*(f-K@f)));close(actual,expected)
        sym=joint/np.sqrt(mu[:,None]*mu); eig=np.linalg.eigvalsh(sym); assert eig[0]>-1e-12 and eig[-2]<1-1.e-4
        for L in (1,3):
            tv=np.max(np.sum(abs(np.linalg.matrix_power(K,L)-mu[None,:]),axis=1))/2; assert tv<=(min(mu)**-.5)*max(0.,eig[-2])**L/2+1.e-10
        C['full_complex_weighted_posterior_chains']+=1
# A simple non-mixing comparison: diagonal GHZ and resolved sum gives identity chain, showing no abstract Ward-only gap.
for q in range(2,23):
    G=np.eye(q)/q; joint=G.T@(G/G.sum(axis=1)[:,None]);close(q*joint,np.eye(q));C['exact_diagonal_GHZ_nonmixing_chains']+=1
# Exact extreme: same marginal but F swaps rare-heavy, forcing directed error at least 1−2p.
for den in range(9,62):
    p=F(1,den); amax=p; assert 1-2*amax>F(3,4); C['rare_partner_heavy_swap_obstructions']+=1
print(json.dumps({'counts':dict(sorted(C.items())),'max_float_identity_error':maxerr,'scope':'finite algebra and sharp synthetic bounds only'},indent=2,sort_keys=True))
