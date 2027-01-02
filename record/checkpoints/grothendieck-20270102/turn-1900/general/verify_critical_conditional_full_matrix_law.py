import itertools, json, math
import numpy as np


def partitions(n):
    def go(x):
        if len(x)==n:
            yield tuple(x); return
        for v in range(max(x)+2 if x else 1): yield from go(x+[v])
    return list(go([]))


def canon(p):
    d={}; return tuple(d.setdefault(v,len(d)) for v in p)


def conn(r,edges,v):
    reached={v}
    for _ in range(r):
        for a,b in edges:
            if a in reached or b in reached: reached.update((a,b))
    return reached


def graph(p, coeff, phase, N):
    r=max(p)+1; out=0j
    for coords in itertools.product(range(N), repeat=r-1):
        n=(0,)+coords; prod=1+0j
        for i,c in enumerate(coeff):
            v=(n[p[i+1]]-n[p[i]])%N
            prod*=c[v]*(phase[v] if i!=len(coeff)//2 else 1)
        out+=prod
    return out


def full_graph(p, coeff, phases, N):
    r=max(p)+1;out=0j
    for coords in itertools.product(range(N), repeat=r-1):
        n=(0,)+coords;prod=1+0j
        for i,c in enumerate(coeff):
            v=(n[p[i+1]]-n[p[i]])%N
            prod*=c[v]*phases[i][v]
        out+=prod
    return out


def run():
    pc={n:partitions(n) for n in range(1,9)}
    num=bridge=nonbridge=0
    for p in range(7):
        for q in range(7-p):
            these=pc[p+q+2];bc=0
            for v in these:
                r=max(v)+1;edges=[(v[i],v[i+1]) for i in range(len(v)-1) if i!=p]
                connected=v[p+1] in conn(r,edges,v[p]);shared=bool(set(v[:p+1])&set(v[p+1:]))
                assert connected==shared
                num+=1
                if connected:nonbridge+=1
                else:bridge+=1;bc+=1
            assert bc==len(pc[p+1])*len(pc[q+1])
    rng=np.random.default_rng(20270102);err=0;count=0
    for p,q in itertools.product(range(3),repeat=2):
        N=5;phase=np.exp(-2j*np.pi*np.arange(N)/N);one=np.ones(N)
        left=[rng.normal(size=N)+1j*rng.normal(size=N) for _ in range(p)]
        right=[rng.normal(size=N)+1j*rng.normal(size=N) for _ in range(q)]
        gamma=rng.normal(size=N)+1j*rng.normal(size=N)
        for v in pc[p+q+2]:
            if set(v[:p+1])&set(v[p+1:]): continue
            direct=full_graph(v,left+[gamma]+right,[phase]*p+[one]+[phase]*q,N)
            factor=full_graph(canon(v[:p+1]),left,[phase]*p,N)*np.sum(gamma)*full_graph(canon(v[p+1:]),right,[phase]*q,N)
            e=abs(direct-factor)/(1+abs(direct)+abs(factor));err=max(err,e);count+=1
            assert e<1e-10
    order=0;maxorder=0.
    for n in (3,7,17,31):
        for _ in range(40):
            Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));L=Z@Z.conj().T/n
            ev,U=np.linalg.eigh(L);f=np.sin(ev);p=ev-ev*ev/2
            C=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));M=C@C.conj().T/n
            K=U@np.diag(f-p)@U.conj().T;J=U@np.diag(abs(f-p))@U.conj().T
            lhs=float(np.sum(abs(np.linalg.eigvalsh(C.conj().T@K@C/n))))
            rhs=float(np.trace(M@J).real)
            maxorder=max(maxorder,lhs-rhs);assert lhs<=rhs+1e-9;order+=1
    return {'partition_bridge_classification':num,'bridge':bridge,'nonbridge':nonbridge,'exact_finite_cyclic_bridge_factorization':count,'bridge_relative_error':err,'positive_compressed_functional_error_controls':order,'max_order_excess':maxorder}
print(json.dumps(run(),sort_keys=True))
