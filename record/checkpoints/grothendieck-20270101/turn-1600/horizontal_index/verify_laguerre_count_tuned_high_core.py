"""Finite exact Beta/count arithmetic and signed duration toy controls.
These do not simulate actual nonlinear primitive phases or chart IVT.
"""
import json, math
from fractions import Fraction as F
import numpy as np
from scipy.special import gammaln

def beta(j):
    return sum((F(math.comb(j,i)*math.factorial(3*i)*math.factorial(3*(j-i)),
                  math.factorial(3*j+1)) for i in range(j+1)),F(0))

# Exact coefficient h_j times the same negative cubic tag class.
coef_cases=0
for j in range(1,31):
    b=[F(1),F(31,4),F(27,4),F(9,8)]
    direct=sum(((-1)**r*b[r]*(-1)**(j-r)/math.factorial(j-r)
                for r in range(min(3,j)+1)),F(0))
    h=sum((b[r]*math.prod(range(j-r+1,j+1)) for r in range(min(3,j)+1)),F(0))
    assert direct==(-1)**j*h/math.factorial(j)
    assert h>0
    assert beta(j)>0
    coef_cases+=1
# Exact rising-basis polynomial zeros.
for a in [F(2,3),F(1),F(4,3)]:
    ans=1-F(31,4)*a+F(27,4)*a*(a+1)-F(9,8)*a*(a+1)*(a+2)
    assert ans==0

def kernel(N,d,D,R=3,maxm=None):
    if maxm is None: maxm=N//2
    m=np.arange(1,maxm+1,dtype=float); t=m/N
    # Degree physical support n=3*j, exact product via gamma ratio.
    # Bounded D used here to avoid floating cancellation artifacts.
    maxj=maxm//(3*d)
    out=np.zeros((R+1,maxm),dtype=np.longdouble)
    out[0,:]=1.
    for j in range(1,maxj+1):
        n=3*j
        idx=m>=n*d
        mm=m[idx]
        logf=(1-n)*np.log(mm)+gammaln(mm-(d-1)*n)-gammaln(mm-d*n+1)
        fj=np.exp(logf).astype(np.longdouble)
        bj=float(beta(j))
        coeff=(np.longdouble(D)*t[idx].astype(np.longdouble)**3)**j * ((-1)**j*bj)
        for r in range(min(R,j)+1):
            out[r,idx]+=coeff*fj/math.factorial(j-r)
    return out*m.astype(np.longdouble)[None,:]

adaptive_cases=0
max_relative_zero=0.
max_chart_ratio=0.
b_range=[float('inf'),0.]
last_tail=[]
for N in [401,1001,5001,20001]:
    d=math.ceil(N**(2/3)/4); D=N**.25
    out=kernel(N,d,D,R=1)
    gmin=math.ceil(N**.75)
    for p in range(math.ceil(1.25*N),math.floor(1.75*N)+1,max(1,N//80)):
        g=1.75*N-p
        if g<gmin: continue
        kmax=math.floor(g); k=np.arange(1,kmax+1)
        w=256*(np.minimum(p+k-1.25*N,1.75*N-p-k)/N)**2
        # Demonstrates exact affine coefficient cancellation in toy duration data.
        # Small synthetic light derivative, not a physical L_N calculation.
        light=.02*(-.4)**k
        A=float(np.dot(w.astype(np.longdouble),out[0,:kmax]+light))
        B=-float(np.dot(w.astype(np.longdouble),out[1,:kmax]))
        assert A>0 and B>0
        b=A/B
        res=float(np.dot(w.astype(np.longdouble),out[0,:kmax]+b*out[1,:kmax]+light))
        max_relative_zero=max(max_relative_zero,abs(res)/A)
        max_chart_ratio=max(max_chart_ratio,D*(1+b)/(D+N**3/g**3))
        b_range=[min(b_range[0],b),max(b_range[1],b)]
        adaptive_cases+=1
    last_tail.append(gmin**5/N**4)
# Finite linear moment system examples. Toy d and D; positivity of
# bounded coefficients and precise zero checked without asymptotic inference.
moment_cases=0; coeffs=[]; max_moment_error=0.
for N,d,D,c0 in [(10001,15,32,.5),(20001,20,45,.5),(50001,35,60,.5)]:
    M=int(c0*N); out=kernel(N,d,D,R=3,maxm=M)
    h=N/D**(1/3); x=np.arange(1,M+1,dtype=np.longdouble)/h
    rows=np.stack([np.asarray(np.sum(out*x[None,:]**s,axis=1)/h**2,float)
                   for s in range(3)])
    b=np.linalg.solve(rows[:,1:],-rows[:,0])
    assert np.all(b>0)
    err=float(np.max(np.abs(rows@np.r_[1.,b])))
    assert err<1e-10
    max_moment_error=max(max_moment_error,err)
    coeffs.append(b.tolist())
    moment_cases+=1
print(json.dumps(dict(status='PASS',coefficient_cases=coef_cases,
 adaptive_cases=adaptive_cases,max_relative_zero=max_relative_zero,
 max_chart_ratio=max_chart_ratio,b_range=b_range,tail_indicator=last_tail,
 moment_cases=moment_cases,moment_coeffs=coeffs,max_moment_error=max_moment_error),
 sort_keys=True))
