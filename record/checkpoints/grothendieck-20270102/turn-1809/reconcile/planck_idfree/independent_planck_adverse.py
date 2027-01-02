"""Finite conditional checks only: no numerical asymptotic claim for native J2."""
import numpy as np,json
rng=np.random.default_rng(20270102)
counts={}
def check(k,cond):
    if not cond: raise AssertionError(k)
    counts[k]=counts.get(k,0)+1
for d in (2,3,7,12,31):
    for m in (1,2,6,9,23):
        for trial in range(8):
            # Variable proper periods. A rank-one coherent geometric center is not
            # the ordinary-root diagonal; unnormalized orbit sums matter.
            sizes=rng.integers(1,m+1,size=2*d)
            D=np.zeros((d,d),complex); G=D.copy()
            for s in sizes:
                a=(rng.normal(size=(s,d))+1j*rng.normal(size=(s,d)))/np.sqrt(s*d)
                D+=a.conj().T@a
                b=a.sum(axis=0)
                G+=np.outer(b.conj(),b)
            check('heterogeneous_orbit_Loewner',np.min(np.linalg.eigvalsh(m*D-G))>=-1e-10)
            v=(rng.normal(size=d)+1j*rng.normal(size=d))/np.sqrt(d)
            R=np.outer(v.conj(),v)-G
            ev=np.linalg.eigvalsh(R); neg=-np.minimum(ev,0).sum()
            check('rank_one_removes_at_most_largest',neg>=np.trace(G).real-np.linalg.norm(G,2)-1e-10)
            check('at_most_one_positive',sum(ev>1e-10)<=1)
            # If negative mass scales as N, max magnitude <=O(log N) yields
            # >= linear/log directions, no implication about a scalar coordinate.
            cap=np.linalg.norm(G,2)
            check('negative_count',sum(ev< -1e-10)*cap+1e-8 >= neg)
# Pointwise scalar error cannot be o(N) from merely bounded corrected trace.
for N in (41,41**2,41**3,41**4):
    p=complex(N,0); delta=complex(1,0)
    error=abs(p+delta)**2-abs(p)**2
    check('pointwise_countermodel',abs(error/N-(2+1/N))<1e-6 and error>N)
# The aggregate o1 follows even with worst sign alignment and sparse large traces.
for N in (41,257,1021,4099,65537):
    k=max(1,int(N/10))
    w=rng.uniform(0,4,k)
    for sparse in (False,True):
        p=rng.normal(size=k)+1j*rng.normal(size=k)
        if sparse: p[:-1]=0; p[-1]=1+1j
        p*=np.sqrt(N**2/(np.log(N)*np.sum(w*abs(p)**2)))
        delta=np.ones(k,complex); nz=abs(p)>0; delta[nz]=p[nz]/abs(p[nz])
        err=np.sum(w*(2*abs(p)+1))/N**2
        bound=2*np.sqrt(np.sum(w)/N**2/np.log(N))+np.sum(w)/N**2
        check('weighted_energy_Cauchy',err<=bound+1e-13)
print(json.dumps({'status':'PASS bounded algebra and adverse controls only','counts':counts,'total':sum(counts.values())},sort_keys=True))
