"""Deterministic finite quadrature and exact moment tests for Jacobi Beta-duality.
Not a native spectral evaluation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
from scipy.special import roots_jacobi, poch
import itertools, math, json, fractions
stats={"phase_exact":0,"phase_quad":0,"power":0,"beta":0,"factor":0,"linear":0,"quadratic":0,"ratio":0,"all_order":0,"root_factor":0,"radial":0}
mx={}
def record(k,v):
    assert np.isfinite(v)
    stats[k]+=1;mx[k]=max(mx.get(k,0),float(v))
def chk(k,a,b,tol=3e-10):
    e=abs(a-b)
    assert e<=tol*max(1,abs(a),abs(b)), (k,a,b,e)
    record(k,e)
def beta_quad(p,q,n=18):
    x,w=roots_jacobi(n,q-1,p-1)
    return (x+1)/2,w/w.sum()
def dir_quad(params,n):
    if len(params)==1: return np.ones((1,1)),np.ones(1)
    p=params[0];q=sum(params[1:]); x,w=beta_quad(p,q,n)
    tail,tw=dir_quad(params[1:],n)
    arr=np.c_[np.repeat(x,len(tw)),(1-np.repeat(x,len(tw)))[:,None]*np.tile(tail,(len(w),1))]
    return arr,np.repeat(w,len(tw))*np.tile(tw,len(w))
def phase_quad(N,n=100):
    ph=2*np.pi*(np.arange(n)+.371)/n
    w=np.sin(ph/2)**(N-1)
    return 1-np.exp(1j*ph),w/w.sum()
def q(a,z):return z*a/(1-z*a)
def prod(a,z):return np.prod(1-z*a)
def combos(w,lam,ww,lw):
    # weighted lambda and w product grid
    return np.repeat(w,len(lam),axis=0),np.tile(lam,len(w)),np.repeat(ww,len(lam))*np.tile(lw,len(w))
def partitions(seq):
    if not seq:
        yield []
    else:
        first,*rest=seq
        for p in partitions(rest):
            yield [[first]]+p
            for j in range(len(p)):
                yield p[:j]+[[first]+p[j]]+p[j+1:]
for N in [3,5,7,11,41]:
    h=(N-1)//2;M=h+1
    lam,lw=phase_quad(N, max(100,N+40))
    for k in range(10):
        for l in range(9):
            c=fractions.Fraction(math.comb(2*h+k+l,h+k),math.comb(2*h,h))
            b=fractions.Fraction(math.prod(range(N,N+k+l)),math.prod(range(M,M+k))*math.prod(range(M,M+l)))
            assert c==b;record("phase_exact",0)
            val=np.dot(lw,lam**k*lam.conj()**l)
            # absolute error scales with large moments, report relative
            er=abs(val-float(b))/max(1,float(b))
            assert er<1e-11;record("phase_quad",er)
for N in [3,5]:
    h=(N-1)//2;M=h+1
    a=np.exp(1j*np.linspace(.13,5.51,N)**1.07)
    w,ww=dir_quad([1]*N,16 if N==3 else 10)
    lam,lw=phase_quad(N,96)
    W,L,P=combos(w,lam,ww,lw)
    z=.28*np.exp(.3j);u=.19*np.exp(-.4j);z2=.24*np.exp(.6j);u2=.12*np.exp(.2j)
    x=q(a,z);d=q(a,u)-x;y=q(a.conj(),.22*np.exp(.8j))
    X=W@x;Y=W@y
    chk("power",np.dot(P,(1+L*X)**(-M)*(1+L.conj()*Y)**(-M)),np.prod(1+x+y)**-1)
    p=.7;qpow=1.2
    B,bw=beta_quad(p,M-p);C,cw=beta_quad(qpow,M-qpow)
    rhs=sum(bw[i]*cw[j]/np.prod(1+b*x+c*y) for i,b in enumerate(B) for j,c in enumerate(C))
    chk("beta",np.dot(P,np.exp(-p*np.log(1+L*X)-qpow*np.log(1+L.conj()*Y))),rhs)
    # p=1 radial factor
    B,bw=beta_quad(1,M-1);rhs=0j
    for i,b in enumerate(B):
        for j,c in enumerate(B):
            r=abs(z);A=1+(1-b-c)*r*r
            K=(A+np.sqrt(A*A-4*(1-b)*(1-c)*r*r))/2
            zb=(1-b)*z/K;zc=(1-c)*z/K
            assert max(abs(zb),abs(zc))<1
            lhs=1+b*x+c*x.conj()
            fac=K*(1-zb*a)*(1-zc*a).conj()/abs(1-z*a)**2
            chk("factor",np.linalg.norm(lhs-fac),0)
            rhs+=bw[i]*bw[j]*K**(-N)/(prod(a,zb)*prod(a,zc).conj())
    direct=np.dot(P,abs(prod(a,z)*(1+L*X))**-2)
    chk("beta",direct,rhs)
    # log derivative formulas
    B,bw=beta_quad(1,M);bw=bw/M
    lval=0j;qval=0j
    for i,b in enumerate(B):
        D=1+b*x;F=1/np.prod(D)
        lval+=bw[i]*F*np.sum(d/D)
        for j,c in enumerate(B):
            D=1+b*x+c*x.conj();F=1/np.prod(D)
            qval+=bw[i]*bw[j]*F*(np.sum(d/D)*np.sum(d.conj()/D)+np.sum(abs(d)**2/D**2))
    t=L*(W@d)/(1+L*X)
    chk("linear",np.dot(P,t),lval)
    chk("quadratic",np.dot(P,abs(t)**2),qval)
    chk("ratio",np.dot(P,abs((prod(a,u)/prod(a,z))*(1+t))**2),abs(prod(a,u)/prod(a,z))**2*(1+2*lval.real+qval))
    # all selected product k=2,s=1
    x2=q(a,z2);d2=q(a,u2)-x2
    e=d.conj()
    direct=np.dot(P,t*(L*(W@d2)/(1+L*(W@x2)))*t.conj())
    BB,bb=dir_quad([1,1,M],14);bb=bb/poch(M,2)
    CC,cc=beta_quad(1,M,14);cc=cc/M
    ints=0j; ds=np.array([d,d2,e])
    for b,bwt in zip(BB,bb):
        for c,cwt in zip(CC,cc):
            Di=1+b[0]*x+b[1]*x2+c*x.conj();F=1/np.prod(Di)
            sums=0j
            for part in partitions(list(range(3))):
                val=1+0j
                for block in part:
                    val*=math.factorial(len(block)-1)*np.sum(np.prod(ds[block],axis=0)/Di**len(block))
                sums+=val
            ints+=bwt*cwt*F*sums
    chk("all_order",direct,ints)
    # all-order Laurent numerator polynomial: two plus and one minus
    Z=[z,z2];Y=[z.conjugate()];BB=[.23,.15];CC=[.37]
    f=np.poly1d([1.])
    plus=[np.poly1d([-zz,1]) for zz in Z]
    minus=[np.poly1d([1,-yy]) for yy in Y] # multiply a per negative
    allf=plus+minus
    for factor in allf:f*=factor
    R=f
    for j in range(len(Z)):
        g=np.poly1d([Z[j],0])
        for k,factor in enumerate(allf):
            if k!=j:g*=factor
        R+=BB[j]*g
    for j in range(len(Y)):
        g=np.poly1d([Y[j]])
        for k,factor in enumerate(allf):
            if k!=len(Z)+j:g*=factor
        R+=CC[j]*g
    roots=np.roots(R);inside=[a for a in roots if abs(a)<1];outside=[1/a for a in roots if abs(a)>1]
    assert len(inside)==1 and len(outside)==2
    K=R(1)/(np.prod([1-x for x in inside])*np.prod([1-x for x in outside]))
    for th in np.linspace(0,6,9):
        aa=np.exp(1j*th)
        val=R(aa)/aa
        est=K*np.prod([1-x/aa for x in inside])*np.prod([1-x*aa for x in outside])
        chk("root_factor",val,est)
# positive radial origin transform: independent deterministic origin sums
N=3;M=2;a=np.exp(1j*np.array([.1,1.3,4.7]));r=.37
coef=np.array([1.]+[0j]*100)
for ai in a:
    seq=(ai**np.arange(101))
    coef=np.convolve(coef,seq)[:101]
B,bw=beta_quad(1,M-1,18)
lhs=0j;rhs=0.
for i,b in enumerate(B):
    for j,c in enumerate(B):
        A=1+(1-b-c)*r*r;K=(A+np.sqrt(A*A-4*(1-b)*(1-c)*r*r))/2
        rb=(1-b)*r/K;rc=(1-c)*r/K
        val=0j
        for th in np.arange(256)*2*np.pi/256:
            val+=1/(prod(a,rb*np.exp(1j*th))*prod(a,rc*np.exp(1j*th)).conj())/256
        lhs+=bw[i]*bw[j]*K**(-N)*val
        rhs+=bw[i]*bw[j]*K**(-N)*np.dot((rb*rc)**np.arange(len(coef)),abs(coef)**2)
chk("radial",lhs,rhs)
print(json.dumps({"result":"PASS","counts":stats,"max_controls":mx},indent=2,sort_keys=True))
