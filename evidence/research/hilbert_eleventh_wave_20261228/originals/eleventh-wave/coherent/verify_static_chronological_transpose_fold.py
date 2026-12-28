"""Finite chronological transpose fold tests: seam graph, actual index
orientation in synthetic adjoint-symmetric unitaries, and exact run-union algebra.
No simulation of native Heisenberg asymptotics is asserted."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations
from math import comb
from collections import defaultdict
import numpy as np
rng=np.random.default_rng(19112026)

def matchings(v):
    if not v:yield ();return
    a=v[0]
    for i,b in enumerate(v[1:],1):
        for r in matchings(v[1:i]+v[i+1:]):yield ((a,b),)+r

def graph_cycles(pi):
    q=len(pi);r=2*q;which={a:j for j,p in enumerate(pi) for a in p}
    edges=[(which[(a+1)%r],q+which[a]) for a in range(r)]
    degree=[0]*r;adj=[set() for _ in range(r)]
    for a,b in edges:degree[a]+=1;degree[b]+=1;adj[a].add(b);adj[b].add(a)
    assert all(x==2 for x in degree)
    visited=set();c=0
    for a in range(r):
        if a in visited:continue
        c+=1;todo=[a];visited.add(a)
        while todo:
            for b in adj[todo.pop()]:
                if b not in visited:visited.add(b);todo.append(b)
    anti=all((a+q)%r in pi[which[a]] for a in range(r))
    assert (c==q)==anti
    return c,anti
cases=anti_count=0
for q in range(1,6):
    anti=0
    for pi in matchings(tuple(range(2*q))):
        c,a=graph_cycles(pi);anti+=a;cases+=1
    assert anti==1;anti_count+=anti
print('Exact two-regular seam graphs / unique antipodal matchings:',cases,anti_count)

def adjoint_unitary(n):
    pairs=[(i,j) for i in range(n) for j in range(n) if i!=j];L=len(pairs);look={a:j for j,a in enumerate(pairs)}
    basis=[]
    for i in range(n):
      for j in range(i+1,n):
        a=np.zeros(L,complex);b=a.copy();a[look[(i,j)]]=a[look[(j,i)]]=2**-0.5;b[look[(i,j)]]=1j*2**-0.5;b[look[(j,i)]]=-1j*2**-0.5
        basis.extend([a,b])
    C=np.column_stack(basis);O,_=np.linalg.qr(rng.normal(size=(L,L)));S=C@O@C.conj().T
    rev=[look[(j,i)] for i,j in pairs]
    assert np.max(abs(S[np.ix_(rev,rev)]-S.conj()))<1e-12
    return S,pairs,rev

boundary_cases=direct_cases=marked_cases=0
for n in (3,4):
    S,pairs,rev=adjoint_unitary(n);L=len(pairs);P=abs(S)**2
    for q in (1,2):
        r=2*q;states=list(product(range(L),repeat=q));D=len(states)
        Q=P.copy()
        for _ in range(q-1):Q=np.kron(Q,P)
        for pi in matchings(tuple(range(r))):
            c,anti=graph_cycles(pi);idx={a:(j,k) for j,p in enumerate(pi) for k,a in enumerate(p)}
            def lift(x):return [x[idx[a][0]] if idx[a][1]==0 else rev[x[idx[a][0]]] for a in range(r)]
            ls=[lift(x) for x in states]
            for _ in range(3):
                b=[int(rng.integers(0,4)) for i in range(r)]
                if anti and _==0:b[q:]=b[:q]
                powers=[np.linalg.matrix_power(S,z+1) for z in b]
                K=np.empty((D,D),complex);direct=0j
                for ix,x in enumerate(ls):
                  for iy,y in enumerate(ls):
                    K[ix,iy]=np.prod([powers[a][x[(a+1)%r],y[a]] for a in range(r)])
                    native=np.prod([S[y[a],x[a]] for a in range(r)])
                    # exact original paired internal block steps at d=2
                    assert abs(native-Q[iy,ix])<1e-11
                    direct+=native*K[ix,iy];direct_cases+=1
                assert np.max(abs(K).sum(axis=0))<=1+1e-12
                assert np.max(abs(K).sum(axis=1))<=1+1e-12
                assert abs(direct-np.trace(K@Q))<1e-10
                beta=K.sum()/D;assert abs(beta)<=L**(c-q)+1e-12
                if anti:
                    formula=np.prod([np.trace(np.linalg.matrix_power(S,b[a]-b[a+q]))/L for a in range(q)])
                    assert abs(beta-formula)<1e-11
                    if b[q:]==b[:q]:assert np.min(K.real)>=-1e-12 and np.max(abs(K.imag))<1e-12
                # Collision mark of first+last columns, exact orientation.
                collision=[]
                for x in states:
                    labels=[a for j in x for a in pairs[j]]
                    collision.append(len(set(labels))!=len(labels))
                f=np.where(collision,.1+.3j,1.);T=f[:,None]*Q
                directz=sum(K[ix,iy]*Q[iy,ix]*f[ix]*f[iy] for ix in range(D) for iy in range(D))
                assert abs(directz-np.trace(K@T@np.diag(f)))<1e-10;marked_cases+=1
                boundary_cases+=1
print('Synthetic chronological seam cases / direct internal+boundary products / marked orientation:',boundary_cases,direct_cases,marked_cases)

# Exact cyclic binary identity for once-counted long-run unions.
run_cases=0
for h in range(2,13):
  for ell in range(1,h+1):
    km=h//(ell+1)
    for w in product((0,1),repeat=h):
        run=any(all(w[(t+j)%h] for j in range(ell)) for t in range(h))
        starts=[int(not w[(t-1)%h] and all(w[(t+j)%h] for j in range(ell))) for t in range(h)]
        K=sum(starts);assert K<=km
        union=int(all(w))+sum((-1)**(k+1)*comb(K,k) for k in range(1,km+1) if K>=k)
        assert union==int(run);run_cases+=1
print('Exact cyclic half-turn run-union identities:',run_cases)

# Verify original single-word scores of every nonempty imposed set and
# actual once-counted union, directly enumerating all original path labels.
orig_words=subset_cases=union_cases=0
for n,h in [(2,4),(2,6),(3,3)]:
    S,pairs,rev=adjoint_unitary(n);L=len(pairs);allmask=(1<<h)-1
    imposed=[0j for _ in range(1<<h)];unions=[0j for _ in range(h+1)]
    R=np.eye(L)[rev]
    for p in product(range(L),repeat=2*h):
        w=np.prod([S[p[(t+1)%(2*h)],p[t]] for t in range(2*h)])
        word=tuple(int(p[t+h]==rev[p[t]]) for t in range(h));mask=sum(v<<t for t,v in enumerate(word));sub=mask
        while True:
            imposed[sub]+=w
            if sub==0:break
            sub=(sub-1)&mask
        for ell in range(1,h+1):
            if any(all(word[(t+j)%h] for j in range(ell)) for t in range(h)):unions[ell]+=w
        orig_words+=1
    powers=[abs(np.linalg.matrix_power(S,k))**2 for k in range(h+1)]
    for mask in range(1,1<<h):
        B=[i for i in range(h) if mask>>i&1]
        gaps=[B[j+1]-B[j] for j in range(len(B)-1)]+[h+B[0]-B[-1]]
        T=np.eye(L)
        for g in gaps:T=powers[g]@T
        formula=np.trace(R@T)
        assert abs(imposed[mask]-formula)<2e-10
        subset_cases+=1
    # Evaluate run-union formula via only imposed sets and finite start products.
    for ell in range(1,h+1):
        score=imposed[allmask];km=h//(ell+1)
        for k in range(1,km+1):
            for starts in combinations(range(h),k):
                mask=0
                for t in starts:
                    for j in range(ell):mask|=1<<((t+j)%h)
                pre=[(t-1)%h for t in starts]
                term=0j
                for v in range(1<<k):
                    z=mask
                    for j,t in enumerate(pre):
                        if v>>j&1:z|=1<<t
                    term+=(-1)**v.bit_count()*imposed[z]
                score+=(-1)**(k+1)*term
        assert abs(score-unions[ell])<2e-10;union_cases+=1
print('Synthetic original full static words / exact imposed-subset formulas / once-counted signed run unions:',orig_words,subset_cases,union_cases)
print('PASS: finite constituents only; no native W6 asymptotic simulation.')
