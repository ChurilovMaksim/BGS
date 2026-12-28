#!/usr/bin/env python3
"""Independent controls: literal permutation/higher-probe trace sums, residual Gram, cyclic union, Fourier cosets. Not an asymptotic proof."""
if not __debug__:raise RuntimeError('Optimized verification is not permitted.')
import numpy as np,itertools,math,json
def need(test,s):
    if not test:raise ValueError(s)
def overlaps(n,owners,slopes,c):
    R=len(owners);P=list(p for p in itertools.permutations(range(R)) if all(slopes[owners[p[j]]]==slopes[owners[j]] for j in range(R)))
    P.sort(key=lambda p:any(owners[p[j]]!=owners[j] for j in range(R)));inside=sum(all(owners[p[j]]==owners[j] for j in range(R)) for p in P)
    X=np.array(list(itertools.product(range(n),repeat=R)),dtype=np.int64)
    Z=np.exp(2j*np.pi*np.arange(n)/n);t=np.array([c[l] for l in owners]);nvec=len(X);M=np.empty((len(P),len(P)),complex);G=np.empty(M.shape)
    idx={p:i for i,p in enumerate(P)};points=[X[:,p] for p in P];phases=[Z[(((Y-X)@t)%n)] for Y in points];ct=0
    for i,pi in enumerate(P):
        for j,sig in enumerate(P):
            mask=np.all(points[i]==points[j],axis=1);G[i,j]=np.mean(mask);M[i,j]=phases[j][mask].sum()/nvec
            if i!=j:need(G[i,j]<=1/n+1e-14 and abs(M[i,j])<=G[i,j]+1e-14,'off-diagonal cycles');ct+=1
    need(np.linalg.norm(M[:inside,:inside]-G[:inside,:inside])<1e-12,'inside fixed')
    if len(P)==inside:return ct,0,0
    gram=G[inside:,inside:]-G[inside:,:inside]@np.linalg.solve(G[:inside,:inside],G[:inside,inside:])
    reduced=M[inside:,inside:]-G[inside:,:inside]@np.linalg.solve(G[:inside,:inside],G[:inside,inside:])
    lower=np.linalg.cholesky(gram);T=np.linalg.solve(lower,np.linalg.solve(lower,reduced).T).T
    sep=all(c[l]%n!=c[k]%n for l,k in itertools.combinations(range(len(slopes)),2) if slopes[l]==slopes[k]);norm=np.linalg.norm(T,2)
    if sep:
        need(max(abs(M[k,k]) for k in range(inside,len(P)))<1e-14,'outsider diag');
        need(norm<=len(P)/n+1e-12,'residual N^-1 aggregate bound sampled')
    if len(set(c))==1:need(abs(norm-1)<2e-12,'same-probe exact no contraction')
    return ct,1,norm
def fourier():
    rng=np.random.default_rng(81509);tests=0;bad=0
    for n in [3,5,9]:
        m=2;labels=list(itertools.product(range(n),repeat=m));ind={v:j for j,v in enumerate(labels)};L=len(labels)
        Z=np.exp(2j*np.pi*np.arange(n)/n);Q=np.array([[Z[sum(x*y for x,y in zip(u,r))%n] for r in labels] for u in labels]);I=rng.uniform(0,2,size=L)
        B=Q.conj().T@I/L
        for u in labels:
            ui=ind[u];minus=[ind[tuple((x-y)%n for x,y in zip(u,v))] for v in labels]
            M=Q[ui]@(B**2);need(abs(M-sum(I*I[minus])/L)<2e-13,'no-conjugation signed-square seam');tests+=1
            if abs(M-Q[ui]@abs(B)**2)>1e-3:bad+=1
            msk=np.array([((x+2*y)%n)==u[0] for x,y in labels]);nu=B.copy();nu[0]=0
            phase=float(rng.uniform(-np.pi,np.pi));C=Q[ui]@(msk*np.real(np.exp(1j*phase)*nu)**2)
            alt=Q[ui]@(msk*(abs(nu)**2/2+np.real(np.exp(2j*phase)*nu**2)/2));need(abs(C-alt)<4e-14,'rotated quadrature even on affine cosets');tests+=1
    need(bad>10,'wrong conjugation not detected');return tests,bad
def rotations():
    cases=0;correct_double_count=0; periods=0
    for m in range(3,121):
        for k in range(2,min(m,16)+1):
            ds=[d for d in range(2,k+1) if m%d==0]
            unfold=set()
            for d in ds:unfold.update(range(0,m,m//d))
            unfold.discard(0)
            total=sum(sum(math.gcd(d,i)==1 for i in range(d)) for d in ds)
            need(len(unfold)==total,'once-counted homogeneous period mask')
            if len(unfold)<sum(d-1 for d in ds):correct_double_count+=1
            cases+=1
    for primes in [(2,3),(3,5,7),(5,7,11,13)]:
        Q=math.prod(primes);v=sum(all(x%p for p in primes) for x in range(Q));need(v==math.prod(p-1 for p in primes),'count on complete physical-clock residue pattern');periods+=Q
    return cases,correct_double_count,periods
def main():
    out=[];cnt=0;comps=0
    for owners,slopes in [((0,1),(1,1)),((0,1,2),(2,2,-1)),((0,0,1,2),(1,1,1)),((0,1,2),(1,2,3))]:
        for n in [5,7,9]:
            for c in [(0,)*len(slopes),tuple(range(len(slopes)))]:
                t,d,val=overlaps(n,owners,slopes,c);cnt+=t;comps+=d
                out.append(round(val,9))
    f,b=fourier();d,dd,p=rotations()
    print(json.dumps(dict(status='PASS',higher_probe_pair_entries=cnt,orthogonal_residual_compressions=comps,coset_complex_square_quadratures=f,false_conjugation_detected=b,once_counted_period_union_cases=d,naive_sum_double_count_failures=dd,fixed_clock_avoidance_residues=p,scope='Finite controls on two analytic companion drafts, not an asymptotic certificate.'),sort_keys=True,indent=2))
if __name__=='__main__':main()
