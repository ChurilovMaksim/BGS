import itertools, json
import numpy as np


def partitions(n):
    def go(x):
        if len(x)==n:
            yield tuple(x); return
        for v in range(max(x)+2 if x else 1):
            yield from go(x+[v])
    return list(go([]))


def connected(r,edges):
    seen={0}
    for _ in range(r):
        for a,b in edges:
            if a in seen or b in seen: seen.update((a,b))
    return len(seen)==r


def run():
    pp=[p for p in partitions(4) if p[0]!=p[1] and p[2]!=p[3]]
    collision=0; ratio_max=0.
    for p in pp:
        r=max(p)+1
        if r==4: continue
        collision+=1
        assert connected(r,[(p[0],p[1]),(p[2],p[3])])
        for n in (4,8,16,32,64,128):
            s=1/n;t=s*s;G=np.arange(-6*n,6*n+1,dtype=float)
            if r==2: xs=[np.zeros_like(G),G]
            else: xs=[np.zeros((G.size,G.size)),G[:,None],G[None,:]]
            a,b,c,d=[xs[v] for v in p]
            u=b-a;v=c-b;w=d-c
            B=lambda q:s*np.exp(-s*np.abs(q))*(q!=0)
            T=lambda q:t*np.exp(-t*np.abs(q))
            mass=float(np.sum(B(u)*T(v)*B(w)))
            ratio=mass/(t*s**(3-r)); ratio_max=max(ratio_max,ratio)
            assert ratio<=4.001
    signed=0; signed_err=0.
    for N in (101,401,1001,4001):
        th=2*np.pi*np.arange(N)/N;th=(th+np.pi)%(2*np.pi)-np.pi
        for a in (.06,.12,.20):
            g=np.maximum(0,1-(th/a)**2)**4;h=np.maximum(0,1-(th/(a*a))**2)**4
            beta=np.fft.fft(g)/N;b0=beta[0];beta[0]=0;gamma=np.fft.fft(h)/N
            k=N//2;phase=np.exp(-2j*np.pi*k*np.arange(N)/N)
            v=(np.sum(beta*phase)**2)*np.sum(gamma)
            expect=b0*b0*h[0]
            err=abs(v-expect);signed_err=max(signed_err,err);signed+=1
            assert err<1e-12
    rng=np.random.default_rng(20270102);ineq=0;trace=0.
    for n in (3,7,17,31):
        for _ in range(40):
            Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));D=(Z+Z.conj().T)/2
            m=rng.random(n)*(rng.random(n)<.3);e=m+rng.random(n)
            M=np.diag(m);E=np.diag(e);S=np.diag(np.sqrt(m))@D@np.diag(np.sqrt(m))
            lhs=np.trace(M@D@M@D).real;rhs=np.trace(M@D@E@D).real
            assert lhs<=rhs+1e-10
            tn=float(np.sum(np.abs(np.linalg.eigvalsh(S))));r=np.count_nonzero(m)
            assert tn*tn<=r*lhs+1e-9
            trace=max(trace,abs(lhs-float(np.linalg.norm(S,'fro')**2)));ineq+=1
    return {'allowed_partitions':len(pp),'collision_nonbridge':collision,'tree_scaled_bound_max':ratio_max,'mixed_width_graph_controls':collision*6,'signed_complete_baseline_controls':signed,'signed_complete_baseline_error':signed_err,'positive_majorant_rank_HS_controls':ineq,'trace_HS_error':trace}

print(json.dumps(run(),sort_keys=True))
