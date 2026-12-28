"""Finite exact shift algebra and high-sublinear angular-calculus controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import pi
import numpy as np


def exact_composition():
    cases=0
    for n in (11,17):
        half=n//2
        grid=list(product(range(-half,half+1),repeat=2))
        def wrap(v):
            return tuple((x+half)%n-half for x in v)
        def sub(v,k):
            return tuple(x-y for x,y in zip(v,k))
        def add(v,k):
            return tuple(x+y for x,y in zip(v,k))
        ks=((1,0),(-1,0),(0,1),(0,-1))
        ls=((1,1),(-1,1),(0,-1))
        def c(k,v):
            # exact rational finite-band generator analogue with nonperiodic
            # seam factors irrelevant on central support.
            return F(k[0]*v[1]-k[1]*v[0])+F(k[0]+2*k[1],3)
        def a(l,v):
            x,y=v
            return F(x*x+l[0],x*x+y*y+1) if max(abs(x),abs(y))<=2 and v!=(0,0) else F(0)
        # Direct dictionary multiplication versus factorized commutator.
        dm,am={},{}
        for v in grid:
            for k in ks:dm[(v,wrap(sub(v,k)))]=c(k,v)
            for l in ls:am[(v,wrap(sub(v,l)))]=a(l,v)
        check=defaultdict(F)
        direct=defaultdict(F)
        for (u,m),x in dm.items():
            for (p,v),y in am.items():
                if p==m:direct[u,v]+=x*y
        for (u,m),x in am.items():
            for (p,v),y in dm.items():
                if p==m:direct[u,v]-=x*y
        for v,k,l in product(grid,ks,ls):
            c0=c(k,v);a0=a(l,v)
            col=wrap(sub(v,add(k,l)))
            coeff=c0*(a(l,wrap(sub(v,k)))-a0)+a0*(c0-c(k,wrap(sub(v,l))))
            if coeff:
                assert max(abs(x) for x in v)<=3
            check[v,col]+=coeff
            cases+=1
        assert {k:v for k,v in check.items() if v}=={k:v for k,v in direct.items() if v}
    return cases


LD=np.longdouble
PI=np.arccos(LD(-1))


def degree_zero(w):
    x,y=w
    r2=x*x+y*y
    return x*x/r2,np.array([2*x*y*y/r2**2,-2*y*x*x/r2**2],dtype=LD)


def cN(n,k,w):
    return -2*LD(n)*np.sin(PI*(k[0]*w[1]-k[1]*w[0])/n)


def cInf(k,w):
    return -2*PI*(k[0]*w[1]-k[1]*w[0])


def angular_commutator():
    reports=[]
    for n in (41**3,41**4,41**5,41**6,41**7):
        m=int(LD(n)**LD('.8'))
        w=np.array([m,3*m//5],dtype=LD)
        rad=np.linalg.norm(w)
        err=0.; raw=0.
        for k,l in product(((1,0),(0,1),(2,-1)),((1,1),(-2,1),(0,2))):
            a,d=degree_zero(w)
            cn=cN(n,k,w)
            actual=cn*(degree_zero(w-k)[0]-a)+a*(cn-cN(n,k,w-l))
            expected=-cInf(k,w)*np.dot(k,d)+a*cInf(k,l)
            err=max(err,abs(actual-expected))
            raw=max(raw,abs(cn-cInf(k,w)))
        bound=1/rad+(rad/n)**2
        # The raw generator mismatch indeed grows, but its angular
        # commutator error vanishes; test beyond N^(2/3).
        assert err<5000*bound
        reports.append((n,m,float(raw),float(err),float(err/bound)))
    assert reports[-1][2]>reports[0][2]*30
    assert reports[-1][3]<reports[0][3]/10
    return reports


def smoothstep(x):
    if x<=-1:return LD(0),LD(0)
    if x>=0:return LD(1),LD(0)
    z=x+1
    return z*z*(3-2*z),6*z*(1-z)


def cut(n,w):
    r=np.linalg.norm(np.array(w,dtype=LD))
    if r==0:return LD(0),np.zeros(2,dtype=LD)
    R=LD(n)**LD('.35')
    S=LD(n)**LD('.8')
    t=min(np.log(R),np.log(LD(n)/S))/3
    a,da=smoothstep(np.log(r/R)/t)
    b,db=smoothstep(np.log(S/r)/t)
    return a*b,(da*b-a*db)/t*np.array(w,dtype=LD)/r**2


def slow_radial():
    cases=0
    for n in (41**3,41**5,41**7):
        R=LD(n)**LD('.35'); S=LD(n)**LD('.8')
        t=min(np.log(R),np.log(LD(n)/S))/3
        for center in (R*np.exp(-t/2),S*np.exp(t/2)):
            w=np.array([center/2,center*np.sqrt(LD(3))/2],dtype=LD)
            b,db=cut(n,w)
            for k in ((1,0),(0,1),(2,1)):
                assert abs(cInf(k,w)*np.dot(k,2*b*db))<100/t
                chi=b*b
                finite=cN(n,k,w)*(cut(n,w-k)[0]**2-chi)
                linear=-cInf(k,w)*np.dot(k,2*b*db)
                bound=1/np.linalg.norm(w)+(np.linalg.norm(w)/n)**2
                assert abs(finite-linear)<1000*bound
                cases+=1
    return cases


def square_product():
    # Finite shifts of the same left-quantized function: the exact B*B
    # coefficient (l,j) is the sampled product at w+l, not at w.
    count=0
    for n in (41**3,41**5,41**7):
        R=LD(n)**LD('.35')
        S=LD(n)**LD('.8')
        for radius in (R,(R*S)**LD('.5'),S):
            w=np.array([radius/2,radius*np.sqrt(LD(3))/2],dtype=LD)
            def h(l,v):
                b,_=cut(n,v)
                a,_=degree_zero(v)
                return b*(a+l[0]+1j*l[1])
            for l,j in product(((1,0),(0,1),(-2,1)),repeat=2):
                direct=h(l,w+l).conjugate()*h(j,w+l)
                leading=h(l,w).conjugate()*h(j,w)
                assert abs(direct-leading)<100/radius
                count+=1
    return count


if __name__=="__main__":
    print("Exact rational commutator shift-composition checks:",exact_composition())
    print("High-sublinear angular residuals (N,|w_x|,raw mismatch,residual,scale factor):",angular_commutator())
    print("Log-slow radial derivative and cutoff residuals:",slow_radial())
    print("Left operator adjoint-product controls:",square_product())
