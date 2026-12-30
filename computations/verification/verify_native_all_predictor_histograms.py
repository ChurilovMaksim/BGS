#!/usr/bin/env python3
"""No project imports. Exact signed path matrices/open endpoints/Mobius and an abstract sharpness model."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise SystemExit("REFUSED: assertions disabled")
from collections import defaultdict, Counter
from itertools import product,combinations
from math import comb,exp,prod,log,ceil
import json
import numpy as np
rng=np.random.default_rng(4130)
def zeros(d):return [0]*(d*d)
def add(a,b,sg=1):return [x+sg*y for x,y in zip(a,b)]
def filt(c,h):return tuple(n if n>=v else 0 for n,v in zip(c,h))
def matrices(d,m,case):
    A=((3,4),(-4,3)) if d==2 else ((7,-4,-4),(-4,1,-8),(-4,-8,1))
    den=5 if d==2 else 9
    U=[]; hits=[]
    for j in range(m):
        U.append(tuple(tuple(A[(u+j+case)%d][(v+case+j//2)%d]*(-1 if (u+case+j)%3==0 else 1)*(-1 if (2*v+j)%3==0 else 1) for v in range(d)) for u in range(d)))
        assert np.array_equal(np.array(U[-1])@np.array(U[-1]).T,np.eye(d,dtype=int)*den**2)
        hits.append({(u,v):tuple(int((u-v-j-case)%d==z) for z in range(d))+(int((u+v+case)%d==j%d),int((u-v)%d==0 and j%2==0)) for u,v in product(range(d),repeat=2)})
    return U,hits,den
def rawpaths(d,m,U,T,h):
    ans=defaultdict(lambda:zeros(d)); cnt=0
    for x in product(range(d),repeat=m+1):
        nums=[0]*len(h); val=1
        for j,(v,u) in enumerate(zip(x,x[1:])):
            val*=U[j][u][v]
            for i,b in enumerate(T[j][u,v]):nums[i]+=b
        ans[filt(nums,h)][x[-1]*d+x[0]]+=val;cnt+=1
    return dict(ans),cnt
def matrixpoly(d,U,T,K):
    zero=(0,)*K;pol={zero:[int(i//d==i%d) for i in range(d*d)]}
    for V,st in zip(U,T):
        nxt=defaultdict(lambda:zeros(d))
        for c,A in pol.items():
            for v,u in product(range(d),repeat=2):
                k=tuple(a+b for a,b in zip(c,st[u,v]));dest=nxt[k];vlu=V[u][v]
                for i in range(d):dest[u*d+i]+=vlu*A[v*d+i]
        pol=dict(nxt)
    return pol
def test():
    r=Counter()
    for d,mm in ((2,(4,6,8)),(3,(3,4,6))):
        for m,case in product(mm,range(3)):
            K=d+2;U,G,D=matrices(d,m,case);h=tuple(1+(2*i+case)%max(2,m-1) for i in range(K))
            raw,n=rawpaths(d,m,U,G,h);r['literal_open_paths']+=n
            pol=matrixpoly(d,U,G,K);summed=defaultdict(lambda:zeros(d))
            for c,M in pol.items():
                a=filt(c,h);summed[a]=add(summed[a],M)
            assert {k:v for k,v in raw.items() if any(v)}=={k:v for k,v in summed.items() if any(v)}
            for rec,mat in raw.items():
                active=[i for i in range(K) if rec[i]];inactive=[i for i in range(K) if not rec[i]]
                got=zeros(d)
                for k in range(len(inactive)+1):
                    for J in combinations(inactive,k):
                        block=zeros(d)
                        for c,M in pol.items():
                            if all(c[i]==rec[i] for i in active) and all(c[j]>=h[j] for j in J):block=add(block,M)
                        got=add(got,block,(-1)**k);r['intersection_exact_open_matrix_coefficients']+=1
                assert got==mat;r['once_counted_censored_open_records']+=1
            A=sum(np.array(M,dtype=np.int64) for M in pol.values()).reshape(d,d)
            B=np.eye(d,dtype=np.int64)
            for V in U:B=np.array(V)@B
            assert np.array_equal(A,B)
            # Complex overlap tests: arbitrary selected subsets, any dated masks.
            for Jmask in range(1,1<<K):
                J=[i for i in range(K) if Jmask>>i&1]; R=1.27
                zz={i:R*np.exp(1j*rng.random()*6.28) for i in J};Bmax=max(sum(x) for graph in G for x in graph.values())
                ans=np.eye(d,dtype=complex);envelop=1.
                for V,gr in zip(U,G):
                    A=np.array(V,complex)/D
                    marked=np.asarray([[A[u,v]*prod(zz[i] for i in J if gr[u,v][i]) for v in range(d)] for u in range(d)])
                    bsum=sum(np.linalg.norm(np.asarray([[abs(A[u,v])*gr[u,v][i] for v in range(d)] for u in range(d)]),2) for i in J)
                    assert np.linalg.norm(marked-A,2)<=(1+R**Bmax)*bsum+1e-12
                    envelop*=1+(1+R**Bmax)*bsum;ans=marked@ans
                obs=sum(np.array(M,dtype=complex).reshape(d,d)/D**m*prod(zz[i]**c[i] for i in J) for c,M in pol.items())
                assert np.max(abs(obs-ans))<1e-9 and np.linalg.norm(ans,2)<=envelop+1e-10
                r['complex_overlap_polynomial_products']+=1
    # True small graph loads without vacuous RHS: rational rotations, degree one.
    for denpar in (40,90,160):
        den=denpar**2+1; U=np.array([[den-2,-2*denpar],[2*denpar,den-2]],dtype=object)
        for m in (9,18,26):
            for h in (m//2,m-1):
                M=np.eye(2,dtype=object);pol=[M]
                G=np.diag(np.diag(U));V=U-G
                for _ in range(m):
                    new=[np.zeros((2,2),dtype=object) for _ in range(len(pol)+1)]
                    for j,mat in enumerate(pol):new[j]+=G@mat;new[j+1]+=V@mat
                    pol=new
                real=sum(np.linalg.norm(np.array(mat/den**m,dtype=float),2) for mat in pol[h:])
                R=3;b=2*denpar/den;w=exp((1+R)*m*b)*R**(-h)/(1-1/R)
                assert real<=w and 2*w<1
                r['strict_subunit_high_tail_load_tests']+=1
    for n in range(2,42):
        d=n*n; m=d;j=(m+1)//(n+2); dp,dm=(d+n)//2,(d-n)//2
        C=comb(m,j)*(dp*(n-1)**(m-j)+(-1)**(m-j)*dm*(n+1)**(m-j))
        assert 2*(m+1)*abs(C)>=dm*(n+2)**m
        for t in (j-1,j+1):
            if 0<=t<=m:assert comb(m,j)*(n+1)**(m-j)>=comb(m,t)*(n+1)**(m-t)
        r['exact_sharp_flat_mode_lower_bounds']+=1
        if n<=6:
            T=list(product(range(n),repeat=2))
            H=np.array([[np.exp(2j*np.pi*(x*v-y*u)/n)/n for u,v in T] for x,y in T])
            assert np.max(abs(H-H.conj().T))<1e-12 and np.linalg.norm(H@H-np.eye(d))<1e-10
            for z in (0,-1,.3+.4j,1+.03j):
                mat=H+(z-1)*np.eye(d)/n
                got=np.trace(np.linalg.matrix_power(mat,m))
                want=dp*(1+(z-1)/n)**m+dm*(-1+(z-1)/n)**m
                assert abs(got-want)<=1e-9*max(1,abs(want))
                r['unitary_flat_fourier_trace_polynomials']+=1
    return dict(result='PASS',**r)
if __name__=="__main__":print(json.dumps(test(),indent=2))
