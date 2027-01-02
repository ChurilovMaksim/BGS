#!/usr/bin/env python3
"""Independent exact high-order hook vs Beta moments and small-disk flat model."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import comb,factorial,ceil
import mpmath as mp
import random,json
rng=random.Random(41017)
C={}
def check(k,cond):
    C[k]=C.get(k,0)+1
    if not cond: raise RuntimeError(k)
def exp_series(Z,n,sgn=False):
    a=[F(1)]
    for k in range(1,n+1):
        a.append(sum(((-1)**(j-1) if sgn else 1)*Z[j]*a[k-j] for j in range(1,k+1))/k)
    return a
def hooked(h,e,k,wrong=False):
    return sum(((-1)**r if wrong else 1)*sum((-1)**p*h[k-r+p]*e[r-p] for p in range(r+1))/ (k*comb(k-1,r)) for r in range(k))
def beta(h,e,k):
    return sum(h[i]*e[k-i]*F(factorial(i)*factorial(k-i),factorial(k+1)) for i in range(k+1))
def exact_h_flat(D,n):
    # exp(Dz)(1-z)^D/(1-z^3)^D
    h=[]
    for k in range(n+1):
        h.append(sum(F((-1)**i*comb(D,i)*comb(D+j-1,j)*D**(k-i-3*j),factorial(k-i-3*j))
               for i in range(min(D,k)+1) for j in range((k-i)//3+1)))
    return h
def main():
    n=72; wrong_witness=0
    for _ in range(5):
        Z=[F(0),F(0)]+[F(rng.randint(-8,8),rng.randint(1,5)) for _ in range(n-1)]
        h=exp_series(Z,n);e=exp_series(Z,n,True)
        for k in range(1,n+1):
            a=beta(h,e,k);check('exact_hook_beta_1_to_72',hooked(h,e,k)==a)
            if hooked(h,e,k,True)!=a:wrong_witness+=1
        check('zero_1_2',beta(h,e,1)==beta(h,e,2)==0)
    mp.mp.dps=90; maxerr=mp.mpf(0); rate=[]
    for D in [1,4,9,16,25,100]:
        n=100;Z=[F(0),F(0)]+[F(D*(3*(k%3==0)-1)) for k in range(2,n+1)]
        h=exp_series(Z,n);e=exp_series(Z,n,True)
        for a,b in zip(h,exact_h_flat(D,n)): check('flat_h_closed_series',a==b)
        a=[F(0)]+[beta(h,e,k) for k in range(1,n+1)]
        for z in [mp.mpf('.04'),mp.mpf('.08'),mp.mpf('.12')]:
            approx=mp.fsum(mp.mpf(v.numerator)/v.denominator*z**k for k,v in enumerate(a))
            H=lambda x: mp.exp(D*x)*(1-x)**D/(1-x**3)**D
            exact=mp.quad(lambda u: H(z*(1-u))/H(-z*u)-1,[0,1])
            err=abs(approx-exact)/max(1,abs(exact));maxerr=max(err,maxerr)
            check('independent_large_order_series_quadrature',err<mp.mpf('1e-36'))
    for D in [256,512,1024,2048]:
        z=mp.mpf('.12'); f=z+mp.log(1-z+z*z)
        Hlog=lambda x:D*(x-mp.log(1+x+x*x))
        g=mp.quad(lambda u:mp.exp(Hlog(z*(1-u))-Hlog(-z*u))-1,[0,1])
        r=mp.log(g)/D;rate.append(str(r));check('positive_exponential_rate',0<r<f)
    # Exact duration ratio tested at genuine slow cutoff and adverse fast cutoff.
    biggest=F(0)
    for N in [10000,100000,1000000]:
        eps=F(1,100);m=3*N//2
        for k in [3,6,9,12]:
            d=ceil((1-eps)*m/k);s=m-k*d;z=eps*m/N
            if s<0:continue
            product_exact=F(factorial(k-1)*comb(s+k-1,k-1),N**(k-1))
            product_direct=F(1)
            for j in range(1,k):product_direct*=F(s+j,N)
            check('duration_factorial_normalization',product_exact==product_direct)
            rel=abs(product_exact/z**(k-1)-1);biggest=max(rel,biggest)
    check('adverse_wrong_hook_residue_sign',wrong_witness>100)
    print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'wrong_hook_sign_separations':wrong_witness,'max_scaled_small_disk_model_error':str(maxerr),'flat_D_log_rate_256_512_1024_2048':rate,'duration_max_test_relative':str(float(biggest)),'scope':'exact abstract class/Beta coefficient high k and flat model numerical disk; no growing native transfer simulation'},indent=2,sort_keys=True))
if __name__=='__main__':main()
