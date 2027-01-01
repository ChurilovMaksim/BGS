"""Finite exact algebra and numerical signed gamma-localization proxies.
No native spectral or physical flight numerical claim."""
from math import comb,ceil,pi
from fractions import Fraction as F
import mpmath as mp
import numpy as np
from collections import Counter
import json

def req(x,lab):
    if not x: raise RuntimeError(lab)

def bi(Q,n,d,b):
    return comb(Q-d*n+n+b-1,n) if Q-d*n+b-1>=0 else 0

def rawweight(Q,n,d,b):
    return F(bi(Q,n,d,b)*mp.factorial(n).__int__(),Q**n) if Q else F(int(n==0))

cnt=Counter();adv=Counter()
# Exact q Pascal and shared monomial multipliers (using scaled N powers).
for N in (31,67,103):
    for d in (2,3,7):
        for q in range(2*d+1,N,3):
            for j in (0,1,7,17,29):
                for l in range(1,6):
                    for r in range(5):
                        k=l+r
                        a=F(1,N**k)*mp.factorial(l).__int__()*mp.factorial(r).__int__()*bi(q,l,d,0)*bi(j,r,d,1)
                        # use exact scale rather than rawweight at zero
                        x=rawweight(q,l,d,0)*F(q,N)**l*rawweight(j,r,d,1)*F(j,N)**r
                        req(a==x,('c1',N,d,q,j,l,r))
                        b=F(1,N**k)*mp.factorial(l-1).__int__()*mp.factorial(r+1).__int__()*bi(q,l-1,d,0)*bi(j,r+1,d,1)
                        y=rawweight(q,l-1,d,0)*F(q,N)**(l-1)*rawweight(j,r+1,d,1)*F(j,N)**(r+1)
                        req(b==y,('c2',N,d,q,j,l,r))
                        cnt['shared_principal']+=2
                        n=l-1
                        c=F(k,N**k)*mp.factorial(n).__int__()*mp.factorial(r).__int__()*bi(q-d,n,d,1)*bi(j,r,d,1)
                        z=F(k,N)*rawweight(q-d,n,d,1)*F(q-d,N)**n*rawweight(j,r,d,1)*F(j,N)**r
                        req(c==z,('cut',N,d,q,j,l,r))
                        cnt['cutoff_euler']+=1
                        prev=F(k,N**k)*mp.factorial(n).__int__()*mp.factorial(r).__int__()*bi(q-d-1,n,d,1)*bi(j,r,d,1)
                        if n:
                            dif=F(k*n,N*N)*rawweight(q-2*d,n-1,d,1)*F(q-2*d,N)**(n-1)*rawweight(j,r,d,1)*F(j,N)**r
                        else:dif=F(0)
                        req(c-prev==dif,('pascal',N,d,q,j,l,r,c-prev,dif))
                        cnt['pascal']+=1
                        if q-d*n>=1 and r:
                            wrong=F(k,N)*rawweight(q-d,n,d,0)*F(q-d,N)**n*rawweight(j,r,d,1)*F(j,N)**r
                            if c!=wrong:adv['wrong_cutoff_b']+=1
