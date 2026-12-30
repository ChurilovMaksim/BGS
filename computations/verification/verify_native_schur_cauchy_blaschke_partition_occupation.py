#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools
import random
import mpmath as mp
mp.mp.dps = 65
TOL = mp.mpf('1e-40')

def close(a,b):
    assert abs(a-b) <= TOL*max(1,abs(a),abs(b)), (a,b)

def poly(zs):
    c=[mp.mpc(1)]
    for z in zs:
        c=[c[0]]+[c[i]-z*c[i-1] for i in range(1,len(c))]+[-z*c[-1]]
    return c

def determinant(m):
    if not m.rows: return mp.mpc(1)
    return mp.det(m)

def submat(m,S):
    return mp.matrix([[m[i,j] for j in S] for i in S]) if S else mp.matrix(0,0)

def betas(c,r,L):
    d=[v*r**j for j,v in enumerate(c)]
    n=len(c)-1
    out=[]
    for j in range(L):
        b=mp.conj(d[n-j]) if j<=n else mp.mpc(0)
        out.append(b-sum(d[k]*out[j-k] for k in range(1,min(n,j)+1)))
    return out

def kernel(beta,L):
    return mp.matrix([[(1 if j==k else 0)-sum(beta[j-v]*mp.conj(beta[k-v]) for v in range(min(j,k)+1))
                       for k in range(L)] for j in range(L)])

def exact_checks(us,a):
    n=len(us); r=mp.exp(-a/(2*n)); x=r*r; q=1-x**n; L=max(n,6)
    c=poly(us)
    A=mp.matrix([[r**j*u**j for u in us] for j in range(L)])
    C=mp.matrix([[1/(1-x*mp.conj(u)*v) for v in us] for u in us])
    K=A*C**-1*A.H
    beta=betas(c,r,L)
    J=kernel(beta,L)
    for i,j in itertools.product(range(L),repeat=2): close(K[i,j],J[i,j])
    patterns=0
    prob_sum=0
    for bit in itertools.product((0,1), repeat=6):
        S=[i for i in range(6) if bit[i]]; N0=[i for i in range(6) if not bit[i]]
        P=mp.matrix([[J[i,j]-(1 if i==j and i in N0 else 0) for j in range(6)] for i in range(6)])
        p=(-1)**len(N0)*determinant(P)
        ie=0
        for mask in itertools.product((0,1),repeat=len(N0)):
            T=[j for j,b in zip(N0,mask) if b]
            ie+=(-1)**len(T)*determinant(submat(J,S+T))
        close(p,ie)
        assert p.real > -TOL and abs(p.imag)<TOL
        patterns+=1; prob_sum+=p
    close(prob_sum,1)
    # Direct reciprocal Toeplitz formula by partial fractions, independent of K.
    coef=[1/mp.fprod(1-v/u for j,v in enumerate(us) if j!=i) for i,u in enumerate(us)]
    hs=[sum(coef[i]*mp.conj(coef[j])*(r*mp.conj(v))**d/(1-x*u*mp.conj(v))
            for i,u in enumerate(us) for j,v in enumerate(us)) for d in range(n)]
    Ds=[1]
    for k in range(1,n+1):
        D=mp.matrix([[hs[j-i] if j>=i else mp.conj(hs[i-j]) for j in range(k)] for i in range(k)])
        Ds.append(mp.det(D))
    for k in range(n+1):
        t=determinant(submat(J,list(range(k))))
        close(t,Ds[n-k]/Ds[n])
        assert t.real <= q**k + TOL and abs(t.imag)<TOL
    product=mp.fprod(1-x*u*mp.conj(v) for u in us for v in us)
    close(product,determinant(submat(J,list(range(n)))))
    # Residue expansion of B yields exact beta tail first/second moments.
    d=[v*r**j for j,v in enumerate(c)]
    res=[]
    for i,u in enumerate(us):
        z=1/(r*u)
        num=sum(mp.conj(d[n-j])*z**j for j in range(n+1))
        res.append(num*coef[i])
    first=second=0
    for i,u in enumerate(us):
        for j,v in enumerate(us):
            s=x*u*mp.conj(v)
            w=res[i]*mp.conj(res[j])
            first+=w*s/(1-s)**2
            second+=w*s*(1+s)/(1-s)**3
    close(first,n)
    size=sum(x*u*mp.conj(v)/(1-x*u*mp.conj(v)) for u in us for v in us)
    close((second-n*n)/2,size)
    # Compound-Poisson size PGF: independent finite rank-n Toeplitz normalization ratio.
    t=mp.mpf('.7')
    pgf=mp.fprod((1-x*u*mp.conj(v))/(1-x*t*u*mp.conj(v)) for u in us for v in us)
    truncated=mp.exp(sum(x**m*abs(sum(u**m for u in us))**2*(t**m-1)/m for m in range(1,3001)))
    # Uniformly control the absolute omitted logarithmic tail.
    tail=n*n*x**3001/(3001*(1-x))
    assert abs(mp.log(pgf/truncated)) <= tail+TOL
    return patterns

