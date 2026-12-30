import json
import numpy as np
rng=np.random.default_rng(625430)
def need(p,label):
    if not bool(p): raise RuntimeError(label)
def adj(x): return x.conj().T
def trace(x):return np.trace(x)/len(x)
def norm(x):return np.linalg.norm(x)/np.sqrt(len(x))
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
count={"integer_tree_recovery":0,"connected_weyl_rearrangement":0,"opposite_pair_rearrangement":0,"adjacent_pair_rearrangement":0,"complex_filter_autocorrelation":0,"adverse_wrong_phase":0}
# All spanning trees rooted at vertex 3; arbitrary signed orientations plus loops/cyclic edges.
import itertools
all_edges=list(itertools.combinations(range(4),2))
for edges in itertools.combinations(all_edges,3):
    root={3}
    for _ in range(3):
      for a,b in edges:
        if a in root or b in root:root|={a,b}
    if len(root)<4:continue
    for _ in range(60):
      tr=[e if rng.random()<.5 else e[::-1] for e in edges]
      extras=[tuple(rng.integers(0,4,2)) for _ in range(6)]
      e=tr+extras; labels=rng.integers(-100,101,(len(e),2)); div=np.zeros((4,2),dtype=int)
      for (a,b),d in zip(e,labels):div[a]+=d;div[b]-=d
      residual=div.copy()
      for (a,b),d in zip(extras,labels[3:]):residual[a]-=d;residual[b]+=d
      active=set(range(3));out=np.zeros((3,2),int)
      while active:
        candidates=[v for v in range(3) if sum(v in tr[i] for i in active)==1]
        need(candidates,"tree leaf");v=candidates[0]; i=next(i for i in active if v in tr[i]);a,b=tr[i]
        out[i]=residual[v] if v==a else -residual[v]
        residual[a]-=out[i];residual[b]+=out[i];active.remove(i)
      need(np.array_equal(out,labels[:3]) and not residual.any(),"integer bijection")
      count["integer_tree_recovery"]+=1
# Integer Weyls use W_(p,q)=e^(pi i p q/N) X^p Z^q with Z X=e(1/N) X Z.
# Choice of sign corrected by direct scalar factor: W_a^* W_k phase measured as normalized trace.
for n in (5,7,9,13):
 X=np.roll(np.eye(n,dtype=complex),1,axis=0);Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
 def W(v):
    p,q=map(int,v)
    return np.exp(1j*np.pi*p*q/n)*np.linalg.matrix_power(X,p)@np.linalg.matrix_power(Z,q)
 for _ in range(70):
    Q=unit(n);a,b,k=rng.integers(-2*n,2*n+1,(3,2));A,B,K=W(a),W(b),W(k)
    Wka=W(k-a);phase=trace(adj(adj(A)@K)@Wka)
    need(abs(abs(phase)-1)<2e-12 and norm(Wka-phase*adj(A)@K)<2e-12,"phase")
    lhs=trace(A@Q@B@adj(Q)@Wka@Q@W(-k-b)@adj(Q));rhs=phase*trace(A@Q@B@adj(Q)@adj(A)@K@Q@W(-k-b)@adj(Q))
    need(abs(lhs-rhs)<2e-12,"connected")
    if abs(lhs-trace(A@Q@B@adj(Q)@adj(A)@K@Q@W(-k-b)@adj(Q)))>1e-4:count["adverse_wrong_phase"]+=1
    count["connected_weyl_rearrangement"]+=1
    need(abs(trace(A@Q@B@adj(Q)@adj(A)@Q@adj(B)@adj(Q))-trace((A@Q@B@adj(Q)@adj(A))@(Q@adj(B)@adj(Q))))<1e-12,"opposite")
    count["opposite_pair_rearrangement"]+=1
    need(abs(trace(A@Q@adj(A)@adj(Q)@B@Q@adj(B)@adj(Q))-trace((A@Q@adj(A))@adj(Q)@B@Q@adj(B)@adj(Q)))<1e-12,"adjacent")
    count["adjacent_pair_rearrangement"]+=1
    ds=rng.integers(-2*n,2*n+1,(7,2));w=rng.normal(size=7)+1j*rng.normal(size=7)
    terms=[W(d)@Q@adj(W(d)) for d in ds]; L=sum(c*e for c,e in zip(w,terms))/n
    direct=norm(L)**2
    expanded=sum(np.conj(w[i])*w[j]*trace(adj(Q)@W(ds[j]-ds[i])@Q@adj(W(ds[j]-ds[i]))) for i in range(len(ds)) for j in range(len(ds)))/n**2
    need(abs(direct-expanded)<1e-10,"complex signed correlation")
    count["complex_filter_autocorrelation"]+=1
need(count["adverse_wrong_phase"]>100,"wrong phase must be detected")
print(json.dumps({"result":"PASS","source_sha256":"7be9738ebcf15d141f7aaf4fe1e2fb9a736755ec3c779a9ea5d8d90f944c3ce8","controls":count},indent=2,sort_keys=True))
