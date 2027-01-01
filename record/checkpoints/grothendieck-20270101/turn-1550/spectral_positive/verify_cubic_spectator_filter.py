#!/usr/bin/env python3
import json, math, mpmath as mp
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
mp.mp.dps=100

def mu(c):return 2*quad(lambda r:(1-r/c)*np.sinc(r)**2,0,c)[0]
cstar=brentq(lambda c:mu(c)-.5,.5,.625)
# Tensor Gauss-Legendre direct triple sinc integral for nu.
g,w=np.polynomial.legendre.leggauss(40);a=(g+1)*cstar/2;w=w*cstar/2
nu=np.einsum('a,b,c,ab,bc,ca->',w,w,w,np.sinc(a[:,None]-a[None,:]),np.sinc(a[:,None]-a[None,:]),np.sinc(a[:,None]-a[None,:]))/cstar
assert nu<cstar/2
alpha0=(1.25-4*nu)/3;assert alpha0>0
# Exact rational support-aware Pascal including n=0 boundary jump.
checks=0
N=53;d=4
F={(0,0):Q(2),(0,1):Q(-3),(1,0):Q(5),(2,1):Q(7,3),(3,2):Q(-4,5)}
def B(q,n):
    if q<d*n:return Q(0)
    return Q(math.factorial(n)*math.comb(q-d*n+n,n),N**n)
def C(q,j):return sum(c*B(q-d,n)*B(j,m) for (n,m),c in F.items())/N
for q in range(0,35):
    for j in range(0,20):
        rhs=sum(c*n*B(q-2*d,n-1)*B(j,m) for (n,m),c in F.items() if n)/N**2
        if q==d:rhs+=sum(c*B(j,m) for (n,m),c in F.items() if n==0)/N
        assert C(q,j)-C(q-1,j)==rhs,(q,j)
        checks+=1

# Toy exact zero-first-two-degree analytic field, numerical moving rescaled raw filter.
alpha=mp.mpf('.7');beta=mp.mpf('.03');rows=[]
for W in (256,1024,4096):
    d=W**2;N=W*d;D=mp.mpf(W)/80;L=D**(mp.mpf(1)/3);K=int(12*D)+30
    def series(sign):
        a=[mp.mpf(1)]
        for k in range(1,K+1):
            v=mp.mpf(0)
            if k>=3:v-=3*alpha*a[k-3]
            if k>=4:v+=4*sign*beta*a[k-4]
            a.append(D*v/k)
        return a
    H=series(1);E=series(-1)
    def trans(Q0,b,a):
        if Q0==0:return mp.mpf(b==1)
        z=mp.mpf(Q0)/N;terms=[mp.mpf(1)]
        for k in range(1,K+1):
            if Q0-d*k+b-1<0:break
            f=mp.exp(-k*mp.log(Q0)+mp.loggamma(Q0-(d-1)*k+b)-mp.loggamma(Q0-d*k+b))
            terms.append(a[k]*z**k*f)
        return mp.fsum(terms)
    for x,y in ((0,0),(.25,.5),(.5,.75),(1,1),(1.2,.4)):
        q=max(1,int(mp.mpf(x)*N/L));j=int(mp.mpf(y)*N/L)
        val=trans(q,0,H)*trans(j,1,E)
        expected=mp.exp(-alpha*(mp.mpf(x)**3+mp.mpf(y)**3));err=abs(val/expected-1)
        assert val>0 and err<mp.mpf('.12'),(W,x,y,err)
        rows.append({'W':W,'D':float(D),'x':x,'y':y,'value':float(val),'expected':float(expected),'relative_error':float(err)})
out={'status':'PASS','cstar':cstar,'nu':float(nu),'alpha_divided_by_mask_p_cubed':float(alpha0),'exact_pascal_support_jump_controls':checks,'toy_rescaled_filter_rows':rows,'max_toy_relative_error':max(r['relative_error'] for r in rows),'scope':'toy analytic zero quadratic pressure moving rows plus exact support algebra; no finite native global trace claim'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='toy_rescaled_filter_rows'}))