def cb_check(us,r,M):
    n=len(us)
    A=mp.matrix([[r**j*u**j for u in us] for j in range(M)])
    C=A.H*A; K=A*C**-1*A.H
    Z=mp.det(C)
    total=0; sites=[0]*M; pairs={}
    count=0
    for S in itertools.combinations(range(M),n):
        mat=mp.matrix([[A[i,j] for j in range(n)] for i in S])
        w=abs(mp.det(mat))**2/Z
        close(w,determinant(submat(K,list(S))))
        total+=w; count+=1
        for i in S: sites[i]+=w
        for i,j in itertools.combinations(S,2): pairs[i,j]=pairs.get((i,j),0)+w
    close(total,1)
    for i in range(M): close(sites[i],K[i,i])
    for (i,j),v in pairs.items(): close(v,determinant(submat(K,[i,j])))
    return count

def scale_checks(n,a):
    # N−3 clock plus three fixed nodes; nonnative scale control only.
    extra=[mp.exp(1j*mp.mpf(t)) for t in ('.123','1.437','2.721')]
    c0=poly(extra)
    c=[mp.mpc(0)]*(n+1)
    for j,v in enumerate(c0): c[j]+=v; c[n-3+j]-=v
    r=mp.exp(-a/(2*n)); l=7; x=r*r; q=1-x**n
    beta=betas(c,r,l); K=kernel(beta,l)
    # Test all-pattern determinant ratio against elementary relative perturbation bound.
    delta=max(sum(abs(K[i,j]-(q if i==j else 0)) for j in range(l)) for i in range(l))
    bound=(1+delta/min(q,1-q))**l-1
    for bits in itertools.product((0,1),repeat=l):
        S0=[i for i in range(l) if not bits[i]]
        M=mp.matrix([[K[i,j]-(1 if i==j and i in S0 else 0) for j in range(l)] for i in range(l)])
        p=(-1)**len(S0)*mp.det(M)
        p0=q**(l-len(S0))*(1-q)**len(S0)
        assert abs(p/p0-1)<=bound+TOL
    return float(n*delta)

def main():
    rng=random.Random(2310)
    patterns=0; cb=0; cases=0
    for n in range(2,8):
        for trial in range(4):
            ts=sorted(mp.mpf(str(rng.random()))*2*mp.pi for _ in range(n))
            if trial==0: ts[1]=ts[0]+mp.mpf('1e-5')
            us=[mp.exp(1j*t) for t in ts]
            patterns+=exact_checks(us,mp.mpf('.55')+mp.mpf('1.1')*trial)
            cases+=1
            if n<=4: cb+=cb_check(us,mp.mpf('.8'),9)
    worst=0
    for a in map(mp.mpf,('.4','1','3')):
        for n in (41,201,1681): worst=max(worst,scale_checks(n,a))
    assert worst<5
    print(f'PASS {cases} projection/Toeplitz/size/PGF checks, {patterns} all-pattern controls, {cb} complete finite Cauchy-Binet sets, 1152 scale pattern tests; max N*low-block perturbation {worst:.6g}')
if __name__=='__main__':
    main()
