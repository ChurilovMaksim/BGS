"""Outward integer convolution and rational terminal bounds for the actual b_*."""
from fractions import Fraction as Q
from math import factorial, isqrt
import numpy as np

P=1999999999999999999999999999999999999999784341
H=2048
S=1<<21
PI=Q(3141593,10**6)

def floor(x):
    return x.numerator//x.denominator
def ceil(x):
    return -floor(-x)
def require(test,msg):
    if not test: raise ValueError(msg)
def bump(x):
    z=1/(1-x*x)
    if z>=16: return 0,1
    t=z/16
    cur=a=Q(1)
    for n in range(1,14):
        cur*=-t/n
        a+=cur
    lo,hi=floor(S*a),ceil(S*(a-cur*t/14))
    for _ in range(4):
        lo=lo*lo//S
        hi=(hi*hi+S-1)//S
    return lo,hi

def table():
    # Numpy dot is exact: maximum possible sum < 4096*(2**21)**2 = 2**54.
    a,b=(np.array(z,dtype=np.int64) for z in zip(*(bump(Q(2*k+1-2*H,2*H)) for k in range(2*H))))
    errI=Q(8,3*H*H)
    I0=Q(int(a.sum()),H*S)-errI
    I1=Q(int(b.sum()),H*S)+errI
    errC=Q(9,4*H*H)
    def row(k):
        lo=Q(int(np.dot(a[:2*H-k],a[k:])),H*S*S)
        hi=Q(int(np.dot(b[:2*H-k],b[k:])),H*S*S)
        return max(Q(0),lo-errC),hi+errC
    phi2_up=Q(int(np.dot(b,b)),H*S*S)+Q(9,4*H*H)
    return I0,I1,phi2_up/(2*I0**2),[row(k) for k in range(2*H+1)]

def proof():
    I0,I1,integral_b,C=table()
    dlo,dhi=4*I0**4,4*I1**4
    W1=C[H][1]**2/dlo
    gridmax=max(Q(k,H)*c1/(2*I0**2) for k,(_,c1) in enumerate(C))
    t_weight=gridmax+Q(5,2*H)
    J0=(sum((Q(1,2) if k in (0,2*H) else 1)*min(Q(k,H),1)*x*x for k,(x,_) in enumerate(C))/H-Q(8,3*H*H))/dhi
    # Jensen after u=sqrt(1-s) on 8 equal bins, upper square roots rounded up.
    scale=10**6
    integral=Q(0)
    for k in range(8):
        a,b=Q(k,8),Q(k+1,8)
        z=1+2*PI*(a*a+a*b+b*b)/3
        u=isqrt(ceil(z*scale**2))+1
        integral+=Q(u,4*scale)
    transport=2*PI*t_weight*integral
    newW=W1+Q(5,P)
    clock_root=Q(isqrt(ceil(newW*scale**2))+1,scale)
    deficit=(clock_root+transport*Q(491,10**6))**2-J0+Q(5,P)
    require(I0>Q(".443") and W1<Q(".00738002"),"smoother guards")
    require(t_weight<Q(".12647") and integral<Q("3.36") and transport<Q("2.67"),"Jensen transport guards")
    require(J0>Q(".0206229") and deficit<-Q(".013"),"signed deficit")
    z=Q(255,100)
    ee=sum(z**j/factorial(j) for j in range(21))+z**21/factorial(21)/(1-z/22)
    require(integral_b<Q(".34") and ee<13,"bounded smoother moment")
    e17_lo=sum(Q(17)**j/factorial(j) for j in range(36))
    require(Q(2,25)/e17_lo<Q(4,10**9),"Haar square tail")
    bounded=(2*deficit+Q(4,10**9))/25
    require(bounded<-Q(".001039"),"bounded deficit")
    j1=(sum((Q(1,2) if k in (0,2*H) else 1)*min(Q(k,H),1)*x*x
            for k,(_,x) in enumerate(C))/H+Q(8,3*H*H))/dlo
    w_half=C[H//2][0]**2/dhi
    q=1+Q(1,10**6)
    r_bound=Q(".00012")+Q(".16")*q*q+Q(".00000001")
    require(r_bound<Q(".161"),"nonmaximal return")
    amplitude=1-Q(".161")**2/2
    require(w_half>Q(".05773838") and j1<Q(".0206353"),"nonmaximal calibration")
    require(Q(".05773838")*amplitude**2-Q(".0206353")-Q(5,10**16)>Q(".0356"),
            "nonmaximal signed excess")
    tmax=10*Q(".334")**2
    sinc_lo=1-tmax/6+tmax**2/120-tmax**3/5040
    require(amplitude*sinc_lo/2>Q(".4067"),"nonmaximal void excess")
    print("I enclosure",float(I0),float(I1))
    print("w(1) upper / CUE lower",float(W1),float(J0))
    print("weighted maximum / Jensen / transport",float(t_weight),float(integral),float(transport))
    print("signed deficit / bounded deficit upper",float(deficit),float(bounded))

if __name__=="__main__":
    proof()
