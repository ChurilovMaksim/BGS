#!/usr/bin/env python3
"""Exact physical arithmetic at h_105; finite dense controls at explicitly
VARYING couplings for Palm/escape. No statistical sampling, no asymptotic
conclusions from finite numerics, no implicit r/prime assumption."""
from fractions import Fraction as F
from collections import Counter
import argparse, json, math
import numpy as np
from scipy import linalg, sparse, integrate
from scipy.sparse.linalg import expm_multiply

def req(p,msg):
    if not p:
        raise ArithmeticError(msg)

def pell(r):
    h,v=1,0
    for _ in range(r):
        h,v=h+2*v,h+v
    return h

def kernel_counts(n,r):
    a,b,c,d=1,0,0,1
    out=[]
    for j in range(1,r+1):
        a,b,c,d=(3*a+4*c)%n,(3*b+4*d)%n,(2*a+3*c)%n,(2*b+3*d)%n
        t=math.gcd(1-a,b,c,1-d)
        m=n*n if t==0 else math.gcd(n,t)*math.gcd(n,abs((1-a)*(1-d)-b*c)//t)
        req(m==pell(math.gcd(r,j))**2,"Smith versus Pell")
        out.append(m)
    return out

def split_ranks(r):
    n,v=1,0
    for _ in range(r):
        n,v=n+2*v,n+v
    c=2*v%n
    lam=(3+2*c)%n
    req(c*c%n==2%n and lam*(3-2*c)%n==1%n,"Pell split")
    D=kernel_counts(n,r)
    dlist=[j for j in range(1,r+1) if r%j==0]
    cycles={}
    for d in dlist:
        g=math.gcd(pow(lam,d,n)-1,n)
        req(g*g==D[d-1],"split-dilation versus Smith count")
        rest=g-sum(k*z for k,z in cycles.items() if d%k==0)
        req(rest>=0 and rest%d==0,"permutation cycle count")
        cycles[d]=rest//d
    return [sum(c for d,c in cycles.items() if l%(r//d)==0) for l in range(r)]

def exact():
    n=pell(105)
    x,y=1,1
    for _ in range(2,106):
        x,y=y,2*y+x
    req(y==n==7769927470067109254612252866121474934193,"dimension")
    Z=kernel_counts(n,105)
    S=sum(Z[:-1])
    rank=n//105-pell(35)
    p=(n*n+S)//105-n
    req(105*(p+n)==n*n+S and S==311363698976169246774959816,"Parseval count")
    req(p==574969265620033037922004182268395934075941192986320925646683998848949386546960,"pair count")
    width=F(8*n*n,15*10**80)
    req(width<F(322,1000) and rank>10**37,"physical arc/rank")
    req(105*(1+width)<139,"finite physical hit bound")
    sig2=F(1650797,4000000); b=F(6,5)
    req(sig2<F(5,12) and sig2<F(643,1000)**2 and b*b/(2*sig2)>F(216,125),"Gaussian tail constants")
    req(sum(F(216,125)**k/math.factorial(k) for k in range(6))>F(50,9),"rational exponential bound")
    void=1-F(48,125)-F(1286,3000)*F(9,50)
    req(void>F(53,100),"unit microscopic void separation")
    ranks=split_ranks(105)
    req(sum(ranks)==n and sum(z*(z-1) for z in ranks)==p,"rank count")
    triple=sum(z*(z-1)*(z-2) for z in ranks)
    req(triple==42547328489384828976175684368571626094626265431458305892508782775530020955158669641310337133308902428994312063052976,"rank triple")
    return {'distinct_varying_coupling_void_lower_bound':str(void), 'exact_rank_classes_ranks_multiplicities':sorted(Counter(ranks).items()),
            'ordered_close_triples':str(triple),'scope':'literal fixed pin via exact integer geometry' ,'N':str(n),'r':105,
            'physical_hit_probability_upper':'139/N','diameter_upper_approx':float(width),'integer_lower_rank':str(rank),
            'k1_large_gaps':105,'distinct_ordered_close_pairs':str(p),
            'smallest_to_largest_proper_Pell_kernel_multiplicities':sorted(Counter(map(math.isqrt,Z[:-1])).items())}

def model(n):
    j=np.arange(n)
    c=np.cos(14*np.pi*j/n)
    R=(1-c)*(1+np.cos(2*np.pi*j/n))
    diag=c+(R/10)+(R*np.sin(2*np.pi*j/n)/100)-.1
    inv2,inv8=pow(2,-1,n),pow(8,-1,n)
    rows=[j];cols=[j];data=[diag]
    for ell in (-1,1):
        rows.append(j);cols.append((j+ell)%n)
        data.append((-3-4j*ell)*R[(j+inv2*ell)%n]/1000)
    A=sparse.coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)).tocsr()
    zz=np.exp(2j*np.pi*j/n)
    x=j[:,None];y=j[None,:]
    U=zz[(-inv8*(3*x*x-2*x*y+3*y*y))%n]/math.sqrt(n)
    return A,U

def angles(A,M,t):
    z=linalg.eigvals(expm_multiply(1j*t*A,M),overwrite_a=True,check_finite=False)
    req(np.max(abs(abs(z)-1))<2e-11,"unitary spectrum residual")
    return np.sort(np.angle(z)%(2*np.pi))

def gap_control(A,M,r):
    n=len(M)
    bare=linalg.eigvals(M,check_finite=False)
    phase=np.trace(M)
    req(abs(abs(phase)-1)<1e-12,"canonical projective phase")
    labels=np.rint(np.angle(bare/phase)*r/(2*np.pi)).astype(int)%r
    req(np.array_equal(np.bincount(labels,minlength=r),split_ranks(r)),"all bare ranks")
    t=1/(4*n)
    x=angles(A,M,t)*n/(2*np.pi)
    expected=sum(kernel_counts(n,r))//r-n
    count=0
    for Z in np.array_split(x,max(1,(n+127)//128)):
        d=abs(Z[:,None]-x[None,:])
        count+=int(np.sum(np.minimum(d,n-d)<=1))
    req(count-n==expected,"threshold pair count")
    maxk=int(n//r-max(pell(math.gcd(r,j)) for j in range(1,r)))
    ks=sorted({1,min(3,maxk),min(7,maxk),maxk})
    for k in ks:
        distances=np.concatenate((x,x+n))[k:k+n]-x
        req(np.count_nonzero(distances>1)==r*k,"kth neighbor count")
        req(np.all((distances<1/6+1e-8)|(np.abs(distances-n/r)<1/6+1e-8)),"two-band gap geometry")
    return {'scope':'resolvable finite control tau=1/(4 N^2), not literal pin','r':r,'N':n,
            'threshold_ordered_pairs':expected,'successor_orders_tested':ks}

def limiting_moments(a,comb):
    w=a*a*(1650797/4000000)
    # Test f(x)=exp(-x^2/2). Uniform second moments suffice to pass from
    # compactly supported approximants; Gaussian lattice tails are summable.
    if not comb:
        return (1/math.sqrt(1+2*w),1/math.sqrt((1+w)*(1+3*w)))
    def cloud(z):
        return sum(math.exp(-(2*math.pi*k-math.sqrt(w)*z)**2/(2*(1+w)))
                   for k in range(-9,10))/math.sqrt(1+w)
    out=[]
    for p in (1,2):
        v,e=integrate.quad(lambda z:math.exp(-z*z/2)*cloud(z)**p/math.sqrt(2*math.pi),
                           -12,12,epsabs=1e-13)
        out.append(v)
    return out

def measure_check(r,A,M,c0,clock):
    n=len(M)
    t=c0/math.sqrt(r) if clock else c0*math.sqrt(r)/n
    th=angles(A,M,t)
    gaps=np.diff(np.r_[th,th[0]+2*np.pi])*n/(2*np.pi)
    q=math.exp(-2/n)
    scale=r if clock else n
    obs=[]
    poisson=0.
    for block in np.array_split(th,max(1,(n+127)//128)):
        d=(block[:,None]-th[None,:]+np.pi)%(2*np.pi)-np.pi
        w=scale*d
        obs.extend((r/n*np.sum(np.exp(-.5*w*w),axis=1)).tolist())
        poisson+=np.sum((1-q*q)/((1-q)**2+4*q*np.sin(.5*d)**2))
    E1=float(np.mean(obs)); E2=float(np.mean(np.asarray(obs)**2))
    v1,v2=limiting_moments(c0,clock)
    # The uncentered Palm second moment is not the squared mean.
    req(E2>=E1*E1-2e-12 and v2>v1*v1, "Palm variance")
    occ=float(np.minimum(1,gaps).sum()/n)
    tail=float(np.mean(gaps>=1))
    req(tail<=occ+2e-13,"gap tail <= occupation")
    return {'scope':'changing coupling dense diagnostic, not fixed pin','r':r,'N':n,
            'scale':'r (clock)' if clock else 'N (mean/radians)',
            'input_a_or_kappa':c0,'a':t*math.sqrt(r),'kappa':n*t/math.sqrt(r),
            'Palm_mean_and_second':[E1,E2],'Gaussian_or_comb_prediction':[v1,v2],
            'scaled_Abel_s1':float((r/n)*(.5*poisson/n**2-.5)),
            'unit_mean_interval_occupation':occ,'fraction_of_gaps_at_least_one_mean':tail}

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--indices',type=int,nargs='*',default=[5,7,9])
    ns=ap.parse_args()
    if any(r not in (5,7,9) for r in ns.indices):
        ap.error("finite dense cap r=5,7,9; use --indices alone for only exact arithmetic")
    print(json.dumps(exact()),flush=True)
    for r in ns.indices:
        A,M=model(pell(r))
        for obj in (gap_control(A,M,r),measure_check(r,A,M,1.,False),measure_check(r,A,M,1.,True)):
            print(json.dumps(obj),flush=True)
