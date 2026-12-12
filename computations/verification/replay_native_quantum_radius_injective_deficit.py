"""Exact finite stress test for selective dyadic transport and partial Hall.
This tests finite algebra on arbitrary selected parent sets, not a pressure asymptotic.
The neutral capacities added when needed leave every discrepancy unchanged.
Only Python's standard library is used.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product
from random import Random
from collections import defaultdict, Counter
from hashlib import sha256

def grid(n):
    return [(x,y) for x in range(n) for y in range(n)]

def verify(n,X,Y,masks,stats,digest):
    C=grid(n)
    assert sum(X)==sum(Y)
    d=dict(zip(C,[x-y for x,y in zip(X,Y)]))
    M=n**3
    F=[]
    k=2
    while k<=n:
        for i,j in product(range(0,n,k),repeat=2):
            A=[(x+i,y+j) for x,y in grid(k)]
            D=sum(d[z] for z in A)
            ds=Counter()
            for x,y in A:
                ds[(x-i)//(k//2),(y-j)//(k//2)]+=d[x,y]
            child=lambda x,y:ds[(x-i)//(k//2),(y-j)//(k//2)]
            f={(x,y):(4*child(x,y)-D)*(M//(k*k)) for x,y in A}
            assert sum(f.values())==0
            assert sum(map(abs,f.values())) <= M*(abs(D)+sum(map(abs,ds.values())))
            G={}
            col=0
            for y in range(j,j+k):
                rowSum=sum(f[x,y] for x in range(i,i+k))
                assert rowSum%k==0
                mean=rowSum//k
                row=0
                col+=mean
                for x in range(i,i+k):
                    row+=f[x,y]-mean
                    if x+1<i+k: G[(x,y),(x+1,y)]=row
                    if y+1<j+k: G[(x,y),(x,y+1)]=col
                assert row==0
            assert col==0
            assert max(map(abs,G.values()))<=2*k*max(map(abs,f.values()))
            div=Counter()
            for (a,b),t in G.items():
                div[a]+=t
                div[b]-=t
            assert all(f[z]==div[z] for z in A)
            F.append((f,G))
        k*=2
    assert all(sum(f.get(z,0) for f,G in F)==M*d[z] for z in C)
    for mask in masks:
        flow=Counter()
        skipped=Counter()
        cost=0
        for p,(f,G) in enumerate(F):
            if mask>>p&1:
                flow.update(G)
            else:
                skipped.update(f)
                cost+=sum(map(abs,f.values()))
        out,inc=Counter(),Counter()
        for (u,v),t in flow.items():
            if t<0: u,v,t=v,u,-t
            assert abs(u[0]-v[0])+abs(u[1]-v[1])==1
            out[u]+=t
            inc[v]+=t
        assert all(M*d[z]-out[z]+inc[z]==skipped[z] for z in C)
        Dscaled=sum(max(skipped[z],0) for z in C)
        assert 2*Dscaled==sum(abs(skipped[z]) for z in C)<=cost
        X1={};Y1={}
        for z,x,y in zip(C,X,Y):
            add=max(0,(out[z]+M-1)//M-x,(inc[z]+M-1)//M-y)
            X1[z],Y1[z]=x+add,y+add
        assert all(out[z]<=M*X1[z] and inc[z]<=M*Y1[z] for z in C)
        total=sum(X1.values())
        assert total==sum(Y1.values())
        frac=sum(out.values())+sum(min(M*X1[z]-out[z],M*Y1[z]-inc[z]) for z in C)
        assert frac+Dscaled==total*M
        # Independently solve the ordinary individual-date assignment by augmenting paths.
        left=[z for z in C for _ in range(X1[z])]
        right=[z for z in C for _ in range(Y1[z])]
        neigh={z:[j for j,w in enumerate(right) if abs(z[0]-w[0])+abs(z[1]-w[1])<=1] for z in C}
        match=[None]*total
        def extend(i,seen):
            for j in neigh[left[i]]:
                if j not in seen:
                    seen.add(j)
                    if match[j] is None or extend(match[j],seen):
                        match[j]=i
                        return True
            return False
        actual=total-sum(extend(i,set()) for i in range(total))
        assert actual<=Dscaled//M
        stats['cases']+=1
        stats['n'+str(n)]+=1
        stats['nonintegral_deficits']+=int(Dscaled%M!=0)
        stats['nonzero_actual_deficits']+=int(actual>0)
        stats['no_extra_capacity']+=int(total==sum(X))
        stats['genuinely_mixed_masks']+=int(0<mask<(1<<len(F))-1)
        digest.update(repr((n,X,Y,mask,total,actual,Dscaled,M)).encode())
def main():
    rng = Random(20261212)
    stats = Counter()
    digest = sha256()
    for X in product(range(3),repeat=4):
        for Y in product(range(3),repeat=4):
            if sum(X)==sum(Y)>0:
                verify(2,X,Y,[0,1],stats,digest)
    for k in range(60):
        n=4
        X=tuple(rng.randrange(4) for _ in range(n*n))
        ys=[0]*(n*n)
        for _ in range(sum(X)): ys[rng.randrange(n*n)]+=1
        verify(n,X,tuple(ys),range(32),stats,digest)
    for k in range(40):
        n=8
        X=tuple(rng.randrange(3) for _ in range(n*n))
        ys=[0]*(n*n)
        for _ in range(sum(X)): ys[rng.randrange(n*n)]+=1
        verify(n,X,tuple(ys),[0,(1<<21)-1]+[rng.randrange(1<<21) for _ in range(10)],stats,digest)
    print(sorted(stats.items()))
    print('instance SHA256:',digest.hexdigest())

if __name__=="__main__":
    main()
