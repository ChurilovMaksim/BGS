"""Finite/replay controls only. Does not prove a spectral limit. Python without -O."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools, math, random, json
from collections import Counter
import numpy as np
from mpmath import mp

def dist(i,j,n):
    r=(i-j)%n
    return min(r,n-r)

def cross(x,c,d):
    n=len(x); inside=[dist(i,c,n)<=d for i in range(n)]
    return sum((F(x[i]*x[j],(1+dist(i,j,n))**2) for i in range(n) for j in range(n) if inside[i]!=inside[j]),F())

def replay(count):
    rng=random.Random(310129)
    for n in range(3,10):
        for r in itertools.product(range(2),repeat=n):
            x=[u*(1+(i%3)) for i,u in enumerate(r)]; q=sum(y*y for y in x)
            if not q:continue
            c=x.index(max(x))
            for d in (1,2):
                v=[cross(x,c,k) for k in range(d,2*d+1)]
                mean=sum(v,F())/(d+1)
                bd=q*sum((F(min(i,d+1),d+1)/(i+1)**2 for i in range(1,1+n//2)),F())*2
                assert min(v)<=mean<=bd
                count["exact_radius_average"]+=1
                for j in range(n):
                    assert sum(x[i]*x[(i+j)%n] for i in range(n))<=q
                    count["exact_cyclic_shift"]+=1
    # Sparse active arrays on a large cycle; rational kernel with true wrapped distances.
    for _ in range(100):
        n=317; h=2; d=h**4
        active={i:rng.randint(1,40) for i in rng.sample(range(n),rng.randint(3,19))}
        r2=sum(a*a for a in active.values()); m=max(active.values()); qq=[]; beta=[]; removed=0
        while active and max(active.values())**2*h**2>sum(a*a for a in active.values()):
            q=sum(a*a for a in active.values()); c=max(active,key=active.get)
            def value(j):
                I=[i for i in active if dist(i,c,n)<=j]
                O=[i for i in active if dist(i,c,n)>j]
                return 2*sum((F(active[i]*active[k],(1+dist(i,k,n))**2) for i in I for k in O),F())
            z=min(range(d,2*d+1),key=value); v=value(z)
            rem=[i for i in active if dist(i,c,n)<=z]; loss=sum(active[i] for i in rem)
            for i in rem:del active[i]
            assert loss**2 <= (4*d+1)*q
            assert h*h*sum(a*a for a in active.values()) <= (h*h-1)*q
            qq.append(q);beta.append(v);removed+=loss
            count["adaptive_peel_steps"]+=1
        assert sum(qq)<=h*h*r2 and (not active or max(active.values())**2*h*h<=sum(a*a for a in active.values()))
        assert removed**2 <= (4*d+1)*4*h**6*m*m
        bound=2*sum((F(min(i,d+1),d+1)/(1+i)**2 for i in range(1,n//2+1)),F())
        assert sum(beta,F()) <= h*h*r2*bound
        count["exact_complete_peelings"]+=1
    # If finitely many comparable large bins are kept, normalizing cannot erase fourth chaos.
    for k in range(1,20):
        for n in (k+2,2*k+3,4*k+9):
            b=n**2; rr=n+k*b*b
            assert F(b*b,rr)*k>=F(1,2)
            count['separated_finite_cluster_obstructions']+=1

def fan(ph,n,j,count,field,rng):
    ph=np.asarray(ph,dtype=float); labels=len(ph); t=j/n
    w=np.exp(-2j*np.pi*np.outer(np.arange(j),ph)).conj().T
    A=w@w.conj().T/n
    vals=np.maximum(np.linalg.eigvalsh(A),0)[::-1]
    d=np.bincount((np.floor(n*ph).astype(np.int64)%n),minlength=n)
    dl=np.sort(d)[::-1]
    B=math.ceil(8*t)+1
    lo=t/(2*B); hi=t*math.ceil(1/t+4*math.pi)+1e-8
    for s in range(1,labels+1):
        dv=dl[:s].sum();sv=sum(vals[:s]);assert lo*dv-1e-7<=sv<=hi*dv+1e-7
        count[field+'_Ky_Fan']+=1
    for p in (1,1.3,2,3,4,5.75,8):
        v=np.linalg.norm(vals,ord=p);v0=np.linalg.norm(d,ord=p)
        assert v0*lo-1e-7<=v<=v0*hi+1e-7
        count[field+'_Schatten']+=1
    sel=rng.random(labels)<0.48
    loA=A*(sel[:,None]&sel[None,:]);hiA=A*((~sel)[:,None]&(~sel)[None,:]);off=A-loA-hiA
    assert np.abs(np.trace(loA@hiA))<1e-8
    assert np.abs(2*np.linalg.norm(A[np.ix_(sel,~sel)])**2-np.linalg.norm(off)**2)<1e-7
    z=rng.normal(size=labels)+1j*rng.normal(size=labels)
    theta=lambda K: np.vdot(z,K@z)-np.trace(K)
    assert abs(theta(A)-theta(loA)-theta(hiA)-theta(off))<1e-6
    count[field+'_split_and_cross']+=1

def physical(N):
    mp.dps=112; I=mp.j; pi=mp.pi
    # Actual raw Fourier coefficients via exact-degree sample quadrature; no shifted ordinary symbol here.
    q=31; p=5; ca=mp.mpf(-3)/5;sa=mp.mpf(4)/5
    er=lambda x:mp.exp(2*pi*I*x)
    t2=pow(2,-1,N); t8=pow(8,-1,N); A=mp.matrix(N); roots=[er(mp.mpf(j)/N) for j in range(N)]
    # Only l=-1,0,1. Fourier in q of finite trig polynomials, degree <=9.
    for l in (-1,0,1):
        qs=[]
        for i in range(q):
            a=2*pi*i/q;r=(1-mp.cos(7*a))*(1+mp.cos(a))
            if l==0:y=mp.cos(7*a)+r/10+r*mp.sin(a)/100-mp.mpf(1)/10
            else:y=r*(ca-I*l*sa)/200
            qs.append(y)
        for k in range(-9,10):
            coeff=sum(qs[i]*er(-mp.mpf(k*i)/q) for i in range(q))/q
            for x in range(N):A[x,(x+l)%N]+=coeff*roots[(k*(x+t2*l))%N]
    M=mp.matrix(N)
    for x,y in itertools.product(range(N),repeat=2):M[x,y]=roots[(-t8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
    assert mp.mnorm(A-A.H,'inf')<mp.mpf('1e-105')
    U=mp.expm(I*mp.mpf('1e-80')*N*A)*M
    assert mp.mnorm(U-M,'inf')>mp.mpf('1e-82') and mp.mnorm(U.H*U-mp.eye(N),'inf')<mp.mpf('1e-105')
    eig=mp.eig(U,left=False,right=False)
    assert max(abs(abs(j)-1) for j in eig)<mp.mpf('1e-100')
    for h in range(1,2*N+1):
        e=sum(z**h for z in eig)
        UU=U**h;assert abs(e-sum(UU[i,i] for i in range(N)))<mp.mpf('1e-96')
    return [float((mp.arg(z)/(2*pi))%1) for z in eig]

def run():
    count=Counter();replay(count);rng=np.random.default_rng(411)
    for n in range(5,68,4):
        for ph in (rng.random(n),np.arange(n)/n,np.floor(rng.random(n)*3)/3,rng.random(n)**8):
            for j in (max(1,n//3),n,2*n):
                fan(ph,n,j,count,'synthetic',rng)
    for n in (3,5,7,9):
        pp=physical(n)
        for j in (2,n,2*n):fan(pp,n,j,count,'literal_112dps_spectrum',rng)
        count["literal_high_precision_power_sum_crosschecks"]+=2*n
    return {"status":"PASS","counts":dict(sorted(count.items())),"boundary":"Exact finite counts/rational peeling and adversarial scales, floating Ky Fan/Schatten/Gram controls, 4 actual spectra with 112-digit kick and power checks; not a limiting-law computation."}
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
