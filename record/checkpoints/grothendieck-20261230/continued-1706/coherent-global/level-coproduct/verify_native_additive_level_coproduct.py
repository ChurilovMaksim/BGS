#!/usr/bin/env python3
"""Exact finite weighted grid/Weyl algebra and finite numerical full coproduct; no native limit inference."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools as it
import math
import json
import random
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
def req(b,tag):
    if not b:raise RuntimeError(str(tag))
def plan(ns):
    r=len(ns)
    A=[[1]+[0]*(r-1)for _ in ns]
    for k in range(1,r):
        S=sum(ns[:k]);g=math.gcd(S,ns[k])
        for i in range(k):A[i][k]=ns[k]//g
        A[k][k]=-S//g
    D=[sum(ns[i]*A[i][a]**2 for i in range(r))for a in range(r)]
    req(all(sum(ns[i]*A[i][a]*A[i][b]for i in range(r))==int(a==b)*D[a]
            for a in range(r)for b in range(r)),"weighted orthogonality")
    d2=Q(math.prod(D),math.prod(ns));req(d2.denominator==1,"delta square integer")
    det=math.isqrt(int(d2));req(det*det==d2,"delta exact")
    req(D[0]==sum(ns) and all(t%2==0 for t in D[1:]),"target parity")
    return A,D,det
def gridmap(ns,A,D):
    r=len(ns)
    vals={}
    for kk in it.product(*(range(d)for d in D)):
        x=[sum(Q(ns[i]*A[i][a]*kk[a],D[a])for a in range(r))for i in range(r)]
        vals[kk]=tuple(int(v)%n for v,n in zip(x,ns)) if all(v.denominator==1 for v in x) else None
    return vals
def apply_tensor(mats,vec):
    n=[m.shape[1]for m in mats];A=vec.reshape(n)
    for i,M in enumerate(mats):
        A=np.moveaxis(np.tensordot(M,A,axes=(1,i)),0,i)
    return A.reshape(-1)
def bare(n):
    x=np.arange(n)[:,None]/n;y=np.arange(n)[None,:]/n
    S=np.zeros((n,n),complex)
    for l in range(4):
        q=y+l
        F0=-(3*x*x-2*x*q+3*q*q)/8
        S+=np.exp(2j*np.pi*n*F0)
    return np.exp(1j*np.pi/4)*S/(2*np.sqrt(n))
def weyl(n,k,l):
    j=np.arange(n)
    return sparse.csr_matrix((np.exp(2j*np.pi*k*(j+l/2)/n),(j,(j+l)%n)),shape=(n,n))
def tensor_weyl(D,ks,ls):
    v=sparse.csr_matrix([[1.]])
    for n,k,l in zip(D,ks,ls):
        v=sparse.kron(v,weyl(n,k,l),format='csr')
    return v
def ordinary_symbol_exact():
    rr={0:Q(1),1:Q(1,2),-1:Q(1,2),6:Q(-1,4),-6:Q(-1,4),
        8:Q(-1,4),-8:Q(-1,4),7:Q(-1,2),-7:Q(-1,2)}
    get=lambda k:rr.get(k,Q(0))
    co={}
    for k in range(-9,10):
        co[k,0]=(Q(int(abs(k)==7),2)+get(k)/10-Q(int(k==0),10),-(get(k-1)-get(k+1))/200)
        if k in rr:
            sg=-1 if k%2 else 1
            co[k,1]=(sg*rr[k]*Q(-3,1000),sg*rr[k]*Q(-4,1000))
            co[k,-1]=(sg*rr[k]*Q(-3,1000),sg*rr[k]*Q(4,1000))
    return {d:complex(a,b) for d,(a,b) in co.items() if a or b}
def J_sparse(ns,D,delta,mapping):
    rows=[];cols=[]
    for k,x in mapping.items():
        if x is not None:
            rows.append(np.ravel_multi_index(k,D));cols.append(np.ravel_multi_index(x,ns))
    return sparse.csr_matrix((np.ones(len(rows))/np.sqrt(delta),(rows,cols)),shape=(math.prod(D),math.prod(ns)))
def run():
    rng=random.Random(310491);plans=0;parity=0;phase=0;grids=0
    for r in range(2,7):
        for _ in range(300):
            ns=[2*rng.randrange(1,201)+1 for i in range(r)]
            A,D,delta=plan(ns)
            for i in range(r):
                for j in range(r):
                    req(sum(Q(A[i][a]*A[j][a],D[a])for a in range(r))==Q(int(i==j),ns[i]),"exact inverse metric")
            v=[rng.randrange(-5,6)for _ in range(r)];w=[rng.randrange(-5,6)for _ in range(r)]
            av=[sum(A[i][a]*v[a]for a in range(r))for i in range(r)]
            aw=[sum(A[i][a]*w[a]for a in range(r))for i in range(r)]
            req(sum(ns[i]*av[i]*aw[i]for i in range(r))==sum(D[a]*v[a]*w[a]for a in range(r)),"parity deck equality")
            parity+=1;plans+=1
    small=[[1,1],[1,3],[3,3],[3,5],[1,1,1],[1,1,3],[3,3,3],[1,1,1,1]]
    nums=[]
    co=ordinary_symbol_exact()
    rco=np.random.default_rng(31241)
    for ns in small:
        r=len(ns);A,D,delta=plan(ns);maps=gridmap(ns,A,D)
        counts={}
        for x in maps.values():
            if x is not None:counts[x]=counts.get(x,0)+1
        req(len(counts)==math.prod(ns)and set(counts.values())=={delta},"isometry exact preimage count");grids+=1
        for kk,x in maps.items():
            for i in range(r):
                for k,l in ((1,0),(0,1),(3,-2),(-2,3),(5,5)):
                    yy=tuple((kk[a]+A[i][a]*l)%D[a]for a in range(r))
                    xx=maps[yy]
                    if x is None:req(xx is None,"invalid preservation")
                    else:
                        want=list(x);want[i]=(want[i]+l)%ns[i]
                        req(xx==tuple(want),"valid grid shift")
                        target=sum(Q(k*A[i][a]*(2*kk[a]+A[i][a]*l),2*D[a])for a in range(r))
                        source=Q(k*(2*x[i]+l),2*ns[i])
                        req((target-source).denominator==1,"exact ordinary-half Weyl phase")
                    phase+=1
        J=J_sparse(ns,D,delta,maps)
        req(np.linalg.norm((J.conj().T@J).toarray()-np.eye(math.prod(ns)))<1e-12,"numeric isometry")
        bs=[bare(n)for n in ns];bt=[bare(n)for n in D]
        for n,b in zip(ns,bs):
            inv8=pow(8,-1,n) if n>1 else 0
            j=np.arange(n);x=j[:,None];y=j[None,:]
            raw=np.exp(-2j*np.pi*((inv8*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
            req(np.max(abs(b-np.exp(2j*np.pi*(1-3*n)/8)*raw))<1e-11,"actual odd scalar")
        for b in bs+bt:req(np.linalg.norm(b@b.conj().T-np.eye(len(b)))<1e-10,"ordinary comb bare unitarity")
        x=rco.normal(size=math.prod(ns))+1j*rco.normal(size=math.prod(ns));x/=np.linalg.norm(x)
        be=np.linalg.norm(apply_tensor(bt,J@x)-J@apply_tensor(bs,x))
        req(be<1e-10,("bare isogeny",ns,be))
        H=sparse.csr_matrix((math.prod(D),math.prod(D)),dtype=complex)
        Hs=sparse.csr_matrix((math.prod(ns),math.prod(ns)),dtype=complex)
        Hc=sparse.csr_matrix(H.shape,dtype=complex)
        for (k,l),c in co.items():
            Hc+=sum(ns)*c*tensor_weyl(D,[k]+[0]*(r-1),[l]+[0]*(r-1))
            for i in range(r):
                H+=ns[i]*c*tensor_weyl(D,[k*A[i][a]for a in range(r)],[l*A[i][a]for a in range(r)])
                ks=[0]*r;ls=[0]*r;ks[i]=k;ls[i]=l
                Hs+=ns[i]*c*tensor_weyl(ns,ks,ls)
        he=np.linalg.norm((H@J-J@Hs).toarray())
        req(he<1e-10,("generator covariance",ns,he))
        # Full nonliteral stronger kick stress via sparse exponential; actual tau fixed analytically.
        tau=.017
        ae=np.linalg.norm(expm_multiply(1j*tau*H,apply_tensor(bt,J@x))-
                          J@expm_multiply(1j*tau*Hs,apply_tensor(bs,x)))
        req(ae<1e-9,("full nonliteral stress",ns,ae))
        # Interaction norm identity at levels with no alias tested separately if possible.
        nums.append({"source":ns,"target":D,"delta":delta,"bare_error":float(be),"generator_error":float(he),"NONLITERAL_kick_error":float(ae)})
    # Exact interaction labeling and no-alias formula for large comparable levels.
    count_interact=0
    for ns in ([41,43],[41,41,41],[41,43,47],[51,55,61,67]):
        A,D,delta=plan(ns); r=len(ns)
        for d in co:
            if d==(0,0):continue
            R=[tuple((A[i][a]*d[0]%D[a],A[i][a]*d[1]%D[a])for a in range(1,r))for i in range(r)]
            req(len(set(R))==r and all(any(x or y for x,y in row)for row in R),"interaction orthogonality labels")
            count_interact+=1
    print(json.dumps({"weighted_exact_plans":plans,"exact_parity":parity,"exact_grid_counts":grids,
                      "exact_covariance_phase_or_invalid":phase,"finite_bare_and_nonnative_kick":nums,
                      "interaction_exact_noalias":count_interact},sort_keys=True))
if __name__=="__main__":run()
