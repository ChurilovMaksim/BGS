#!/usr/bin/env python3
"""Independent exact Gaussian-integer word enumeration/zeta and all K3,3 polymer topologies.
A finite guard for algebra; not an asymptotic computation on the native spectrum."""
import itertools as it
import json
import math
from collections import Counter
import numpy as np
from pathlib import Path
C=Counter()
def yes(a,key):
    if not bool(a): raise AssertionError(key)
    C[key]+=1
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return a[0],-a[1]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sc(a,t):return a[0]*t,a[1]*t
one=(1,0);zero=(0,0)
def dot(a,b):return tuple(map(sum,zip(*(mul(c,d) for c,d in zip(a,b)))))
def mm(a,b):return tuple(tuple(dot(row,col) for col in zip(*b)) for row in a)
def ident(n):return tuple(tuple(one if i==j else zero for j in range(n)) for i in range(n))
def tr(a):return tuple(map(sum,zip(*(row[i] for i,row in enumerate(a)))))
def mi(a):return tuple(tuple((int(complex(x).real),int(complex(x).imag)) for x in row) for row in a)
def basis(X):
    return [tuple((int(v.real),int(v.imag)) for v in x) for x in X]
def fixture(n,idcase):
    if n==2:
        # Exact Gaussian-integer projectors of a Weyl-Heisenberg fiducial of norm^2 15.
        x=basis([[1+2j,3-1j],[1+2j,-3+1j],[3-1j,1+2j],[3-1j,-1-2j]])
        U=mi([[3,-4],[4j,3j]]); den=5;g2=15
    else:
        # Union of THREE distinct orthogonal bases, all norm squared nine.
        H=np.array([[1,2,2],[2,1,-2],[-2,2,-1]])
        x=basis(np.concatenate([3*np.eye(3),H,H*np.array([1,1j,-1])]))
        U=mi(H*np.array([1,-1,1j]));den=3;g2=9
    if idcase:U=ident(n);den=1
    return x,U,den,g2
def outer(x):return tuple(tuple(mul(a,conj(b)) for b in x) for a in x)
def edges_activities(F,m=3):
    stars=Counter();V=set()
    for i,j in F:V|={i,m+j}
    while V:
        span={V.pop()}
        while True:
            new={v for i,j in F if i in span or m+j in span for v in (i,m+j)}
            if new<=span:break
            span|=new
        V.difference_update(span);stars[len(span)]+=1
    return tuple(sorted(stars.items()))
