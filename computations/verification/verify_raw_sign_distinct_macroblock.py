"""Finite constituent checks: nested unitary loss, traceless Bell identity,
exact signed equivalences and chronological Bell contraction.
No simulation of native semiclassical asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations
from collections import defaultdict
from fractions import Fraction
from random import Random
import numpy as np
rng=Random(19311909);rn=np.random.default_rng(19311909)

# Nested projection two-step loss preserves the scale.
loss_cases=0;max_ratio=0.
for n in (5,9,15,23):
    for _ in range(35):
        U,_=np.linalg.qr(rn.normal(size=(n,n))+1j*rn.normal(size=(n,n)))
        r=int(rn.integers(2,n+1));p=int(rn.integers(1,r+1));inds=rn.permutation(n)
        R=np.zeros(n);P=np.zeros(n);R[inds[:r]]=1;P[inds[:p]]=1
        x=(rn.normal(size=n)+1j*rn.normal(size=n))*P;x=x/np.linalg.norm(x)
        v=U@x;y=P*v;z=R*v
        L1=np.linalg.norm((1-P)*v)**2;L2=np.linalg.norm((1-P)*(U@y))**2
        r1=np.linalg.norm((1-R)*v)**2;r2=np.linalg.norm((1-R)*(U@z))**2
        assert abs(1-np.linalg.norm(P*(U@y))**2-L1-L2)<1e-12
        assert abs(1-np.linalg.norm(R*(U@z))**2-r1-r2)<1e-12
        assert r1<=L1+1e-12 and r2<=2*(L1+L2)+1e-12
        assert r1+r2<=3*(L1+L2)+1e-12
        if L1+L2>1e-12:max_ratio=max(max_ratio,(r1+r2)/(L1+L2))
        loss_cases+=1
print('Nested two-step projection loss cases / largest loss ratio:',loss_cases,max_ratio)

# Full normalized physical Swap and unique traceless Bell vector in a
# Hermitian basis. The finite matrix identity is exact up to float tolerance.
bell_cases=0
for n in (3,5,7):
    hs=[np.eye(n,dtype=complex)/np.sqrt(n)]
    for a in range(1,n):
        z=np.zeros((n,n),complex);z[:a,:a]=np.eye(a);z[a,a]=-a;hs.append(z/np.sqrt(a*(a+1)))
    for a in range(n):
        for b in range(a+1,n):
            x=np.zeros((n,n),complex);y=x.copy();x[a,b]=x[b,a]=2**-0.5;y[a,b]=1j*2**-0.5;y[b,a]=-1j*2**-0.5
            hs.extend([x,y])
    H=np.column_stack([z.ravel() for z in hs]);D=n*n-1
    assert np.max(abs(H.conj().T@H-np.eye(n*n)))<1e-12
    u=H[:,0];omega=sum(np.kron(H[:,a],H[:,a]) for a in range(1,n*n))/np.sqrt(D)
    swap=np.zeros((n*n,n*n),complex)
    for i,j in product(range(n),repeat=2):swap[i*n+j,j*n+i]=1
    assert np.max(abs(swap.ravel()-np.kron(u,u)-np.sqrt(D)*omega))<1e-12
    offsets=np.array([(j-i)%n for i,j in product(range(n),repeat=2)])
    plus=((offsets[:,None]+offsets[None,:])%n==0).ravel()
    assert np.linalg.norm(omega[~plus])<1e-12
    U,_=np.linalg.qr(rn.normal(size=(n,n))+1j*rn.normal(size=(n,n)))
    Q=np.kron(U,U.conj());QH=H.conj().T@Q@H
    assert np.max(abs(QH.imag))<1e-12 and np.linalg.norm(QH[:,0]-np.eye(n*n)[:,0])<1e-12
    assert np.linalg.norm((Q@omega.reshape(n*n,n*n)@Q.T).ravel()-omega)<1e-12
    bell_cases+=1
print('Physical Swap/traceless Bell decomposition and invariant cases:',bell_cases)

# Signed finite relation graph: consistent components have exactly one
# representative sign assignment up to global reversal per component.
def neg(w,N):return tuple((-x)%N for x in w)
def orient(w,label,N):return label if w==1 else neg(label,N)
def solve_graph(r,edges):
    adj=[[] for _ in range(r)]
    for a,b,s in edges:adj[a].append((b,s));adj[b].append((a,s))
    reps={};signs={}
    for i in range(r):
        if i in signs:continue
        reps[i]=i;signs[i]=1;todo=[i]
        while todo:
            a=todo.pop()
            for b,s in adj[a]:
                v=signs[a]*s
                if b in signs:
                    if signs[b]!=v:return None
                else:signs[b]=v;reps[b]=i;todo.append(b)
    return reps,signs

graph_cases=inconsistent=coarsened=0
for r in range(1,7):
    all_edges=[(a,b,s) for a,b in combinations(range(r),2) for s in (-1,1)]
    words=[(1,),(2,)];assignments=list(product(words,repeat=r))
    for _ in range(120):
        edges=rng.sample(all_edges,rng.randint(0,len(all_edges)))
        result=solve_graph(r,edges)
        direct={x for x in assignments if all(x[b]==orient(s,x[a],3) for a,b,s in edges)}
        if result is None:
            assert not direct;inconsistent+=1
        else:
            reps,sign=result;expected={x for x in assignments if all(x[a]==orient(sign[a],x[reps[a]],3) for a in range(r))}
            assert direct==expected and len(direct)==2**len(set(reps.values()));coarsened+=1
        graph_cases+=1
print('Signed consistency graph cases / negative-cycle empty / compatible components:',graph_cases,inconsistent,coarsened)

# Exact inclusion-exclusion over chosen representative events. Synthetic
# nonzero records, arbitrary signed integer whole-tuple weights.
ie_cases=allowed_survivors=0
for r in range(2,5):
    edges=[(a,b,s) for a,b in combinations(range(r),2) for s in (-1,1)]
    words=[(1,0),(2,0),(0,1),(0,2)]
    assignments=list(product(words,repeat=r));weights={a:rng.randint(-5,5) for a in assignments}
    # Compute imposed subsets by collecting active event sets; no phase simplification.
    vals={}
    for x in assignments:
        m=0
        for i,(a,b,s) in enumerate(edges):
            if x[b]==orient(s,x[a],3):m|=1<<i
        vals[m]=vals.get(m,0)+weights[x]
    Dscore=vals.get(0,0);inclusion=0
    for mask in range(1<<len(edges)):
        subtotal=sum(v for m,v in vals.items() if m&mask==mask)
        result=solve_graph(r,[edges[i] for i in range(len(edges)) if mask>>i&1])
        if result is None:assert subtotal==0
        else:
            reps,signs=result;classes=defaultdict(list)
            for a,j in reps.items():classes[j].append(a)
            if all(len(v)<=1 or (len(v)==2 and signs[v[0]]!=signs[v[1]]) for v in classes.values()):
                # Surviving merged singleton pairs must be exactly opposite edges.
                assert mask.bit_count()==sum(len(v)==2 for v in classes.values())
                assert all(edges[i][2]==-1 for i in range(len(edges)) if mask>>i&1)
                allowed_survivors+=1
        inclusion+=(-1)**mask.bit_count()*subtotal;ie_cases+=1
    assert inclusion==Dscore
print('Exact signed inclusion-exclusion masks / surviving opposite singleton merges:',ie_cases,allowed_survivors)

# Actual chronological Bell wiring algebra in a rational real orthogonal
# Hilbert space: compare direct full singleton-and-pair boundary sum to
# collapsed induced cyclic graph, including arbitrary seam powers.
Q=((Fraction(3,5),Fraction(4,5)),(Fraction(-4,5),Fraction(3,5)))
I=((Fraction(1),Fraction(0)),(Fraction(0),Fraction(1)))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def transpose(A):return tuple(tuple(A[j][i] for j in range(2)) for i in range(2))
def powq(n):
    A=I;B=Q if n>=0 else transpose(Q)
    for _ in range(abs(n)):A=mm(A,B)
    return A
pows={n:powq(n) for n in range(-60,61)}
def trace(A):return A[0][0]+A[1][1]
chron_cases=antipodal=nonanti=singleton_cases=0
for _ in range(140):
    k=rng.randint(2,6);q=rng.randint(1,k//2);marked=sorted(rng.sample(range(k),2*q));perm=marked[:];rng.shuffle(perm)
    pairs=[tuple(sorted(perm[2*j:2*j+2])) for j in range(q)];pair_idx={a:j for j,p in enumerate(pairs) for a in p}
    singles=[a for a in range(k) if a not in pair_idx];ids={a:q+i for i,a in enumerate(singles)};ids.update(pair_idx)
    b=[rng.randint(0,3) for _ in range(k)];d=rng.randint(1,3);v=q+len(singles)
    direct=Fraction(0)
    for x in product(range(2),repeat=v):
      for y in product(range(2),repeat=v):
        z=Fraction(1,2**q)
        for a in singles:z*=pows[d][y[ids[a]]][x[ids[a]]]
        for a in range(k):z*=pows[b[a]][x[ids[(a+1)%k]]][y[ids[a]]]
        direct+=z
    gaps=[];match=[pair_idx[a] for a in marked]
    for t,a in enumerate(marked):
        z=0;p=a;target=marked[(t+1)%(2*q)]
        while True:
            z+=b[p];p=(p+1)%k
            if p==target:break
            assert p in singles;z+=d
        gaps.append(z)
    collapsed=Fraction(0)
    for x in product(range(2),repeat=q):
      for y in product(range(2),repeat=q):
        z=Fraction(1,2**q)
        for t in range(2*q):z*=pows[gaps[t]][x[match[(t+1)%(2*q)]]][y[match[t]]]
        collapsed+=z
    assert direct==collapsed
    edges=[(match[(t+1)%(2*q)],q+match[t]) for t in range(2*q)];adj=[set() for _ in range(2*q)];degree=[0]*(2*q)
    for a,bv in edges:adj[a].add(bv);adj[bv].add(a);degree[a]+=1;degree[bv]+=1
    assert all(vv==2 for vv in degree)
    seen=set();cycles=0
    for a in range(2*q):
        if a in seen:continue
        seen.add(a);todo=[a];cycles+=1
        while todo:
            for bb in adj[todo.pop()]:
                if bb not in seen:seen.add(bb);todo.append(bb)
    anti=all(match[t]==match[(t+q)%(2*q)] for t in range(2*q))
    assert (cycles==q)==anti and abs(collapsed)<=Fraction(1,2**(q-cycles))
    if anti:
        formula=Fraction(1)
        for t in range(q):formula*=trace(pows[gaps[t]-gaps[t+q]])/2
        assert formula==collapsed;antipodal+=1
    else:nonanti+=1
    singleton_cases+=bool(singles);chron_cases+=1
print('Exact rational Bell seam/singleton contractions / antipodal / nonantipodal / nonempty singleton positions:',chron_cases,antipodal,nonanti,singleton_cases)
print('PASS: finite constituents only; no native W6 asymptotic simulation.')
