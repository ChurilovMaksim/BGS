"""Finite constituent checks for balanced static signed poles; not native asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools as it
import math
from collections import Counter
from fractions import Fraction
import numpy as np


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def reverse_cycles(p):
    r = len(p)
    s = [-1]*r
    for a in range(r):
        if s[a] < 0:
            cyc = [a]
            while p[cyc[-1]] != a:
                cyc.append(p[cyc[-1]])
            for k, x in enumerate(cyc):
                s[x] = cyc[-k % len(cyc)]
    return tuple(s)


def allowed(n,p,exact=False):
    pinv = inverse(p)
    return [x for x in it.product(range(n),repeat=len(p))
            if all(x[a] != x[pinv[a]] for a in range(len(p)))
            and (not exact or len(set(x))==len(p))]


def reps(x,p):
    return tuple((x[a],x[inverse(p)[a]]) for a in range(len(p)))


def types(p):
    r=len(p)
    edges={tuple(sorted((a,p[a]))) for a in range(r)}
    return [e for e in it.combinations(range(r),2) if e not in edges]

rev_cases=assignment_cases=collision_cases=pair_density_cases=overlap_cases=0
for r in range(2,7):
    perms=[p for p in it.permutations(range(r)) if all(p[a]!=a for a in range(r))]
    for p in perms:
        pinv=inverse(p); s=reverse_cycles(p)
        assert inverse(s)==s
        assert all(s[p[s[a]]]==pinv[a] for a in range(r))
        n2=sum(p[p[a]]==a for a in range(r))//2
        ts=types(p)
        assert len(ts)==math.comb(r,2)-r+n2
        rev_cases+=1
        # exhaust r<=5, sample larger r and a few sizes
        if r==6 and p not in perms[:16]: continue
        for n in {r,max(r,4),min(r+1,6)}:
            w=allowed(n,p)
            if not w: continue
            ws=set(w)
            for exact in (False,True):
                a=allowed(n,p,exact)
                aset=set(a)
                if not a: continue
                for x in a:
                    xp=tuple(x[pinv[s[j]]] for j in range(r))
                    assert xp in aset
                    assert reps(xp,p)==tuple(tuple(reversed(reps(x,p)[s[j]])) for j in range(r))
                    assignment_cases+=1
                for j in range(r):
                    red=Counter()
                    env={}
                    for x in a:
                        lab=reps(x,p)
                        red[lab[j]]+=1
                        key=lab[:j]+lab[j+1:]
                        assert key not in env or env[key]==lab[j]
                        env[key]=lab[j]
                    assert len(red)==n*(n-1)
                    assert set(red.values())=={len(a)//(n*(n-1))}
                    assert len(a) % (n*(n-1))==0
                    pair_density_cases+=1
            for i,e in enumerate(ts):
                ca=sum(x[e[0]]==x[e[1]] for x in w)
                # compare to full independent equality count; forbidden joint intersections <= N^(r-2)
                assert 0<=n**(r-1)-ca<=r*n**(r-2)
                collision_cases+=1
                for f in ts[i+1:]:
                    c2=sum(x[e[0]]==x[e[1]] and x[f[0]]==x[f[1]] for x in w)
                    assert c2<=n**(r-2)
                    collision_cases+=1
    for p,q in it.combinations(perms,2):
        # union of both bipartite matchings contains at least one class >=4
        root=list(range(2*r))
        def find(a):
            while root[a]!=a: a=root[a]
            return a
        for a in range(r):
            for b in (p[a],q[a]): root[find(a)]=find(r+b)
        multiplicity=Counter(find(a) for a in range(2*r))
        assert min(multiplicity.values())>=2 and max(multiplicity.values())>=4
        overlap_cases+=1
print('Exact cycle reversal / assignment / uniform reduced-density / collision / overlap cases:',rev_cases,assignment_cases,pair_density_cases,collision_cases,overlap_cases)

# Synthetic one-body unitary models with the same exact static construction (not literal BGS).
# Complex DFT and small seeded random unitary admit static Schur elimination of the centered diagonal.
num_cases=marked_cases=0
max_residual=0.
for n in [3,4,5,6]:
    rng=np.random.default_rng(20261227+n)
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    units=[np.fft.fft(np.eye(n))/math.sqrt(n),np.linalg.qr(z)[0]]
    for u in units:
        full=np.kron(u,u.conj())
        labels=[(a,b) for a in range(n) for b in range(n) if a!=b]
        lookup={lab:i for i,lab in enumerate(labels)}
        inds=[a*n+b for a,b in labels]
        diag=np.zeros((n*n,n))
        for a in range(n): diag[a*n+a,a]=1
        # exact centered-diagonal subspace, orthonormal numerical coordinates
        basis=np.column_stack([np.eye(n)[:,a]-np.eye(n)[:,-1] for a in range(n-1)])
        cen=diag@np.linalg.qr(basis)[0]
        aa=cen.T@full@cen; bb=cen.T@full[:,inds]
        cc=full[inds,:]@cen; dd=full[np.ix_(inds,inds)]
        delta=cc@np.linalg.solve(np.eye(n-1)-aa,bb)
        sm=dd+delta
        assert np.linalg.norm(sm.conj().T@sm-np.eye(len(labels)))<1e-10
        assert np.linalg.matrix_rank(delta,tol=1e-10)<=n-1
        rev=[lookup[(b,a)] for a,b in labels]
        assert np.linalg.norm(sm[np.ix_(rev,rev)]-sm.conj())<1e-10
        assert np.linalg.norm(delta,'fro')**2/len(labels)<=4/n+1e-10
        # r=2 transpose and r=3 longer cycle, r=4 long cycle/2 pairs at modest N
        plist=[(1,0),(1,2,0)]
        if n in [4,5]: plist += [(1,2,3,0),(1,0,3,2)]
        for p in plist:
            r=len(p)
            if n<r: continue
            for exact in (False, True):
                ass=allowed(n,p,exact)
                codes=np.array([[lookup[l] for l in reps(x,p)] for x in ass])
                if not len(ass): continue
                size=len(ass)
                t=np.ones((size,size),dtype=complex); g=np.ones((size,size))
                for j in range(r):
                    t*=sm[np.ix_(codes[:,j],codes[:,j])]
                    a=np.array([x[j] for x in ass]); g*=abs(u[np.ix_(a,a)])**2
                y=np.ones(size)/math.sqrt(size)
                a=y@t@y
                assert abs(a.imag)<1e-9
                sig=reverse_cycles(p); pinv=inverse(p)
                idx={x:i for i,x in enumerate(ass)}
                tr=[idx[tuple(x[pinv[sig[j]]] for j in range(r))] for x in ass]
                assert np.linalg.norm(t[np.ix_(tr,tr)]-t.conj())<1e-9
                # Uniform state leakage identity, evaluated via compression of full unitary V.
                loss=2*(1-a.real)
                assert loss>=-1e-10
                # rank telescope and excluded state, with crude explicit constant
                excluded=math.sqrt(max(0,2*(1-math.sqrt(size/n**r))))
                assert math.sqrt(max(0,loss)) <= 2*excluded+2*r/math.sqrt(n)+1e-8
                q=np.eye(size)-np.outer(y,y)
                b=q@t@y; c=y@t@q; d=q@t@q
                # Schur identity on a genuinely simple pole, if finite model is in pole region.
                ev=np.linalg.eigvals(t)
                rho=np.linalg.norm(d,2)
                cand=ev[np.abs(ev)>rho+1e-7]
                if len(cand)==1:
                    lam=cand[0]
                    assert abs(lam.imag)<1e-8
                    term=c@np.linalg.solve(lam*np.eye(size)-d,b)
                    assert abs(lam-a-term)<1e-8
                # Actual row/column error bounds with finite constant r via telescoping row CS.
                rowerr=np.max(np.sum(abs(sm-dd)**2,axis=1))**.5
                colerr=np.max(np.sum(abs(sm-dd)**2,axis=0))**.5
                assert np.max(np.sum(abs(t-g),axis=1))<=r*rowerr+1e-8
                assert np.max(np.sum(abs(t-g),axis=0))<=r*colerr+1e-8
                num_cases+=1
                if exact or not types(p): continue
                f=np.ones(size,dtype=complex); mask=np.zeros(size,dtype=bool)
                for j,e in enumerate(types(p)):
                    h=np.array([x[e[0]]==x[e[1]] for x in ass]); mask|=h
                    f[h]*=complex(.15,.31) if j%2==0 else -.42
                # direct marks and block differences
                tf=f[:,None]*t
                h=(f-1)*(t@y); ddiff=q@h
                assert np.linalg.norm((q@tf@y-b)-ddiff)<1e-9
                cdiff=y@tf@q-c
                assert np.linalg.norm(cdiff)<=2*np.linalg.norm(t[mask,:],2)*math.sqrt(mask.mean()) +1e-8
                assert np.linalg.norm(q@tf@q-d,2)<=2*np.linalg.norm(t[mask,:],2)+1e-8
                assert np.linalg.norm(d@ddiff)<=np.linalg.norm(t[:,mask],2)*np.linalg.norm(h)+abs(y@h)*np.linalg.norm(t@y)+1e-8
                # Exact signed generating function at all marks zero is exact distinct compression.
                zero=(~mask)[:,None]*t
                t_e=t[np.ix_(~mask,~mask)]
                for m in (1,2,3):
                    residual=abs(np.trace(np.linalg.matrix_power(zero,m))-np.trace(np.linalg.matrix_power(t_e,m)))
                    max_residual=max(max_residual,residual)
                    assert residual<1e-8
                marked_cases+=1
print('Synthetic static rank / invariance / Schur signed checks:',num_cases,'marked checks:',marked_cases,'max killed-trace residual:',max_residual)
print('PASS: exact finite assignment controls and synthetic matrix constituents; not a native asymptotic simulation.')