# Gamma interpolation matches exact products for all physical integers, including zeros.
mp.mp.dps=70
for Q in (100,1031,30007,1000001):
    for d in (2,5,21):
        for b in (0,1):
            for n in range(0,min(40,(Q+b-1)//d+1)):
                f=mp.exp(mp.loggamma(Q-(d-1)*n+b)-mp.loggamma(Q-d*n+b)-n*mp.log(Q))
                ex=F(bi(Q,n,d,b)*mp.factorial(n).__int__(),Q**n)
                req(abs(f-mp.mpf(ex.numerator)/ex.denominator)<mp.mpf('1e-60'),('gamma',Q,d,b,n))
                cnt['gamma_interp']+=1
# Complex signed kernels, use exact analytic negative-integer extension.
kernel=[]
for W in (100,400,1600,6400):
    d=300;Q=W*d;M=int(.08*W)+.5;L=max(1,int(.05*W));B=16384
    arr=np.zeros(B,dtype=np.complex128)
    for n in range(-int(M),int(M)+1):
        f=mp.exp(mp.loggamma(Q-(d-1)*n)-mp.loggamma(Q-d*n)-n*mp.log(Q))
        P=(1-mp.power(mp.mpf(n)/M,2*L))**2
        arr[n%B]=float(f*P)
    z=np.fft.fft(arr);theta=2*pi*np.minimum(np.arange(B),B-np.arange(B))/B
    l1=np.mean(np.abs(z));moment=np.mean(np.abs(z)*theta)*np.sqrt(W)
    tail=max(np.abs(z)[theta>=.5]);mean=np.mean(z)
    req(abs(mean-1)<1e-12 and l1<3 and moment<5,('kernel',W))
    kernel.append({'W':W,'l1':round(float(l1),10),'scaled_angle_moment':round(float(moment),8),'tail_theta_ge_half':float(tail)})
    cnt['kernel']+=1
# Exact transformed ideal H proxy, with optional negative tag; signed summation
# includes huge intermediate coefficients. H is not a native connector.
mp.mp.dps=150
def coeffs(D,p,Z5,K,dual=False):
    a=[mp.mpf(1)]
    def at(j):return a[j] if j>=0 else mp.mpf(0)
    for n in range(1,K+1):
        if dual: val=-p*(n-1)*at(n-1)-D*p*p*at(n-2)+Z5*at(n-5)+p*Z5*at(n-6)
        else:val=p*(n-1)*at(n-1)+D*p*p*at(n-2)+Z5*at(n-5)-p*Z5*at(n-6)
        a.append(val/n)
    return a
def fprod(Q,n,d,b):
    if Q-d*n+b-1<0:return mp.mpf(0)
    return mp.exp(mp.loggamma(Q-(d-1)*n+b)-mp.loggamma(Q-d*n+b)-n*mp.log(Q))
def evaluate(a,b,N,d,q,j,K):
    u=mp.mpf(q)/N;v=mp.mpf(j)/N
    av=[a[n]*u**n*fprod(q,n,d,0) for n in range(K+1)]
    if j:
        bv=[b[n]*v**n*fprod(j,n,d,1) for n in range(K+1)]
    else:bv=[mp.mpf(1)]+[mp.mpf(0)]*K
    ps=[];aps=[];s=mp.mpf(0); ss=mp.mpf(0)
    for x in bv:
        s+=x;ss+=abs(x);ps.append(s);aps.append(ss)
    val=sum(av[n]*ps[K-n] for n in range(K+1))
    return val,sum(abs(av[n])*aps[K-n] for n in range(K+1))
examples=[]
for N,D in ((10**9,3),(10**12,6),(10**15,10)):
    d=ceil(N**(2/3)/4);p=mp.mpf('.12');K=650
    q=5*N//4;j=N//3
    a=coeffs(D,p,0,K);b=coeffs(D,p,0,K,True)
    vp,en=evaluate(a,b,N,d,q,j,K)
    at=coeffs(D,p,-5*D,K);bt=coeffs(D,p,-5*D,K,True)
    vt,ent=evaluate(at,bt,N,d,q,j,K)
    req(vp>1 and abs(vt)<mp.mpf('.01'),('signed probe',N,D,vp,vt))
    req(ent>100,('actual cancellation proxy',N,D,ent))
    examples.append({'N':N,'D':D,'positive_R':float(vp),'tag_R':float(vt),'tag_absolute_coeff_envelope':float(ent)})
    cnt['signed_gamma_proxy']+=1
# Positive H bulk coefficients for fine ideal pressure, and exact monotonic product ratios.
for D in (100,300,900):
    p=mp.mpf('.24');U=mp.mpf('1.4');K=2500
    # positive ideal H exp[D h_p], no assertion of actual H positivity outside bulk
    aa=[mp.mpf(1),mp.mpf(0)]
    for n in range(2,K+1):aa.append((p*(n-1)*aa[n-1]+D*p*p*aa[n-2])/n)
    mu=D*(p*U)**2/(1-p*U)
    mass=sum(aa[n]*U**n for n in range(K+1))
    cut=mp.mpf('.07')*D
    bulk=sum(aa[n]*U**n for n in range(K+1) if abs(n-mu)<=cut)
    req(bulk/mass>mp.mpf('.4'),('bulk',D))
    cnt['fine_bulk_proxy']+=1
print(json.dumps({'counts':dict(cnt),'adverse':dict(adv),'kernel':kernel,'signed_examples':examples,'pass':True},sort_keys=True))
