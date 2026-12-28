#!/usr/bin/env python3
"""Finite guards for the marked adjoint-Fourier relift. A deliberately exactly
degree-one midpoint-Weyl toy cut, not the native 32-mode numerical model."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math, itertools
from collections import defaultdict, deque
import numpy as np
T=np.array([[3,2],[4,3]],dtype=int); R=T.T
one=np.eye(2,dtype=int); js=[(0,0),(1,0),(-1,0)]
e=lambda x: np.exp(2j*np.pi*x)
def adj(B):
    a,b,c,d=B.flatten().tolist()
    return np.array([[d,-b],[-c,a]],dtype=int),a*d-b*c
def kernel_num(B):
    V,dt=adj(B); D=abs(dt); V=(V if dt>0 else -V)%D
    todo=deque([(0,0)]); keys={(0,0)}
    while todo:
        v=np.array(todo.popleft())
        for g in V.T:
            w=tuple((v+g)%D)
            if w not in keys: keys.add(w);todo.append(w)
    assert len(keys)==D
    return np.array(sorted(keys),dtype=int),D
def alias(v,N):
    x,y=v; a,b=x%N,y%N; i,j=(x-a)//N,(y-b)//N
    return (a,b),(-1 if (i*b+j*a+N*i*j)%2 else 1)
def all_edges(N):
    out={}
    for d in itertools.product(range(N),repeat=2):
        u=tuple(T@d); edges=[]
        for n in js:
            v=(u[0]+n[0],u[1]+n[1]); new,al=alias(v,N)
            w=(1. if n==(0,0) else .34*math.sin(math.pi*(n[0]*u[1]-n[1]*u[0])/N))
            if abs(w)>1e-14: edges.append((n,new,al*w))
        out[d]=edges
    return out
def cap(c,N):
    # width 1.7 exceeds the real closed-history bound 1/(1-lambda^-1).
    x,y=c; S=set()
    for i in range(math.floor(x)-4,math.ceil(x)+5):
      for j in range(math.floor(y)-5,math.ceil(y)+6):
        a,b=i-x,j-y
        if max(abs(a+b/math.sqrt(2)),abs(a-b/math.sqrt(2)))<=1.7+1e-12:S.add((i%N,j%N))
    return S
def compress(z,p,m,N,edges):
    c=(np.array(z)-p)%N; sets=[cap(c,N)]
    for _ in range(m): c=(T@c)%N; sets.append(cap(c,N))
    assert sets[-1]==sets[0]
    tr=0.
    for d in sets[0]:
        rows={d:1.}
        for j in range(m):
            nxt=defaultdict(float)
            for s,a in rows.items():
                for _,v,w in edges[s]:
                    if v in sets[j+1]:nxt[v]+=a*w
            rows=nxt
        tr+=rows.get(d,0.)
    return tr
def run(N,m):
    edges=all_edges(N); hset=[(0,0),(3,2)]
    freqs=[defaultdict(complex) for _ in hset]
    # Direct real-cover diagonal trace, sparse multiplication in the actual
    # finite Weyl basis, including integer midpoint alias signs.
    for d in edges:
        phases=[e(np.dot(h,d)/N) for h in hset]
        paths=[(d,(0,0),1.)]
        for j in range(m):
            nxt=[]
            for s,(x,y),a in paths:
                for n,v,w in edges[s]:
                    nxt.append((v,(3*x+2*y+n[0],4*x+3*y+n[1]),a*w))
            paths=nxt
        for v,f,a in paths:
            if v==d:
                for phase,co in zip(phases,freqs):co[f]+=phase*a
    B=np.linalg.matrix_power(T,m)-one
    pnum,D=kernel_num(B); xnum,dx=kernel_num(B.T)
    assert D==dx
    allz=np.array(list(edges),dtype=int); res=(allz@B.T)%N
    def st(z):return tuple(map(int,z))
    sols=defaultdict(list)
    for z,b in zip(allz,res):sols[st(b)].append(st(z))
    Ks=[];er=0.;ng=0;ns=0;maxu=0;maxcov=0
    direct_fields=[]
    for h,cf in zip(hset,freqs):
        x0=np.linalg.solve(B.T,np.array(h)/N);x=xnum/D+x0
        cfreq=np.array(list(cf.keys()));cw=np.array(list(cf.values()))
        f=e(x@cfreq.T)@cw;direct_fields.append((x,f))
    for num in pnum:
        p=num/D;k=(B@num)//D;assert np.array_equal(B@num,k*D)
        A=sols[st(k%N)];vals=[compress(z,p,m,N,edges) for z in A]
        maxu=max(maxu,len(A))
        for (x,f),h in zip(direct_fields,hset):
            direct=np.mean(e(x@k)*f)
            pred=sum(e(np.dot(h,z)/N)*v for z,v in zip(A,vals))
            er=max(er,abs(pred-direct));ng+=abs(direct)>1e-6 and np.any(num)
            if np.any(num): ns+=1
            w=np.array([1,-2]); k2=k+B@w
            translated=np.mean(e(x@k2)*f)
            maxcov=max(maxcov,abs(translated-e(np.dot(h,w)/N)*direct))
    assert er<3e-10 and maxcov<3e-10
    print(f'N={N}, m={m}, |K|={D}, tests={2*D}, nontrivial marked values={ng}/{ns}, max returned sectors={maxu}, relift max.err={er:.3e}, gauge max.err={maxcov:.3e}')


from fractions import Fraction as Fr
from math import gcd,lcm,log,ceil,floor
J=np.array([[0,-1],[1,0]],int); L=J@T@(-J); la=3+2*math.sqrt(2)
def tor(v):return tuple(x%1 for x in v)
def mat(A,v):return tuple(sum(int(a)*x for a,x in zip(row,v)) for row in A)
def exact(N,m,cutoff):
    B=np.linalg.matrix_power(T,m)-one
    pnum,D=kernel_num(B)
    zall=np.array(list(itertools.product(range(N),repeat=2)),dtype=int)
    sol=defaultdict(list)
    for z,b in zip(zall,(zall@B.T)%N):sol[tuple(b)].append(tuple(z))
    Y={}; MM=np.linalg.matrix_power(L,m)-one
    for v in pnum:
        p=tuple(Fr(int(t),D) for t in v);ordp=lcm(*(x.denominator for x in p))
        if ordp>cutoff:continue
        k=(B@v)//D
        for z in sol[tuple(k%N)]:
            y=tor(mat(J,tuple((int(a)-x)/N for a,x in zip(z,p))))
            assert y not in Y and not any(tor(mat(MM,y)))
            assert lcm(*((N*x).denominator for x in y))==ordp
            Y[y]=(tuple(k),z)
    direct=set()
    for q in range(1,cutoff+1):
        nq=N*q
        for a,b in itertools.product(range(nq),repeat=2):
            if lcm(q//gcd(q,a),q//gcd(q,b))!=q:continue
            if (int(MM[0,0])*a+int(MM[0,1])*b)%nq or (int(MM[1,0])*a+int(MM[1,1])*b)%nq:continue
            direct.add((Fr(a,nq),Fr(b,nq)))
    assert direct==set(Y)
    ell=2*ceil(log(16*N*cutoff**2)/log(la))+1; codes=set()
    for y in Y:
        v=tuple(x-floor(x+Fr(1,2)) for x in y); word=[]
        visits=0
        for j in range(ell-1):
            informative=max(map(abs,v))>=Fr(1,100);visits+=informative
            w=mat(L,v);n=tuple(floor(x+Fr(1,2)) for x in w)
            assert informative or not any(n)
            v=tuple(x-r for x,r in zip(w,n));word.append(n)
        word=tuple(word)
        assert word not in codes;codes.add(word)
        assert any(y) or not any(any(n) for n in word)
    print(f'exact integer/rational: N={N},m={m},Q*={cutoff}, |Y|={len(Y)}, length={ell}; sector bijection and unique jumps PASS')


if __name__ == "__main__":
    for case in [(41,2),(41,3),(49,3)]: run(*case)
    for case in [(5,2,8),(7,3,9),(9,4,10),(11,4,13)]: exact(*case)

