"""Finite 155-digit check of the short signed overlap, not an asymptotic proof."""
from itertools import product
import mpmath as mp
from replay_native_cyclic_heisenberg_physical import physical, require
mp.mp.dps=155

def check(N):
    U=physical(N)
    rows=U.tolist()
    P={0:mp.eye(N),1:U}
    for l in (2,3,4):P[l]=U*P[l-1]
    for l in (1,2,3,4):P[-l]=P[l].H
    shapes=[(0,0,0,0),(0,1,0,0,1),(0,1,0,2,1,2),(0,1,1,2,2,0),
            (0,1,0,2,0,1),(0,1,2,0,3,1,2)]
    if N>=11:shapes=shapes[:-1]
    best=[0.,0.]; residual=mp.mpf(0); cases=0
    for p in shapes:
        x=p[0];y=p[-1];i=int(x!=y)
        B=mp.zeros(N);n=max(p)+1
        require(len(p)-n==3,'rank')
        for v in product(range(N),repeat=n):
            w=tuple(v[a] for a in p)
            B[v[y],v[x]]+=mp.fprod(rows[b][a] for a,b in zip(w,w[1:]))
        for k in range(-4,5):
            direct=mp.fsum(mp.fprod(rows[b][a] for a,b in zip(w,w[1:]))*P[k][w[0],w[-1]]
                           for v in product(range(N),repeat=n) for w in [tuple(v[z] for z in p)])/N
            C=B*P[k]
            by_matrix=mp.fsum(C[z,z] for z in range(N))/N
            err=abs(by_matrix-direct)
            require(err<mp.mpf('1e-141'),('trace',N,k,p))
            residual=max(residual,err)
            scale=N**(2+mp.mpf(i)/2)
            v=float(abs(by_matrix)*scale);best[i]=max(v,best[i])
            cases+=1
    require(cases == (45 if N>=11 else 54), "shape and clock count")
    print(N,cases,best,mp.nstr(residual,6),flush=True)
for N in (5,7,9,13):check(N)
