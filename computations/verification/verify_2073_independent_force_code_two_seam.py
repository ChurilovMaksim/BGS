#!/usr/bin/env python3
"""Independent numerical noncommuting folded trace checks for force-code audit. Finite fixtures only."""
if not __debug__: raise RuntimeError('Optimized mode not allowed.')
from itertools import product,permutations
from collections import defaultdict,Counter
import numpy as np,math,json

def need(ok,why):
    if not ok:raise ValueError(why)
def go():
    rng=np.random.default_rng(591);counts=Counter();N=3;G=list(product(range(N),repeat=2));dim=N*N;z=np.exp(2j*np.pi/N)
    u,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)));Q=np.kron(u,np.conj(u));chars=np.array([(a-b)%N for a,b in G]);P=[np.diag(chars==(-d)%N).astype(complex) for d in range(N)]
    C=lambda d:np.trace(np.linalg.multi_dot([P[j]@Q for j in d]))
    for k in (2,3):
        p=2;m=k*p; words=list(product(range(N),repeat=m));blocks=list(product(range(N),repeat=k));Z={d:C(d) for d in words};dcalc=lambda d:tuple((6*d[i]-d[i-1]-d[(i+1)%m])%N for i in range(m));B=defaultdict(complex)
        for d,c in Z.items():B[dcalc(d)]+=c
        Arows=[tuple([1]*k),tuple(range(1,k+1)),(1,-1)+(0,)*(k-2)]
        for A in Arows:
            MA=lambda c:tuple(sum(A[i]*c[(i+j)%k] for i in range(k))%N for j in range(k));sy=lambda d:tuple(MA(d[j::p]) for j in range(p)); values=defaultdict(complex);power=defaultdict(float)
            for r,b in B.items():values[sy(r)]+=b;power[sy(r)]+=abs(b)**2
            # Independently build complete folded *matrix* trace with the true cyclic seam for each admissible syndrome on offsets.
            # In single-tape position-pair coordinates, R_j simply reads the actual ±difference label; keep only its allowed tuples.
            Y=np.array(list(product(range(dim),repeat=k)),int);dchars=((-chars[Y])%N);global_ids=np.arange(dim**k);syvec=np.array([MA(c) for c in dchars]);rot=np.ravel_multi_index(tuple(np.roll(Y,-1,axis=1).T),[dim]*k);U=Q
            for _ in range(k-1):U=np.kron(U,Q)
            by=defaultdict(list)
            for d,c in Z.items():by[sy(d)].append((d,c))
            v=tuple(map(int,rng.integers(0,N,m)));t=tuple((6*v[i]-v[i-1]-v[(i+1)%m])%N for i in range(m));phase=lambda d:z**(np.dot(d,t)%N)
            for ss,els in list(by.items())[::max(1,len(by)//12)]:
                I=[global_ids[np.all(syvec==np.array(s),axis=1)] for s in ss];H=U[np.ix_(I[0],I[1])]; ph0=np.array([z**(np.dot(dchars[i],t[::p])%N) for i in I[0]]);ph1=np.array([z**(np.dot(dchars[i],t[1::p])%N) for i in I[1]])
                Uback=U[np.ix_(I[1],rot[I[0]])];raw=np.sum(ph0[:,None]*H*ph1[None,:]*Uback.T)
                expect=sum(c*phase(d) for d,c in els);need(abs(raw-expect)<2e-10,('seam twisted affine',k,A,ss,raw,expect));counts['noncommuting_twisted_seam']+=1
            # Exact two-seam factorization at force level independently grouped through h ∈ kernel, including every feasible affine target.
            kernel=[d for d in words if not any(dcalc(d))];re=defaultdict(complex)
            for h in kernel:
                for d,c in Z.items():
                    e=tuple((-x-y)%N for x,y in zip(d,h));re[sy(dcalc(d))]+=c*Z[e]
            for s,x in power.items():need(abs(re[s]-x)<3e-10,'two-seam square on force fibre');counts['all_affine_square_targets']+=1
    # Exhaustively identify Boolean rotation stabilizer counts for all binary labels up to 8, including nonprimitive words.
    for k in range(2,9):
        for word in product((0,1), repeat=k):
            if not any(word):continue
            rot=lambda a:word[a:]+word[:a];cols=[rot(i) for i in range(k)];t=sum(rot(i)==word for i in range(k));
            cnt=sum(all(cols[(a+i)%k]==cols[i] for i in range(k)) for a in range(k));need(t==cnt,'rotation class preservation');counts['binary_cyclic_stabilizers']+=1
    return {'status':'PASS','checks':dict(counts),'boundary':'Random unitary finite chronology/combinatorial replay, not verification of the imported asymptotic quantum gap.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
