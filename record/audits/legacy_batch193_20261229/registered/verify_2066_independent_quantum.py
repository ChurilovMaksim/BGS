"""Independent finite audit of force-period affine cosets and multi-site Ward tests.
Composite moduli, explicit fixed Weyl histories, adjacent selected sites,
arbitrary force characters and actual unexpanded native middle steps.
Numerical phase calculations at moderate effective kick do not prove asymptotics.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import defaultdict
from itertools import product
import numpy as np
from scipy.linalg import expm


def group_test(n,m):
    words=list(product(range(n),repeat=m))
    def L(d):
        return tuple((6*d[j]-d[j-1]-d[(j+1)%m])%n for j in range(m))
    kernel={d for d in words if not any(L(d))}
    assert len(kernel)<=n*n
    checks=0
    for p in range(1,m):
        if m%p:continue
        buckets=defaultdict(list)
        for d in words:
            h=tuple((d[(j+p)%m]-d[j])%n for j in range(m))
            r=L(d)
            assert (h in kernel)==(r==r[:p]*(m//p))
            if h in kernel:buckets[h].append(d)
        assert len(buckets)<=n*n
        periodic=[w*(m//p) for w in product(range(n),repeat=p)]
        for h,ds in buckets.items():
            origin=ds[0]
            coset={tuple((a+b)%n for a,b in zip(origin,w)) for w in periodic}
            assert coset==set(ds)
            assert ((0,)*m in coset)==(h==(0,)*m)
        # Exact annihilator: coordinates in each modulo-p class sum to zero.
        annih=[v for v in words if all(sum(v[j] for j in range(i,m,p))%n==0 for i in range(p))]
        assert len(annih)*len(periodic)==n**m
        # Exact modular character histogram; for r outside H_p the phase
        # values lie uniformly in a nontrivial cyclic subgroup of Z/n.
        # This verifies the root-of-unity cancellation algebra exactly.
        rng=np.random.default_rng(n*10+m+p)
        for r in periodic[:4]+[tuple(rng.integers(0,n,m)) for _ in range(12)]:
            hist=np.bincount([sum(a*b for a,b in zip(v,r))%n for v in annih],minlength=n)
            if r in periodic:assert hist[0]==len(annih)
            else:
                nonzero=np.flatnonzero(hist)
                assert len(nonzero)>1 and np.all(hist[nonzero]==hist[0])
                from math import gcd
                step=n
                for x in nonzero:step=gcd(step,int(x))
                assert list(nonzero)==list(range(0,n,step))
        checks+=len(words)
    print(f"PASS composite/odd group N={n}, m={m}, kernel={len(kernel)}, {checks} exact affine-period tests, annihilator normalized")


def ward(n,m,named):
    x=np.arange(n);half=pow(2,-1,n);inv8=pow(8,-1,n)
    e=lambda z:np.exp(2j*np.pi*(np.asarray(z)%n)/n)
    rr=lambda q:(1-e(7*q).real)*(1+e(q).real)
    a=np.diag(e(7*x).real+rr(x)/10+rr(x)*e(x).imag/100-.1).astype(complex)
    forward=(-3-4j)*rr(x+half)/1000
    a[x,(x+1)%n]=forward;a[(x+1)%n,x]=forward.conjugate()
    bare=e(-inv8*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))/np.sqrt(n)
    u=expm(1j*2.7*a)@bare
    paths=np.array(list(product(range(n),repeat=m)))
    # Force tuple for all pairs with d = y-x.
    lf=(6*paths-np.roll(paths,1,axis=1)-np.roll(paths,-1,axis=1))%n
    force=(lf[None,:,:]-lf[:,None,:])%n
    touched={j for j in range(m) if j in named or (j+1)%m in named}
    rng=np.random.default_rng(n*19+m*2+len(named))
    tested=0; nonzero=0
    for trial in range(7):
        col=[]; sources=[]
        for _s in range(2):
            steps=[];src=np.zeros(m,int)
            for j in range(m):
                if j not in touched:steps.append(u);continue
                step=bare.copy()
                for _ in range(1+trial%3):
                    k,l=map(int,rng.integers(-2,3,2))
                    w=np.zeros((n,n),complex)
                    w[x,(x+l)%n]=e(k*(x+half*l))
                    step=w@step
                    src[j]+=-4*k+3*l
                    src[(j+1)%m]-=l
                steps.append(step)
            col.append(steps);sources.append(src)
        pred=(sources[0]-sources[1])%n
        for v in [np.zeros(m,int),rng.integers(0,n,m),rng.integers(0,n,m)]:
            w=(6*v-np.roll(v,1)-np.roll(v,-1))%n
            amps=[];traces=[]
            for color in range(2):
                vec=np.ones(len(paths),complex)
                total=np.eye(n,dtype=complex)
                for j in range(m):
                    diag=e(-w[j]*x)
                    step=diag[:,None]*col[color][j]
                    vec*=step[paths[:,j],paths[:,(j+1)%m]]
                    total=total@step
                amps.append(vec);traces.append(np.trace(total))
            # The conjugate negative trace has opposite unitary phase.
            pathmass=amps[0][:,None]*amps[1][None,:].conj()
            unconstrained=traces[0]*traces[1].conj()
            assert abs(pathmass.sum()-unconstrained)<1e-8
            for values in product(range(n),repeat=len(named)):
                selected=np.ones(pathmass.shape,bool)
                for j,s in zip(named,values):selected&=force[:,:,j]==s
                score=pathmass[selected].sum()
                wanted=all(pred[j]==s for j,s in zip(named,values))
                assert abs(score-(unconstrained if wanted else 0))<1e-8
                if wanted and abs(score)>1e-7:nonzero+=1
                tested+=1
    assert tested>0 and nonzero>0
    print(f"PASS raw native Ward N={n}, m={m}, named={named}: {tested} tested force bins with arbitrary difference characters, {nonzero} nonzero surviving scores; touched edges={len(touched)}")


if __name__=="__main__":
    for n,m in [(3,6),(5,4),(9,4),(3,8)]:group_test(n,m)
    ward(3,4,(0,))
    ward(5,3,(0,1))
    ward(3,5,(0,2))
    print("Finite arithmetic/orthogonality checks only; asymptotic Ward tilt and quantum gaps reside in the proofs.")