def weights(n,m,graphs,idcase=False):
    fr,U,D,g2=fixture(n,idcase);Q=n*n; V=[outer(v) for v in fr]; N0=n*g2
    for i in range(n):
        for j in range(n):yes(tuple(map(sum,zip(*(v[i][j] for v in V))))==((N0 if i==j else 0),0),'exact_tight_frame_entries')
    toM=[mm(v,U) for v in V]
    words=list(it.product(range(Q),repeat=m)); am=[]
    for w in words:
        a=ident(n)
        for k in w:a=mm(toM[k],a)
        am.append(tr(a))  # raw dense time-ordered matrices, no link-overlap formula
    U_pow=[ident(n)]
    for j in range(m):U_pow.append(mm(U,U_pow[-1]))
    yes(tuple(map(sum,zip(*am)))==sc(tr(U_pow[m]),N0**m),'exact_unmarked_trace_from_dense_words')
    cache={}
    def collapsed(J):
        if J in cache:return cache[J]
        K=len(J);gaps=[(J[(i+1)%K]-J[i])%m or m for i in range(K)]
        tensor=[]
        for w in it.product(range(Q),repeat=K):
            a=one
            for i,t in enumerate(gaps):
                p=fr[w[i]];q=fr[w[(i+1)%K]]
                up=[dot(r,p) for r in U_pow[t]]
                a=mul(a,dot([conj(v) for v in q],up))
            tensor.append(sc(a,N0**(m-K))) # same common denominator as brute
        cache[J]=tensor;return tensor
    for ix,G in enumerate(graphs):
        nm=len(G)
        # Each edge uses its own exact row/col-degree 1 or 2 relation.
        rel=[]
        for h,(i,j) in enumerate(G):
            aa=(1 if h%2==0 else Q-1);b=(h*(h+1)//2+ix)%Q
            ds=(0,) if (h+ix)%3 else (0,1)
            if idcase:aa,b,ds=1,0,(0,)
            rel.append([[((l-aa*k-b)%Q) in ds for l in range(Q)] for k in range(Q)])
        mx=1<<nm
        table=[zero]*mx
        # First record complete exact contact profile on EACH pair, no inclusion-exclusion.
        # Group all negative words by observable edge-label tuple for each positive one.
        for x,a in zip(words,am):
            for y,b in zip(words,am):
                mask=0
                for h,(i,j) in enumerate(G):
                    if rel[h][x[i]][y[j]]:mask|=1<<h
                table[mask]=add(table[mask],mul(a,conj(b)))
        z=table[:]
        for j in range(nm):
            for s in range(mx):
                if not(s>>j&1):z[s]=add(z[s],z[s|1<<j])
        d=max(sum(row) for f in rel for row in f)
        yes(z[0]==mul(sc(tr(U_pow[m]),N0**m),conj(sc(tr(U_pow[m]),N0**m))),'zeta_partition_full_energy')
        incl=zero
        for s in range(mx):
            incl=add(incl,sc(z[s],(-1)**s.bit_count()))
            if not s:continue
            H=[G[k] for k in range(nm) if s>>k&1]
            J=tuple(sorted({i for i,j in H}));L=tuple(sorted({j for i,j in H}))
            ap=collapsed(J);an=collapsed(L);wp=it.product(range(Q),repeat=len(J))
            wt=list(it.product(range(Q),repeat=len(L)))
            val=zero;rs=[];cs=[0]*len(wt);ids=[h for h in range(nm) if s>>h&1]
            trip=[(J.index(G[h][0]),L.index(G[h][1]),rel[h]) for h in ids]
            for x,a in zip(wp,ap):
                rc=0
                for j,(y,b) in enumerate(zip(wt,an)):
                    if all(f[x[u]][y[v]] for u,v,f in trip):
                        val=add(val,mul(a,conj(b)));rc+=1;cs[j]+=1
                rs.append(rc)
            yes(val==z[s],'exact_superset_zeta_vs_collapsed_asynchronous_gram')
            yes(max(rs)<=d**len(L) and max(cs)<=d**len(J),'exact_vertex_schur_rows')
            norm2=sum(t*t for t in val);raw=(N0*D)**(4*m)
            yes(norm2*n**(len(J)+len(L))<=raw*n*n*d**(len(J)+len(L)),'exact_squared_vertex_bound')
            yes(norm2<=d**(len(J)+len(L))*sum(a*a+b*b for a,b in ap)*sum(a*a+b*b for a,b in an),'exact_collapsed_two_side_schur')
            if len(J)==len(L)==1 and idcase:yes(val==((N0*D)**(2*m),0),'identity_singleton_obstruction')
            if val[1]:C['strictly_complex_signed_intersections']+=1
        yes(incl==table[0],'exact_boolean_recovery')
def graph_enum():
    universe=list(it.product(range(3),repeat=2))
    E=[tuple(universe[i] for i in range(9) if s>>i&1) for s in range(512)]
    profile=[edges_activities(e) for e in E]
    for g in range(512):
        F=E[g];deg=max([0]+[sum(a==i for a,b in F) for i in range(3)]+[sum(b==j for a,b in F) for j in range(3)])
        c=Counter();groups=Counter();s=g
        while s:
            prof=profile[s];groups[prof]+=1
            if len(prof)==1 and prof[0][1]==1:c[prof[0][0]]+=1
            s=(s-1)&g
        yes(c[2]==len(F),'all_K33_single_components')
        for d,k in c.items():
            # Square the walk-count inequality to keep 2^(d Delta/2) exact.
            yes(k*k<=(6*max(1,deg)**(2*d-2))**2*2**(d*deg),'all_K33_dfs_connected_bound')
        for prof,k in groups.items():
            lhs=k;rhs=1
            for s,h in prof:lhs*=math.factorial(h);rhs*=c[s]**h
            yes(lhs<=rhs,'all_K33_unordered_disjoint_vs_exponential')
        if any(len(x)>1 or sum(h for s,h in x)>1 for x in groups):C['graphs_with_nontrivial_disjointness']+=1
def fejer_spectrum():
    # Choose periodic unitaries with true revivals, no random asymptotic statement.
    for n in (3,5,7):
        rng=np.random.default_rng(568+n);q=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        per=2*n+3;v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v)
        frame=np.array([np.roll(v,k)*np.exp(2j*np.pi*j*np.arange(n)/n) for k,j in it.product(range(n),repeat=2)]).T
        rr=[];kk=[]
        for t in range(per):
            b=frame.conj().T@(q@np.diag(np.exp(2j*np.pi*np.arange(n)*t/per))@q.conj().T)@frame
            rr.append(np.sum(abs(b)**4)/n**3);kk.append(np.mean(abs(np.diag(b))**2))
        for v in (rr,kk):
            v=np.array(v);mass=np.fft.fft(v).real/per
            yes(np.min(mass)>-1e-10,'actual_periodic_spectral_nonnegative_DFT')
            for h in range(1,27):
                theta=2*np.pi*np.arange(per)/per
                ker=np.abs(np.sum(np.exp(1j*np.arange(2*h)[:,None]*theta),axis=0))**2/(2*h)
                en=float(mass@ker)
                for M in range(-4*per,4*per+1,3):
                    a=sum(v[t%per] for t in range(M,M+h))
                    yes(a<=2*en+1e-9,'arbitrary_start_fejer_integral_true_revivals')
    yes(C['strictly_complex_signed_intersections']>10,'genuinely_signed_values_exercised')
weights(2,4,[[(0,1),(0,3),(1,2),(2,0),(2,1),(3,3)],[(0,2),(1,3),(2,1),(3,0),(3,1)]])
weights(2,3,[[(0,2),(1,1),(2,0),(2,2)]],True)
weights(3,3,[[(0,2),(1,0),(2,1),(1,2)]])
graph_enum();fejer_spectrum()
print(json.dumps({'scope':'exact dense-matrix words, Boolean zeta, all 512 temporal K3,3 graphs, periodic spectra; not BGS asymptotics','counts':dict(sorted(C.items())),'total':sum(C.values())},sort_keys=True,indent=2))
