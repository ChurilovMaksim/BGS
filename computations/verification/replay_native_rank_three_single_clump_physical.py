"""Finite 125-digit literal weighted identity for rank-three basis regrouping."""
from itertools import product
from collections import defaultdict
import mpmath as mp
from replay_native_cyclic_heisenberg_physical import physical, require
mp.mp.dps=125

def parts(n,k,w=(0,),M=0):
    if len(w)==n:
        if M+1==k: yield w
        return
    for z in range(min(M+2,k)):
        if max(M,z)+1+n-len(w)-1>=k:
            yield from parts(n,k,w+(z,),max(M,z))

def trial(N,m,r):
    U=physical(N); W=[mp.eye(N)]
    for _ in range(m): W.append(U*W[-1])
    patterns=[p for s in range(3,r+1) for p in parts(s+1,s-2)
              if p.count(p[0])>1 and p.count(p[-1])>1]
    per_span=defaultdict(list)
    for p in patterns: per_span[len(p)-1].append(p)
    approximant=mp.mpc(0)
    for p in patterns:
        s=len(p)-1
        Y=mp.mpc(0)
        for z in product(range(N),repeat=max(p)+1):
            t=tuple(z[i] for i in p)
            Y+=mp.fprod(U[t[i+1],t[i]] for i in range(s))*W[m-s][t[0],t[-1]]
        approximant+=m*Y/N
    rows=U.tolist()
    direct_marked=mp.mpc(0); direct_union=mp.mpc(0); proper_h1_residual=mp.mpc(0); other_residual=mp.mpc(0)
    good=0; cells=0
    for w in product(range(N),repeat=m):
        y=[[] for _ in range(m)]
        elig=[]
        for i in range(m):
            ww=w[i:]+w[:i]
            if r+1-len(set(ww[:r+1]))>=3: elig.append(i)
            for s,P in per_span.items():
                for p in P:
                    K={}
                    if all(K.setdefault(j,x)==x for x,j in zip(ww[:s+1],p)):
                        y[i].append((s,p))
        A=sum(len(a) for a in y)
        if not elig:
            require(A==0,"only bad words marked")
            continue
        direct=mp.fprod(rows[w[i]][w[i-1]] for i in range(m))/N
        direct_union+=direct; direct_marked+=A*direct
        h1=0
        for mask in range(1,1<<len(elig)):
            I=[i for j,i in enumerate(elig) if mask>>j&1]
            gaps=[(I[(j+1)%len(I)]-i)%m or m for j,i in enumerate(I)]
            if sum(g>r for g in gaps)!=1 or m-max(gaps)+r>2*r: continue
            h1+=1 if len(I)%2 else -1
        proper_h1_residual+=(h1-A)*direct
        other_residual+=(1-h1)*direct
        good+=int(A==1 and h1==1);cells+=1
    e=max(abs(direct_marked-approximant),
          abs(direct_union-approximant-proper_h1_residual-other_residual))
    require(e<mp.mpf('1e-112'),"literal regrouping")
    print(N,m,r,len(patterns),cells,good,mp.nstr(e,10),flush=True)

if __name__=="__main__":
    trial(3,9,4)
    trial(5,7,3)
