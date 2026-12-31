#!/usr/bin/env python3
"""Independent finite tests of exact viscous characteristics, free saddles, and the low-density count cut."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp as ce
from fractions import Fraction as Q
from math import ceil, cos, exp, pi, sin
from random import Random


def H0(a,z,deriv=0):
    n=len(a);q=[ce(2j*pi*(z-y)/n) for y in a]
    if deriv==0: return (1j*pi/n)*sum((1+k)/(1-k) for k in q)
    if deriv==1: return -4*(pi/n)**2*sum(k/(1-k)**2 for k in q)
    return -8j*(pi/n)**3*sum(k*(1+k)/(1-k)**3 for k in q)


def coeff(a):
    n=len(a);c=[1]
    for v in a:
        z=-ce(-2j*pi*v/n); c=[(c[k] if k<len(c) else 0)+(z*c[k-1] if k else 0) for k in range(len(c)+1)]
    return c


def Hm(c,s,z):
    n=len(c)-1; w=ce(2j*pi*z/n)
    v=[c[k]*exp(-2*pi*pi*s*k*(n-k)/n**2)*w**k for k in range(n+1)]
    return 1j*pi-2j*pi/n*sum(j*b for j,b in enumerate(v))/sum(v)


def free(a,s,z):
    w=z+1j*s*pi
    for _ in range(900):
        b=z+s*H0(a,w)
        if abs(b-w)<1e-12*(1+abs(z)): return H0(a,b)
        w=(w+b)/2
    raise AssertionError('free fixed point did not converge')


def height(a,s,u):
    n=len(a)
    k=[sin(pi*(u-y)/n) for y in a]
    if all(abs(t)>1e-10 for t in k) and sum((pi/(n*t))**2 for t in k)<=1/s:
        return 0.
    lo,hi=0.,max(2*s*pi+2*n+1,1.)
    for _ in range(62):
        v=(lo+hi)/2
        if H0(a,u+1j*v).imag>v/s: lo=v
        else: hi=v
    return (lo+hi)/2


def retained(d,s,u):
    b=height(d,s,u); h=H0(d,u+1j*b)
    return u-s*h.real,b


def fixtures():
    R=Random(3117531); out=[]
    for n in (5,9,13):
        out.extend(([(j+.18*R.uniform(-1,1)) for j in range(n)],
                    [.08*R.uniform(-1,1) for _ in range(n)],
                    [0]*(n//2)+[n/2]*(n-n//2)))
    return out


def characteristics():
    stat=[0,0.,0.,0.]
    for a in fixtures():
        c=coeff(a); n=len(a)
        for s in (.13,.7,2.1,8.):
            for j in range(4):
                z=n*(.123+j*.251)+1j*(8*s+.6+j*.4)**.5
                hm=Hm(c,s,z); hf=free(a,s,z);st=220;dv=-s/st;w=z
                for l in range(st):
                    u=s+l*dv
                    k1=-Hm(c,u,w); k2=-Hm(c,u+dv/2,w+dv*k1/2)
                    k3=-Hm(c,u+dv/2,w+dv*k2/2); k4=-Hm(c,u+dv,w+dv*k3)
                    w+=dv*(k1+2*k2+2*k3+k4)/6
                h0=H0(a,w); e=abs(h0-hm)*z.imag; f=abs(w-s*h0-z)*z.imag/s
                g=abs(hm-hf)/(1/z.imag+4*s*hf.imag/z.imag**2)
                assert e<=1.000001 and f<=1.000001 and g<=1.000001
                stat[0]+=1;stat[1:]=list(map(max,stat[1:],[e,f,g]))
    return stat


def saddles():
    cnt=0;bad=0;dens=0.;der=0.;ratio=0.
    for a in fixtures():
        n=len(a)
        for s in (.055,.31,1.3,4.7):
            K=301; grid=[n*(j+.319)/K for j in range(K+1)]
            values=[retained(a,s,u) for u in grid]; acc=0.
            for j,((th,b),(th1,b1)) in enumerate(zip(values,values[1:])):
                assert th1>=th-2.e-10
                acc+=(b+b1)/2*(th1-th)/(pi*s*n)
                if b<1.e-6: bad+=1; continue
                u=grid[j]; w=u+1j*b; J=1-s*H0(a,w,1)
                assert J.real>0 and abs(w-s*H0(a,w)-th)<1.e-9*(1+n)
                # Independent directional second derivative/contour loss on both sides.
                y=b*(1.025 if j%2 else .975); delt=.5j*pi/n
                logder=lambda v: H0(a,u+1j*v).imag-v/s
                Qdiff=(y-b)*(logder(y)+4*logder((y+b)/2)+logder(b))/6
                assert Qdiff<0
                ratio=max(ratio,abs(Qdiff/(-(y-b)**2*J.real/(2*s))-1))
                if j%43==0 and b>.15:
                    e=1.e-5
                    numeric=(retained(a,s,u+e)[0]-retained(a,s,u-e)[0])/(2*e)
                    err=abs(numeric-abs(J)**2/J.real)/max(1.,abs(numeric)); der=max(der,err)
                    assert err<2.e-5
                cnt+=1
            dens=max(dens,abs(acc-1.)); assert abs(acc-1)<.02
    return cnt,bad,dens,der,ratio


def exact_kernels():
    count=0
    for a in range(-19,20):
        for b in range(1,13):
            for y in range(0,12):
                D=Q(a*a+b*b); v=(y*y-b*b)/D
                assert 1+v==Q(a*a+y*y)/D and (1+v)>=0
                assert 1/D-Q(a*a-b*b)/D**2==2*b*b/(D**2)
                count+=1
    vac=0;rng=Random(11417)
    for eta in (2,3,4,6):
        N=12*eta; labels=[rng.randrange(N) for _ in range(N)]
        for k in range(12):
            cell=[(k*eta+j)%N for j in range(eta)]
            ext={(k*eta+j)%N for j in range(-1,eta+1)}; idx=[a for a in labels if a in ext]
            for x in cell:
                # The periodized full Poisson sum dominates its shortest-lift summands.
                dist=lambda a:min((a-x)%N,(x-a)%N)
                R=sum(Q(eta,eta*eta+dist(a)**2) for a in labels)
                assert Q(len(idx),5*eta)<=R;vac+=1
    return count,vac


if __name__=='__main__':
    a,b=exact_kernels(); c=characteristics(); d=saddles()
    print(f'{a} exact pole and contour/kernels; {b} exact hostile low-density cell incidences.')
    print(f'{c[0]} independent complex characteristic integrations; max scaled viscous,foot,free errors {c[1]:.5g}, {c[2]:.5g}, {c[3]:.5g}.')
    print(f'{d[0]} actual finite positive-saddle controls, {d[1]} vacuum grid origins; max mean-density quadrature error {d[2]:.6g}, implicit slope relative error {d[3]:.6g}, nonflat action curvature deviation {d[4]:.6g}.')
